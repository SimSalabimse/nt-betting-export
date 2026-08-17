"""Quality mode = coverage ledger + evidence floors ON (2026-08-12 constitution).

Families stay eligible. Rank by honest EV = p_model × odds − 1.
data_quality is a gate (prior_only / missing numbers), not a kill multiplier.
Learning bans and family parks are not applied on the desk path.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge.ledger import ROOT
from nt_bridge.market_family import (
    CORE_FAMILIES,
    SUSPENDED_FAMILIES,
    is_core,
    is_goals_family,
    is_suspended,
    market_maturity as _market_maturity,
)

# ── Quality mode: coverage ledger + floors (not family parks) ─────────

QUALITY_MODE_DEFAULT = True  # coverage + evidence floors ON

DATA_QUALITY_SCORE = {
    "full": 1.0,
    "partial": 0.55,
    "prior_only": 0.05,
    "none": 0.0,
    "error": 0.0,
    "unsupported": 0.0,
}

ENFORCEABLE_RULES_PATH = ROOT / "data" / "state" / "enforceable_filters.json"
REJECT_LOG_PATH = ROOT / "data" / "state" / "shortlist_rejects.jsonl"
QUALITY_MODE_PATH = ROOT / "data" / "state" / "quality_mode.json"


def _utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def quality_mode_active(cfg: dict[str, Any] | None = None) -> bool:
    """Return whether temporary quality mode is on."""
    if cfg and "quality_mode" in cfg:
        return bool(cfg["quality_mode"])
    if QUALITY_MODE_PATH.exists():
        try:
            d = json.loads(QUALITY_MODE_PATH.read_text(encoding="utf-8"))
            if "enabled" in d:
                return bool(d["enabled"])
        except (OSError, json.JSONDecodeError):
            pass
    return QUALITY_MODE_DEFAULT


def set_quality_mode(enabled: bool, reason: str = "") -> Path:
    QUALITY_MODE_PATH.parent.mkdir(parents=True, exist_ok=True)
    QUALITY_MODE_PATH.write_text(
        json.dumps(
            {
                "enabled": enabled,
                "reason": reason,
                "updated_at": _utc(),
                "coverage_ledger": True,
                "floors": True,
                "meaning": "coverage ledger + evidence floors ON; families stay eligible",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return QUALITY_MODE_PATH


def load_enforceable_filters() -> dict[str, Any]:
    if not ENFORCEABLE_RULES_PATH.exists():
        return {"schema": "enforceable_filters_v1", "rules": [], "banned_until": {}}
    try:
        return json.loads(ENFORCEABLE_RULES_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"schema": "enforceable_filters_v1", "rules": [], "banned_until": {}}


def save_enforceable_filters(data: dict[str, Any]) -> Path:
    ENFORCEABLE_RULES_PATH.parent.mkdir(parents=True, exist_ok=True)
    data["updated_at"] = _utc()
    ENFORCEABLE_RULES_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return ENFORCEABLE_RULES_PATH


def append_enforceable_rule(
    *,
    family: str,
    action: str,
    reason: str,
    until_n: int | None = None,
    source_settle: str = "",
) -> dict[str, Any]:
    """Learning seat / orchestrator writes hard filter for next shortlist.

    action: ban | deprioritise | require_full_data | haircut
    """
    data = load_enforceable_filters()
    rule = {
        "family": family,
        "action": action,
        "reason": reason,
        "until_n": until_n,
        "source_settle": source_settle,
        "created_at": _utc(),
        "active": True,
    }
    rules = list(data.get("rules") or [])
    # replace same family+action
    rules = [r for r in rules if not (r.get("family") == family and r.get("action") == action)]
    rules.append(rule)
    data["rules"] = rules
    if action == "ban":
        banned = dict(data.get("banned_until") or {})
        banned[family] = {"until_n": until_n, "reason": reason, "created_at": _utc()}
        data["banned_until"] = banned
    save_enforceable_filters(data)
    return rule


def family_is_banned(family: str, n_family: int | None = None) -> tuple[bool, str]:
    data = load_enforceable_filters()
    fam = (family or "").strip()
    banned = data.get("banned_until") or {}
    if fam in banned:
        meta = banned[fam] or {}
        until_n = meta.get("until_n")
        if until_n is None or n_family is None or n_family < int(until_n):
            return True, str(meta.get("reason") or "enforceable ban")
    for r in data.get("rules") or []:
        if not r.get("active", True):
            continue
        if r.get("family") == fam and r.get("action") == "ban":
            until_n = r.get("until_n")
            if until_n is None or n_family is None or n_family < int(until_n):
                return True, str(r.get("reason") or "enforceable ban")
    return False, ""


def data_quality_score(q: str | None) -> float:
    return float(DATA_QUALITY_SCORE.get((q or "prior_only").lower(), 0.05))


def market_maturity(family: str | None) -> float:
    return _market_maturity(family)


def family_requires_full_data(family: str, n_family: int | None = None) -> tuple[bool, str]:
    """True if enforceable require_full_data rule applies to this family."""
    data = load_enforceable_filters()
    fam = (family or "").strip()
    for r in data.get("rules") or []:
        if not r.get("active", True):
            continue
        if r.get("family") == fam and r.get("action") == "require_full_data":
            until_n = r.get("until_n")
            if until_n is None or n_family is None or n_family < int(until_n):
                return True, str(r.get("reason") or "require_full_data")
    return False, ""


def family_deprioritise_mult(family: str) -> float:
    """Maturity multiplier from deprioritise rules (default 1.0)."""
    data = load_enforceable_filters()
    fam = (family or "").strip()
    mult = 1.0
    for r in data.get("rules") or []:
        if not r.get("active", True):
            continue
        if r.get("family") == fam and r.get("action") == "deprioritise":
            mult = min(mult, float(r.get("mult") or 0.4))
        if r.get("family") == fam and r.get("action") == "haircut":
            mult = min(mult, float(r.get("mult") or 0.7))
    return mult


def repetition_penalty(
    family: str,
    *,
    recent_families: list[str] | None = None,
    n_recent_same: int = 0,
) -> float:
    """0..0.7 penalty. Recent same-family recs raise penalty."""
    recent = recent_families or []
    count = n_recent_same or sum(1 for f in recent if f == family)
    if count <= 0:
        return 0.0
    if count == 1:
        return 0.15
    if count == 2:
        return 0.35
    return min(0.7, 0.35 + 0.15 * (count - 2))


@dataclass
class ScoredCandidate:
    match: str
    selection: str
    odds: float
    family: str
    sport: str = ""
    rough_ev: float = 0.0
    p_model: float | None = None
    data_quality: str = "prior_only"
    score: float = 0.0
    core: bool = False
    suspended: bool = False
    banned: bool = False
    reject_reason: str = ""
    components: dict[str, float] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def score_candidate(
    *,
    family: str,
    odds: float,
    rough_ev: float | None = None,
    p_model: float | None = None,
    data_quality: str = "prior_only",
    recent_families: list[str] | None = None,
    n_family_hist: int | None = None,
    quality_mode: bool | None = None,
    match: str = "",
    selection: str = "",
    sport: str = "",
    apply_learning_filters: bool = False,
) -> ScoredCandidate:
    """Desk-path score = honest EV. Parks / kill formula / learning bans off.

    ``apply_learning_filters`` is unused on desk-pipeline (learning ban is not
    a desk gate). data_quality gates prior_only football goals only.
    """
    _ = quality_mode  # API compat; enabled means floors on, not a park switch
    fam = (family or "OTHER").strip()
    banned, ban_reason = family_is_banned(fam, n_family_hist)
    suspended = is_suspended(fam)
    core = is_core(fam)
    dq_label = (data_quality or "prior_only").lower()

    if p_model is not None and float(odds or 0) > 1:
        ev = float(p_model) * float(odds) - 1.0
    elif rough_ev is not None:
        ev = float(rough_ev)
    else:
        ev = 0.0

    dq = data_quality_score(dq_label)
    mat = market_maturity(fam)
    rep = repetition_penalty(fam, recent_families=recent_families)
    score = max(0.0, ev)

    reject = ""
    if dq_label in ("prior_only", "none") and _prior_only_blocks_place(fam, sport):
        score = 0.0
        reject = "prior_only_unsupported_for_place"
    elif ev <= 0:
        reject = "no_honest_ev"
        score = 0.0

    if apply_learning_filters and banned:
        score = 0.0
        reject = f"banned_family:{ban_reason}"

    return ScoredCandidate(
        match=match or "",
        selection=selection or "",
        odds=float(odds or 0),
        family=fam,
        sport=sport or "",
        rough_ev=ev,
        p_model=p_model,
        data_quality=dq_label,
        score=round(score, 6),
        core=core,
        suspended=suspended,
        banned=banned,
        reject_reason=reject,
        components={
            "ev": round(ev, 6),
            "data_quality_score": dq,
            "market_maturity": mat,
            "repetition_penalty": rep,
            "score": round(score, 6),
        },  # debug only; score is honest EV
    )


_FB_SPORT_RX = re.compile(r"football|fotball|soccer", re.I)
_FB_GOALS_PRIOR = frozenset(
    {"HUB", "BTTS", "TOTALS", "DNB", "TEAM_TOTALS", "1H_HUB", "1H_TOTALS", "1H"}
)


def _prior_only_blocks_place(fam: str, sport: str) -> bool:
    """prior_only fail-closed only for football goals (empty sport = football)."""
    if fam not in _FB_GOALS_PRIOR:
        return False
    sl = (sport or "").strip()
    return (not sl) or bool(_FB_SPORT_RX.search(sl))


def enforce_core_share(
    candidates: list[ScoredCandidate],
    *,
    min_core_share: float = 0.70,
    max_n: int = 15,
) -> tuple[list[ScoredCandidate], list[dict[str, Any]]]:
    """Fill preference only — never reject a data-backed exotic for core share.

    ``min_core_share`` is ignored as a veto. Rank by honest EV.
    """
    del min_core_share  # preference lives in packing mix, not a reject
    from nt_bridge.line_score import midband_rank_ev

    rejects: list[dict[str, Any]] = []
    ranked = sorted(
        [c for c in candidates if c.score > 0],
        key=lambda c: (midband_rank_ev(c.odds, c.rough_ev), c.rough_ev, c.score),
        reverse=True,
    )
    accepted = ranked if max_n <= 0 else ranked[:max_n]
    for c in candidates:
        if c.score <= 0 and c.reject_reason:
            if c.reject_reason == "suspended_family_quality_mode":
                continue
            rejects.append(
                {
                    "match": c.match,
                    "selection": c.selection,
                    "family": c.family,
                    "reason": c.reject_reason,
                    "score": c.score,
                    "data_quality": c.data_quality,
                }
            )
    return accepted, rejects


_EXACTSETS_KEY_RX = re.compile(
    r"3.?set|three.?set|hold.?serve|h2h.?bo3|bo3|exact.?sets.?rate",
    re.I,
)
_CORNER_KEYS = (
    "home_corners_for",
    "away_corners_for",
    "team_corner_rate",
    "corners_for",
    "corners_against",
    "lambda_corners",
    "home_corner_rate",
    "away_corner_rate",
    "corner_rate",
)
_CARD_KEYS = (
    "home_cards_for",
    "away_cards_for",
    "team_card_rate",
    "cards_for",
    "lambda_cards",
    "card_rate",
)
_H1_KEYS = (
    "lambda_1h_home",
    "lambda_1h_away",
    "first_half_xg_home",
    "first_half_xg_away",
    "period_goals_home",
    "period_goals_away",
    "h1_goals_home",
    "h1_goals_away",
    "xg_1h_home",
    "xg_1h_away",
    "lambda_home_1h",
    "lambda_away_1h",
)
_US_TOTAL_KEYS_NUM = (
    "starter_era",
    "pace",
    "implied_total",
    "team_total",
    "season_total",
    "pace_number",
)
_FOOTBALL_GOAL_FAMS = frozenset(
    {"HUB", "BTTS", "TOTALS", "DNB", "TEAM_TOTALS", "1H", "1H_HUB", "1H_TOTALS", "1X2"}
)


def _as_float(v: Any) -> float | None:
    if isinstance(v, bool) or v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _has_numeric_field(pl: dict[str, Any], keys: tuple[str, ...]) -> bool:
    for k in keys:
        if _as_float(pl.get(k)) is not None:
            return True
    for nest in (pl.get("stats"), pl.get("evidence"), pl.get("rates")):
        if isinstance(nest, dict):
            for k in keys:
                if _as_float(nest.get(k)) is not None:
                    return True
    return False


def has_exactsets_numeric(pl: dict[str, Any]) -> bool:
    """≥1 numeric 3-set / hold-serve / H2H-BO3 field."""
    for k, v in pl.items():
        if not _EXACTSETS_KEY_RX.search(str(k)):
            continue
        if _as_float(v) is not None:
            return True
        if isinstance(v, dict):
            for vv in v.values():
                if _as_float(vv) is not None:
                    return True
    for nest in (pl.get("stats"), pl.get("evidence"), pl.get("rates")):
        if not isinstance(nest, dict):
            continue
        for k, v in nest.items():
            if _EXACTSETS_KEY_RX.search(str(k)) and _as_float(v) is not None:
                return True
    return False


def _has_sources_or_noweb(pl: dict[str, Any]) -> bool:
    notes = str(pl.get("notes") or pl.get("Notes") or "")
    if "NO_WEB=" in notes:
        return True
    if "sources=" in notes:
        return True
    src = pl.get("sources_ranked") or pl.get("sources")
    if isinstance(src, str) and src.strip():
        return True
    if isinstance(src, list) and src:
        return True
    return False


def _required_fields_present(pl: dict[str, Any]) -> bool:
    for f in ("match", "selection", "odds", "p0", "p_model", "EV", "cat"):
        if pl.get(f) in (None, "", []):
            if f == "EV" and pl.get("ev") not in (None, "", []):
                continue
            return False
    return True


def _cannot_estimate(pl: dict[str, Any]) -> bool:
    if pl.get("cannot_estimate_rates") is True or pl.get("cannot_estimate") is True:
        return True
    rates = pl.get("rates") or {}
    return isinstance(rates, dict) and rates.get("cannot_estimate") is True


def _rates_or_xg(pl: dict[str, Any]) -> bool:
    if pl.get("lambda_home") is not None and pl.get("lambda_away") is not None:
        return True
    xg = (
        "home_xg_for",
        "home_xg_against",
        "away_xg_for",
        "away_xg_against",
    )
    if all(pl.get(k) is not None for k in xg):
        return True
    rates = pl.get("rates") or pl.get("lambdas") or {}
    if isinstance(rates, dict) and rates.get("lambda_home") is not None:
        return rates.get("lambda_away") is not None
    return False


def _resolve_family(pl: dict[str, Any]) -> str:
    from nt_bridge.market_family import infer_family as _inf

    tagged = str(pl.get("cat") or pl.get("family") or "").strip()
    inferred = _inf(str(pl.get("selection") or pl.get("market") or ""), "")
    if inferred in {"ExactSets", "CORNERS", "CARDS", "1H_TOTALS", "1H", "1H_HUB"}:
        return inferred
    return tagged or inferred


def _as_int(v: Any) -> int | None:
    if v is None or v == "" or isinstance(v, bool):
        return None
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def _tennis_rate_family(fam: str, pl: dict[str, Any]) -> bool:
    cat = str(pl.get("cat") or "")
    if fam == "ExactSets" or cat == "ExactSets":
        return True
    if fam == "GAMES" or cat in {"GAMES", "GamesTotal"}:
        return True
    return False


def _tennis_rate_sample_ok(pl: dict[str, Any]) -> bool:
    """ExactSets / GamesTotal need a 3-set or hold-serve rate with n≥5."""
    n = None
    for k in ("h2h_bo3", "three_set_n", "exact_sets_n", "hold_serve_n"):
        n = _as_int(pl.get(k))
        if n is not None:
            break
    hold = _as_float(pl.get("hold_serve"))
    hold_n = _as_int(pl.get("hold_serve_n"))
    if hold is not None and hold_n is not None and hold_n >= 5:
        return True
    return n is not None and n >= 5


_FLAG_RESOLUTION = {
    "favorite_vs_h2h_dog": "place_h2h_dog",
    "h2h_vs_form_conflict": "place_leader",
}
_LEGAL_PLACE_BASIS = frozenset({"form", "rank", "injury", "live_state"})


def _attached_forms(pl: dict[str, Any]) -> tuple[Any, Any]:
    """Home/away form from attached card fields only."""
    fh, fa = pl.get("form_home"), pl.get("form_away")
    if fh not in (None, "", []) or fa not in (None, "", []):
        return fh, fa
    fl = pl.get("form_last_5")
    if isinstance(fl, dict):
        return fl.get("home"), fl.get("away")
    return None, None


def _form_for_name(pl: dict[str, Any], who: Any) -> Any:
    if not who:
        return None
    from nt_bridge.h2h_audit import selection_is

    home = str(pl.get("home") or "")
    away = str(pl.get("away") or "")
    fh, fa = _attached_forms(pl)
    probe = {"home": home, "away": away}
    if home and selection_is({**probe, "selection": home}, who):
        return fh
    if away and selection_is({**probe, "selection": away}, who):
        return fa
    return None


def _card_ranks(pl: dict[str, Any]) -> tuple[Any, Any] | None:
    """Ranks only from attached card nests — ignore seat rank_home."""
    for nest in (pl.get("rates"), pl.get("card"), pl.get("evidence")):
        if not isinstance(nest, dict):
            continue
        rh, ra = nest.get("rank_home"), nest.get("rank_away")
        if rh not in (None, "", []) and ra not in (None, "", []):
            return rh, ra
    return None


def _dog_form_beats_fav(pl: dict[str, Any]) -> bool:
    from nt_bridge.h2h_audit import form_win_rate

    mp = pl.get("ml_pair") if isinstance(pl.get("ml_pair"), dict) else {}
    dw = form_win_rate(_form_for_name(pl, mp.get("h2h_dog")))
    fw = form_win_rate(_form_for_name(pl, mp.get("favorite")))
    if dw is None or fw is None:
        return False
    return dw >= fw


def _basis_ok(flag: str, spec: dict[str, Any], pl: dict[str, Any]) -> bool:
    basis = spec.get("basis")
    if not isinstance(basis, str) or basis not in _LEGAL_PLACE_BASIS:
        return False
    if flag == "h2h_vs_form_conflict" and basis == "form":
        return False
    if basis == "live_state":
        return pl.get("is_live") is True
    if basis == "injury":
        return str(pl.get("injury_conf") or "").lower() == "dual"
    if basis == "rank":
        return _card_ranks(pl) is not None
    if basis == "form":
        if spec.get("resolution") == "place_h2h_dog":
            return _dog_form_beats_fav(pl)
        return any(x not in (None, "", []) for x in _attached_forms(pl))
    return False


def _audit_floor(pl: dict[str, Any]) -> str:
    """Tennis line-side flags + invented H2H n. Never gate on flat blocking_flags."""
    from nt_bridge.h2h_audit import blocking_for_selection

    n_used = _as_int(pl.get("h2h_n_used"))
    n_ok = _as_int(pl.get("h2h_n_deduped"))
    if n_used is not None and n_ok is not None and n_used > n_ok:
        return "no_honest_ev"

    blocking = blocking_for_selection(
        pl,
        {
            "blocking_by_side": pl.get("blocking_by_side") or {},
            "home": pl.get("home"),
            "away": pl.get("away"),
            "ml_pair": pl.get("ml_pair") or {},
            "sport": pl.get("sport"),
        },
    )
    if not blocking:
        return ""
    addressed = pl.get("addressed_flags") or {}
    if not isinstance(addressed, dict):
        return "no_honest_ev"
    for flag in blocking:
        spec = addressed.get(flag) if isinstance(addressed.get(flag), dict) else None
        if spec is None:
            return "no_honest_ev"
        want = _FLAG_RESOLUTION.get(flag)
        if want is None or spec.get("resolution") != want:
            return "no_honest_ev"
        if flag == "h2h_vs_form_conflict" and spec.get("basis") == "form":
            return "no_honest_ev"
        if spec.get("basis") == "live_state" and pl.get("is_live") is not True:
            return "no_honest_ev"
        if not _basis_ok(flag, spec, pl):
            return "no_honest_ev"
    return ""


def evidence_floor_reason(pl: dict[str, Any]) -> str:
    """Closed reject reason if the evidence floor fails, else \"\".

    Never returns suspended_family_quality_mode.
    """
    fam = _resolve_family(pl)
    sport = str(pl.get("sport") or "").lower()

    if not _required_fields_present(pl):
        return "missing_evidence"
    if not _has_sources_or_noweb(pl):
        return "missing_evidence"

    try:
        odds = float(pl.get("odds") or 0)
        pm = float(pl.get("p_model"))
        ev = pm * odds - 1.0 if odds > 1 else float(pl.get("EV") or pl.get("ev") or 0)
    except (TypeError, ValueError):
        return "missing_evidence"

    complete_bar = (
        pl.get("p0") is not None
        and pl.get("p_model") is not None
        and _has_sources_or_noweb(pl)
    )

    dq = str(pl.get("data_quality") or "").lower()
    us_scoring = any(
        x in sport for x in ("baseball", "mlb", "wnba", "nba", "basketball")
    )
    tennisish = "tennis" in sport
    footballish = (
        sport in ("", "football", "soccer", "fotball")
        and not us_scoring
        and not tennisish
        and fam not in {"ExactSets", "GAMES"}
    )
    if footballish and (fam in _FOOTBALL_GOAL_FAMS or is_goals_family(fam)):
        if _cannot_estimate(pl) or dq == "prior_only" or not _rates_or_xg(pl):
            return "missing_evidence"
        # λ present but no mapped p_sim (1H DNB with cat=1H, unmapped line)
        if "p_sim" in pl and pl.get("p_sim") is None:
            return "missing_evidence"

    if fam == "ExactSets":
        if not has_exactsets_numeric(pl):
            return "missing_evidence"

    if _tennis_rate_family(fam, pl) and not _tennis_rate_sample_ok(pl):
        return "no_honest_ev" if complete_bar else "missing_evidence"

    if fam == "CORNERS" and not _has_numeric_field(pl, _CORNER_KEYS):
        return "missing_evidence"
    if fam == "CARDS" and not _has_numeric_field(pl, _CARD_KEYS):
        return "missing_evidence"
    if fam in {"1H_TOTALS", "1H"}:
        if us_scoring:
            starter = pl.get("starter") or pl.get("starter_name")
            if not (
                starter
                or _has_numeric_field(pl, _US_TOTAL_KEYS_NUM)
                or _has_numeric_field(pl, _H1_KEYS)
            ):
                return "missing_evidence"
        elif not (_has_numeric_field(pl, _H1_KEYS) or _rates_or_xg(pl)):
            return "missing_evidence"

    if fam in {"TOTALS", "BB_TOTALS", "TEAM_TOTALS"} and us_scoring:
        starter = pl.get("starter") or pl.get("starter_name")
        if not starter and not _has_numeric_field(pl, _US_TOTAL_KEYS_NUM):
            return "missing_evidence"

    audit = _audit_floor(pl)
    if audit:
        return audit

    if ev <= 0:
        return "no_honest_ev" if complete_bar else "missing_evidence"
    return ""


def log_rejects(rejects: list[dict[str, Any]], *, run_id: str = "") -> Path:
    REJECT_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REJECT_LOG_PATH.open("a", encoding="utf-8") as f:
        for r in rejects:
            row = {"ts": _utc(), "run_id": run_id, **r}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return REJECT_LOG_PATH


def infer_family(market: str, selection: str = "") -> str:
    """Backward-compat wrapper — SSOT is market_family.infer_family."""
    from nt_bridge.market_family import infer_family as _inf

    return _inf(market, selection)
