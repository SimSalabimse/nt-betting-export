"""PR1 bridge CLI smoke tests: unknown cmd, status, validate, refresh/learn, bet_id."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RUN_NT = ROOT / "run_nt.py"
CLASSIC_LOG = ROOT / "nt-betting-tracker" / "bet_log.csv"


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
    # place-ack/settle are known after PR3+PR4 — use a never-implemented cmd
    r = _run("engine-only-mutate")
    assert r.returncode == 1
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert first.startswith("BRIDGE_UNSUPPORTED"), r.stdout
    assert "engine-only-mutate" in first
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined


def test_place_ack_is_supported_not_bridge_unsupported():
    """PR3: place-ack is a known command (unknown id still fails with JSON, not BRIDGE_UNSUPPORTED)."""
    r = _run("place-ack", "--ids", "x")
    assert r.returncode != 0
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert not first.startswith("BRIDGE_UNSUPPORTED"), r.stdout
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined


def test_unknown_command_bare_word():
    r = _run("definitely-not-a-cmd")
    assert r.returncode == 1
    assert (r.stdout or "").splitlines()[0].startswith("BRIDGE_UNSUPPORTED")


def test_unknown_empty_argv():
    r = _run()
    assert r.returncode == 1
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert first.startswith("BRIDGE_UNSUPPORTED")


def test_unknown_multi_token_phrase():
    r = _run("capital", "unfreeze", "--confirm", "--actor", "x")
    assert r.returncode == 1
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert first == "BRIDGE_UNSUPPORTED capital unfreeze", r.stdout


def test_root_help_exit_0():
    r = _run("--help")
    assert r.returncode == 0, r.stderr + r.stdout
    assert "status" in (r.stdout or "")
    assert "BRIDGE_UNSUPPORTED" not in (r.stdout or "")


def test_status_smoke():
    r = _run("status")
    assert r.returncode == 0, r.stderr + r.stdout
    out = r.stdout
    assert "Equity:" in out
    assert "Phase:" in out
    assert "classic_skills_bridge" in out or "Mode:" in out


def test_validate_smoke():
    r = _run("validate")
    out = r.stdout
    assert "Classic rows:" in out
    assert "Luminant rows:" in out
    assert "Errors:" in out
    assert "Open risk:" in out
    # Live desk ledger in this repo should be clean after refresh path
    assert r.returncode == 0, out + r.stderr


def test_refresh_pure_json_and_classic_invariant():
    before = CLASSIC_LOG.read_bytes() if CLASSIC_LOG.exists() else b""
    before_n = before.count(b"\n")
    r = _run("refresh")
    assert r.returncode == 0, r.stderr + r.stdout
    assert "Traceback" not in (r.stdout or "") + (r.stderr or "")
    # stdout must be pure JSON (no sync progress lines)
    payload = json.loads(r.stdout)
    assert payload.get("bridge") == "classic_skills_bridge"
    assert "bankroll" in payload
    after = CLASSIC_LOG.read_bytes() if CLASSIC_LOG.exists() else b""
    assert after == before, "refresh must not mutate classic bet_log.csv"
    assert after.count(b"\n") == before_n


def test_learn_pure_json_and_classic_invariant():
    before = CLASSIC_LOG.read_bytes() if CLASSIC_LOG.exists() else b""
    r = _run("learn")
    assert r.returncode == 0, r.stderr + r.stdout
    assert "Traceback" not in (r.stdout or "") + (r.stderr or "")
    payload = json.loads(r.stdout)
    assert payload.get("bridge") == "classic_skills_bridge"
    assert payload.get("stake_mult_locked") is True
    after = CLASSIC_LOG.read_bytes() if CLASSIC_LOG.exists() else b""
    assert after == before, "learn must not mutate classic bet_log.csv"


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


def test_odds_needs_rebuild_uses_resolve_odds_dir():
    sys.path.insert(0, str(ROOT))
    from nt_bridge import state

    odds_dir = state.resolve_odds_dir()
    # Same first candidate that has current_odds*.txt as the converter
    from nt_bridge.state import _load_module

    odds_mod = _load_module(
        "inbox_odds_to_structured_test",
        ROOT / "scripts" / "inbox_odds_to_structured.py",
    )
    assert odds_dir == odds_mod.resolve_odds_dir()
