"""Append-only desk-run progress log for Lumina / operator status.

Default path: ``data/state/desk_run_events.jsonl`` under tracker ROOT.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge.ledger import ROOT

DEFAULT_PATH = ROOT / "data" / "state" / "desk_run_events.jsonl"

STAGES = frozenset(
    {
        "start",
        "settle",
        "learn",
        "can_bet",
        "collect",
        "stage1",
        "research",
        "portfolio",
        "auto_log",
        "place_these",
        "done",
        "halt",
    }
)
STATUSES = frozenset({"ok", "warn", "error", "skipped"})


def new_run_id(now: datetime | None = None) -> str:
    """UTC run id, e.g. 2026-07-29T20-15-desk."""
    dt = now or datetime.now(timezone.utc)
    return dt.strftime("%Y-%m-%dT%H-%M") + "-desk"


def append_event(
    *,
    stage: str,
    status: str,
    detail: dict[str, Any] | None = None,
    halt: bool = False,
    run_id: str | None = None,
    path: Path | None = None,
) -> dict[str, Any]:
    """Append one JSON line. Returns the event dict written."""
    if status not in STATUSES:
        raise ValueError(f"status must be one of {sorted(STATUSES)}, got {status!r}")
    # Allow free-form stages beyond STAGES for forward-compat; prefer known set
    stage_s = str(stage).strip()
    if not stage_s:
        raise ValueError("stage required")
    rid = run_id or new_run_id()
    event: dict[str, Any] = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "run_id": rid,
        "stage": stage_s,
        "status": status,
        "detail": detail or {},
        "halt": bool(halt),
    }
    out = path or DEFAULT_PATH
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")
    return event


def read_last_run(
    path: Path | None = None, max_lines: int = 200
) -> list[dict[str, Any]]:
    """Read trailing events; return only the last run_id group (in order)."""
    p = Path(path or DEFAULT_PATH)
    if not p.is_file():
        return []
    raw_lines = p.read_text(encoding="utf-8").splitlines()
    if max_lines > 0:
        raw_lines = raw_lines[-max_lines:]
    events: list[dict[str, Any]] = []
    for ln in raw_lines:
        ln = ln.strip()
        if not ln:
            continue
        try:
            obj = json.loads(ln)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict):
            events.append(obj)
    if not events:
        return []
    last_rid = events[-1].get("run_id")
    if not last_rid:
        return events
    # Return contiguous tail sharing last run_id
    out: list[dict[str, Any]] = []
    for e in reversed(events):
        if e.get("run_id") != last_rid:
            break
        out.append(e)
    out.reverse()
    return out
