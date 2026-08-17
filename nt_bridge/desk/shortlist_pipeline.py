"""Canonical desk shortlist pipeline (floors, not parks).

1. Load seat JSON(s) / placeable list
2. Validate research contracts
3. Evidence floors + honest-EV rank (no family parks, no kill formula)
4. Log rejects (closed reasons)
5. Match-sim fail-closed on prior_only football goals
6. Return surviving seats + diagnostics

CLI: ``python run_nt.py desk-pipeline --seats-dir outbox --run-id …``
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge.ledger import ROOT
from nt_bridge.market_family import infer_family, is_goals_family
from nt_bridge.quality_mode import (
    enforce_core_share,
    evidence_floor_reason,
    log_rejects,
    quality_mode_active,
    score_candidate,
)
from nt_bridge.research_contract import validate_seat_payload


def _utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass
class PipelineResult:
    ok: bool
    code: str
    placeables: list[dict[str, Any]] = field(default_factory=list)
    rejects: list[dict[str, Any]] = field(default_factory=list)
    match_sim: dict[str, Any] | None = None
    summary: str = ""
    quality_mode: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _load_seat_payloads(
    seats_dir: Path | None = None,
    seat_files: list[Path] | None = None,
    placeables: list[dict[str, Any]] | None = None,
    *,
    run_id: str = "",
    wave: str = "",
) -> list[dict[str, Any]]:
    """Collect placeables from this-run seat JSON files or a direct list.

    Always runs research-contract validation — no bypass path.
    """
    qm = quality_mode_active()
    payloads: list[Any] = []
    if placeables is not None:
        payloads.append({"placeables": list(placeables)})
    files: list[Path] = list(seat_files or [])
    if seats_dir is not None:
        from nt_bridge.coverage_ledger import list_this_run_seat_files

        files.extend(
            list_this_run_seat_files(
                seats_dir,
                run_id=run_id,
                fail_unscoped_outbox=True,
                wave=wave or None,
            )
        )
    for f in files:
        try:
            data = json.loads(f.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            continue
        payloads.append(data)

    out: list[dict[str, Any]] = []
    for data in payloads:
        vr = validate_seat_payload(data, quality_mode=qm)
        out.extend(vr.placeables_kept)
        # contract drops become rejects
        for d in vr.placeables_dropped:
            out.append({**d, "_contract_dropped": True})
    return out


def _reject_audit_fields(pl: dict[str, Any]) -> dict[str, Any]:
    from nt_bridge.h2h_audit import blocking_for_selection

    return {
        "blocking_flags": blocking_for_selection(
            pl,
            {
                "blocking_by_side": pl.get("blocking_by_side") or {},
                "home": pl.get("home"),
                "away": pl.get("away"),
                "ml_pair": pl.get("ml_pair") or {},
                "sport": pl.get("sport"),
            },
        ),
        "h2h_n_used": pl.get("h2h_n_used"),
        "h2h_n_deduped": pl.get("h2h_n_deduped"),
        "addressed_flags": pl.get("addressed_flags"),
    }


def _score_placeables(
    placeables: list[dict[str, Any]],
    *,
    recent_families: list[str] | None = None,
) -> tuple[list[Any], list[dict[str, Any]]]:
    scored = []
    rejects: list[dict[str, Any]] = []
    for pl in placeables:
        if pl.get("_contract_dropped"):
            rejects.append(
                {
                    "match": pl.get("match"),
                    "selection": pl.get("selection"),
                    "reason": "research_contract:"
                    + ",".join(pl.get("contract_errors") or ["dropped"]),
                    "family": pl.get("cat"),
                    **_reject_audit_fields(pl),
                }
            )
            continue
        fam = str(pl.get("cat") or infer_family(str(pl.get("selection") or "")))
        try:
            odds = float(pl.get("odds") or 0)
            pm = float(pl.get("p_model")) if pl.get("p_model") is not None else None
        except (TypeError, ValueError):
            rejects.append(
                {
                    "match": pl.get("match"),
                    "selection": pl.get("selection"),
                    "reason": "invalid_odds_or_p_model",
                    "family": fam,
                    **_reject_audit_fields(pl),
                }
            )
            continue
        floor = evidence_floor_reason(pl)
        if floor:
            rejects.append(
                {
                    "match": pl.get("match"),
                    "selection": pl.get("selection"),
                    "family": fam,
                    "reason": floor,
                    "event_key": pl.get("event_key"),
                    "p0": pl.get("p0"),
                    "p_model": pl.get("p_model"),
                    "notes": pl.get("notes"),
                    "sources": pl.get("sources") or pl.get("sources_ranked"),
                    **_reject_audit_fields(pl),
                }
            )
            continue
        sc = score_candidate(
            family=fam,
            odds=odds,
            p_model=pm,
            data_quality=str(pl.get("data_quality") or "prior_only"),
            recent_families=recent_families,
            quality_mode=quality_mode_active(),
            match=str(pl.get("match") or ""),
            selection=str(pl.get("selection") or ""),
            sport=str(pl.get("sport") or ""),
        )
        if sc.reject_reason == "suspended_family_quality_mode":
            sc.reject_reason = ""
        if sc.score <= 0:
            reason = sc.reject_reason or "no_honest_ev"
            if reason == "suspended_family_quality_mode":
                reason = "missing_evidence"
            if reason == "ev_non_positive":
                reason = "no_honest_ev"
            rejects.append(
                {
                    "match": sc.match,
                    "selection": sc.selection,
                    "family": sc.family,
                    "reason": reason,
                    "score": sc.score,
                    "data_quality": sc.data_quality,
                    "event_key": pl.get("event_key"),
                    "p0": pl.get("p0"),
                    "p_model": pl.get("p_model"),
                    "notes": pl.get("notes"),
                    "sources": pl.get("sources") or pl.get("sources_ranked"),
                    **_reject_audit_fields(pl),
                }
            )
        else:
            scored.append((sc, pl))
    return scored, rejects


def _match_sim_input_from_placeables(
    placeables: list[dict[str, Any]],
) -> dict[str, Any]:
    """Build match-sim payload for football goals placeables that have rates."""
    by_match: dict[str, dict[str, Any]] = {}
    tickets: list[dict[str, Any]] = []
    for pl in placeables:
        match = str(pl.get("match") or "")
        tickets.append(
            {
                "match": match,
                "selection": pl.get("selection"),
                "odds": pl.get("odds"),
                "stake": pl.get("stake") or 10,
                "p_model": pl.get("p_model"),
                "cat": pl.get("cat"),
            }
        )
        cat = str(pl.get("cat") or "")
        if not is_goals_family(cat):
            continue
        if pl.get("lambda_home") is None and not all(
            pl.get(k) is not None
            for k in (
                "home_xg_for",
                "home_xg_against",
                "away_xg_for",
                "away_xg_against",
            )
        ):
            continue
        mkey = match
        if mkey not in by_match:
            home = pl.get("home") or ""
            away = pl.get("away") or ""
            if (not home or not away) and " - " in match:
                home, away = [x.strip() for x in match.split(" - ", 1)]
            if (not home or not away) and " vs " in match.lower():
                parts = match.split(" vs ", 1) if " vs " in match else match.split(" VS ", 1)
                if len(parts) == 2:
                    home, away = parts[0].strip(), parts[1].strip()
            by_match[mkey] = {
                "match": match.replace(" - ", " vs ") if " vs " not in match else match,
                "home": home,
                "away": away,
                "sport": "football",
                "lambda_home": pl.get("lambda_home"),
                "lambda_away": pl.get("lambda_away"),
                "home_xg_for": pl.get("home_xg_for"),
                "home_xg_against": pl.get("home_xg_against"),
                "away_xg_for": pl.get("away_xg_for"),
                "away_xg_against": pl.get("away_xg_against"),
                "source_quality": "high"
                if pl.get("data_quality") == "full"
                else "medium",
                "data_sources": pl.get("data_sources") or [],
                "tickets": [],
            }
        by_match[mkey]["tickets"].append(
            {
                "match": by_match[mkey]["match"],
                "selection": pl.get("selection"),
                "odds": pl.get("odds"),
                "stake": pl.get("stake") or 10,
                "p_model": pl.get("p_model"),
            }
        )
    return {"matches": list(by_match.values()), "tickets": tickets}


def run_shortlist_pipeline(
    *,
    seats_dir: str | Path | None = None,
    seat_files: list[str | Path] | None = None,
    placeables: list[dict[str, Any]] | None = None,
    recent_families: list[str] | None = None,
    run_match_sim: bool = True,
    write_sim: bool = True,
    n_trials: int = 10_000,
    seed: int = 42,
    equity_nok: float | None = None,
    liquid_nok: float | None = None,
    min_core_share: float = 0.70,
    max_n: int = 15,
    run_id: str = "",
    ledger_path: str | Path | None = None,
    wave: str = "",
    rates_path: str | Path | None = None,
) -> PipelineResult:
    """Single canonical path: floors → honest-EV rank → placeables."""
    qm = quality_mode_active()
    rid = run_id or _utc()
    wave_n = wave
    if not wave_n and ledger_path:
        from nt_bridge.coverage_ledger import load_ledger

        try:
            wave_n = str(load_ledger(ledger_path).get("wave") or "")
        except (OSError, ValueError, TypeError):
            wave_n = ""
    raw = _load_seat_payloads(
        seats_dir=Path(seats_dir) if seats_dir else None,
        seat_files=[Path(p) for p in seat_files] if seat_files else None,
        placeables=placeables,
        run_id=rid if run_id else "",
        wave=wave_n,
    )
    if not rates_path and rid:
        from nt_bridge.ledger import ROOT as _ROOT

        cand = _ROOT / "outbox" / f"rates_{rid}.json"
        if cand.is_file():
            rates_path = cand
    if rates_path:
        from nt_bridge.rates_prefetch import apply_card_haircuts, load_rates_file

        try:
            rates = load_rates_file(rates_path)
        except (OSError, json.JSONDecodeError):
            rates = {}
        cards = [c for c in (rates.get("cards") or []) if isinstance(c, dict)]

        def _card_for(pl: dict[str, Any]) -> dict[str, Any] | None:
            ek = str(pl.get("event_key") or "")
            if ek:
                for c in cards:
                    if str(c.get("event_key") or "") == ek:
                        return c
            m = str(pl.get("match") or "").lower()
            for c in cards:
                home = str(c.get("home") or "").lower()
                away = str(c.get("away") or "").lower()
                if home and away and home in m and away in m:
                    return c
                cm = str(c.get("match") or "").lower()
                if cm and (cm in m or m in cm):
                    return c
            return None

        raw = [apply_card_haircuts(pl, _card_for(pl)) for pl in raw]
    scored_pairs, rejects = _score_placeables(raw, recent_families=recent_families)
    scored_only = [sc for sc, _ in scored_pairs]
    src_by_key = {(sc.match, sc.selection): pl for sc, pl in scored_pairs}
    # core share is a fill preference, not a reject
    accepted, share_rejects = enforce_core_share(
        scored_only, min_core_share=min_core_share, max_n=max_n
    )
    for r in share_rejects:
        if r.get("reason") == "suspended_family_quality_mode":
            continue
        rejects.append(r)
    from nt_bridge.line_score import midband_rank_ev

    accepted = sorted(
        accepted,
        key=lambda c: (midband_rank_ev(c.odds, c.rough_ev), c.rough_ev),
        reverse=True,
    )

    survivors: list[dict[str, Any]] = []
    for sc in accepted:
        pl = dict(src_by_key.get((sc.match, sc.selection)) or {})
        if not pl:
            pl = {
                "match": sc.match,
                "selection": sc.selection,
                "odds": sc.odds,
                "p_model": sc.p_model,
                "data_quality": sc.data_quality,
                "cat": sc.family,
                "stake": 10,
                "EV": sc.rough_ev,
            }
        pl["quality_score"] = sc.score
        pl["cat"] = pl.get("cat") or sc.family
        survivors.append(pl)

    match_sim_result = None
    if run_match_sim and survivors:
        sim_in = _match_sim_input_from_placeables(survivors)
        if sim_in.get("matches"):
            try:
                from nt_bridge.match_sim import run_shortlist, write_match_sim
            except ImportError:
                run_shortlist = None  # type: ignore[assignment]
            if run_shortlist is not None:
                match_sim_result = run_shortlist(
                    sim_in,
                    n_trials=n_trials,
                    seed=seed,
                    equity_nok=equity_nok,
                    liquid_nok=liquid_nok,
                    write_portfolio_layer=True,
                )
                if write_sim:
                    write_match_sim(match_sim_result)
                # fail-closed: drop FB goals tickets not placeable
                placeable_keys = set()
                for m in match_sim_result.get("matches") or []:
                    if m.get("placeable") is True:
                        placeable_keys.add(str(m.get("match") or "").lower())
                        placeable_keys.add(str(m.get("home") or "").lower())
                kept: list[dict[str, Any]] = []
                for pl in survivors:
                    cat = str(pl.get("cat") or "")
                    if is_goals_family(cat):
                        mk = str(pl.get("match") or "").lower()
                        ok = any(k and k in mk for k in placeable_keys if k)
                        if not ok and placeable_keys:
                            ok = any(mk in k for k in placeable_keys if len(k) > 3)
                        if not placeable_keys:
                            ok = False
                        if not ok:
                            rejects.append(
                                {
                                    "match": pl.get("match"),
                                    "selection": pl.get("selection"),
                                    "family": cat,
                                    "reason": "missing_evidence",
                                    "data_quality": pl.get("data_quality"),
                                }
                            )
                            continue
                        for m in match_sim_result.get("matches") or []:
                            if m.get("placeable") and str(
                                pl.get("match") or ""
                            ).lower() in str(m.get("match") or "").lower():
                                for t in m.get("tickets") or []:
                                    if t.get("selection") == pl.get("selection") and t.get(
                                        "p_model_from_match_sim"
                                    ) is not None:
                                        pl["p_model"] = t["p_model_from_match_sim"]
                                        pl["p_model_source"] = "match_sim_matrix"
                    kept.append(pl)
                survivors = kept
        else:
            # no rates for any FB goals — drop all goals placeables
            kept = []
            for pl in survivors:
                if is_goals_family(str(pl.get("cat") or "")):
                    rejects.append(
                        {
                            "match": pl.get("match"),
                            "selection": pl.get("selection"),
                            "family": pl.get("cat"),
                            "reason": "missing_evidence",
                        }
                    )
                else:
                    kept.append(pl)
            survivors = kept

    log_rejects(rejects, run_id=rid)
    if ledger_path:
        from nt_bridge.coverage_ledger import apply_pipeline, load_ledger, save_ledger

        led = load_ledger(ledger_path)
        apply_pipeline(led, survivors=survivors, rejects=rejects)
        save_ledger(led, ledger_path)
    summary = (
        f"desk_pipeline · quality_mode={qm} · "
        f"in={len(raw)} survivors={len(survivors)} rejects={len(rejects)} · "
        f"match_sim_placeable="
        f"{(match_sim_result or {}).get('n_placeable', 'n/a')}"
    )
    code = "PIPELINE_OK" if survivors else "PIPELINE_EMPTY"
    return PipelineResult(
        ok=True,  # empty is legal after a finished file; not celebrated
        code=code,
        placeables=survivors,
        rejects=rejects,
        match_sim=match_sim_result,
        summary=summary,
        quality_mode=qm,
    )


def write_pipeline_result(result: PipelineResult, path: str | Path | None = None) -> Path:
    out = Path(path) if path else ROOT / "data" / "state" / "desk_pipeline_last.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = result.to_dict()
    payload["generated_at"] = _utc()
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out
