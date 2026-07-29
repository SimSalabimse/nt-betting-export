"""Learning taxonomy D: structured ``learn=`` tags and edge-update gate.

Only ``process_miss`` and ``mixed`` may propose updates to
``sport_edges_and_filters.md`` (process half of mixed).
"""
from __future__ import annotations

import re

LEARN_VALUES = frozenset({"process_miss", "unforeseeable", "mixed", "monitor"})

_LEARN_RE = re.compile(r"learn\s*=\s*([A-Za-z0-9_\-]+)", re.I)


def parse_learn_token(notes: str) -> str | None:
    """Return learn value from notes or None if missing/invalid."""
    if not notes:
        return None
    m = _LEARN_RE.search(notes)
    if not m:
        return None
    val = m.group(1).strip().lower()
    if val not in LEARN_VALUES:
        return None
    return val


def may_update_edges(learn: str | None) -> bool:
    """True only for process_miss or mixed."""
    if learn is None:
        return False
    return learn in ("process_miss", "mixed")


def format_learn_note(learn: str, result_sources: list[str] | None = None) -> str:
    """Format note fragment: ``learn=…; result_sources=url|url`` or ``NO_WEB_RESULT=…``."""
    base = f"learn={learn}"
    urls: list[str] = []
    if result_sources:
        for u in result_sources:
            s = (u or "").strip()
            if s:
                urls.append(s)
    if urls:
        return f"{base}; result_sources={'|'.join(urls)}"
    return f"{base}; NO_WEB_RESULT=no_results"
