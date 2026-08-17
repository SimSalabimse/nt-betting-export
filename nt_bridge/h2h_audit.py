"""Sport-split H2H unique-meeting rewrite on rates cards.

Mutates the card SSOT before specialty/football finalize. Does not score
tennis ML and does not attach line-side blocking flags.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from nt_bridge.h2h_goals import _as_int, _split_score

# Unix below this is a score / enum, not a kickoff (2001-09-09).
_UNIX_MIN = 1_000_000_000


def _norm_name(name: str) -> str:
    from nt_bridge.rates_prefetch import normalize_name

    return normalize_name(name)


def _name_hit(who: str, listed: str) -> bool:
    a, b = _norm_name(who), _norm_name(listed)
    if not a or not b:
        return False
    if a == b or a in b or b in a:
        return True
    ta, tb = set(a.split()), set(b.split())
    return bool(ta and tb and ta & tb and (ta <= tb or tb <= ta))


def _coerce_date(raw: Any) -> str | None:
    if raw is None or raw == "":
        return None
    if isinstance(raw, bool):
        return None
    if isinstance(raw, (int, float)) or (
        isinstance(raw, str) and str(raw).strip().isdigit()
    ):
        try:
            ts = int(float(raw))
        except (TypeError, ValueError):
            return None
        if ts > 10_000_000_000:
            ts //= 1000
        if ts < _UNIX_MIN:
            return None
        try:
            return datetime.fromtimestamp(ts, tz=timezone.utc).date().isoformat()
        except (OSError, OverflowError, ValueError, TypeError):
            return None
    s = str(raw).strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(s).date().isoformat()
    except ValueError:
        if len(s) >= 10 and s[4] == "-" and s[7] == "-":
            return s[:10]
        return None


def row_date_key(row: dict[str, Any]) -> str | None:
    """ISO date if the row carries one; KU/KA are ignored unless they look like dates."""
    if not isinstance(row, dict):
        return None
    for key in ("date", "unix", "AD", "KC", "utcTime"):
        parsed = _coerce_date(row.get(key))
        if parsed:
            return parsed
    for key in ("KU", "KA"):
        parsed = _coerce_date(row.get(key))
        if parsed:
            return parsed
    st = row.get("status")
    if isinstance(st, dict):
        parsed = _coerce_date(st.get("utcTime"))
        if parsed:
            return parsed
    return None


def row_score(row: dict[str, Any]) -> tuple[int, int] | None:
    if not isinstance(row, dict):
        return None
    scored = _split_score(str(row.get("score") or row.get("scoreStr") or ""))
    if scored:
        return scored
    hs, aws = _as_int(row.get("home_goals")), _as_int(row.get("away_goals"))
    if hs is not None and aws is not None:
        return hs, aws
    our, opp = _as_int(row.get("our")), _as_int(row.get("opp"))
    if our is not None and opp is not None:
        if row.get("home_was_our") is False:
            return opp, our
        return our, opp
    return None


def _row_names(row: dict[str, Any]) -> tuple[str, str]:
    return _norm_name(str(row.get("home") or "")), _norm_name(
        str(row.get("away") or "")
    )


def _is_tennis(sport: str) -> bool:
    return "tennis" in (sport or "").lower()


def _meeting_key(row: dict[str, Any], sport: str, idx: int) -> tuple[Any, ...]:
    h, a = _row_names(row)
    sc = row_score(row)
    dated = row_date_key(row)
    if _is_tennis(sport):
        if h > a:
            h, a = a, h
            if sc:
                sc = (sc[1], sc[0])
        return ("t", dated or "", h, a, sc)
    if dated:
        if h > a:
            h, a = a, h
            if sc:
                sc = (sc[1], sc[0])
        return ("f", dated, h, a, sc)
    return ("f", None, idx)


def collect_match_rows(h2h: dict[str, Any]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    seen_lists: set[int] = set()
    for key in ("matches", "h2h"):
        raw = h2h.get(key)
        if not isinstance(raw, list) or id(raw) in seen_lists:
            continue
        seen_lists.add(id(raw))
        for row in raw:
            if isinstance(row, dict):
                out.append(row)
    return out


def dedupe_h2h_matches(matches: list[Any], sport: str) -> list[dict[str, Any]]:
    """Keep unique meetings. Tennis collapses undated reverse/exact; football does not."""
    rows = [m for m in (matches or []) if isinstance(m, dict)]
    seen: set[tuple[Any, ...]] = set()
    unique: list[dict[str, Any]] = []
    for i, row in enumerate(rows):
        key = _meeting_key(row, sport, i)
        if key in seen:
            continue
        seen.add(key)
        unique.append(row)
    return unique


def goals_for_side(
    row: dict[str, Any], side: str, *, card_home: str = ""
) -> int | None:
    sc = row_score(row)
    listed_h = str(row.get("home") or "")
    listed_a = str(row.get("away") or "")
    if side:
        if sc:
            if _name_hit(side, listed_h):
                return sc[0]
            if _name_hit(side, listed_a):
                return sc[1]
        our, opp = _as_int(row.get("our")), _as_int(row.get("opp"))
        if our is None:
            return None
        if not listed_h and not listed_a:
            if card_home and _name_hit(side, card_home):
                return our
            return opp
        return None
    if sc:
        return sc[0]
    return _as_int(row.get("our"))


def rebuild_gf_lists(
    matches: list[dict[str, Any]], home: str, away: str
) -> tuple[list[int], list[int]]:
    home_gf: list[int] = []
    away_gf: list[int] = []
    for row in matches:
        hg = goals_for_side(row, home, card_home=home)
        ag = goals_for_side(row, away, card_home=home)
        if hg is None and ag is None:
            continue
        if hg is not None:
            home_gf.append(hg)
        if ag is not None:
            away_gf.append(ag)
    return home_gf, away_gf


def _int_list(raw: Any) -> list[int]:
    if not isinstance(raw, list):
        return []
    out: list[int] = []
    for v in raw:
        n = _as_int(v)
        if n is not None:
            out.append(n)
    return out


def _count_home_wins(matches: list[dict[str, Any]], home: str, away: str) -> int:
    wins = 0
    for row in matches:
        hg = goals_for_side(row, home, card_home=home)
        ag = goals_for_side(row, away, card_home=home)
        if hg is None or ag is None:
            if (
                row.get("home_won") in ("1", 1, True)
                and home
                and _name_hit(home, str(row.get("home") or ""))
            ):
                wins += 1
            continue
        if hg > ag:
            wins += 1
    return wins


def _pick_gf(rebuilt: list[int], prior: list[int], *, tennis: bool) -> list[int]:
    if tennis:
        return rebuilt if rebuilt else prior
    if len(rebuilt) >= len(prior):
        return rebuilt
    return prior


def apply_unique_h2h(
    h2h: dict[str, Any],
    sport: str,
    *,
    home: str = "",
    away: str = "",
) -> dict[str, Any]:
    """Rewrite one h2h dict in place: unique matches, played, gf lists."""
    rows = collect_match_rows(h2h)
    prior_h = _int_list(h2h.get("home_gf"))
    prior_a = _int_list(h2h.get("away_gf"))
    tennis = _is_tennis(sport)

    if rows:
        n_raw = len(rows)
        unique = dedupe_h2h_matches(rows, sport)
        n_unique = len(unique)
        rebuilt_h, rebuilt_a = rebuild_gf_lists(unique, home, away)
        home_gf = _pick_gf(rebuilt_h, prior_h, tennis=tennis)
        away_gf = _pick_gf(rebuilt_a, prior_a, tennis=tennis)
        wins = _count_home_wins(unique, home, away)
        h2h["matches"] = unique
        if isinstance(h2h.get("h2h"), list):
            h2h["h2h"] = unique
    else:
        n_raw = max(len(prior_h), len(prior_a), int(_as_int(h2h.get("played")) or 0))
        n_unique = n_raw
        home_gf, away_gf = prior_h, prior_a
        wins = int(_as_int(h2h.get("wins")) or 0)
        if n_unique and wins > n_unique:
            wins = n_unique

    if not rows:
        played = n_unique if n_unique else max(len(home_gf), len(away_gf))
    else:
        played = n_unique

    h2h["n_raw"] = n_raw
    h2h["n_deduped"] = n_unique
    h2h["played"] = played
    h2h["h2h_n"] = n_unique
    h2h["wins"] = wins
    if home_gf or prior_h:
        h2h["home_gf"] = home_gf
    if away_gf or prior_a:
        h2h["away_gf"] = away_gf
    h2h["inflated"] = n_raw > n_unique
    return h2h


def audit_card(
    card: dict[str, Any], event: dict[str, Any] | None = None
) -> dict[str, Any]:
    """Mutate card H2H to unique meetings. Safe no-op when h2h is missing."""
    if not isinstance(card, dict):
        return card
    h2h = card.get("h2h")
    if not isinstance(h2h, dict):
        return card
    sport = str(card.get("sport") or (event or {}).get("sport") or "")
    home = str(card.get("home") or "")
    away = str(card.get("away") or "")
    apply_unique_h2h(h2h, sport, home=home, away=away)
    card["h2h_n_raw"] = h2h.get("n_raw")
    card["h2h_n_deduped"] = h2h.get("n_deduped")
    return card
