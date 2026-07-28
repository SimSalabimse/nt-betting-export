"""PR1 bridge CLI smoke tests: unknown cmd, status, validate, bet_id parity."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RUN_NT = ROOT / "run_nt.py"


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(RUN_NT), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def test_unknown_command_no_traceback():
    r = _run("place-ack", "--ids", "x")
    assert r.returncode == 1
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert first.startswith("BRIDGE_UNSUPPORTED"), r.stdout
    assert "place-ack" in first
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined


def test_unknown_command_bare_word():
    r = _run("definitely-not-a-cmd")
    assert r.returncode == 1
    assert (r.stdout or "").splitlines()[0].startswith("BRIDGE_UNSUPPORTED")


def test_status_smoke():
    r = _run("status")
    assert r.returncode == 0, r.stderr + r.stdout
    out = r.stdout
    assert "Equity:" in out
    assert "Phase:" in out
    assert "classic_skills_bridge" in out or "Mode:" in out


def test_validate_smoke():
    r = _run("validate")
    # Live desk data should validate clean; still assert structure
    out = r.stdout
    assert "Classic rows:" in out
    assert "Luminant rows:" in out
    assert "Errors:" in out
    assert r.returncode in (0, 1)


def test_bet_id_matches_sync():
    sys.path.insert(0, str(ROOT))
    from nt_bridge.ledger import bet_id as bridge_bet_id

    # Load sync module the same way state does
    from nt_bridge.state import _load_module

    sync = _load_module("sync_to_luminant_test", ROOT / "scripts" / "sync_to_luminant.py")
    a = bridge_bet_id("2026-07-28", "A vs B", "HUB: A", "2.05")
    b = sync.bet_id("2026-07-28", "A vs B", "HUB: A", "2.05")
    assert a == b
    assert len(a) == 12
