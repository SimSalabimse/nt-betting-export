"""Fine-grained learning market / outcome keys for desk multipliers.

Learning must NOT bucket by coarse NT market names alone (e.g. one
"Over/Under" bag).  Over vs Under, BTTS Yes vs No, handicap + vs −, etc.
are separate keys so the engine can prefer the side that actually works.
"""

from __future__ import annotations

import re
from typing import Optional


def _totals_side(selection: str) -> Optional[str]:
    sel = (selection or "").lower()
    if re.search(r"(?<![/\w])under\s*[\d,.]|(?<![/\w])under\s+(?:\d|mål|goals?|games?|points?|corners?)", sel):
        return "Under"
    if re.search(r"(?<![/\w])over\s*[\d,.]|(?<![/\w])over\s+(?:\d|mål|goals?|games?|points?|corners?)", sel):
        return "Over"
    if re.search(r":\s*under\b", sel):
        return "Under"
    if re.search(r":\s*over\b", sel):
        return "Over"
    has_under = bool(re.search(r"(?<![/\w])under\b", sel))
    has_over = bool(re.search(r"(?<![/\w])over\b", sel))
    if has_under and not has_over:
        return "Under"
    if has_over and not has_under:
        return "Over"
    return None


def _extract_line(text: str) -> Optional[str]:
    """Line number from selection/market (2.5, 21.5, …)."""
    s = (text or "").strip()
    if not s:
        return None
    m = re.search(r"(?:over|under)\s*(\d+(?:[.,]\d+)?)", s, re.I)
    if m:
        return m.group(1).replace(",", ".")
    # trailing "… 2.5" on market titles
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*$", s)
    if m and re.search(r"totalt|total|over|under|o/u|mål|maal|goals?|games?", s, re.I):
        return m.group(1).replace(",", ".")
    return None


def _handicap_sign(selection: str, market_type: str = "") -> Optional[str]:
    """Return '+' or '-' from selection/market when a spread is present."""
    blob = f"{selection or ''} {market_type or ''}"
    # Prefer signed number on the pick itself: "Rockies +1.5", "Zhao -1.5"
    m = re.search(
        r"([+-])\s*(\d+(?:[.,]\d+)?)(?:\s*(?:sets?|maps?|games?|innings?))?\s*$",
        (selection or "").strip(),
        re.I,
    )
    if m:
        return m.group(1)
    m = re.search(r"\s([+-])\s*(\d+(?:[.,]\d+)?)\b", selection or "")
    if m:
        return m.group(1)
    # Market title "Handikap 2-veis -1.5: Team" without + on team → favorite (−)
    m = re.search(r"handi(?:cap|kap)[^\d+-]*([+-])\s*(\d+(?:[.,]\d+)?)", blob, re.I)
    if m:
        # If selection is the listed team without its own sign, market sign applies
        if not re.search(r"[+-]\s*\d", selection or ""):
            return m.group(1)
        return m.group(1)
    return None


def _btts_side(selection: str) -> Optional[str]:
    s = (selection or "").lower()
    if not (
        "begge lag" in s
        or "btts" in s
        or "both teams" in s
        or "scorer" in s
        and ("ja" in s or "nei" in s or "yes" in s or "no" in s)
    ):
        # still allow pure "Begge lag scorer: Ja"
        if "begge lag" not in s and "btts" not in s and "both teams" not in s:
            return None
    if re.search(r"\b(nei|no)\b", s) or s.rstrip().endswith(": nei") or ": nei" in s:
        return "No"
    if re.search(r"\b(ja|yes)\b", s) or s.rstrip().endswith(": ja") or ": ja" in s:
        return "Yes"
    return None


def learning_outcome_key(selection: str, market_type: str = "") -> str:
    """
    Canonical learning bucket for one bet.

    Examples:
      Totals Over 2.5 | Totals Under 2.5
      BTTS Yes | BTTS No
      Handicap + | Handicap −
      Match result | DNB | Clean sheet | …
    """
    sel = (selection or "").strip()
    mt = (market_type or "").strip()
    sel_l = sel.lower()
    blob = f"{sel_l} {mt.lower()}".strip()

    # --- BTTS (Yes / No) ---
    if (
        "begge lag" in blob
        or "btts" in blob
        or "both teams" in blob
        or (re.search(r"begge\s+lag\s+scorer", sel_l) is not None)
    ):
        side = _btts_side(sel)
        if side == "Yes":
            return "BTTS Yes"
        if side == "No":
            return "BTTS No"
        return "BTTS"

    # --- Clean sheet ---
    if "holder nullen" in blob or "clean sheet" in blob or "clean-sheet" in blob:
        if re.search(r"\b(nei|no)\b", sel_l):
            return "Clean sheet No"
        if re.search(r"\b(ja|yes)\b", sel_l):
            return "Clean sheet Yes"
        return "Clean sheet"

    # --- DNB ---
    if "tilbakebetales" in blob or "dnb" in blob or "draw no bet" in blob:
        return "DNB"

    # --- Correct score ---
    if "correct score" in blob or "riktig resultat" in blob or "korrekt resultat" in blob:
        return "Correct score"

    # --- Map markets (esports) ---
    if "kart" in blob or re.search(r"\bmaps?\b", blob):
        if "total" in blob or "over" in blob or "under" in blob or "totalt" in blob:
            side = _totals_side(sel)
            line = _extract_line(sel) or _extract_line(mt)
            if side and line:
                return f"Map totals {side} {line}"
            if side:
                return f"Map totals {side}"
            return "Map totals"
        sign = _handicap_sign(sel, mt)
        if sign == "+":
            return "Map handicap +"
        if sign == "-":
            return "Map handicap -"
        return "Map handicap"

    # --- Set handicap (tennis) ---
    if re.search(r"[+-]\s?\d+(?:[.,]\d+)?\s*sets?\b", sel_l) or (
        "sets" in sel_l and re.search(r"[+-]\s?\d", sel_l)
    ):
        sign = _handicap_sign(sel, mt)
        if sign == "+":
            return "Set handicap +"
        if sign == "-":
            return "Set handicap -"
        return "Set handicap"

    # --- Handicap / spread ---
    is_hcap = (
        "handikap" in blob
        or "handicap" in blob
        or "asian" in blob
        or re.search(r"[+-]\s?\d+(?:[.,]\d+)?(?:\s*(?:sets?|maps?|games?|innings?))?\s*$", sel_l)
        is not None
        or re.search(r"\s[+-]\s?\d+(?:[.,]\d+)?\s*(?:\(|$)", sel_l) is not None
    )
    if is_hcap and not (
        "totalt" in blob
        or re.search(r"(?<![/\w])over\b", blob)
        or re.search(r"(?<![/\w])under\b", blob)
    ):
        sign = _handicap_sign(sel, mt)
        if sign == "+":
            return "Handicap +"
        if sign == "-":
            return "Handicap -"
        return "Handicap"

    # --- Player props ---
    if "scorer" in blob or "to score" in blob or "målscorer" in blob or "anytime" in blob:
        if "begge lag" not in blob:
            return "Player props"

    # --- Place / outright ---
    if (
        re.search(r"\btopp?\s*\d", blob)
        or "topp " in blob
        or re.search(r"\btop\s*\d", blob)
        or "outright" in blob
        or "rytter" in blob
        or "best leadout" in blob
    ):
        return "Place / outright"

    # --- Motorsport ---
    if (
        "safety car" in blob
        or "raskeste runde" in blob
        or "fastest lap" in blob
        or "formel 1" in blob
        or "f1 " in blob
    ):
        return "Motorsport"

    # --- Totals O/U (goals, games, points…) — side + line ---
    is_totals = (
        "totalt" in blob
        or "over/under" in blob
        or "over under" in blob
        or " o/u" in blob
        or re.search(r"(?<![/\w])over\b", blob) is not None
        or re.search(r"(?<![/\w])under\b", blob) is not None
        or (
            "total" in blob
            and any(x in blob for x in ("mål", "maal", "goal", "game", "point", "corner"))
        )
    )
    if is_totals:
        side = _totals_side(sel)
        line = _extract_line(sel) or _extract_line(mt)
        # games vs goals when obvious
        kind = "Totals"
        if re.search(r"\bgames?\b", blob) and "mål" not in blob and "goal" not in blob:
            kind = "Game totals"
        if side and line:
            return f"{kind} {side} {line}"
        if side:
            return f"{kind} {side}"
        if line:
            return f"{kind} O/U {line}"
        return kind

    # --- Match result / ML / HUB ---
    if (
        "to win" in blob
        or "vinner" in blob
        or "seier" in blob
        or "winner" in blob
        or sel_l in ("uavgjort", "draw", "x", "1", "2", "1x2")
        or sel_l.startswith("hub")
        or mt in ("HUB", "Vinner")
        or ("uavgjort" in blob and "tilbakebetales" not in blob)
    ):
        if "hub" in blob or mt == "HUB":
            return "Match result (HUB)"
        if sel_l in ("uavgjort", "draw", "x"):
            return "Match result Draw"
        return "Match result"

    if "win" in blob:
        return "Match result"

    if sel and not re.search(r"\d", sel_l):
        if "," in sel:
            return "Place / outright"
        words = sel_l.split()
        if 1 <= len(words) <= 5 and " vs " not in sel_l:
            return "Match result"

    # Fallback: keep non-empty market_type if already fine-grained
    if mt and mt not in ("(empty)",):
        # Avoid coarse NT dump strings as buckets
        if re.search(r"over/under|totalt antall", mt, re.I):
            side = _totals_side(sel)
            line = _extract_line(sel) or _extract_line(mt)
            if side and line:
                return f"Totals {side} {line}"
            if side:
                return f"Totals {side}"
        return mt

    return "Other"
