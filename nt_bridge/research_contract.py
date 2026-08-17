"""Pure research-seat contract validation (no input mutation).

Placeable dict in → violations out; optional normalize() returns cleaned copy.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any

from nt_bridge.market_family import GOALS_FAMILIES, is_goals_family

REQUIRED_PLACEABLE_FIELDS = (
    "match",
    "selection",
    "odds",
    "stake",
    "p0",
    "p_model",
    "EV",
    "cat",
)

# Rates-prefetch match-path hosts count as P1. Seats must not re-scrape these.
P1_FOOTBALL = (
    "transfermarkt",
    "fbref",
    "understat",
    "fbref.com",
    "understat.com",
    "transfermarkt.",
    "fotmob.com",
    "fotmob",
    "flashscore.com",
    "flashscore.",
)


@dataclass
class ContractResult:
    ok: bool
    code: str
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    placeables_kept: list[dict[str, Any]] = field(default_factory=list)
    placeables_dropped: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _has_p1_source(sources: Any) -> bool:
    if not sources:
        return False
    if isinstance(sources, str):
        blob = sources.lower()
        return any(p in blob for p in P1_FOOTBALL)
    if isinstance(sources, list):
        for s in sources:
            if isinstance(s, dict):
                u = str(s.get("url") or s.get("source") or "").lower()
            else:
                u = str(s).lower()
            if any(p in u for p in P1_FOOTBALL):
                return True
    return False


def _rates_present(pl: dict[str, Any]) -> bool:
    if pl.get("lambda_home") is not None and pl.get("lambda_away") is not None:
        return True
    xg_keys = (
        "home_xg_for",
        "home_xg_against",
        "away_xg_for",
        "away_xg_against",
    )
    if all(pl.get(k) is not None for k in xg_keys):
        return True
    rates = pl.get("rates") or pl.get("lambdas") or {}
    if isinstance(rates, dict) and rates.get("lambda_home") is not None:
        return rates.get("lambda_away") is not None
    return False


def _cannot_estimate(pl: dict[str, Any]) -> bool:
    if pl.get("cannot_estimate_rates") is True:
        return True
    rates = pl.get("rates") or {}
    return isinstance(rates, dict) and rates.get("cannot_estimate") is True


def normalize_placeable(pl: dict[str, Any]) -> dict[str, Any]:
    """Return a new dict with aliases resolved. Does not mutate input."""
    out = dict(pl)
    if out.get("EV") is None and out.get("ev") is not None:
        out["EV"] = out["ev"]
    if out.get("sources_ranked") is None and out.get("sources") is not None:
        out["sources_ranked"] = out["sources"]
    if out.get("form_last_5") is None and out.get("form") is not None:
        out["form_last_5"] = out["form"]
    if out.get("injury_lineup") is None and out.get("injuries") is not None:
        out["injury_lineup"] = out["injuries"]
    if not out.get("data_quality"):
        xg = str(out.get("xg") or "").lower()
        if xg == "ok":
            out["data_quality"] = "full"
        elif xg == "partial":
            out["data_quality"] = "partial"
        elif xg == "na" or _cannot_estimate(out) or not _rates_present(out):
            if is_goals_family(str(out.get("cat") or "")):
                out["data_quality"] = "prior_only"
            else:
                out["data_quality"] = out.get("data_quality") or "partial"
        else:
            out["data_quality"] = "partial"
    if _cannot_estimate(out) and is_goals_family(str(out.get("cat") or "")):
        out["data_quality"] = "prior_only"
    return out


def validate_placeable(pl: dict[str, Any], *, sport: str = "") -> list[str]:
    """Pure: return list of violation codes. Does not mutate pl."""
    if not isinstance(pl, dict):
        return ["placeable_not_object"]
    n = normalize_placeable(pl)
    errs: list[str] = []

    for f in REQUIRED_PLACEABLE_FIELDS:
        if n.get(f) in (None, "", []):
            errs.append(f"missing_{f}")

    # structure fields required in quality mode
    if n.get("sources_ranked") in (None, "", []) and "sources=" not in str(n.get("notes") or ""):
        errs.append("missing_sources_ranked")
    if n.get("form_last_5") in (None, "", []) and n.get("form") is None:
        errs.append("missing_form_last_5")
    if (
        n.get("injury_lineup") in (None, "")
        and n.get("injuries") is None
        and n.get("injury_conf") is None
    ):
        errs.append("missing_injury_lineup")
    if n.get("data_quality") in (None, ""):
        errs.append("missing_data_quality")

    cat = str(n.get("cat") or "")
    sport_l = (sport or str(n.get("sport") or "")).lower()
    non_fb = any(
        tok in sport_l
        for tok in (
            "baseball",
            "mlb",
            "tennis",
            "dota",
            "lol",
            "esport",
            "basket",
            "darts",
            "snooker",
            "hockey",
            "handball",
            "golf",
            "american",
        )
    )
    football = (not non_fb) and (
        (not sport_l)
        or any(tok in sport_l for tok in ("football", "soccer", "fotball"))
    )
    goals = football and is_goals_family(cat)

    if goals:
        rates_ok = _rates_present(n)
        cannot = _cannot_estimate(n)
        if not rates_ok and not cannot:
            errs.append("missing_lambda_or_xg_or_cannot_estimate")
        if cannot or not rates_ok or str(n.get("data_quality") or "").lower() == "prior_only":
            errs.append("prior_only_football_goals")
        src = (
            n.get("sources_ranked")
            or n.get("sources")
            or n.get("notes")
            or n.get("lambda_source")
            or n.get("xg_source")
        )
        form = n.get("form_last_5")
        if isinstance(form, dict) and form.get("source"):
            src = f"{src} {form.get('source')}"
        if not _has_p1_source(src) and not cannot:
            errs.append("missing_p1_source_transfermarkt_fbref_understat")

    try:
        odds = float(n.get("odds") or 0)
        pm = float(n.get("p_model"))
        if odds <= 1:
            errs.append("odds_invalid")
        if pm <= 0 or pm >= 1:
            errs.append("p_model_out_of_range")
    except (TypeError, ValueError):
        errs.append("p_model_or_odds_invalid")

    n_used = _as_int(n.get("h2h_n_used"))
    n_ok = _as_int(n.get("h2h_n_deduped"))
    if n_used is not None and n_ok is not None and n_used > n_ok:
        errs.append("h2h_n_exceeds_card")

    from nt_bridge.h2h_audit import blocking_for_selection

    blocking = blocking_for_selection(
        n,
        {
            "blocking_by_side": n.get("blocking_by_side") or {},
            "home": n.get("home"),
            "away": n.get("away"),
            "ml_pair": n.get("ml_pair") or {},
            "sport": n.get("sport"),
        },
    )
    addressed = n.get("addressed_flags")
    if blocking:
        if not isinstance(addressed, dict) or any(f not in addressed for f in blocking):
            errs.append("unaddressed_blocking_flag")

    return errs


def _as_int(v: Any) -> int | None:
    if v is None or v == "" or isinstance(v, bool):
        return None
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def validate_seat_payload(
    payload: dict[str, Any] | list[Any],
    *,
    quality_mode: bool = True,
    drop_prior_only_goals: bool = True,
) -> ContractResult:
    """Validate research-seat JSON. Pure w.r.t. input (uses copies)."""
    errors: list[str] = []
    warnings: list[str] = []
    kept: list[dict[str, Any]] = []
    dropped: list[dict[str, Any]] = []

    rejects: list[Any] = []
    if isinstance(payload, list):
        placeables = payload
    else:
        placeables = list(payload.get("placeables") or [])
        rejects = list(payload.get("rejects") or payload.get("reject_table") or [])
        if not placeables and not rejects:
            warnings.append("no_rejects_and_no_placeables")
        for rej in rejects:
            if not isinstance(rej, dict):
                continue
            reason = str(rej.get("reason") or rej.get("reject_reason") or "")
            if reason != "no_honest_ev":
                continue
            key = str(rej.get("event_key") or rej.get("match") or "?")
            if rej.get("p0") is None or rej.get("p_model") is None:
                warnings.append(f"{key}:reject_missing_p0_p_model")
            notes = str(rej.get("notes") or "")
            has_src = (
                "sources=" in notes
                or "NO_WEB=" in notes
                or rej.get("sources")
                or rej.get("sources_ranked")
            )
            if not has_src:
                warnings.append(f"{key}:reject_missing_sources")
            if rej.get("n_mid_scanned") is None and rej.get("n_mid_band") is None:
                warnings.append(f"{key}:reject_missing_n_mid_scanned")

    for pl in placeables:
        if not isinstance(pl, dict):
            dropped.append({"raw": pl, "contract_errors": ["not_object"]})
            continue
        cleaned = normalize_placeable(pl)
        errs = validate_placeable(cleaned, sport=str(cleaned.get("sport") or ""))
        hard = [
            e
            for e in errs
            if e.startswith("missing_")
            or e
            in (
                "p_model_out_of_range",
                "p_model_or_odds_invalid",
                "odds_invalid",
                "h2h_n_exceeds_card",
            )
        ]
        if quality_mode and drop_prior_only_goals and "prior_only_football_goals" in errs:
            hard.append("prior_only_football_goals")
        if hard:
            dropped.append({**cleaned, "contract_errors": errs})
            errors.append(f"{cleaned.get('match')}|{cleaned.get('selection')}: " + ",".join(errs))
        else:
            if errs:
                warnings.extend(errs)
            kept.append(cleaned)

    if placeables and not kept and quality_mode:
        code = "RESEARCH_CONTRACT_ALL_DROPPED"
        ok = False
    elif not placeables:
        code = "RESEARCH_CONTRACT_EMPTY_OK"
        ok = True
    elif kept and errors:
        code = "RESEARCH_CONTRACT_PARTIAL"
        ok = True
    elif not errors:
        code = "RESEARCH_CONTRACT_OK"
        ok = True
    else:
        code = "RESEARCH_CONTRACT_FAIL"
        ok = False

    return ContractResult(
        ok=ok,
        code=code,
        errors=errors,
        warnings=warnings,
        placeables_kept=kept,
        placeables_dropped=dropped,
    )


def load_and_validate_seat_file(path: str | Path, **kwargs: Any) -> ContractResult:
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    return validate_seat_payload(data, **kwargs)
