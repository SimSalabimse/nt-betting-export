"""Unit tests for desk_run_events append/read."""
from __future__ import annotations

from pathlib import Path

import pytest

from nt_bridge.desk_run_events import append_event, new_run_id, read_last_run


def test_append_and_read_roundtrip(tmp_path: Path):
    p = tmp_path / "desk_run_events.jsonl"
    rid = new_run_id()
    append_event(stage="start", status="ok", run_id=rid, path=p, detail={"from": "22:10"})
    append_event(
        stage="collect", status="ok", run_id=rid, path=p, detail={"n_events": 3}
    )
    lines = read_last_run(path=p)
    assert len(lines) == 2
    assert lines[0]["stage"] == "start"
    assert lines[1]["detail"]["n_events"] == 3
    assert lines[1]["run_id"] == rid


def test_halt_flag(tmp_path: Path):
    p = tmp_path / "e.jsonl"
    append_event(
        stage="can_bet",
        status="error",
        halt=True,
        path=p,
        detail={"can_bet": False},
    )
    assert read_last_run(path=p)[-1]["halt"] is True


def test_bad_status_raises(tmp_path: Path):
    p = tmp_path / "e.jsonl"
    with pytest.raises(ValueError):
        append_event(stage="start", status="nope", path=p)


def test_read_last_run_filters_prior_run(tmp_path: Path):
    p = tmp_path / "e.jsonl"
    append_event(stage="start", status="ok", run_id="run-a", path=p)
    append_event(stage="done", status="ok", run_id="run-a", path=p)
    append_event(stage="start", status="ok", run_id="run-b", path=p)
    last = read_last_run(path=p)
    assert all(e["run_id"] == "run-b" for e in last)
    assert len(last) == 1
