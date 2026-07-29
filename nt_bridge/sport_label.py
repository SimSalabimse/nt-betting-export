"""Sport labels for classic → Lumina projection.

Primary SSOT: odds collection (`Sport:` on dumps / structured latest.json).
Heuristic fallback only when no odds match is found.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

# Normalize odds labels → luminant lowercase keys
_SPORT_NORM = {
    "football": "football",
    "soccer": "football",
    "tennis": "tennis",
    "baseball": "baseball",
    "mlb": "baseball",
    "snooker": "snooker",
    "basketball": "basketball",
    "wnba": "basketball",
    "nba": "basketball",
    "lol": "esports",
    "league of legends": "esports",
    "esports": "esports",
    "cs2": "esports",
    "dota": "esports",
    "handball": "handball",
    "ice hockey": "hockey",
    "hockey": "hockey",
    "darts": "darts",
}


def normalize_sport_label(raw: str) -> str:
    s = (raw or "").strip().lower()
    if not s or s == "unknown":
        return ""
    return _SPORT_NORM.get(s, s)


def _norm_event_key(name: str) -> str:
    """Normalize event/match names for lookup (vs/-/punctuation)."""
    s = (name or "").lower().strip()
    s = s.replace("–", "-").replace("—", "-")
    s = re.sub(r"\s+vs\.?\s+", " - ", s)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[^\w\s\-æøåäöü,]", "", s, flags=re.I)
    return s.strip(" -")


def _split_sides(name: str) -> tuple[str, str] | None:
    s = _norm_event_key(name)
    parts = re.split(r"\s+-\s+", s, maxsplit=1)
    if len(parts) != 2:
        return None
    return parts[0].strip(), parts[1].strip()


def _odds_json_paths() -> list[Path]:
    return [
        ROOT / "data" / "odds" / "latest.json",
        ROOT / "artifacts" / "odds_structured.json",
    ]


def _odds_txt_dirs() -> list[Path]:
    return [
        ROOT / "nt-betting-tracker" / "inbox" / "odds",
        ROOT / "inbox" / "odds",
    ]


def _index_from_structured(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return out
    if not isinstance(data, list):
        return out
    for e in data:
        if not isinstance(e, dict):
            continue
        sport = normalize_sport_label(str(e.get("sport") or ""))
        if not sport:
            continue
        for field in ("event", "home", "away"):
            val = e.get(field)
            if isinstance(val, str) and val.strip():
                if field == "event":
                    out[_norm_event_key(val)] = sport
        home, away = e.get("home") or "", e.get("away") or ""
        if home and away:
            out[_norm_event_key(f"{home} - {away}")] = sport
            out[_norm_event_key(f"{home} vs {away}")] = sport
    return out


def _index_from_raw_txt(path: Path) -> dict[str, str]:
    """Parse Event: + Sport: pairs from NT dump (authoritative per block).

    Dump order is typically: markets → Sport: → Kick-off: → Event: → Competition:
    so Sport is buffered until the next Event: line.
    """
    out: dict[str, str] = {}
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return out
    pending_sport = ""
    for ln in lines:
        s = ln.strip()
        if s.startswith("Sport:") and "Source" not in s:
            pending_sport = normalize_sport_label(s[6:].strip())
        elif s.startswith("Event:"):
            event = s[6:].strip()
            sport = pending_sport
            if event and sport:
                out[_norm_event_key(event)] = sport
                sides = _split_sides(event)
                if sides:
                    a, b = sides
                    out[_norm_event_key(f"{a} vs {b}")] = sport
                    out[_norm_event_key(f"{a} - {b}")] = sport
            # next block will set a new Sport:
            pending_sport = ""
    return out


@lru_cache(maxsize=1)
def build_odds_sport_index() -> dict[str, str]:
    """Map normalized event key → sport (raw dumps preferred over structured)."""
    index: dict[str, str] = {}
    # Structured first (may be stale / mis-tagged lookback) — overwrite with raw
    for p in _odds_json_paths():
        if p.is_file():
            index.update(_index_from_structured(p))
    for d in _odds_txt_dirs():
        if not d.is_dir():
            continue
        for p in sorted(d.glob("current_odds*.txt")):
            index.update(_index_from_raw_txt(p))
    return index


def clear_odds_sport_index_cache() -> None:
    """Call after odds rebuild so next guess sees fresh Sport: lines."""
    build_odds_sport_index.cache_clear()


def lookup_sport_from_odds(match: str, selection: str = "") -> str:
    """Return sport from odds index or \"\" if no match."""
    index = build_odds_sport_index()
    if not index:
        return ""
    key = _norm_event_key(match or "")
    if key in index:
        return index[key]
    # fuzzy: both sides contained in some event key (min token length 4)
    sides = _split_sides(match or "")
    if sides:
        a, b = sides
        for cand in (
            _norm_event_key(f"{a} - {b}"),
            _norm_event_key(f"{b} - {a}"),
            _norm_event_key(f"{a} vs {b}"),
            _norm_event_key(f"{b} vs {a}"),
        ):
            if cand in index:
                return index[cand]
        a0, b0 = a, b
        if len(a0) >= 4 and len(b0) >= 4:
            for ek, sport in index.items():
                if a0 in ek and b0 in ek:
                    return sport
    return ""


# --- Heuristic fallback (used only when odds index misses) ---

_MLB_TEAMS = (
    "tigers",
    "orioles",
    "yankees",
    "red sox",
    "blue jays",
    "nationals",
    "phillies",
    "mets",
    "braves",
    "marlins",
    "rays",
    "guardians",
    "white sox",
    "twins",
    "royals",
    "astros",
    "rangers",
    "angels",
    "athletics",
    "mariners",
    "dodgers",
    "giants",
    "padres",
    "diamondbacks",
    "rockies",
    "cubs",
    "brewers",
    "cardinals",
    "pirates",
    "reds",
    "mlb",
)

_SNOOKER_MARKERS = (
    "snooker",
    "partier",
    "parti handikap",
    "antall partier",
    "frame",
    "frames",
    "shanghai masters",
)

_SNOOKER_PLAYERS = (
    "higgins",
    "lisowski",
    "murphy",
    "yuelong",
    "o'sullivan",
    "osullivan",
    "trump",
    "robertson",
    "selby",
    "brecel",
    "bingtao",
    "shaun murphy",
    "john higgins",
    "jack lisowski",
)

_TENNIS_MARKERS = (
    "set",
    "game handikap",
    "totalt antall games",
    "wimbledon",
    " atp",
    "atp ",
    " wta",
    "wta ",
    "vinner minimum et sett",
    "vinner minst ett sett",
    "1. sett",
    "2. sett",
)

_ESPORTS_MARKERS = (
    "lol",
    "cs2",
    "dota",
    "map handikap",
    "kart handikap",
    "totalt antall kart",
    "league of legends",
    "lck",
    " lpl",
    "lpl ",
)

_BASEBALL_MARKERS = (
    "innings",
    "inning",
    "ekstra innings",
    "extra innings",
    "baseball",
    "mlb",
    "pitcher",
)

_BASKETBALL_MARKERS = (
    "wnba",
    "nba",
    "basketball",
    "overtid",
    "inkludert overtid",
)

_FOOTBALL_MARKERS = (
    "uavgjort",
    "m\u00e5l",
    " btts",
    "btts",
    "begge lag",
    "hub:",
    "hub ",
    " over/under",
    "totalt antall m",
    "1x2",
    "corner",
    "serie a",
    "premier league",
    "champions league",
    "superettan",
    "primera",
    "serie b",
)


def _looks_like_tennis_match(match: str) -> bool:
    m = (match or "").strip()
    if " vs " not in m.lower() and " - " not in m:
        return False
    parts = re.split(r"\s+vs\.?\s+|\s+-\s+", m, maxsplit=1, flags=re.I)
    if len(parts) != 2:
        return False
    a, b = parts[0].strip(), parts[1].strip()
    low = m.lower()
    if any(
        x in low
        for x in (
            " fc",
            "club",
            "united",
            "tigers",
            "orioles",
            "yankees",
            "padres",
            "dodgers",
        )
    ):
        return False
    if "," in a and "," in b:
        return True
    if len(a.split()) >= 2 and len(b.split()) >= 2 and not any(ch.isdigit() for ch in m):
        if any(t in low for t in (" fc", "club", " sp ", " rs", " sc", " aa ", " ca ")):
            return False
        return True
    return False


def _heuristic_sport(match: str, selection: str) -> str:
    text = f"{match or ''} {selection or ''}".lower()
    if any(k in text for k in _BASEBALL_MARKERS) or any(t in text for t in _MLB_TEAMS):
        return "baseball"
    if any(k in text for k in _SNOOKER_MARKERS) or any(p in text for p in _SNOOKER_PLAYERS):
        return "snooker"
    if _looks_like_tennis_match(match or ""):
        return "tennis"
    if any(k in text for k in _TENNIS_MARKERS):
        return "tennis"
    if "vinner:" in text and "innings" not in text and "vinner (inkludert" not in text:
        return "tennis"
    if any(k in text for k in _ESPORTS_MARKERS):
        return "esports"
    if any(k in text for k in _BASKETBALL_MARKERS):
        return "basketball"
    if any(k in text for k in _FOOTBALL_MARKERS):
        return "football"
    if re.search(r"\b(fc|bk|sk|if|cf|ac|sc|nk|ca)\b", text):
        return "football"
    return ""


def _odds_heuristic_conflict(from_odds: str, match: str, selection: str) -> str:
    """Reject stale/mis-merged structured odds labels when selection is unambiguous.

    Seen failure: Brasil Serie B HUB tagged Tennis after market bleed in latest.json.
    """
    if not from_odds:
        return ""
    h = _heuristic_sport(match, selection)
    if not h or h == from_odds:
        return from_odds
    text = f"{match or ''} {selection or ''}".lower()
    # Strong football market tokens always win over tennis/esports bleed
    if h == "football" and any(
        k in text for k in ("hub:", "uavgjort", "begge lag", "totalt antall m", "1x2")
    ):
        return h
    if h == "baseball" and any(k in text for k in ("innings", "inning", "mlb")):
        return h
    if h == "snooker" and any(k in text for k in ("parti", "frame", "snooker")):
        return h
    return from_odds


def guess_sport(match: str, selection: str = "") -> str:
    """Sport label: odds collection first, then heuristics."""
    from_odds = lookup_sport_from_odds(match, selection)
    if from_odds:
        return _odds_heuristic_conflict(from_odds, match, selection)
    return _heuristic_sport(match, selection)


def guess_sport_with_source(match: str, selection: str = "") -> tuple[str, str]:
    """Return (sport, source) where source is odds|heuristic|unknown."""
    from_odds = lookup_sport_from_odds(match, selection)
    if from_odds:
        resolved = _odds_heuristic_conflict(from_odds, match, selection)
        if resolved != from_odds:
            return resolved, "heuristic_override"
        return from_odds, "odds"
    h = _heuristic_sport(match, selection)
    return (h, "heuristic") if h else ("", "unknown")
