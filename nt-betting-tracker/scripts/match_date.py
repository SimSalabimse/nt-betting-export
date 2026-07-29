#!/usr/bin/env python3
"""Resolve classic bet Date from odds dump Kick-off (match played day).

SSOT for Date column and Lumina chart axis:
  Kick-off: YYYY-MM-DD HH:MM  (Europe/Oslo as printed on NT dump)
  paired with Event: ...

Never use "today when we logged" unless Kick-off cannot be found.
"""

from __future__ import annotations

import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ODDS_DIRS = [
    BASE / "inbox" / "odds",
    BASE.parent / "inbox" / "odds",
]


def _norm(s: str) -> str:
    s = (s or "").lower()
    s = s.replace(" - ", " vs ")
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _tokens(s: str) -> set[str]:
    stop = {
        "vs",
        "v",
        "fc",
        "the",
        "and",
        "of",
        "at",
        "de",
        "la",
        "ec",
        "ce",
        "sp",
        "ca",
        "club",
    }
    return {t for t in _norm(s).split() if len(t) > 1 and t not in stop}


def iter_odds_files() -> list[Path]:
    seen: set[Path] = set()
    out: list[Path] = []
    for d in ODDS_DIRS:
        if not d.is_dir():
            continue
        for p in sorted(d.glob("current_odds_*.txt"), key=lambda x: x.stat().st_mtime, reverse=True):
            rp = p.resolve()
            if rp in seen:
                continue
            seen.add(rp)
            out.append(p)
        # also all_sports / props patterns already covered by glob
    return out


def build_event_kickoff_index(paths: list[Path] | None = None) -> dict[str, str]:
    """Map normalized Event string → Kick-off date YYYY-MM-DD (first / newest file wins)."""
    index: dict[str, str] = {}
    for path in paths or iter_odds_files():
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        # Kick-off then Event (NT dump order used in this repo)
        for m in re.finditer(
            r"Kick-off:\s*(\d{4}-\d{2}-\d{2})\s+\d{1,2}:\d{2}\s*\nEvent:\s*(.+)",
            text,
        ):
            day, event = m.group(1), m.group(2).strip()
            key = _norm(event)
            if key and key not in index:
                index[key] = day
        # Event then Kick-off (alternate)
        for m in re.finditer(
            r"Event:\s*(.+)\n(?:Competition:[^\n]*\n)?Kick-off:\s*(\d{4}-\d{2}-\d{2})",
            text,
        ):
            event, day = m.group(1).strip(), m.group(2)
            key = _norm(event)
            if key and key not in index:
                index[key] = day
    return index


def resolve_match_date(
    match: str,
    fallback: str | None = None,
    index: dict[str, str] | None = None,
) -> str:
    """Best-effort match date from odds Event index; else fallback (caller may pass '')."""
    idx = index if index is not None else build_event_kickoff_index()
    mkey = _norm(match)
    if mkey in idx:
        return idx[mkey]
    # token overlap
    mt = _tokens(match)
    if not mt:
        return (fallback or "").strip()
    best_key = ""
    best_score = 0
    for key, day in idx.items():
        kt = _tokens(key)
        score = len(mt & kt)
        if score > best_score and score >= 2:
            best_score = score
            best_key = day
    if best_key:
        return best_key
    return (fallback or "").strip()
