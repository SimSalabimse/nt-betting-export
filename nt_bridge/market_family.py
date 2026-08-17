"""Canonical market-family taxonomy (single SSOT).

Used by quality scoring, research contracts, board coverage, and desk pipeline.
"""
from __future__ import annotations

import re
from typing import Final

# Core high-data families (quality-mode shortlist share target)
CORE_FAMILIES: Final = frozenset(
    {
        "HUB",
        "ML",
        "BTTS",
        "TOTALS",
        "DNB",
        "BB_TOTALS",
        "BB_ML",
        "1H_HUB",
        "FRAMES_TOTALS",
    }
)

# Display / diary labels only — not a desk-pipeline hard zero (floors, not parks)
SUSPENDED_FAMILIES: Final = frozenset(
    {
        "ExactSets",
        "PLAYER_PROP",
        "NEXT_GOAL",
        "CS",
        "HTFT",
        "BOTH_HALVES",
        "HALF_MOST",
    }
)

GOALS_FAMILIES: Final = frozenset(
    {"HUB", "BTTS", "TOTALS", "DNB", "1H", "1H_HUB", "1H_TOTALS", "TEAM_TOTALS"}
)

MARKET_MATURITY: Final = {
    "HUB": 1.0,
    "ML": 1.0,
    "BTTS": 0.95,
    "TOTALS": 0.95,
    "DNB": 0.85,
    "BB_TOTALS": 0.9,
    "BB_ML": 0.9,
    "1H_HUB": 0.7,
    "FRAMES_TOTALS": 0.75,
    "TEAM_TOTALS": 0.55,
    "1H_TOTALS": 0.5,
    "HC": 0.45,
    "CORNERS": 0.4,
    "CARDS": 0.4,
    "BB_INNING": 0.4,
    "MAP_TOTALS": 0.45,
    "MAP_HC": 0.35,
    "GAMES": 0.4,
    "FramesHC": 0.4,
    "SET": 0.4,
    "LoLML": 0.55,
    "ExactSets": 0.08,
    "PLAYER_PROP": 0.05,
    "NEXT_GOAL": 0.08,
    "CS": 0.1,
    "HTFT": 0.1,
    "BOTH_HALVES": 0.15,
    "HALF_MOST": 0.15,
    "OTHER": 0.35,
}


def infer_family(market: str, selection: str = "") -> str:
    """Map NT market + selection strings → canonical family label.

    Single SSOT for quality scoring, research contracts, board coverage, learning.
    """
    mk = (market or "").strip()
    t = f"{mk} {selection or ''}".lower()
    if not t.strip():
        return "OTHER"

    # Corners / cards before generic totals
    if re.search(r"hjørne|hjorne|corner", t):
        return "CORNERS"
    if re.search(r"\bkort\b|cards?|yellow|red card", t) and "mål" not in t:
        return "CARDS"

    if re.search(r"halvtid\s*/\s*fulltid|halvtid/fulltid|ht\s*/\s*ft|\bhtft\b", t):
        return "HTFT"
    if re.search(r"omgang med flest", t):
        return "HALF_MOST"
    if re.search(r"scorer i begge omganger|begge omganger|both halves", t):
        return "BOTH_HALVES"
    if re.search(r"1\.\s*m[aå]l\b|neste m[aå]l|next goal|first goal|lag til å score", t):
        return "NEXT_GOAL"

    if re.search(r"\d+\.\s*inning\b|første inning|first inning|\d+\.\s*run\b", t):
        return "BB_INNING"

    if re.search(r"korrekt resultat|correct score|\bcs\b", t):
        return "CS"

    if re.search(r"1\.\s*omgang\s*-\s*hub|1\.\s*omgang - hub", t):
        return "1H_HUB"
    if re.search(r"1\.\s*omgang.*(totalt|over/under)|1h.*total|first half.*total", t):
        return "1H_TOTALS"
    if re.search(r"2\.\s*omgang.*(totalt|over/under)|2h.*total", t):
        return "2H_TOTALS"

    if re.search(r"kart handikap|map handikap|map hc", t):
        return "MAP_HC"
    if re.search(r"totalt antall kart|map total", t):
        return "MAP_TOTALS"

    if re.search(
        r"\bspiller\s+(scorer|gjor|gjør|med)\b|målscorer|maalscorer|anytime scorer|player (to score|shots|assists)",
        t,
    ):
        return "PLAYER_PROP"

    if "begge lag" in t or "btts" in t or "both teams" in t:
        return "BTTS"
    if "eksakt antall sett" in t or ("exact" in t and "sett" in t):
        return "ExactSets"
    if "tilbakebetales" in t or re.search(r"\bdnb\b", t):
        return "DNB"
    if "dobbelsjanse" in t or "double chance" in t:
        return "DC"

    if "handikap" in t or "handicap" in t or "spredning" in t or "runline" in t:
        if "kart" in t or "map" in t:
            return "MAP_HC"
        if "parti" in t or "frame" in t:
            return "FramesHC"
        return "HC"

    if re.search(r"totalt\s+\d|team total|lag total", t) and not re.search(
        r"totalt antall mål|totalt antall games|over/under", t
    ):
        return "TEAM_TOTALS"

    if "totalt" in t or "over/under" in t or "total" in t:
        if "kart" in t or "map" in t:
            return "MAP_TOTALS"
        if "parti" in t or "frame" in t:
            return "FRAMES_TOTALS"
        if "inning" in t:
            return "BB_INNING"
        if "1. omgang" in t or "1h" in t:
            return "1H_TOTALS"
        if "games" in t:
            return "GAMES"
        return "TOTALS"

    if re.search(r"\bhub\b", t) or mk.upper() == "HUB" or t.strip().startswith("hub"):
        if "1. omgang" in t or "1h" in t:
            return "1H_HUB"
        return "HUB"
    if "vinner" in t or mk.lower() in ("ml", "moneyline"):
        if "lol" in t:
            return "LoLML"
        return "ML"
    if "game" in t or "games" in t:
        return "GAMES"
    if "sett" in t or "set " in t:
        return "SET"
    return "OTHER"


def market_maturity(family: str | None) -> float:
    fam = (family or "OTHER").strip()
    return float(MARKET_MATURITY.get(fam, MARKET_MATURITY["OTHER"]))


def is_core(family: str | None) -> bool:
    return (family or "").strip() in CORE_FAMILIES


def is_suspended(family: str | None) -> bool:
    return (family or "").strip() in SUSPENDED_FAMILIES


def is_goals_family(family: str | None) -> bool:
    return (family or "").strip() in GOALS_FAMILIES
