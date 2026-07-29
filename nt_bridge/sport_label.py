"""Best-effort sport labels for classic → Lumina projection."""
from __future__ import annotations

import re

# MLB nicknames / franchise tokens (lowercase) — keep short, high-signal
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
    "bluejays",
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
    "uk championship",
    "world championship",
    "masters snooker",
)

# High-signal surnames / names seen on NT desk + major tour (lowercase)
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
    "williams",
    "bingtao",
    "brecel",
    "allen",
    "wilson",
    "vafaei",
    "ding",
    "zhao",
    "si",
    "xiao",
    "judd",
    "mark selby",
    "shaun murphy",
    "john higgins",
    "jack lisowski",
    "zhou yuelong",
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
    "counter-strike",
    "lck",
    " lpl",
    "lpl ",
)

_BASKETBALL_MARKERS = (
    "wnba",
    "nba",
    "basketball",
    "overtid",
    "inkludert overtid",
    "storm",
    "fever",
    "aces",
    "liberty",
    "sparks",
    "portland fire",
)

_BASEBALL_MARKERS = (
    "innings",
    "inning",
    "ekstra innings",
    "extra innings",
    "baseball",
    "mlb",
    "pitcher",
    "totalt 9.5",
    "totalt 8.5",
    "totalt 7.5",
    "totalt 6.5",
    "totalt 10.5",
    "totalt 11.5",
)

_FOOTBALL_MARKERS = (
    "uavgjort",
    "m\u00e5l",
    "mal ",
    " btts",
    "btts",
    "begge lag",
    "hub:",
    "hub ",
    " over/under",
    "over/under ",
    "totalt antall m",
    "1x2",
    "corner",
    "hj\u00f8rne",
    "kort ",
    "yellow",
    "serie a",
    "premier league",
    "champions league",
    "conference league",
    "superettan",
    "primera",
    "serie b",
    "kvindeligaen",
)


def _looks_like_tennis_match(match: str) -> bool:
    """Surname, First vs Surname, First style fixtures."""
    m = (match or "").strip()
    if " vs " not in m.lower() and " - " not in m:
        return False
    # split on vs or -
    parts = re.split(r"\s+vs\.?\s+|\s+-\s+", m, maxsplit=1, flags=re.I)
    if len(parts) != 2:
        return False
    a, b = parts[0].strip(), parts[1].strip()
    # both sides look like person names (comma or 2+ tokens, no FC/club)
    club_markers = (
        " fc",
        "fc ",
        " if",
        " bk",
        " sk",
        "united",
        "city",
        "club",
        "imps",
        "bois",
        "tigers",
        "orioles",
        "yankees",
    )
    low = m.lower()
    if any(x in low for x in club_markers):
        return False
    if "," in a and "," in b:
        return True
    # First Last vs First Last (2+ words each, no digits-heavy)
    if len(a.split()) >= 2 and len(b.split()) >= 2:
        if not any(ch.isdigit() for ch in m):
            # avoid "AA Ponte Preta SP vs Athletic Club"
            if any(
                t in low
                for t in (" fc", "club", "sp ", " rs", " sc", " aa ", " ca ", " nk ")
            ):
                return False
            return True
    return False


def _looks_like_snooker(match: str, selection: str, text: str) -> bool:
    if any(k in text for k in _SNOOKER_MARKERS):
        return True
    # Surname tokens in match/selection (Higgins, John vs Lisowski, Jack)
    blob = f"{match or ''} {selection or ''}".lower()
    if any(p in blob for p in _SNOOKER_PLAYERS):
        return True
    return False


def guess_sport(match: str, selection: str) -> str:
    """Return lowercase sport: baseball, snooker, tennis, esports, basketball, football, or \"\"."""
    text = f"{match or ''} {selection or ''}".lower()

    # Baseball before racket/cue — "Vinner (inkludert ekstra innings)" and MLB teams
    if any(k in text for k in _BASEBALL_MARKERS):
        return "baseball"
    if any(t in text for t in _MLB_TEAMS):
        return "baseball"

    # Snooker BEFORE tennis — same "Surname, First vs …" + Vinner: shape on NT
    if _looks_like_snooker(match or "", selection or "", text):
        return "snooker"

    # Tennis — player fixtures / set markets
    if _looks_like_tennis_match(match or ""):
        return "tennis"
    if any(k in text for k in _TENNIS_MARKERS):
        return "tennis"
    if "vinner:" in text and "innings" not in text:
        # desk tennis ML "Vinner: Player" — not baseball Vinner (inkludert…)
        if "vinner (inkludert" not in text:
            return "tennis"

    if any(k in text for k in _ESPORTS_MARKERS):
        return "esports"

    if any(k in text for k in _BASKETBALL_MARKERS):
        return "basketball"

    # Football — market markers only (NOT bare " vs " / " - ")
    if any(k in text for k in _FOOTBALL_MARKERS):
        return "football"
    # club codes common on NT desk
    if re.search(r"\b(fc|bk|sk|if|cf|ac|sc|nk|ca)\b", text):
        return "football"

    return ""
