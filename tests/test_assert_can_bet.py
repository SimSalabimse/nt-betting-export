"""Exit codes for ``assert-can-bet`` from risk.json can_bet."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_assert_can_bet_exit_codes(tmp_path, monkeypatch):
    from nt_bridge.commands import assert_can_bet as acb

    state = tmp_path / "data" / "state"
    state.mkdir(parents=True)
    (state / "risk.json").write_text(
        json.dumps(
            {
                "can_bet": False,
                "remaining_risk_nok": 1.0,
                "daily_risk_cap_nok": 40,
            }
        )
    )
    monkeypatch.setattr(acb, "RISK_PATH", state / "risk.json")
    assert acb.run() == 1
    (state / "risk.json").write_text(
        json.dumps(
            {
                "can_bet": True,
                "remaining_risk_nok": 30.0,
                "daily_risk_cap_nok": 40,
            }
        )
    )
    assert acb.run() == 0


def test_assert_can_bet_missing_risk_exit_1(tmp_path, monkeypatch, capsys):
    from nt_bridge.commands import assert_can_bet as acb

    missing = tmp_path / "no_such_risk.json"
    monkeypatch.setattr(acb, "RISK_PATH", missing)
    assert acb.run() == 1
    out = capsys.readouterr().out
    assert "can_bet=" in out
    assert "remaining_risk_nok=" in out
    assert "daily_risk_cap_nok=" in out


def test_assert_can_bet_cli_alias_known():
    """assert_can_bet and assert-can-bet are registered (not BRIDGE_UNSUPPORTED)."""
    for cmd in ("assert-can-bet", "assert_can_bet"):
        r = subprocess.run(
            [sys.executable, "run_nt.py", cmd],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        assert "BRIDGE_UNSUPPORTED" not in r.stdout
        assert "BRIDGE_UNSUPPORTED" not in r.stderr
        # Real risk.json may be true or false; only require 0 or 1 and snapshot line.
        assert r.returncode in (0, 1)
        assert "can_bet=" in r.stdout
