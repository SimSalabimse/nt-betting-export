"""Tight-clock + dual results.txt helpers for desk-run Stage 0."""

from __future__ import annotations

import shutil
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from nt_bridge.results_dirty import results_body_nonempty

OSLO = ZoneInfo("Europe/Oslo")
TIGHT_MINUTES = 12

RESULTS_CANDIDATES: tuple[str, ...] = (
    "inbox/results.txt",
    "nt-betting-tracker/inbox/results.txt",
)


def is_tight(
    now: datetime,
    first_ko: datetime,
    *,
    operator_tight: bool = False,
) -> bool:
    """True if operator said tight or first KO is under TIGHT_MINUTES away."""
    if operator_tight:
        return True
    if now.tzinfo is None:
        now = now.replace(tzinfo=OSLO)
    if first_ko.tzinfo is None:
        first_ko = first_ko.replace(tzinfo=OSLO)
    return (first_ko - now).total_seconds() < TIGHT_MINUTES * 60


def is_dirty_results(path: Path) -> bool:
    """Non-comment, non-blank body counts as dirty."""
    return results_body_nonempty(path)


def dirty_results_paths(repo_root: Path) -> list[Path]:
    found: list[Path] = []
    for rel in RESULTS_CANDIDATES:
        p = repo_root / rel
        if is_dirty_results(p):
            found.append(p)
    return found


def sync_dirty_results(repo_root: Path) -> Path | None:
    """If exactly one inbox is dirty, copy it onto the other. Return source or None."""
    root = Path(repo_root)
    paths = [root / rel for rel in RESULTS_CANDIDATES]
    dirty = [p for p in paths if is_dirty_results(p)]
    if len(dirty) != 1:
        return dirty[0] if dirty else None
    src = dirty[0]
    for dest in paths:
        if dest.resolve() != src.resolve():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
    return src
