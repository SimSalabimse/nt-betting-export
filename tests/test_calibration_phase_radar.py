"""Bridge calibration summary feeds Bankroll plan Calib bar (phase_state)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

from nt_bridge.commands.calibrate import summarize_calibration


ROOT = Path(__file__).resolve().parents[1]


def _load_sync():
    sync_path = ROOT / "scripts" / "sync_to_luminant.py"
    spec = importlib.util.spec_from_file_location("sync_to_luminant", sync_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_summarize_thin_sample_is_neutral():
    rows = [
        {"p_model": 0.6, "outcome": 1.0},
        {"p_model": 0.55, "outcome": 0.0},
        {"p_model": 0.5, "outcome": 1.0},
    ]
    s = summarize_calibration(rows, min_n=15)
    assert s["n"] == 3
    assert s["thin_sample"] is True
    assert s["calibration_score"] == 0.5
    assert s["cal_poor"] is False
    assert s["brier"] is not None


def test_summarize_enough_sample_scores_brier():
    # Perfect preds → brier 0 → score 1.0
    rows = [{"p_model": 1.0, "outcome": 1.0} for _ in range(20)]
    s = summarize_calibration(rows, min_n=15)
    assert s["n"] == 20
    assert s["thin_sample"] is False
    assert s["brier"] == 0.0
    assert s["calibration_score"] == 1.0
    assert s["cal_poor"] is False


def test_summarize_poor_brier_flags_cal_poor():
    # Always predict 0.9, always lose → brier 0.81 → poor
    rows = [{"p_model": 0.9, "outcome": 0.0} for _ in range(20)]
    s = summarize_calibration(rows, min_n=15, poor_brier=0.28)
    assert s["thin_sample"] is False
    assert s["brier"] is not None and s["brier"] > 0.28
    assert s["cal_poor"] is True
    assert s["calibration_score"] < 0.35


def test_pick_phase_uses_calibration_and_concentration():
    mod = _load_sync()
    cal = {
        "n": 20,
        "brier": 0.20,
        "calibration_score": 0.75,
        "cal_poor": False,
        "thin_sample": False,
        "min_n": 15,
    }
    rows = [
        {"result": "Pending", "stake_nok": "20", "sport": "tennis"},
        {"result": "ConfirmedPlaced", "stake_nok": "10", "sport": "tennis"},
        {"result": "Win", "stake_nok": "10", "sport": "football"},
    ]
    _pid, _lab, phase = mod.pick_phase(516.65, settled=18, rows=rows, cal=cal)
    ps = phase["phase_state"]
    assert ps["calibration_score"] == 0.75
    assert ps["raw"]["cal_n"] == 20
    assert ps["raw"]["brier"] == 0.20
    assert ps["raw"]["thin_sample"] is False
    # open stake 30 all tennis → concentration 1.0
    assert ps["open_risk_concentration"] == 1.0
    assert ps["raw"]["top_open_sport"] == "tennis"
    assert phase["high_odds_stress_block"] is True


def test_pick_phase_progress_fields_still_present():
    mod = _load_sync()
    _pid, _lab, phase = mod.pick_phase(516.65, settled=18, rows=[], cal=None)
    assert phase["phase_id"] == "1A"
    assert phase["phase_state"]["equity_score"] == phase["progress_inside_phase"]
