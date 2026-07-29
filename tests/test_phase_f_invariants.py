"""Phase F dual-ledger / desk-run hard-law pack (aggregator + progress fields)."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SYNC_PATH = ROOT / "scripts" / "sync_to_luminant.py"
SKILL = ROOT / ".grok" / "skills" / "desk-run" / "SKILL.md"


def _load_sync():
    spec = importlib.util.spec_from_file_location("sync_to_luminant_pf", SYNC_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_open_risk_includes_confirmed_placed_excludes_abandoned():
    sync = _load_sync()
    rows = [
        {"result": "Pending", "stake_nok": "10", "p_l_nok": ""},
        {"result": "ConfirmedPlaced", "stake_nok": "10", "p_l_nok": ""},
        {"result": "Abandoned", "stake_nok": "10", "p_l_nok": "0"},
        {"result": "Win", "stake_nok": "10", "p_l_nok": "5"},
    ]
    figs = sync.figures_from_rows(rows)
    assert figs["pending_at_risk_nok"] == 20.0
    assert figs["pending_count"] == 2
    assert figs["settled_count"] == 1


def test_phase_json_emits_progress_inside_phase_after_pick_phase():
    sync = _load_sync()
    _pid, _lab, phase = sync.pick_phase(equity=516.65, settled=18)
    assert phase["phase_id"] == "1A"
    assert phase["progress_inside_phase"] == pytest.approx(0.891, abs=0.01)
    assert phase["phase_state"]["equity_score"] == phase["progress_inside_phase"]
    assert phase.get("phase_hard_id") == "1A"


def test_desk_run_skill_encodes_hold_no_append():
    text = SKILL.read_text(encoding="utf-8")
    assert "hold" in text.lower()
    assert "append_pending" in text
    # hold path forbids append (Phase F skill law)
    assert "no** `append_pending`" in text or "no `append_pending`" in text or (
        "`hold`" in text and "no append" in text.lower()
    ) or ("`--hold`" in text and "**no** append" in text.lower())


def test_collect_cli_missing_args_exit_2():
    from nt_bridge.commands.collect import run as collect_run

    assert collect_run([]) == 2
