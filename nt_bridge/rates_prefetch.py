"""Machine match-facts collect (FotMob JSON) + haircut-then-EV flags.

CLI::

    python -m nt_bridge.rates_prefetch --collection PATH --out outbox/rates_<stamp>.json
    python run_nt.py rates-prefetch --collection PATH
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from nt_bridge.board_coverage import (
    _is_football,
    event_key,
    load_collection_payload,
    parse_kickoff_oslo,
)
from nt_bridge.fotmob import (
    EUROPA_TOKENS,
    fetch_day_matches,
    fetch_match_details,
    fetch_player_data,
    flatten_day_matches,
    match_roster_player,
    parse_detail_facts,
    summarize_player_data,
)
from nt_bridge.market_family import infer_family

# Subtract from p_model when the flag applies; place still allowed if EV>0 after.
HAIRCUT_P = {
    "europa_midweek": 0.03,
    "h2h_home_fortress": 0.03,
    "home_attack_vs_team_under": 0.05,
    "h2h_home_never_2": 0.08,
    "h2h_away_never_2": 0.08,
}
H2H_FORTRESS_WINS = 4
H2H_FORTRESS_N = 6
HOME_ATTACK_GF_PG = 1.6
EUROPA_WITHIN_DAYS = 10
NAME_MIN_SCORE = 0.55

_STRIP = re.compile(
    r"\b(fc|fk|if|sk|bk|il|ff|cf|afc|sc|ac|as|aa|sp|pe|ce|rj|mg|pr|rs|"
    r"calcio|club|united|city)\b",
    re.I,
)
_NON_ALNUM = re.compile(r"[^a-z0-9æøåäöüéèáíóúñß]+", re.I)

AWAY_FAMILIES = frozenset({"DNB", "HUB", "ML", "1H", "1H_HUB"})
HOME_UNDER_FAMILIES = frozenset({"TEAM_TOTALS"})
PLAYER_NAME_MAX = 16
_PLAYER_MKT = re.compile(
    r"\bspiller\s+(scorer|gjor|gjør|med)\b|målscorer|maalscorer|anytime scorer",
    re.I,
)
_JA_NEI = re.compile(r"\s+(ja|nei|yes|no)\s*$", re.I)


def normalize_name(name: str) -> str:
    s = _STRIP.sub(" ", (name or "").lower())
    s = _NON_ALNUM.sub(" ", s)
    return " ".join(s.split())


def _tokens(name: str) -> set[str]:
    return {t for t in normalize_name(name).split() if len(t) > 1}


def name_score(a: str, b: str) -> float:
    ta, tb = _tokens(a), _tokens(b)
    if not ta or not tb:
        return 0.0
    if normalize_name(a) == normalize_name(b):
        return 1.0
    inter = ta & tb
    if not inter:
        return 0.0
    # "Everton CD" ⊂ "CD Everton Vina del Mar"; "AGF (W)" ⊂ "AGF Aarhus"
    if ta <= tb or tb <= ta:
        smaller = ta if len(ta) <= len(tb) else tb
        if any(len(t) >= 3 for t in smaller):
            return 1.0
    return len(inter) / max(len(ta), len(tb))


def pair_score(nt_home: str, nt_away: str, fm_home: str, fm_away: str) -> float:
    direct = min(name_score(nt_home, fm_home), name_score(nt_away, fm_away))
    swapped = min(name_score(nt_home, fm_away), name_score(nt_away, fm_home))
    return max(direct, swapped)


def extract_player_names(ev: dict[str, Any]) -> list[str]:
    """Player names from NT player-prop outcomes (e.g. 'Amin Chiakha Ja')."""
    names: list[str] = []
    seen: set[str] = set()
    for m in ev.get("markets") or []:
        mname = str(m.get("market") or m.get("name") or "")
        if not _PLAYER_MKT.search(mname):
            continue
        for o in m.get("outcomes") or []:
            raw = str(o.get("outcome") or o.get("name") or "").strip()
            raw = _JA_NEI.sub("", raw).strip()
            key = raw.lower()
            if len(raw) < 3 or key in seen:
                continue
            seen.add(key)
            names.append(raw)
    return names


def split_nt_match(ev: dict[str, Any]) -> tuple[str, str]:
    home = str(ev.get("home") or ev.get("participantname_home") or "")
    away = str(ev.get("away") or ev.get("participantname_away") or "")
    if home and away:
        return home, away
    label = str(ev.get("event") or ev.get("name") or ev.get("match") or "")
    for sep in (" - ", " – ", " vs ", " v "):
        if sep in label:
            a, b = label.split(sep, 1)
            return a.strip(), b.strip()
    return label.strip(), ""


def _ko_proximity(ev: dict[str, Any], row: dict[str, Any]) -> float:
    """Tiny bonus when FotMob utc is within 45 minutes of NT kick-off."""
    ko = parse_kickoff_oslo(ev)
    raw = str(row.get("utc") or "")
    if ko is None or not raw:
        return 0.0
    fm = _parse_utc(raw)
    if fm is None:
        return 0.0
    if fm.tzinfo is None:
        fm = fm.replace(tzinfo=timezone.utc)
    k = ko if ko.tzinfo else ko.replace(tzinfo=timezone.utc)
    delta = abs((k - fm).total_seconds())
    if delta <= 45 * 60:
        return 0.08
    if delta <= 3 * 3600:
        return 0.03
    return 0.0


def match_fotmob_row(
    ev: dict[str, Any],
    fm_rows: list[dict[str, Any]],
    *,
    min_score: float = NAME_MIN_SCORE,
) -> tuple[dict[str, Any] | None, float]:
    nt_h, nt_a = split_nt_match(ev)
    best: dict[str, Any] | None = None
    best_s = 0.0
    for row in fm_rows:
        s = pair_score(
            nt_h, nt_a, str(row.get("home") or ""), str(row.get("away") or "")
        )
        s += _ko_proximity(ev, row)
        if s > best_s:
            best_s = s
            best = row
    if best is None or best_s < min_score:
        return None, best_s
    return best, best_s


def _parse_utc(raw: str) -> datetime | None:
    s = (raw or "").strip()
    if not s:
        return None
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def derive_flags(facts: dict[str, Any], *, kickoff: datetime | None) -> list[str]:
    flags: list[str] = []
    h2h = facts.get("h2h") if isinstance(facts.get("h2h"), dict) else {}
    wins = int(h2h.get("wins") or 0)
    played = int(h2h.get("played") or 0)
    if played >= 4 and wins >= H2H_FORTRESS_WINS:
        flags.append("h2h_home_fortress")
    from nt_bridge.h2h_goals import h2h_never_cleared

    if h2h_never_cleared(facts, home=True, thresh=2):
        flags.append("h2h_home_never_2")
    if h2h_never_cleared(facts, home=False, thresh=2):
        flags.append("h2h_away_never_2")
    home_form = (
        facts.get("form_home") if isinstance(facts.get("form_home"), dict) else {}
    )
    gf_pg = home_form.get("gf_pg")
    if gf_pg is not None and float(gf_pg) >= HOME_ATTACK_GF_PG:
        flags.append("home_attack_vs_team_under")
    ko = kickoff
    if ko and ko.tzinfo is None:
        ko = ko.replace(tzinfo=timezone.utc)
    for side in ("form_home", "form_away"):
        form = facts.get(side) if isinstance(facts.get(side), dict) else {}
        for raw in form.get("europa_dates") or []:
            dt = _parse_utc(str(raw))
            if dt is None or ko is None:
                # token present without parseable date still counts
                if raw:
                    flags.append("europa_midweek")
                    break
                continue
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            if abs((ko - dt).total_seconds()) <= EUROPA_WITHIN_DAYS * 86400:
                flags.append("europa_midweek")
                break
        if "europa_midweek" in flags:
            break
    # de-dupe preserve order
    seen: set[str] = set()
    out: list[str] = []
    for f in flags:
        if f not in seen:
            seen.add(f)
            out.append(f)
    return out


def _away_side_selection(selection: str, away: str) -> bool:
    sel = (selection or "").lower()
    aw = normalize_name(away)
    if aw and aw in normalize_name(selection):
        return True
    if " 2" in f" {sel}" or sel.endswith(": 2") or "away" in sel:
        return True
    return False


def _home_under_selection(selection: str, home: str) -> bool:
    from nt_bridge.line_score import ou_side

    if ou_side(selection) != "under":
        return False
    hn = normalize_name(home)
    return bool(hn and hn in normalize_name(selection))


def flag_applies(
    flag: str,
    *,
    cat: str,
    selection: str,
    home: str,
    away: str,
) -> bool:
    inferred = (infer_family(selection) or "").upper()
    fam = (cat or inferred or "").upper()
    if inferred in AWAY_FAMILIES:
        fam = inferred
    elif "tilbakebetales" in (selection or "").lower():
        fam = "DNB"
    if flag == "europa_midweek":
        return fam in AWAY_FAMILIES and _away_side_selection(selection, away)
    if flag == "h2h_home_fortress":
        return fam in AWAY_FAMILIES and _away_side_selection(selection, away)
    if flag == "home_attack_vs_team_under":
        return fam in HOME_UNDER_FAMILIES and _home_under_selection(selection, home)
    if flag == "h2h_home_never_2":
        from nt_bridge.line_score import ou_side

        return (
            fam in {"TEAM_TOTALS"}
            and ou_side(selection) == "over"
            and (normalize_name(home) in normalize_name(selection))
        )
    if flag == "h2h_away_never_2":
        from nt_bridge.line_score import ou_side

        return (
            fam in {"TEAM_TOTALS"}
            and ou_side(selection) == "over"
            and (normalize_name(away) in normalize_name(selection))
        )
    return False


def _as_float(v: Any) -> float | None:
    try:
        if v is None or v == "":
            return None
        return float(v)
    except (TypeError, ValueError):
        return None


def _att_def(side: dict[str, Any] | None) -> tuple[float | None, float | None]:
    if not isinstance(side, dict):
        return None, None
    att = _as_float(side.get("last5_xg"))
    if att is None:
        att = _as_float(side.get("xg_pg"))
    if att is None:
        att = _as_float(side.get("gf_pg"))
    dfn = _as_float(side.get("last5_xga"))
    if dfn is None:
        dfn = _as_float(side.get("xga_pg"))
    if dfn is None:
        dfn = _as_float(side.get("ga_pg"))
    n = _as_float(side.get("n"))
    if dfn is None and n and side.get("ga") is not None:
        dfn = _as_float(side.get("ga")) / n if n else None
    return att, dfn


def _card_source_url(card: dict[str, Any], *needles: str) -> str | None:
    for s in card.get("sources") or []:
        if not isinstance(s, dict):
            continue
        url = str(s.get("url") or "")
        low = url.lower()
        if url and any(n in low for n in needles):
            return url
    return None


def football_lambdas(card: dict[str, Any]) -> dict[str, Any]:
    """Best-available λ / xG on a football rates card (Understat > FBref xG > GF)."""
    us = card.get("understat") if isinstance(card.get("understat"), dict) else {}
    fb = card.get("fbref") if isinstance(card.get("fbref"), dict) else {}
    form_h = card.get("form_home") if isinstance(card.get("form_home"), dict) else {}
    form_a = card.get("form_away") if isinstance(card.get("form_away"), dict) else {}

    hatt, hdef = _att_def(us.get("home") if isinstance(us.get("home"), dict) else None)
    aatt, adef = _att_def(us.get("away") if isinstance(us.get("away"), dict) else None)
    src = _card_source_url(card, "understat.com")
    quality = "ok" if hatt is not None and aatt is not None else None

    if hatt is None:
        hatt, hdef = _att_def(
            fb.get("home") if isinstance(fb.get("home"), dict) else None
        )
        aatt, adef = _att_def(
            fb.get("away") if isinstance(fb.get("away"), dict) else None
        )
        src = _card_source_url(card, "fbref.com")
        quality = (
            "ok"
            if hatt is not None
            and _as_float((fb.get("home") or {}).get("xg_pg")) is not None
            else ("partial" if hatt is not None else None)
        )

    if hatt is None:
        hatt, hdef = _att_def(form_h)
        aatt, adef = _att_def(form_a)
        src = _card_source_url(card, "fotmob.com", "flashscore.com")
        quality = "partial" if hatt is not None and aatt is not None else None

    if hatt is None or aatt is None:
        return {}
    if hdef is None:
        hdef = aatt
    if adef is None:
        adef = hatt
    return {
        "lambda_home": round((hatt + adef) / 2.0, 3),
        "lambda_away": round((aatt + hdef) / 2.0, 3),
        "home_xg_for": hatt,
        "home_xg_against": hdef,
        "away_xg_for": aatt,
        "away_xg_against": adef,
        "xg": quality or "partial",
        "lambda_source": src,
        "cannot_estimate_rates": False,
        "cannot_estimate": False,
    }


def finalize_football_cards(cards: list[dict[str, Any]]) -> None:
    for c in cards:
        if not _is_football(str(c.get("sport") or "")):
            continue
        rates = football_lambdas(c)
        if not rates:
            c.setdefault("xg", "na")
            continue
        c.update(rates)


def attach_rates_to_placeable(
    placeable: dict[str, Any], card: dict[str, Any] | None
) -> dict[str, Any]:
    """Copy λ / xG / form / starter / pace / 3-set from the rates card."""
    from nt_bridge.specialty_evidence import copy_specialty_onto_placeable

    pl = copy_specialty_onto_placeable(placeable, card)
    if not card:
        return pl
    rates = (
        football_lambdas(card)
        if _is_football(str(card.get("sport") or pl.get("sport") or ""))
        else {}
    )
    if rates.get("lambda_home") is not None:
        for k, v in rates.items():
            if pl.get(k) in (None, "", []) or k in {
                "lambda_home",
                "lambda_away",
                "home_xg_for",
                "home_xg_against",
                "away_xg_for",
                "away_xg_against",
                "xg",
                "lambda_source",
                "cannot_estimate_rates",
            }:
                pl[k] = v
        pl["cannot_estimate_rates"] = False
        if str(pl.get("data_quality") or "").lower() in {"", "prior_only"}:
            pl["data_quality"] = "full" if rates.get("xg") == "ok" else "partial"
        src = rates.get("lambda_source")
        notes = str(pl.get("notes") or "")
        if src and "sources=" not in notes:
            pl["notes"] = (notes + f"; sources={src}").strip("; ").strip()
        ranked = list(pl.get("sources_ranked") or [])
        if src and not any(src in str(s) for s in ranked):
            ranked.append({"rank": 1, "url": src, "what": "rates card λ/xG"})
            pl["sources_ranked"] = ranked
    fh = card.get("form_home") if isinstance(card.get("form_home"), dict) else {}
    fa = card.get("form_away") if isinstance(card.get("form_away"), dict) else {}
    if pl.get("form_last_5") in (None, "", []) and (fh or fa):
        pl["form_last_5"] = {
            "home": fh.get("last") or fh.get("form"),
            "away": fa.get("last") or fa.get("form"),
            "source": rates.get("lambda_source")
            or _card_source_url(card, "fotmob", "flashscore", "fbref", "understat"),
        }
    # Side map + diagnostics only — never a flat blocking list on every line.
    for k in (
        "h2h_n_raw",
        "h2h_n_deduped",
        "audit_flags",
        "blocking_by_side",
        "ml_pair",
    ):
        if pl.get(k) is None and card.get(k) is not None:
            pl[k] = card.get(k)
    if "is_live" not in pl and "is_live" in card:
        pl["is_live"] = bool(card.get("is_live"))
    return pl


def apply_card_haircuts(
    placeable: dict[str, Any], card: dict[str, Any] | None
) -> dict[str, Any]:
    """Copy placeable; inject card λ/xG; machine-score football goals; haircut.

    p0 is always 1/odds. Football goals p_model = p0 + capped sim Δ from card λ.
    Does not ban the family. EV<=0 after haircut stays no_honest_ev.
    """
    from nt_bridge.line_score import fill_p0, rescore_football_placeable

    pl = fill_p0(attach_rates_to_placeable(placeable, card))
    pl = rescore_football_placeable(pl, card)
    if not card:
        return pl
    flags = list(card.get("t1_against") or [])
    home = str(card.get("home") or "")
    away = str(card.get("away") or "")
    cat = str(pl.get("cat") or infer_family(str(pl.get("selection") or "")) or "")
    applied: list[str] = []
    cut = 0.0
    for flag in flags:
        if flag_applies(
            flag,
            cat=cat,
            selection=str(pl.get("selection") or ""),
            home=home,
            away=away,
        ):
            cut += float(HAIRCUT_P.get(flag) or 0.0)
            applied.append(flag)
    if not applied:
        pl["t1_applied"] = []
        return pl
    try:
        p = float(pl.get("p_model"))
        odds = float(pl.get("odds") or 0)
    except (TypeError, ValueError):
        pl["t1_applied"] = applied
        return pl
    p2 = max(0.01, min(0.99, p - cut))
    pl["p_model_pre_t1"] = p
    pl["p_model"] = round(p2, 4)
    pl["t1_applied"] = applied
    pl["t1_cut"] = round(cut, 4)
    if odds > 1:
        pl["EV"] = round(p2 * odds - 1, 4)
        pl["ev_after_t1"] = pl["EV"]
    notes = str(pl.get("notes") or "")
    token = "t1_applied=" + "+".join(applied)
    if token not in notes:
        pl["notes"] = (notes + "; " + token).strip("; ").strip()
    return pl


def attach_player_stats(
    names: list[str],
    roster: list[dict[str, Any]],
    *,
    allow_network: bool,
    max_fetch: int = PLAYER_NAME_MAX,
    fetch_one=fetch_player_data,
) -> dict[str, Any]:
    """Map NT player-prop names → FotMob season stats. Extra HTTP only for those names."""
    out: dict[str, Any] = {}
    if not names:
        return out
    ids: list[tuple[str, str]] = []  # nt_name, fotmob_id
    for name in names:
        row = match_roster_player(name, roster)
        if row is None:
            out[name] = {"matched": False}
            continue
        base = {
            "matched": True,
            "fotmob_id": row.get("id"),
            "fotmob_name": row.get("name"),
            "side": row.get("side"),
            "role": row.get("role"),
            "goals": row.get("season_goals"),
            "assists": row.get("season_assists"),
            "rating": row.get("season_rating"),
            "xg": row.get("xg"),
            "injury": row.get("injury"),
            "injury_return": row.get("injury_return"),
        }
        out[name] = base
        if row.get("id") and len(ids) < max_fetch:
            ids.append((name, str(row["id"])))
    if allow_network and ids:
        with ThreadPoolExecutor(max_workers=max(1, min(8, len(ids)))) as pool:
            futs = {pool.submit(fetch_one, pid): name for name, pid in ids}
            for fut in as_completed(futs):
                name = futs[fut]
                try:
                    summary = summarize_player_data(fut.result())
                except Exception:  # noqa: BLE001
                    continue
                if not summary:
                    continue
                slot = out.get(name) or {}
                for k in (
                    "goals",
                    "assists",
                    "matches",
                    "minutes",
                    "rating",
                    "recent",
                    "injury",
                ):
                    if summary.get(k) is not None:
                        slot[k] = summary[k]
                slot["league"] = summary.get("league")
                out[name] = slot
    return out


def _event_dates(events: list[dict[str, Any]]) -> list[date]:
    days: set[date] = set()
    for ev in events:
        ko = parse_kickoff_oslo(ev)
        if ko:
            days.add(ko.date())
            days.add((ko - timedelta(hours=6)).date())
    return sorted(days)


def prefetch_collection(
    events: list[dict[str, Any]],
    *,
    fetch_day=fetch_day_matches,
    fetch_detail=fetch_match_details,
    max_workers: int = 8,
    allow_network: bool = True,
    use_flashscore: bool = True,
    use_mlb: bool = True,
    use_f1: bool = True,
    use_espn: bool = True,
    use_liquipedia: bool = True,
    use_understat: bool = True,
    use_fbref: bool = True,
    fetch_mlb_day=None,
    fetch_f1_race=None,
    fetch_f1_standings=None,
    fetch_espn_day=None,
    search_liquipedia=None,
    fetch_understat_league=None,
    fetch_fbref_league=None,
) -> dict[str, Any]:
    """Build rates cards: FotMob + Flashscore + MLB/F1/ESPN/Liquipedia overlays."""
    fb = [e for e in events if _is_football(str(e.get("sport") or ""))]
    cards: list[dict[str, Any]] = []
    fm_rows: list[dict[str, Any]] = []
    errors: list[str] = []
    if allow_network:
        for day in _event_dates(fb):
            payload = fetch_day(day)
            if payload is None:
                errors.append(f"fotmob_day_fail:{day.isoformat()}")
                continue
            fm_rows.extend(flatten_day_matches(payload))
    # unique by fotmob_id
    seen_fm: set[Any] = set()
    uniq: list[dict[str, Any]] = []
    for row in fm_rows:
        fid = row.get("fotmob_id")
        if fid in seen_fm:
            continue
        seen_fm.add(fid)
        uniq.append(row)
    fm_rows = uniq

    planned: list[tuple[dict[str, Any], dict[str, Any], float]] = []
    for ev in fb:
        row, score = match_fotmob_row(ev, fm_rows)
        if row is None:
            cards.append(
                {
                    "event_key": event_key(ev),
                    "match": f"{split_nt_match(ev)[0]} - {split_nt_match(ev)[1]}".strip(
                        " -"
                    ),
                    "sport": ev.get("sport"),
                    "ok": False,
                    "cannot_estimate": True,
                    "reason": "fotmob_unmatched",
                    "match_score": round(score, 3),
                    "t1_against": [],
                    "sources": [],
                }
            )
            continue
        planned.append((ev, row, score))

    details: dict[Any, dict[str, Any] | None] = {}
    if allow_network and planned:
        with ThreadPoolExecutor(max_workers=max(1, int(max_workers))) as pool:
            futs = {
                pool.submit(fetch_detail, row.get("fotmob_id")): row.get("fotmob_id")
                for _, row, _ in planned
            }
            for fut in as_completed(futs):
                fid = futs[fut]
                try:
                    details[fid] = fut.result()
                except Exception as e:  # noqa: BLE001 — isolate one match
                    details[fid] = None
                    errors.append(f"fotmob_detail_fail:{fid}:{e}")

    for ev, row, score in planned:
        fid = row.get("fotmob_id")
        facts = parse_detail_facts(details.get(fid))
        ko = parse_kickoff_oslo(ev)
        flags = derive_flags(facts, kickoff=ko) if facts.get("ok") else []
        nt_h, nt_a = split_nt_match(ev)
        wanted = extract_player_names(ev)
        players = attach_player_stats(
            wanted,
            facts.get("roster") or [],
            allow_network=allow_network,
            max_fetch=PLAYER_NAME_MAX,
        )
        cards.append(
            {
                "event_key": event_key(ev),
                "match": f"{nt_h} - {nt_a}".strip(" -"),
                "sport": ev.get("sport"),
                "ok": bool(facts.get("ok")),
                "cannot_estimate": not bool(facts.get("ok")),
                "reason": None if facts.get("ok") else "fotmob_detail_empty",
                "match_score": round(score, 3),
                "fotmob_id": fid,
                "home": facts.get("home") or row.get("home"),
                "away": facts.get("away") or row.get("away"),
                "league": facts.get("league") or row.get("league"),
                "coverage": facts.get("coverage"),
                "form_home": facts.get("form_home"),
                "form_away": facts.get("form_away"),
                "h2h": facts.get("h2h"),
                "players": players,
                "n_player_odds": len(wanted),
                "t1_against": flags,
                "provider": "fotmob",
                "sources": facts.get("sources") or [],
            }
        )

    for ev in events:
        if _is_football(str(ev.get("sport") or "")):
            continue
        cards.append(
            {
                "event_key": event_key(ev),
                "match": str(ev.get("event") or ev.get("name") or ""),
                "sport": ev.get("sport"),
                "ok": False,
                "cannot_estimate": True,
                "reason": "sport_not_in_v1_fotmob",
                "t1_against": [],
                "sources": [],
            }
        )

    if allow_network and use_flashscore:
        cards, fs_err = enrich_cards_with_flashscore(
            events, cards, max_workers=max_workers
        )
        errors.extend(fs_err)

    if allow_network and use_mlb:
        cards, mlb_err = enrich_cards_with_mlb(events, cards, fetch_day=fetch_mlb_day)
        errors.extend(mlb_err)

    if allow_network and use_f1:
        cards, f1_err = enrich_cards_with_f1(
            events,
            cards,
            fetch_race=fetch_f1_race,
            fetch_standings=fetch_f1_standings,
        )
        errors.extend(f1_err)

    if allow_network and use_espn:
        cards, espn_err = enrich_cards_with_espn(
            events, cards, fetch_day=fetch_espn_day
        )
        errors.extend(espn_err)

    if allow_network and use_liquipedia:
        cards, liq_err = enrich_cards_with_liquipedia(
            events, cards, search_fn=search_liquipedia
        )
        errors.extend(liq_err)

    if allow_network and use_understat:
        cards, us_err = enrich_cards_with_understat(
            events, cards, fetch_league=fetch_understat_league
        )
        errors.extend(us_err)

    if allow_network and use_fbref:
        cards, fb_err = enrich_cards_with_fbref(
            events, cards, fetch_league=fetch_fbref_league
        )
        errors.extend(fb_err)

    from nt_bridge.h2h_audit import audit_card, audit_counters, format_trap_table

    ev_by_key = {event_key(e): e for e in events}
    _h2h_flags = {"h2h_home_fortress", "h2h_home_never_2", "h2h_away_never_2"}
    for c in cards:
        if not isinstance(c, dict):
            continue
        try:
            audit_card(c, event=ev_by_key.get(c.get("event_key")))
        except Exception as e:  # noqa: BLE001 — audit must not fail prefetch
            errors.append(f"audit_error:{c.get('event_key')}:{e}")
            continue
        extra = derive_flags(c, kickoff=None)
        t1 = [f for f in (c.get("t1_against") or []) if f not in _h2h_flags]
        for f in extra:
            if f not in t1:
                t1.append(f)
        c["t1_against"] = t1

    finalize_football_cards(cards)
    from nt_bridge.specialty_evidence import finalize_specialty_cards

    finalize_specialty_cards(cards)
    for c in cards:
        extra = derive_flags(c, kickoff=None)
        t1 = list(c.get("t1_against") or [])
        for f in extra:
            if f not in t1:
                t1.append(f)
        c["t1_against"] = t1

    from nt_bridge.rates_needed import audit_cards

    coverage_audit = audit_cards(events, cards)
    audit_stats = audit_counters(cards)
    trap_txt = format_trap_table(audit_stats.get("traps") or [])
    if trap_txt:
        print(trap_txt, file=sys.stderr)
    print(
        f"n_h2h_inflated={audit_stats['n_h2h_inflated']} "
        f"n_fav_vs_h2h_dog={audit_stats['n_fav_vs_h2h_dog']} "
        f"n_ml_pair_incomplete={audit_stats['n_ml_pair_incomplete']} "
        f"audit_miss={audit_stats['audit_miss']}",
        file=sys.stderr,
    )

    providers = ["fotmob"]
    if use_flashscore:
        providers.append("flashscore")
    if use_mlb:
        providers.append("mlb")
    if use_f1:
        providers.append("f1")
    if use_espn:
        providers.append("espn")
    if use_liquipedia:
        providers.append("liquipedia")
    if use_understat:
        providers.append("understat")
    if use_fbref:
        providers.append("fbref")
    return {
        "schema": "rates_prefetch_v1",
        "provider": "+".join(providers),
        "n_events": len(events),
        "n_football": len(fb),
        "n_cards_ok": sum(1 for c in cards if c.get("ok")),
        "n_unmatched": sum(1 for c in cards if not c.get("ok")),
        "errors": errors,
        "coverage_audit": coverage_audit,
        "n_h2h_inflated": audit_stats["n_h2h_inflated"],
        "n_fav_vs_h2h_dog": audit_stats["n_fav_vs_h2h_dog"],
        "n_ml_pair_incomplete": audit_stats["n_ml_pair_incomplete"],
        "audit_miss": audit_stats["audit_miss"],
        "cards": cards,
    }


def enrich_cards_with_flashscore(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    max_workers: int = 8,
    resolve_sign=None,
    day_events=None,
    event_hh=None,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Fill tennis/baseball/unmatched-FB from Flashscore signed feed."""
    from nt_bridge.flashscore import (
        FlashscoreError,
        day_events as _day_events,
        event_hh as _event_hh,
        match_fs_row,
        resolve_sign as _resolve_sign,
        sport_id_for,
    )

    resolve_sign = resolve_sign or _resolve_sign
    day_events = day_events or _day_events
    event_hh = event_hh or _event_hh
    errors: list[str] = []
    try:
        sign = resolve_sign()
    except FlashscoreError as e:
        return cards, [f"flashscore_sign:{e}"]

    by_key = {str(c.get("event_key")): c for c in cards}
    need: list[dict[str, Any]] = []
    sports_needed: set[int] = set()
    for ev in events:
        key = event_key(ev)
        card = by_key.get(key) or {}
        sport = str(ev.get("sport") or "")
        sid = sport_id_for(sport)
        want = (not card.get("ok")) and sid is not None
        if want:
            need.append(ev)
            sports_needed.add(int(sid))
    if not need:
        return cards, errors

    fs_rows: list[dict[str, Any]] = []
    for sid in sorted(sports_needed):
        for day in (0, 1):
            try:
                fs_rows.extend(day_events(sid, day=day, sign=sign))
            except FlashscoreError as e:
                errors.append(f"flashscore_day:{sid}:{day}:{e}")

    planned: list[tuple[dict[str, Any], dict[str, Any], float]] = []
    for ev in need:
        nt_h, nt_a = split_nt_match(ev)
        row, score = match_fs_row(nt_h, nt_a, fs_rows)
        if row is None:
            c = by_key.get(event_key(ev))
            if c is not None:
                c["reason"] = "flashscore_unmatched"
                c["match_score"] = round(score, 3)
            continue
        planned.append((ev, row, score))

    def _hh(row: dict[str, Any]) -> dict[str, Any]:
        return event_hh(
            str(row["fs_id"]),
            home=str(row["home"]),
            away=str(row["away"]),
            sign=sign,
        )

    hh_by_id: dict[str, dict[str, Any]] = {}
    if planned:
        with ThreadPoolExecutor(max_workers=max(1, min(int(max_workers), 6))) as pool:
            futs = {pool.submit(_hh, row): row for _, row, _ in planned}
            for fut in as_completed(futs):
                row = futs[fut]
                try:
                    hh_by_id[str(row["fs_id"])] = fut.result()
                except Exception as e:  # noqa: BLE001
                    errors.append(f"flashscore_hh:{row.get('fs_id')}:{e}")

    for ev, row, score in planned:
        key = event_key(ev)
        nt_h, nt_a = split_nt_match(ev)
        hh = hh_by_id.get(str(row["fs_id"])) or {}
        flags: list[str] = []
        if (
            int(hh.get("h2h_home_wins") or 0) >= H2H_FORTRESS_WINS
            and int(hh.get("h2h_n") or 0) >= 4
        ):
            flags.append("h2h_home_fortress")
        src = f"https://www.flashscore.com/match/{row['fs_id']}/"
        fs_h2h = {
            "played": hh.get("h2h_n"),
            "wins": hh.get("h2h_home_wins"),
            "home_gf": hh.get("h2h_home_gf") or [],
            "away_gf": hh.get("h2h_away_gf") or [],
            "matches": hh.get("h2h") or [],
        }
        incoming = {
            "event_key": key,
            "match": f"{nt_h} - {nt_a}".strip(" -"),
            "sport": ev.get("sport"),
            "ok": True,
            "cannot_estimate": False,
            "reason": None,
            "fs_id": row["fs_id"],
            "home": row["home"],
            "away": row["away"],
            "form_home": {
                "last": hh.get("form_home") or "",
                "gf_pg": hh.get("gf_pg_home"),
                "ga_pg": hh.get("ga_pg_home"),
            },
            "form_away": {
                "last": hh.get("form_away") or "",
                "gf_pg": hh.get("gf_pg_away"),
                "ga_pg": hh.get("ga_pg_away"),
            },
            "h2h": fs_h2h,
            "t1_against": flags,
            "sources": [{"rank": 1, "url": src, "what": "flashscore df_hh feed"}],
        }
        existing = by_key.get(key)
        if existing is None:
            incoming["provider"] = "flashscore"
            incoming["providers"] = ["flashscore"]
            cards.append(incoming)
            by_key[key] = incoming
            continue
        from nt_bridge.h2h_goals import merge_h2h

        merged = dict(existing)
        merged["fs_id"] = row["fs_id"]
        merged["h2h"] = merge_h2h(
            existing.get("h2h"),
            fs_h2h,
            sport=str(ev.get("sport") or existing.get("sport") or ""),
        )
        for side in ("form_home", "form_away"):
            old = merged.get(side) if isinstance(merged.get(side), dict) else {}
            new = incoming.get(side) if isinstance(incoming.get(side), dict) else {}
            keep = dict(old)
            for fk, fv in new.items():
                if keep.get(fk) in (None, "", []) and fv not in (None, "", []):
                    keep[fk] = fv
            merged[side] = keep
        if not merged.get("home"):
            merged["home"] = row["home"]
        if not merged.get("away"):
            merged["away"] = row["away"]
        srcs = list(merged.get("sources") or [])
        srcs.extend(incoming.get("sources") or [])
        merged["sources"] = srcs
        t1 = list(merged.get("t1_against") or [])
        for f in flags:
            if f not in t1:
                t1.append(f)
        extra = derive_flags(merged, kickoff=parse_kickoff_oslo(ev))
        for f in extra:
            if f not in t1:
                t1.append(f)
        merged["t1_against"] = t1
        merged["ok"] = True
        merged["cannot_estimate"] = False
        merged["reason"] = None
        provs = list(merged.get("providers") or [])
        if merged.get("provider") and merged["provider"] not in provs:
            for part in str(merged["provider"]).split("+"):
                if part and part not in provs:
                    provs.append(part)
        if "flashscore" not in provs:
            provs.append("flashscore")
        merged["providers"] = provs
        merged["provider"] = "+".join(provs)
        for i, c in enumerate(cards):
            if c.get("event_key") == key:
                cards[i] = merged
                break
        by_key[key] = merged
    return cards, errors


def _norm_sport_label(sport: str) -> str:
    t = (sport or "").strip().lower()
    t = t.replace("ø", "o").replace("å", "a").replace("æ", "ae")
    t = t.replace("-", " ")
    return " ".join(t.split())


def _record_text(rec: Any) -> str | None:
    if rec is None:
        return None
    if isinstance(rec, str):
        return rec
    if isinstance(rec, dict):
        w, l = rec.get("wins"), rec.get("losses")
        if w is not None and l is not None:
            extra = rec.get("ot") or rec.get("ties")
            if extra:
                return f"{w}-{l}-{extra}"
            return f"{w}-{l}"
        return rec.get("summary")
    return None


def _merge_card(
    cards: list[dict[str, Any]],
    key: str,
    extra: dict[str, Any],
    *,
    provider: str,
    make_ok: bool,
) -> None:
    for i, c in enumerate(cards):
        if c.get("event_key") != key:
            continue
        merged = dict(c)
        srcs = list(merged.get("sources") or [])
        srcs.extend(extra.get("sources") or [])
        skip = {"sources", "ok", "cannot_estimate", "reason", "provider", "providers"}
        for k, v in extra.items():
            if k in skip:
                continue
            if k in {
                "mlb",
                "f1",
                "espn",
                "liquipedia",
                "understat",
                "fbref",
            } or merged.get(k) in (None, "", [], {}):
                merged[k] = v
        merged["sources"] = srcs
        provs = list(merged.get("providers") or [])
        if merged.get("provider") and merged["provider"] not in provs:
            for part in str(merged["provider"]).split("+"):
                if part and part not in provs:
                    provs.append(part)
        if provider not in provs:
            provs.append(provider)
        merged["providers"] = provs
        merged["provider"] = "+".join(provs)
        if make_ok:
            merged["ok"] = True
            merged["cannot_estimate"] = False
            merged["reason"] = None
        cards[i] = merged
        return
    extra_card = dict(extra)
    extra_card.setdefault("event_key", key)
    extra_card.setdefault("ok", make_ok)
    extra_card.setdefault("cannot_estimate", not make_ok)
    extra_card["provider"] = provider
    extra_card["providers"] = [provider]
    cards.append(extra_card)


def enrich_cards_with_mlb(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    fetch_day=None,
    fetch_era=None,
    fetch_live=None,
) -> tuple[list[dict[str, Any]], list[str]]:
    from nt_bridge.mlb import (
        attach_eras,
        fetch_day as _fetch_day,
        fetch_live_probables,
        fetch_pitcher_era,
        is_mlb_sport,
    )

    fetch_day = fetch_day or _fetch_day
    fetch_era = fetch_era or fetch_pitcher_era
    fetch_live = fetch_live or fetch_live_probables
    errors: list[str] = []
    need = [e for e in events if is_mlb_sport(str(e.get("sport") or ""))]
    if not need:
        return cards, errors
    games: list[dict[str, Any]] = []
    seen: set[str] = set()
    for day in _event_dates(need):
        try:
            rows = fetch_day(day) or []
        except Exception as e:  # noqa: BLE001
            errors.append(f"mlb_day:{day}:{e}")
            continue
        for g in rows:
            pk = str(g.get("game_pk") or "")
            if pk and pk in seen:
                continue
            if pk:
                seen.add(pk)
            games.append(g)
    for ev in need:
        nt_h, nt_a = split_nt_match(ev)
        best, score = None, 0.0
        for g in games:
            s = pair_score(
                nt_h, nt_a, str(g.get("home") or ""), str(g.get("away") or "")
            )
            if s > score:
                score, best = s, g
        if best is None or score < NAME_MIN_SCORE:
            c = next((x for x in cards if x.get("event_key") == event_key(ev)), None)
            if c is not None and not c.get("ok"):
                c["reason"] = "mlb_unmatched"
            continue
        if not (best.get("home_pitcher") or best.get("away_pitcher")):
            try:
                live = fetch_live(best.get("game_pk")) or {}
            except Exception as e:  # noqa: BLE001
                errors.append(f"mlb_live:{best.get('game_pk')}:{e}")
                live = {}
            for k, v in live.items():
                if v and not best.get(k):
                    best[k] = v
        try:
            best = attach_eras(best, fetch_era=fetch_era)
        except Exception as e:  # noqa: BLE001
            errors.append(f"mlb_era:{best.get('game_pk')}:{e}")
        hp, ap = best.get("home_pitcher"), best.get("away_pitcher")
        extra = {
            "home": best.get("home"),
            "away": best.get("away"),
            "match_score": round(score, 3),
            "mlb": {
                "game_pk": best.get("game_pk"),
                "home_pitcher": hp,
                "away_pitcher": ap,
                "home_pitcher_id": best.get("home_pitcher_id"),
                "away_pitcher_id": best.get("away_pitcher_id"),
                "home_sp": hp,
                "away_sp": ap,
                "probable": bool(hp or ap),
                "home_era": best.get("home_era"),
                "away_era": best.get("away_era"),
                "home_record": _record_text(best.get("home_record")),
                "away_record": _record_text(best.get("away_record")),
                "status": best.get("status"),
            },
            "sources": [
                {
                    "rank": 1,
                    "url": best.get("source"),
                    "what": "mlb statsapi probable pitchers",
                }
            ],
        }
        _merge_card(cards, event_key(ev), extra, provider="mlb", make_ok=True)
    return cards, errors


def enrich_cards_with_f1(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    fetch_race=None,
    fetch_standings=None,
) -> tuple[list[dict[str, Any]], list[str]]:
    from nt_bridge.f1 import (
        driver_standings as _standings,
        looks_like_f1,
        next_race as _next_race,
        race_matches_event,
    )

    fetch_race = fetch_race or _next_race
    fetch_standings = fetch_standings or _standings
    errors: list[str] = []
    need = [
        e
        for e in events
        if looks_like_f1(
            str(e.get("sport") or ""), str(e.get("event") or e.get("name") or "")
        )
    ]
    if not need:
        return cards, errors
    try:
        race = fetch_race()
    except Exception as e:  # noqa: BLE001
        return cards, [f"f1_race:{e}"]
    try:
        table = fetch_standings(8) if fetch_standings else []
    except Exception as e:  # noqa: BLE001
        table = []
        errors.append(f"f1_standings:{e}")
    if not race:
        errors.append("f1_race_empty")
        return cards, errors
    src = [
        {"rank": 1, "url": race.get("source"), "what": "jolpica next race + standings"}
    ]
    for ev in need:
        label = str(ev.get("event") or ev.get("name") or "")
        if not race_matches_event(race, label):
            continue
        extra = {
            "match": label or race.get("name"),
            "f1": {
                "race": race.get("name"),
                "circuit": race.get("circuit"),
                "date": race.get("date"),
                "round": race.get("round"),
                "standings": table,
            },
            "sources": src,
        }
        _merge_card(cards, event_key(ev), extra, provider="f1", make_ok=True)
    return cards, errors


def enrich_cards_with_espn(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    fetch_day=None,
) -> tuple[list[dict[str, Any]], list[str]]:
    from nt_bridge.espn import fetch_day as _fetch_day, leagues_for

    fetch_day = fetch_day or _fetch_day
    errors: list[str] = []
    need: list[dict[str, Any]] = []
    leagues: set[str] = set()
    for ev in events:
        lg = leagues_for(str(ev.get("sport") or ""))
        if not lg:
            continue
        need.append(ev)
        leagues.update(lg)
    if not need:
        return cards, errors
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    for day in _event_dates(need):
        for lg in sorted(leagues):
            try:
                batch = fetch_day(lg, day) or []
            except Exception as e:  # noqa: BLE001
                errors.append(f"espn_day:{lg}:{day}:{e}")
                continue
            for g in batch:
                eid = str(g.get("espn_id") or "")
                if eid and eid in seen:
                    continue
                if eid:
                    seen.add(eid)
                rows.append(g)
    for ev in need:
        nt_h, nt_a = split_nt_match(ev)
        best, score = None, 0.0
        for g in rows:
            s = pair_score(
                nt_h, nt_a, str(g.get("home") or ""), str(g.get("away") or "")
            )
            if s > score:
                score, best = s, g
        if best is None or score < NAME_MIN_SCORE:
            continue
        extra = {
            "home": best.get("home"),
            "away": best.get("away"),
            "match_score": round(score, 3),
            "espn": {
                "espn_id": best.get("espn_id"),
                "home_record": best.get("home_record"),
                "away_record": best.get("away_record"),
                "status": best.get("status"),
            },
            "sources": [
                {"rank": 1, "url": best.get("source"), "what": "espn scoreboard"}
            ],
        }
        _merge_card(cards, event_key(ev), extra, provider="espn", make_ok=True)
    return cards, errors


def enrich_cards_with_liquipedia(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    search_fn=None,
    max_search: int = 8,
) -> tuple[list[dict[str, Any]], list[str]]:
    from nt_bridge.liquipedia import search as _search, wiki_for

    search_fn = search_fn or _search
    errors: list[str] = []
    n_done = 0
    for ev in events:
        wiki = wiki_for(str(ev.get("sport") or ""))
        if not wiki:
            continue
        if n_done >= max_search:
            break
        nt_h, nt_a = split_nt_match(ev)
        term = f"{nt_h} {nt_a}".strip() or str(ev.get("event") or "")
        if len(term) < 4:
            continue
        n_done += 1
        try:
            hits = search_fn(wiki, term) or []
        except Exception as e:  # noqa: BLE001
            errors.append(f"liquipedia:{term}:{e}")
            continue
        if not hits:
            continue
        extra = {
            "liquipedia": {
                "wiki": wiki,
                "hits": [
                    {"title": h.get("title"), "url": h.get("url")}
                    for h in hits[:3]
                    if isinstance(h, dict)
                ],
            },
            "sources": [
                {
                    "rank": 1,
                    "url": hits[0].get("url"),
                    "what": f"liquipedia {wiki} search",
                }
            ],
        }
        # Search hits are evidence URLs, not form/H2H — do not flip unmatched → ok.
        existing = next((c for c in cards if c.get("event_key") == event_key(ev)), None)
        _merge_card(
            cards,
            event_key(ev),
            extra,
            provider="liquipedia",
            make_ok=bool(existing and existing.get("ok")),
        )
    return cards, errors


def _league_blob(ev: dict[str, Any], card: dict[str, Any] | None) -> str:
    parts = [
        ev.get("league"),
        ev.get("competition"),
        ev.get("tournament"),
        ev.get("eventGroup"),
        (card or {}).get("league"),
    ]
    return " ".join(str(p) for p in parts if p)


def _best_team(
    name: str, teams: list[dict[str, Any]]
) -> tuple[dict[str, Any] | None, float]:
    best, score = None, 0.0
    for t in teams:
        s = name_score(name, str(t.get("name") or ""))
        if s > score:
            score, best = s, t
    return best, score


def enrich_cards_with_understat(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    fetch_league=None,
) -> tuple[list[dict[str, Any]], list[str]]:
    from nt_bridge.understat import (
        fetch_league_any_season,
        parse_league_teams,
        slug_for,
    )

    errors: list[str] = []
    by_key = {str(c.get("event_key")): c for c in cards}
    slugs: set[str] = set()
    ev_slug: dict[str, str] = {}
    for ev in events:
        if not _is_football(str(ev.get("sport") or "")):
            continue
        slug = slug_for(_league_blob(ev, by_key.get(event_key(ev))))
        if not slug:
            continue
        slugs.add(slug)
        ev_slug[event_key(ev)] = slug
    if not slugs:
        return cards, errors

    teams_by_slug: dict[str, list[dict[str, Any]]] = {}
    for slug in slugs:
        try:
            if fetch_league:
                raw = fetch_league(slug)
                season = None
            else:
                raw, season = fetch_league_any_season(slug)
        except Exception as e:  # noqa: BLE001
            errors.append(f"understat:{slug}:{e}")
            continue
        teams = parse_league_teams(raw) if isinstance(raw, dict) else (raw or [])
        if not teams:
            errors.append(f"understat_empty:{slug}")
            continue
        teams_by_slug[slug] = list(teams)
        _ = season

    for ev in events:
        key = event_key(ev)
        slug = ev_slug.get(key)
        if not slug or slug not in teams_by_slug:
            continue
        nt_h, nt_a = split_nt_match(ev)
        home, hs = _best_team(nt_h, teams_by_slug[slug])
        away, aws = _best_team(nt_a, teams_by_slug[slug])
        if not home or not away or min(hs, aws) < NAME_MIN_SCORE:
            continue
        extra = {
            "understat": {
                "league": slug,
                "home": home,
                "away": away,
                "match_score": round(min(hs, aws), 3),
            },
            "sources": [
                {
                    "rank": 1,
                    "url": f"https://understat.com/league/{slug}",
                    "what": "understat getLeagueData xG",
                }
            ],
        }
        existing = by_key.get(key)
        has_xg = home.get("last5_xg") is not None and away.get("last5_xg") is not None
        _merge_card(
            cards,
            key,
            extra,
            provider="understat",
            make_ok=bool((existing and existing.get("ok")) or has_xg),
        )
    return cards, errors


def enrich_cards_with_fbref(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
    *,
    fetch_league=None,
    max_leagues: int = 8,
) -> tuple[list[dict[str, Any]], list[str]]:
    from nt_bridge.fbref import comp_for, fetch_league_squads, league_url

    errors: list[str] = []
    by_key = {str(c.get("event_key")): c for c in cards}
    labels: list[str] = []
    ev_label: dict[str, str] = {}
    seen_lab: set[str] = set()
    for ev in events:
        if not _is_football(str(ev.get("sport") or "")):
            continue
        blob = _league_blob(ev, by_key.get(event_key(ev)))
        spec = comp_for(blob)
        if not spec:
            continue
        lab = blob.strip() or str(spec[1])
        key_lab = f"{spec[0]}"
        ev_label[event_key(ev)] = key_lab
        if key_lab not in seen_lab:
            seen_lab.add(key_lab)
            labels.append(lab)
    if not labels:
        return cards, errors

    squads_by: dict[str, list[dict[str, Any]]] = {}
    for lab in labels[: max(1, int(max_leagues))]:
        spec = comp_for(lab)
        if not spec:
            continue
        cid = str(spec[0])
        try:
            if fetch_league:
                squads, err = fetch_league(lab)
            else:
                squads, err = fetch_league_squads(lab)
        except Exception as e:  # noqa: BLE001
            errors.append(f"fbref:{lab}:{e}")
            continue
        if err:
            errors.append(err)
        if squads:
            squads_by[cid] = list(squads)

    for ev in events:
        key = event_key(ev)
        cid = ev_label.get(key)
        if not cid or cid not in squads_by:
            continue
        nt_h, nt_a = split_nt_match(ev)
        home, hs = _best_team(nt_h, squads_by[cid])
        away, aws = _best_team(nt_a, squads_by[cid])
        if not home or not away or min(hs, aws) < NAME_MIN_SCORE:
            continue
        spec = comp_for(_league_blob(ev, by_key.get(key)))
        url = league_url(*spec) if spec else "https://fbref.com/"
        extra = {
            "fbref": {
                "home": home,
                "away": away,
                "match_score": round(min(hs, aws), 3),
            },
            "sources": [{"rank": 1, "url": url, "what": "fbref squad table GF/GA/xG"}],
        }
        existing = by_key.get(key)
        has_num = home.get("gf_pg") is not None and away.get("gf_pg") is not None
        _merge_card(
            cards,
            key,
            extra,
            provider="fbref",
            make_ok=bool((existing and existing.get("ok")) or has_num),
        )
    return cards, errors


def cards_by_event_key(payload: dict[str, Any] | None) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    if not isinstance(payload, dict):
        return out
    for c in payload.get("cards") or []:
        if isinstance(c, dict) and c.get("event_key"):
            out[str(c["event_key"])] = c
    return out


def load_rates_file(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_rates(payload: dict[str, Any], path: str | Path) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return p


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="FotMob match-facts prefetch for a collection"
    )
    p.add_argument("--collection", required=True, help="collection_*.json path")
    p.add_argument("--out", default="", help="outbox/rates_<stamp>.json")
    p.add_argument("--max-workers", type=int, default=8)
    p.add_argument("--no-network", action="store_true", help="CI: skip HTTP")
    p.add_argument("--no-flashscore", action="store_true", help="Skip Flashscore feed")
    p.add_argument("--no-mlb", action="store_true", help="Skip MLB statsapi")
    p.add_argument("--no-f1", action="store_true", help="Skip Jolpica/OpenF1")
    p.add_argument("--no-espn", action="store_true", help="Skip ESPN scoreboard")
    p.add_argument(
        "--no-liquipedia", action="store_true", help="Skip Liquipedia search"
    )
    p.add_argument("--no-understat", action="store_true", help="Skip Understat xG")
    p.add_argument("--no-fbref", action="store_true", help="Skip FBref tables")
    args = p.parse_args(argv)
    events, meta = load_collection_payload(args.collection)
    stamp = ""
    col = Path(args.collection).stem
    if col.startswith("collection_"):
        stamp = col.replace("collection_", "", 1)
    out = (
        Path(args.out)
        if args.out
        else Path("outbox") / f"rates_{stamp or 'latest'}.json"
    )
    payload = prefetch_collection(
        events,
        max_workers=int(args.max_workers),
        allow_network=not bool(args.no_network),
        use_flashscore=not bool(args.no_flashscore),
        use_mlb=not bool(args.no_mlb),
        use_f1=not bool(args.no_f1),
        use_espn=not bool(args.no_espn),
        use_liquipedia=not bool(args.no_liquipedia),
        use_understat=not bool(args.no_understat),
        use_fbref=not bool(args.no_fbref),
    )
    payload["collection_path"] = str(Path(args.collection).resolve())
    payload["window"] = meta
    write_rates(payload, out)
    print(
        json.dumps(
            {
                "ok": payload["n_cards_ok"] > 0 or not events,
                "path": str(out),
                "n_events": payload["n_events"],
                "n_football": payload["n_football"],
                "n_cards_ok": payload["n_cards_ok"],
                "n_unmatched": payload["n_unmatched"],
                "coverage_audit": {
                    "n_fields_needed": (payload.get("coverage_audit") or {}).get(
                        "n_fields_needed"
                    ),
                    "n_fields_got": (payload.get("coverage_audit") or {}).get(
                        "n_fields_got"
                    ),
                    "n_events_with_holes": (payload.get("coverage_audit") or {}).get(
                        "n_events_with_holes"
                    ),
                    "missing": (payload.get("coverage_audit") or {}).get("missing")
                    or [],
                },
                "n_h2h_inflated": payload.get("n_h2h_inflated"),
                "n_fav_vs_h2h_dog": payload.get("n_fav_vs_h2h_dog"),
                "n_ml_pair_incomplete": payload.get("n_ml_pair_incomplete"),
                "audit_miss": payload.get("audit_miss"),
                "errors": payload["errors"],
            },
            indent=2,
        )
    )
    return 0 if not payload["errors"] or payload["n_cards_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
