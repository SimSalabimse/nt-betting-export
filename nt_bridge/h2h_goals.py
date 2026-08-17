"""H2H goal lists from FotMob / Flashscore cards.

Used by line_score so team-total Overs cannot ignore a blank H2H
(Lommel O1.5 class: never scored 2 vs this opponent).
"""

from __future__ import annotations

from typing import Any


def _as_int(v: Any) -> int | None:
    try:
        if v is None or v == "":
            return None
        return int(float(v))
    except (TypeError, ValueError):
        return None


def _split_score(raw: str) -> tuple[int, int] | None:
    s = (raw or "").replace("–", "-").replace(":", "-").strip()
    parts = [p.strip() for p in s.split("-") if p.strip() != ""]
    if len(parts) != 2:
        return None
    a, b = _as_int(parts[0]), _as_int(parts[1])
    if a is None or b is None:
        return None
    return a, b


def team_h2h_gf(card: dict[str, Any] | None, *, home: bool) -> list[int]:
    """Goals this card's home (or away) scored in listed H2H rows."""
    if not card:
        return []
    h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
    key = "home_gf" if home else "away_gf"
    raw = h2h.get(key)
    if isinstance(raw, list) and raw:
        out: list[int] = []
        for v in raw:
            n = _as_int(v)
            if n is not None:
                out.append(n)
        if out:
            return out
    matches = h2h.get("matches") if isinstance(h2h.get("matches"), list) else []
    if not matches:
        matches = h2h.get("h2h") if isinstance(h2h.get("h2h"), list) else []
    our = str(card.get("home") if home else card.get("away") or "").lower()
    if not our and " - " in str(card.get("match") or ""):
        a, b = str(card["match"]).split(" - ", 1)
        our = (a if home else b).strip().lower()
    out = []
    for row in matches:
        if not isinstance(row, dict):
            continue
        scored = _split_score(str(row.get("score") or row.get("scoreStr") or ""))
        if scored is None:
            hs, aws = _as_int(row.get("home_goals")), _as_int(row.get("away_goals"))
            if hs is None or aws is None:
                continue
            scored = (hs, aws)
        hs, aws = scored
        rh = str(row.get("home") or "").lower()
        ra = str(row.get("away") or "").lower()
        if our and our in rh:
            out.append(hs)
        elif our and our in ra:
            out.append(aws)
        elif row.get("our") is not None:
            n = _as_int(row.get("our") if home else row.get("opp"))
            if n is not None and home:
                out.append(n)
    return out


def h2h_never_cleared(
    card: dict[str, Any] | None,
    *,
    home: bool,
    thresh: int,
    min_n: int = 3,
) -> bool:
    """True when this team never scored ``thresh``+ vs this opponent in ≥min_n H2H."""
    gfs = team_h2h_gf(card, home=home)
    if len(gfs) < min_n:
        return False
    return max(gfs) < int(thresh)


def h2h_empirical_over(
    card: dict[str, Any] | None,
    *,
    home: bool,
    thresh: int,
    min_n: int = 3,
) -> float | None:
    """P(team scored >= thresh) in listed H2H, Jeffreys-smoothed. None if thin."""
    gfs = team_h2h_gf(card, home=home)
    if len(gfs) < min_n:
        return None
    hits = sum(1 for g in gfs if g >= int(thresh))
    return (hits + 0.5) / (len(gfs) + 2.0)


def merge_h2h(existing: Any, incoming: Any, *, sport: str = "") -> dict[str, Any]:
    """Union H2H rows then sport-split dedupe. Never prefer raw list length."""
    from nt_bridge.h2h_audit import (
        collect_match_rows,
        dedupe_h2h_matches,
        rebuild_gf_lists,
    )

    a = dict(existing) if isinstance(existing, dict) else {}
    b = dict(incoming) if isinstance(incoming, dict) else {}
    out = dict(a)
    special = {
        "home_gf",
        "away_gf",
        "matches",
        "h2h",
        "played",
        "n_raw",
        "n_deduped",
        "h2h_n",
        "inflated",
        "wins",
    }
    for k, v in b.items():
        if k in special:
            continue
        if out.get(k) in (None, "", [], {}) and v not in (None, "", [], {}):
            out[k] = v

    def _gf(d: dict[str, Any], key: str) -> list[int]:
        raw = d.get(key)
        if not isinstance(raw, list):
            return []
        vals: list[int] = []
        for x in raw:
            n = _as_int(x)
            if n is not None:
                vals.append(n)
        return vals

    prior_h, prior_a = _gf(a, "home_gf"), _gf(a, "away_gf")
    inc_h, inc_a = _gf(b, "home_gf"), _gf(b, "away_gf")
    if len(inc_h) > len(prior_h):
        prior_h = inc_h
    if len(inc_a) > len(prior_a):
        prior_a = inc_a

    union = collect_match_rows(a) + collect_match_rows(b)
    unique = dedupe_h2h_matches(union, sport) if union else []
    tennis = "tennis" in (sport or "").lower()

    if unique:
        rebuilt_h, rebuilt_a = rebuild_gf_lists(unique, "", "")
        if tennis:
            out["home_gf"] = rebuilt_h or prior_h
            out["away_gf"] = rebuilt_a or prior_a
        else:
            out["home_gf"] = (
                prior_h if len(prior_h) > len(rebuilt_h) else (rebuilt_h or prior_h)
            )
            out["away_gf"] = (
                prior_a if len(prior_a) > len(rebuilt_a) else (rebuilt_a or prior_a)
            )
        out["matches"] = unique
        if isinstance(a.get("h2h"), list) or isinstance(b.get("h2h"), list):
            out["h2h"] = unique
        out["n_raw"] = len(union)
        out["n_deduped"] = len(unique)
        out["played"] = len(unique)
        out["h2h_n"] = len(unique)
        out["inflated"] = len(union) > len(unique)
    else:
        if prior_h:
            out["home_gf"] = prior_h
        if prior_a:
            out["away_gf"] = prior_a
        n_gf = max(len(prior_h), len(prior_a))
        if n_gf:
            out["played"] = n_gf
        else:
            pa, pb = _as_int(a.get("played")) or 0, _as_int(b.get("played")) or 0
            if max(pa, pb):
                out["played"] = max(pa, pb)

    if out.get("wins") in (None, "", []) and b.get("wins") not in (None, "", []):
        out["wins"] = b["wins"]
    return out
