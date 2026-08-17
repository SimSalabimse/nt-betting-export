"""Sport-split H2H unique-meeting rewrite on rates cards."""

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


def _long_tokens(name: str) -> set[str]:
    return {t for t in _norm_name(name).split() if len(t) >= 3}


def _side_score(a: str, b: str) -> float:
    from nt_bridge.rates_prefetch import name_score

    if not (a or "").strip() or not (b or "").strip():
        return 0.0
    s = name_score(a, b)
    la, lb = _long_tokens(a), _long_tokens(b)
    if la and lb and la & lb:
        s = max(s, 0.85)
    if _name_hit(a, b):
        s = max(s, 1.0)
    return s


def _is_draw_label(label: str) -> bool:
    t = (label or "").strip().lower()
    return t in {"x", "uavgjort", "draw", "uafgjort"} or "uavgjort" in t


def _form_str(form: Any) -> str:
    if form is None:
        return ""
    if isinstance(form, dict):
        raw = form.get("last") or form.get("form") or ""
        return str(raw).strip().upper()
    return str(form).strip().upper()


def form_win_rate(form: Any) -> float | None:
    """W% from form.last / form / raw string. WWDLD → 2/4; D not a full loss."""
    s = _form_str(form)
    if not s:
        return None
    letters = [c for c in s if c.isalpha()]
    wins = sum(1 for c in letters if c == "W")
    losses = sum(1 for c in letters if c == "L")
    draws = sum(1 for c in letters if c == "D")
    n = wins + losses + (1 if draws else 0)
    if n <= 0:
        return None
    return wins / n


def _market_name(market: dict[str, Any]) -> str:
    return str(market.get("market") or market.get("name") or "")


def _outcome_label(outcome: dict[str, Any]) -> str:
    return str(outcome.get("outcome") or outcome.get("name") or "")


def _outcome_odds(outcome: dict[str, Any]) -> float:
    try:
        return float(outcome.get("odds") or 0)
    except (TypeError, ValueError):
        return 0.0


def _match_ml_name(name: str) -> bool:
    t = (name or "").lower()
    if any(bad in t for bad in ("omgang", "sett", "set ", "map")):
        return False
    return "vinner" in t or "kampvinner" in t or "hub" in t


def _map_side(label: str, home: str, away: str) -> str | None:
    t = (label or "").strip()
    if _is_draw_label(t):
        return None
    if t in {"1", "H", "h", "home", "Home"}:
        return "home"
    if t in {"2", "A", "a", "away", "Away"}:
        return "away"
    hs, aws = _side_score(t, home), _side_score(t, away)
    if hs <= 0 and aws <= 0:
        return None
    if hs > aws and hs >= 0.45:
        return "home"
    if aws > hs and aws >= 0.45:
        return "away"
    return None


def _count_side_wins(
    matches: list[dict[str, Any]], home: str, away: str
) -> tuple[int, int]:
    hw = _count_home_wins(matches, home, away)
    aw = 0
    for row in matches:
        hg = goals_for_side(row, home, card_home=home)
        ag = goals_for_side(row, away, card_home=home)
        if hg is None or ag is None:
            if (
                row.get("away_won") in ("1", 1, True)
                or (
                    row.get("home_won") in ("1", 1, True)
                    and away
                    and _name_hit(away, str(row.get("home") or ""))
                )
            ):
                aw += 1
            continue
        if ag > hg:
            aw += 1
    return hw, aw


def extract_two_way_ml(
    event: dict[str, Any] | None, card: dict[str, Any] | None = None
) -> dict[str, Any]:
    """One collection-wide match-winner pair. Never merge half-pairs."""
    from nt_bridge.market_family import infer_family

    ev = event if isinstance(event, dict) else {}
    cd = card if isinstance(card, dict) else {}
    home = str(cd.get("home") or ev.get("home") or "")
    away = str(cd.get("away") or ev.get("away") or "")
    incomplete = {
        "ok": False,
        "reason": "ml_pair_incomplete",
        "home_odds": None,
        "away_odds": None,
        "favorite": None,
        "h2h_leader": None,
        "h2h_dog": None,
        "market": None,
    }
    best: dict[str, Any] | None = None
    best_fav = None
    for market in ev.get("markets") or []:
        if not isinstance(market, dict):
            continue
        mname = _market_name(market)
        home_odds = None
        away_odds = None
        for raw in market.get("outcomes") or []:
            if not isinstance(raw, dict):
                continue
            label = _outcome_label(raw)
            fam = infer_family(mname, label)
            if fam not in {"ML", "HUB"}:
                continue
            if not _match_ml_name(mname):
                continue
            if _is_draw_label(label):
                continue
            odds = _outcome_odds(raw)
            if odds <= 1:
                continue
            side = _map_side(label, home, away)
            if side == "home":
                home_odds = odds
            elif side == "away":
                away_odds = odds
        if home_odds is None or away_odds is None:
            continue
        fav_price = min(home_odds, away_odds)
        if best is None or fav_price < best_fav:
            best_fav = fav_price
            favorite = None
            if home_odds < away_odds:
                favorite = home
            elif away_odds < home_odds:
                favorite = away
            best = {
                "ok": True,
                "reason": None,
                "home_odds": home_odds,
                "away_odds": away_odds,
                "favorite": favorite,
                "h2h_leader": None,
                "h2h_dog": None,
                "market": mname,
            }
    if best is None:
        return incomplete
    leader, loser = _h2h_leader_loser(cd, home, away)
    favorite = best.get("favorite")
    # Disagreement: market dog (longer price) is the H2H-dog ticket (Tauson).
    if favorite and leader and favorite != leader:
        dog = away if favorite == home else home
    else:
        dog = loser
    best["h2h_leader"] = leader
    best["h2h_dog"] = dog
    return best


def _h2h_leader_loser(
    card: dict[str, Any], home: str, away: str
) -> tuple[str | None, str | None]:
    h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
    matches = []
    if isinstance(h2h.get("matches"), list):
        matches = [m for m in h2h["matches"] if isinstance(m, dict)]
    if matches:
        hw, aw = _count_side_wins(matches, home, away)
    else:
        hw = int(_as_int(h2h.get("wins")) or 0)
        n = int(_as_int(h2h.get("n_deduped") or h2h.get("played")) or 0)
        aw = max(0, n - hw)
    if hw > aw and home:
        return home, away or None
    if aw > hw and away:
        return away, home or None
    return None, None


def selection_is(pl: dict[str, Any], who: Any) -> bool:
    if not who:
        return False
    name = str(who)
    sel = str(pl.get("selection") or "")
    outcome = sel.split(":", 1)[1].strip() if ":" in sel else sel
    home = str(pl.get("home") or "")
    away = str(pl.get("away") or "")
    if outcome in {"1", "H", "h"} and _side_score(name, home) >= 0.45:
        return True
    if outcome in {"2", "A", "a"} and _side_score(name, away) >= 0.45:
        return True
    return _side_score(name, outcome) >= 0.45 or _side_score(name, sel) >= 0.45


def blocking_for_selection(
    pl: dict[str, Any], card: dict[str, Any] | None
) -> list[str]:
    """Tennis ML/HUB only. Union matching sides. Never audit_flags."""
    from nt_bridge.market_family import infer_family

    cd = card if isinstance(card, dict) else {}
    sport = str(pl.get("sport") or cd.get("sport") or "").lower()
    if "tennis" not in sport:
        return []
    sel = str(pl.get("selection") or "")
    if infer_family(sel or "") not in {"ML", "HUB"}:
        return []
    mp = cd.get("ml_pair") or pl.get("ml_pair") or {}
    sides: list[str] = []
    if selection_is(pl, mp.get("h2h_dog")):
        sides.append("h2h_dog")
    if selection_is(pl, mp.get("h2h_leader")):
        sides.append("h2h_leader")
    if selection_is(pl, mp.get("favorite")):
        sides.append("favorite")
    out: list[str] = []
    by = cd.get("blocking_by_side") or pl.get("blocking_by_side") or {}
    if not isinstance(by, dict):
        return []
    for s in sides:
        for f in by.get(s) or []:
            if f not in out:
                out.append(f)
    return out


def _empty_blocking() -> dict[str, list[str]]:
    return {"h2h_dog": [], "h2h_leader": [], "favorite": []}


def _populate_audit_flags(
    card: dict[str, Any], event: dict[str, Any] | None
) -> None:
    sport = str(card.get("sport") or (event or {}).get("sport") or "")
    tennis = _is_tennis(sport)
    n_raw = _as_int(card.get("h2h_n_raw"))
    n_ded = _as_int(card.get("h2h_n_deduped"))
    flags: list[str] = []
    if n_raw is not None and n_ded is not None and n_raw > n_ded:
        flags.append("h2h_n_inflated")
    if n_ded is not None and n_ded < 3:
        flags.append("h2h_thin")
    ml = card.get("ml_pair") if isinstance(card.get("ml_pair"), dict) else {}
    if not ml.get("ok"):
        flags.append("ml_pair_incomplete")
    home = str(card.get("home") or (event or {}).get("home") or "")
    away = str(card.get("away") or (event or {}).get("away") or "")
    fav = ml.get("favorite")
    leader = ml.get("h2h_leader")
    dog = ml.get("h2h_dog")
    fav_vs_dog = bool(
        ml.get("ok") and fav and leader and dog and fav != leader
    )
    if fav_vs_dog:
        flags.append("favorite_vs_h2h_dog")

    form_conflict = False
    if ml.get("ok") and leader:
        if _side_score(str(leader), home) >= _side_score(str(leader), away):
            leader_form, other_form = card.get("form_home"), card.get("form_away")
        else:
            leader_form, other_form = card.get("form_away"), card.get("form_home")
        lw, ow = form_win_rate(leader_form), form_win_rate(other_form)
        if lw is not None and ow is not None and lw <= ow - 0.40:
            form_conflict = True
        ls, os_ = _form_str(leader_form), _form_str(other_form)
        if ls.startswith("LL") and os_.startswith("WW"):
            form_conflict = True
        if form_conflict:
            flags.append("h2h_vs_form_conflict")

    card["audit_flags"] = flags
    if not tennis:
        card["blocking_by_side"] = {}
        return
    if not ml.get("ok"):
        card["blocking_by_side"] = _empty_blocking()
        return
    by = _empty_blocking()
    if fav_vs_dog:
        by["h2h_dog"] = ["favorite_vs_h2h_dog"]
    if form_conflict:
        by["h2h_leader"] = ["h2h_vs_form_conflict"]
    card["blocking_by_side"] = by


def trap_rows_from_cards(cards: list[Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for c in cards or []:
        if not isinstance(c, dict):
            continue
        by = c.get("blocking_by_side") if isinstance(c.get("blocking_by_side"), dict) else {}
        if not (by.get("h2h_dog") or []):
            continue
        mp = c.get("ml_pair") if isinstance(c.get("ml_pair"), dict) else {}
        dog = mp.get("h2h_dog")
        fav = mp.get("favorite")
        dog_odds = None
        fav_odds = None
        if dog and _side_score(str(dog), str(c.get("home") or "")) >= _side_score(
            str(dog), str(c.get("away") or "")
        ):
            dog_odds = mp.get("home_odds")
            fav_odds = mp.get("away_odds")
        else:
            dog_odds = mp.get("away_odds")
            fav_odds = mp.get("home_odds")
        if fav and mp.get("home_odds") is not None and mp.get("away_odds") is not None:
            if _side_score(str(fav), str(c.get("home") or "")) >= _side_score(
                str(fav), str(c.get("away") or "")
            ):
                fav_odds = mp.get("home_odds")
                dog_odds = mp.get("away_odds")
            else:
                fav_odds = mp.get("away_odds")
                dog_odds = mp.get("home_odds")
        rows.append(
            {
                "match": c.get("match") or f"{c.get('home')} - {c.get('away')}",
                "dog": dog,
                "n_raw": c.get("h2h_n_raw"),
                "n_deduped": c.get("h2h_n_deduped"),
                "favorite_odds": fav_odds,
                "dog_odds": dog_odds,
            }
        )
    return rows


def audit_counters(cards: list[Any]) -> dict[str, Any]:
    n_inflated = 0
    n_fav = 0
    n_incomplete = 0
    n_miss = 0
    for c in cards or []:
        if not isinstance(c, dict):
            continue
        flags = c.get("audit_flags") or []
        if "h2h_n_inflated" in flags:
            n_inflated += 1
        if "ml_pair_incomplete" in flags:
            n_incomplete += 1
        by = c.get("blocking_by_side") if isinstance(c.get("blocking_by_side"), dict) else {}
        if "favorite_vs_h2h_dog" in (by.get("h2h_dog") or []):
            n_fav += 1
        sport = str(c.get("sport") or "").lower()
        if "tennis" in sport and c.get("ok") and c.get("h2h_n_deduped") is None:
            n_miss += 1
    traps = trap_rows_from_cards(cards)
    return {
        "n_h2h_inflated": n_inflated,
        "n_fav_vs_h2h_dog": n_fav,
        "n_ml_pair_incomplete": n_incomplete,
        "audit_miss": n_miss,
        "traps": traps,
    }


def format_trap_table(traps: list[dict[str, Any]]) -> str:
    if not traps:
        return ""
    lines = ["TRAP favorite_vs_h2h_dog"]
    lines.append(
        f"{'match':<40} {'dog':<22} {'n_raw→n_dedup':<14} {'fav':>6} {'dog_odds':>8}"
    )
    for t in traps:
        n = f"{t.get('n_raw')}→{t.get('n_deduped')}"
        lines.append(
            f"{str(t.get('match') or '')[:40]:<40} "
            f"{str(t.get('dog') or '')[:22]:<22} "
            f"{n:<14} {t.get('favorite_odds')!s:>6} {t.get('dog_odds')!s:>8}"
        )
    return "\n".join(lines)


def audit_card(
    card: dict[str, Any], event: dict[str, Any] | None = None
) -> dict[str, Any]:
    """Mutate card H2H to unique meetings and attach line-side flags."""
    if not isinstance(card, dict):
        return card
    ev = event if isinstance(event, dict) else {}
    card["is_live"] = bool(ev.get("is_live") if ev else card.get("is_live"))
    h2h = card.get("h2h")
    sport = str(card.get("sport") or ev.get("sport") or "")
    home = str(card.get("home") or ev.get("home") or "")
    away = str(card.get("away") or ev.get("away") or "")
    if isinstance(h2h, dict):
        apply_unique_h2h(h2h, sport, home=home, away=away)
        card["h2h_n_raw"] = h2h.get("n_raw")
        card["h2h_n_deduped"] = h2h.get("n_deduped")
    card["ml_pair"] = extract_two_way_ml(ev, card)
    _populate_audit_flags(card, ev)
    return card
