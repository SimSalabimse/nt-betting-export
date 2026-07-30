"""Classic-bridge learning multipliers (unlock at n >= min_sample).

Conservative 1A policy — display + optional desk-run stake scaling.
"""
from __future__ import annotations

from typing import Any

# Clamps (config_snapshot + enforcement)
STAKE_MULT_MIN = 0.85
STAKE_MULT_MAX = 1.15
EV_BOOST_MIN = 0.0
EV_BOOST_MAX = 0.03
MIN_SAMPLE_DEFAULT = 10
PHASE_STAKE_MIN = 10.0
PHASE_STAKE_MAX = 12.0  # 1A band default


def mults_from_roi(roi: float, *, n: int, min_sample: int = MIN_SAMPLE_DEFAULT) -> tuple[float, float]:
    """Return (stake_mult, ev_boost). Thin sample → (1.0, 0.0)."""
    if n < min_sample:
        return 1.0, 0.0
    r = float(roi)
    if r < -0.10:
        sm, eb = 0.90, 0.0
    elif r < 0.0:
        sm, eb = 0.95, 0.0
    elif r < 0.04:
        # Near-flat ROI: stay neutral (avoids noise around 0)
        sm, eb = 1.00, 0.0
    elif r < 0.15:
        # Mild positive (e.g. football ~+5%, band 1.8–2.2 ~+13%)
        sm, eb = 1.05, 0.01
    else:
        sm, eb = 1.10, 0.02
    sm = max(STAKE_MULT_MIN, min(STAKE_MULT_MAX, sm))
    eb = max(EV_BOOST_MIN, min(EV_BOOST_MAX, eb))
    return round(sm, 3), round(eb, 4)


def suggest_stake_nok(
    *,
    unit: float = PHASE_STAKE_MIN,
    sport_mult: float = 1.0,
    market_mult: float = 1.0,
    band_mult: float = 1.0,
    phase_min: float = PHASE_STAKE_MIN,
    phase_max: float = PHASE_STAKE_MAX,
) -> float:
    """Combine mults (geometric mean of the three) × unit, clamp to phase band.

    Desk-run apply: use product-of-avoids-extreme — take geometric mean of
    sport/market/band mults so one weak dimension doesn't dominate alone.
    """
    import math

    parts = [float(sport_mult), float(market_mult), float(band_mult)]
    # Only use mults that are finite and > 0
    parts = [p for p in parts if p > 0 and math.isfinite(p)]
    if not parts:
        combined = 1.0
    else:
        log_avg = sum(math.log(p) for p in parts) / len(parts)
        combined = math.exp(log_avg)
    raw = float(unit) * combined
    # Round to whole NOK for NT min-stake discipline
    stake = round(raw)
    if stake < phase_min:
        stake = phase_min
    if stake > phase_max:
        stake = phase_max
    return float(stake)


def enrich_bucket(
    bucket: dict[str, Any],
    *,
    min_sample: int = MIN_SAMPLE_DEFAULT,
) -> dict[str, Any]:
    """Set stake_mult / ev_boost from ROI when n >= min_sample (in-place + return)."""
    n = int(bucket.get("n") or 0)
    roi = float(bucket.get("roi") or 0.0)
    sm, eb = mults_from_roi(roi, n=n, min_sample=min_sample)
    bucket["stake_mult"] = sm
    bucket["ev_boost"] = eb
    return bucket


def _sport_market_path(sport: str, market_key: str) -> str:
    """Stable path key for history/charts: sport|market_outcome_key."""
    return f"{sport}|{market_key}"


def flatten_sport_markets(sports: dict[str, dict]) -> dict[str, dict]:
    """Flat map sport|market_key → bucket (no nested markets field)."""
    out: dict[str, dict] = {}
    for sport, sb in (sports or {}).items():
        for mk, mb in (sb.get("markets") or {}).items():
            path = _sport_market_path(sport, mk)
            # Copy without nesting
            out[path] = {k: v for k, v in mb.items() if k != "markets"}
    return out


def build_multiplier_moves(
    sports: dict[str, dict],
    markets: dict[str, dict] | None,
    bands: dict[str, dict],
    *,
    min_sample: int = MIN_SAMPLE_DEFAULT,
) -> list[dict[str, Any]]:
    """List buckets that left the neutral (1.0, 0.0) after unlock.

    Prefer nested sports[s].markets (version 2). If markets is a non-empty
    flat dict (legacy), still emit dim=market for those keys.
    """
    moves: list[dict[str, Any]] = []

    def _add(dim: str, key: str, b: dict[str, Any]) -> None:
        n = int(b.get("n") or 0)
        if n < min_sample:
            return
        sm = float(b.get("stake_mult") or 1.0)
        eb = float(b.get("ev_boost") or 0.0)
        if sm == 1.0 and eb == 0.0:
            return
        # dim/key for bridge; kind/name for Lumina movesFromEngine
        moves.append(
            {
                "dim": dim,
                "key": key,
                "kind": dim if dim != "sport_market" else "market",
                "name": key,
                "n": n,
                "roi": b.get("roi"),
                "stake_mult": sm,
                "ev_boost": eb,
                "status": b.get("status"),
            }
        )

    for sport, sb in (sports or {}).items():
        _add("sport", sport, sb)
        for mk, mb in (sb.get("markets") or {}).items():
            _add("sport_market", _sport_market_path(sport, mk), mb)

    # Legacy flat markets (tests / old callers)
    if markets:
        for key, b in markets.items():
            _add("market", key, b)

    for key, b in (bands or {}).items():
        _add("band", key, b)
    return moves


def build_proposals(
    sports: dict[str, dict],
    markets: dict[str, dict] | None,
    bands: dict[str, dict],
    *,
    min_sample: int = MIN_SAMPLE_DEFAULT,
) -> list[dict[str, Any]]:
    """Informational proposals for Lumina (bridge: auto-applied in learning.json)."""
    proposals: list[dict[str, Any]] = []

    def _add(dim: str, key: str, b: dict[str, Any]) -> None:
        n = int(b.get("n") or 0)
        if n < min_sample:
            return
        sm = float(b.get("stake_mult") or 1.0)
        eb = float(b.get("ev_boost") or 0.0)
        if sm == 1.0 and eb == 0.0:
            return
        proposals.append(
            {
                "id": f"{dim}:{key}",
                "dim": dim,
                "kind": dim if dim != "sport_market" else "market",
                "key": key,
                "name": key,
                "status": "applied_bridge",
                "n": n,
                "roi": b.get("roi"),
                "current": {"stake_mult": 1.0, "ev_boost": 0.0},
                "proposed": {"stake_mult": sm, "ev_boost": eb},
                "note": (
                    "Bridge auto-applies mults in learning.json when n>=min_sample. "
                    "Market mults are per sport (sports[s].markets). "
                    "Desk-run may scale stake via learning_mults.suggest_stake_nok / resolve_mults."
                ),
            }
        )

    for sport, sb in (sports or {}).items():
        _add("sport", sport, sb)
        for mk, mb in (sb.get("markets") or {}).items():
            _add("sport_market", _sport_market_path(sport, mk), mb)
    if markets:
        for key, b in markets.items():
            _add("market", key, b)
    for key, b in (bands or {}).items():
        _add("band", key, b)
    return proposals


def history_bucket_snapshot(bag: dict[str, dict]) -> dict[str, dict]:
    """Compact history payload with real mults (flat bag only)."""
    return {
        k: {
            "stake_mult": float(v.get("stake_mult") or 1.0),
            "ev_boost": float(v.get("ev_boost") or 0.0),
            "n": v.get("n"),
            "status": v.get("status"),
            "roi": v.get("roi"),
        }
        for k, v in (bag or {}).items()
        if k != "markets"
    }


def history_sports_snapshot(sports: dict[str, dict]) -> dict[str, dict]:
    """History sports with nested markets snapshots."""
    out: dict[str, dict] = {}
    for sport, sb in (sports or {}).items():
        node = history_bucket_snapshot({sport: sb}).get(sport) or {
            "stake_mult": float(sb.get("stake_mult") or 1.0),
            "ev_boost": float(sb.get("ev_boost") or 0.0),
            "n": sb.get("n"),
            "status": sb.get("status"),
            "roi": sb.get("roi"),
        }
        # Rebuild without going through empty
        node = {
            "stake_mult": float(sb.get("stake_mult") or 1.0),
            "ev_boost": float(sb.get("ev_boost") or 0.0),
            "n": sb.get("n"),
            "status": sb.get("status"),
            "roi": sb.get("roi"),
            "markets": history_bucket_snapshot(sb.get("markets") or {}),
        }
        out[sport] = node
    return out


def history_signature(line_obj: dict[str, Any]) -> str:
    """Stable signature of mult state for append-vs-replace decisions."""
    import json

    sports_sig: dict[str, Any] = {}
    for k, v in (line_obj.get("sports") or {}).items():
        mkts = v.get("markets") if isinstance(v, dict) else None
        sports_sig[k] = (
            v.get("stake_mult"),
            v.get("ev_boost"),
            v.get("n"),
            v.get("status"),
            {
                mk: (mv.get("stake_mult"), mv.get("ev_boost"), mv.get("n"), mv.get("status"))
                for mk, mv in (mkts or {}).items()
            }
            if isinstance(mkts, dict)
            else {},
        )
    # Path-flat sport_markets if present
    sm = line_obj.get("sport_markets") or line_obj.get("markets") or {}
    slim = {
        "sports": sports_sig,
        "sport_markets": {
            k: (v.get("stake_mult"), v.get("ev_boost"), v.get("n"), v.get("status"))
            for k, v in sm.items()
        },
        "bands": {
            k: (v.get("stake_mult"), v.get("ev_boost"), v.get("n"), v.get("status"))
            for k, v in (line_obj.get("bands") or {}).items()
        },
    }
    return json.dumps(slim, sort_keys=True, ensure_ascii=False)


def resolve_mults(
    learning: dict[str, Any] | None,
    sport: str,
    selection: str,
    odds: float | str | None = None,
    *,
    unit: float = PHASE_STAKE_MIN,
    phase_min: float = PHASE_STAKE_MIN,
    phase_max: float = PHASE_STAKE_MAX,
    market_type: str = "",
) -> dict[str, Any]:
    """Look up sport + sport×market leaf + global band mults; suggest stake.

    Thin / missing leaves → mult 1.0 (no hierarchical fallback).
    """
    from nt_bridge.learning_markets import learning_outcome_key

    learning = learning or {}
    sport_key = (sport or "unknown").strip().lower() or "unknown"
    if sport_key in ("(empty)", ""):
        sport_key = "unknown"
    mkey = learning_outcome_key(selection or "", market_type or "") or "(empty)"

    sports = learning.get("sports") or {}
    sb = sports.get(sport_key) or sports.get(sport) or {}
    sport_mult = float(sb.get("stake_mult") or 1.0)
    leaf = (sb.get("markets") or {}).get(mkey) or {}
    market_mult = float(leaf.get("stake_mult") or 1.0)

    # Odds band — labels must match scripts/sync_to_luminant.odds_band
    band_key = "(empty)"
    try:
        o = float(odds) if odds not in (None, "") else 0.0
    except (TypeError, ValueError):
        o = 0.0
    if o > 0:
        if o < 1.5:
            band_key = "<1.5"
        elif o < 1.8:
            band_key = "1.5-1.8"
        elif o < 2.2:
            band_key = "1.8-2.2"
        elif o < 2.5:
            band_key = "2.2-2.5"
        elif o < 3.0:
            band_key = "2.5-3.0"
        else:
            band_key = ">=3.0"
    bands = learning.get("bands") or {}
    bb = bands.get(band_key) or {}
    band_mult = float(bb.get("stake_mult") or 1.0)

    stake = suggest_stake_nok(
        unit=unit,
        sport_mult=sport_mult,
        market_mult=market_mult,
        band_mult=band_mult,
        phase_min=phase_min,
        phase_max=phase_max,
    )
    return {
        "sport": sport_key,
        "market_key": mkey,
        "band_key": band_key,
        "sport_mult": sport_mult,
        "market_mult": market_mult,
        "band_mult": band_mult,
        "sport_n": int(sb.get("n") or 0),
        "market_n": int(leaf.get("n") or 0),
        "band_n": int(bb.get("n") or 0),
        "stake_nok": stake,
        "path": _sport_market_path(sport_key, mkey),
    }
