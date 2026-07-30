"""CLI tests for ``run_nt.py collect`` (required window + live)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_collect_requires_args():
    r = subprocess.run(
        [sys.executable, "run_nt.py", "collect"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert r.returncode != 0
    combined = (r.stderr + r.stdout).lower()
    assert "from" in combined or "required" in combined


def test_collect_missing_live_exit_nonzero():
    r = subprocess.run(
        [sys.executable, "run_nt.py", "collect", "--from", "14:00", "--to", "23:00"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert r.returncode != 0
    combined = (r.stderr + r.stdout).lower()
    assert "live" in combined or "required" in combined


def test_collect_run_empty_events_exit_1():
    """ok path with n_events==0 must exit 1 (no network)."""
    from nt_bridge.commands import collect as collect_cmd

    fake_meta = {
        "ok": True,
        "n_events": 0,
        "dump_path": str(ROOT / "nt-betting-tracker" / "inbox" / "odds" / "empty.txt"),
    }
    with patch("nt_bridge.commands.collect.collect_all", return_value=fake_meta):
        code = collect_cmd.run(
            ["--from", "14:00", "--to", "23:00", "--live", "no"]
        )
    assert code == 1


def test_collect_run_success_exit_0(capsys):
    from nt_bridge.commands import collect as collect_cmd

    dump = str(ROOT / "nt-betting-tracker" / "inbox" / "odds" / "current_odds_2026-07-29_1400.txt")
    fake_meta = {
        "ok": True,
        "n_events": 3,
        "dump_path": dump,
        "window_from": "14:00",
        "window_to": "23:00",
        "live": False,
        "by_sport": {"Football": 2, "Tennis": 1},
        "audits": [
            {
                "mode": "prematch",
                "n_events": 3,
                "n_events_raw_in_window": 3,
                "by_sport": {"Football": 2, "Tennis": 1},
                "depth1_by_sport": {"Fotball": 100, "Tennis": 20, "Snooker": 4},
                "depth2_by_sport": {"Fotball": 10, "Tennis": 4},
            },
            {"mode": "live", "n_events": 0, "by_sport": {}},
        ],
    }
    with patch("nt_bridge.commands.collect.collect_all", return_value=fake_meta):
        code = collect_cmd.run(
            ["--from", "14:00", "--to", "23:00", "--live", "no", "--date", "2026-07-29"]
        )
    assert code == 0
    out = capsys.readouterr().out
    assert "n_events" in out.lower() or "3" in out
    assert "dump" in out.lower() or dump in out or "current_odds" in out
    assert "collect honesty" in out
    assert "n_events_raw_in_window_prematch=3" in out
    assert "WINDOW-FILTERED" in out
