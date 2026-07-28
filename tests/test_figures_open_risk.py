"""PR2: open-risk taxonomy — Pending + ConfirmedPlaced; Abandoned excluded."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SYNC_PATH = ROOT / "scripts" / "sync_to_luminant.py"
EDIT_PATH = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def sync():
    return _load("sync_to_luminant", SYNC_PATH)


@pytest.fixture(scope="module")
def edit():
    return _load("safe_bet_log_edit", EDIT_PATH)


def test_normalize_result_taxonomy(sync):
    assert sync.normalize_result("pending") == "Pending"
    assert sync.normalize_result("ConfirmedPlaced") == "ConfirmedPlaced"
    assert sync.normalize_result("confirmedplaced") == "ConfirmedPlaced"
    assert sync.normalize_result("confirmed_placed") == "ConfirmedPlaced"
    assert sync.normalize_result("Abandoned") == "Abandoned"
    assert sync.normalize_result("abandoned") == "Abandoned"
    assert sync.normalize_result("win") == "Win"
    assert sync.normalize_result("refunded") == "Refunded"
    assert sync.normalize_result("halfwin") == "HalfWin"
    # Must not produce title-case mangling "Confirmedplaced"
    assert sync.normalize_result("confirmedplaced") != "Confirmedplaced"


def test_figures_pending_and_confirmed(sync):
    rows = [
        {"result": "Pending", "stake_nok": "10", "p_l_nok": ""},
        {"result": "ConfirmedPlaced", "stake_nok": "12", "p_l_nok": ""},
        {"result": "Win", "stake_nok": "10", "p_l_nok": "15"},
    ]
    figs = sync.figures_from_rows(rows)
    assert figs["pending_at_risk_nok"] == 22.0
    assert figs["pending_count"] == 2
    assert figs["realized_pl_nok"] == 15.0
    assert figs["equity_nok"] == 515.0  # 500 + 15
    assert figs["liquid_nok"] == 493.0  # 515 - 22
    assert "ConfirmedPlaced" in figs["formula"]


def test_figures_abandoned_excluded(sync):
    rows = [
        {"result": "Pending", "stake_nok": "10", "p_l_nok": ""},
        {"result": "Abandoned", "stake_nok": "50", "p_l_nok": "0"},
        {"result": "Loss", "stake_nok": "10", "p_l_nok": "-10"},
    ]
    figs = sync.figures_from_rows(rows)
    # Abandoned stake must not count as open risk
    assert figs["pending_at_risk_nok"] == 10.0
    assert figs["pending_count"] == 1
    # Abandoned must not affect realized (even if p_l were non-zero)
    assert figs["realized_pl_nok"] == -10.0
    assert figs["equity_nok"] == 490.0
    assert figs["liquid_nok"] == 480.0
    assert figs["settled_count"] == 1
    assert figs["total_bets"] == 3


def test_compute_bankroll_figures_open_set(edit, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    log.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n"
        "2026-07-28,A vs B,A,2.0,10,Pending,\n"
        "2026-07-28,C vs D,C,1.5,12,ConfirmedPlaced,\n"
        "2026-07-28,E vs F,E,2.0,50,Abandoned,0\n"
        "2026-07-28,G vs H,G,2.0,10,Win,10\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(edit, "BET_LOG", log)
    figs = edit.compute_bankroll_figures()
    assert figs["pending_risk"] == 22.0
    assert figs["pending_count"] == 2
    assert figs["realized_pl"] == 10.0
    assert figs["equity"] == 510.0
    assert figs["liquid"] == 488.0
