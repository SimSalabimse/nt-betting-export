"""Skills-mode state builders for Lumina coverage_health and deep_queue.

Honest classic_skills projections — never FEH engine queue semantics.
"""

from __future__ import annotations

import re
from typing import Any

from nt_bridge.ledger import OPEN_RESULTS


def equity_progress_pct(
    equity: float, enter: float, next_enter: float | None
) -> float:
    """Percent progress (0..100) from current phase enter equity toward next.

    Example: 1A enter=0, 1B enter=580, equity=531.85 → ~91.7.
    When next_enter is None (top phase), returns 100.0.
    """
    if next_enter is None:
        progress = 1.0
    elif equity >= next_enter:
        progress = 1.0
    else:
        span = max(1e-9, float(next_enter) - float(enter))
        progress = max(0.0, min(1.0, (float(equity) - float(enter)) / span))
    return round(progress * 100, 1)


def _norm_result(value: str) -> str:
    return (value or "").strip().lower().replace(" ", "").replace("_", "")


def _is_open(row: dict[str, Any]) -> bool:
    res = row.get("result") if row.get("result") is not None else row.get("Result")
    return _norm_result(str(res or "")) in OPEN_RESULTS


def _notes(row: dict[str, Any]) -> str:
    n = row.get("notes") if row.get("notes") is not None else row.get("Notes")
    return str(n or "")


def _http_sources(notes: str) -> list[str]:
    m = re.search(r"sources\s*=\s*([^;]+)", notes or "", re.I)
    if not m:
        return []
    raw = m.group(1).strip()
    return [u.strip() for u in raw.split("|") if u.strip().startswith("http")]


def _grade_from_notes(notes: str) -> str:
    m = re.search(r"grade\s*=\s*([A-Za-z]+)", notes or "", re.I)
    return m.group(1).upper() if m else ""


def open_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Open set: Result Pending / ConfirmedPlaced (case-insensitive)."""
    return [r for r in rows if _is_open(r)]


def build_coverage_health(rows: list[dict[str, Any]], *, now_iso: str) -> dict[str, Any]:
    """Skills-mode coverage_health from open pending rows (not FEH deep queue)."""
    opens = open_rows(rows)
    open_n = len(opens)
    with_deep = 0
    mid_unresearched = 0
    for r in opens:
        if _http_sources(_notes(r)):
            with_deep += 1
        else:
            # NO_WEB, neither sources nor NO_WEB, or sources= without http URLs
            mid_unresearched += 1

    deep_n = with_deep
    deep_pct = (with_deep / open_n) if open_n else 0.0
    empty = open_n == 0
    # thin: empty slip or minority of open picks have live web sources
    if empty or deep_pct < 0.5:
        level = "thin"
    else:
        level = "ok"

    reasons = [
        "classic skills shortlist — not engine FEH deep queue",
        f"open={open_n} with_sources={with_deep} unresearched={mid_unresearched}",
    ]
    if empty:
        reasons.append("empty_slip_risk: no open Pending/ConfirmedPlaced")

    return {
        "schema_version": 1,
        "source": "classic_skills",
        "mode": "classic_skills",
        "updated_at": now_iso,
        "shortlist_n": open_n,
        "shortlist_with_deep_n": with_deep,
        "shortlist_deep_pct": round(deep_pct, 4),
        "deep_n": deep_n,
        "deep_survivable_n": deep_n,
        "deep_survivable_pct": 1.0 if deep_n else 0.0,
        "mid_unresearched_n": mid_unresearched,
        "empty_slip_risk": empty,
        "level": level,
        "reasons": reasons,
        "force_coverage_active": False,
        "soft_gate": False,
    }


def build_deep_queue(
    rows: list[dict[str, Any]], *, day: str, now_iso: str
) -> dict[str, Any]:
    """Skills-mode deep_queue: open Pending/ConfirmedPlaced as preferred list."""
    queue: list[dict[str, Any]] = []
    for r in open_rows(rows):
        notes = _notes(r)
        sources = _http_sources(notes)
        grade = _grade_from_notes(notes) or str(r.get("research_grade") or "")
        queue.append(
            {
                "bet_id": str(r.get("bet_id") or ""),
                "match": str(r.get("match") or r.get("Match") or ""),
                "selection": str(r.get("selection") or r.get("Selection") or ""),
                "grade": grade,
                "has_web_sources": bool(sources),
            }
        )

    n = len(queue)
    preferred_share = 1.0 if n else 0.0
    return {
        "schema_version": 1,
        "source": "classic_skills",
        "updated_at": now_iso,
        "day": day,
        "deep_queue": queue,
        "deep_queue_composition": {
            "n": n,
            "preferred_n": n,
            "short_main_n": 0,
            "preferred_share": preferred_share,
            "short_main_share": 0.0,
            "meets_preferred_floor": True,
            "meets_short_main_cap": True,
        },
        "preferred_share": preferred_share,
        "short_main_share": 0.0,
    }
