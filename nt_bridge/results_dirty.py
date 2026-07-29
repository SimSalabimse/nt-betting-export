"""Detect unprocessed freeform (or pipe) body in ``results.txt``.

Archive after settle clears the body to comments/blanks only; any remaining
non-comment line means results still need processing before new odds.
"""
from __future__ import annotations

from pathlib import Path


def results_body_nonempty(path: Path) -> bool:
    """True if any non-comment, non-blank line exists."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            continue
        return True
    return False


def results_needs_processing(path: Path) -> bool:
    """Alias: body nonempty (archive clears body after --archive)."""
    return results_body_nonempty(path)
