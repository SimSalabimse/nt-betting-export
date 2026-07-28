"""PR2: open-risk taxonomy — Pending + ConfirmedPlaced; Abandoned excluded."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SYNC_PATH = ROOT / "scripts" / "sync_to_luminant.py"
EDIT_PATH = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"
SETTLE_PATH = ROOT / "nt-betting-tracker" / "scripts" / "settle_from_results.py"
TAX_PATH = ROOT / "nt-betting-tracker" / "scripts" / "result_taxonomy.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def tax():
    return _load("result_taxonomy", TAX_PATH)


@pytest.fixture(scope="module")
def sync():
    return _load("sync_to_luminant", SYNC_PATH)


@pytest.fixture(scope="module")
def edit():
    return _load("safe_bet_log_edit", EDIT_PATH)


@pytest.fixture(scope="module")
def settle_mod():
    return _load("settle_from_results_mod", SETTLE_PATH)


def test_open_results_ssot_across_modules(tax, sync, edit, settle_mod):
    """Issue 1: all consumers share the same OPEN_RESULTS set."""
    assert edit.OPEN_RESULTS is tax.OPEN_RESULTS or edit.OPEN_RESULTS == tax.OPEN_RESULTS
    assert sync.OPEN_RESULTS == tax.OPEN_RESULTS
    assert settle_mod.OPEN_RESULTS == tax.OPEN_RESULTS
    assert tax.OPEN_RESULTS == frozenset({"pending", "confirmedplaced"})
    assert tax.TERMINAL_RESULTS == edit.TERMINAL_RESULTS
    assert tax.TERMINAL_RESULTS == sync.TERMINAL_RESULTS


def test_normalize_result_taxonomy(sync):
    assert sync.normalize_result("pending") == "Pending"
    assert sync.normalize_result("ConfirmedPlaced") == "ConfirmedPlaced"
    assert sync.normalize_result("confirmedplaced") == "ConfirmedPlaced"
    assert sync.normalize_result("confirmed_placed") == "ConfirmedPlaced"
    assert sync.normalize_result("Confirmed Placed") == "ConfirmedPlaced"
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
        # Non-zero P/L must still be ignored for equity (Issue 4)
        {"result": "Abandoned", "stake_nok": "50", "p_l_nok": "99"},
        {"result": "Loss", "stake_nok": "10", "p_l_nok": "-10"},
    ]
    figs = sync.figures_from_rows(rows)
    # Abandoned stake must not count as open risk
    assert figs["pending_at_risk_nok"] == 10.0
    assert figs["pending_count"] == 1
    # Abandoned must not affect realized even if p_l non-zero
    assert figs["realized_pl_nok"] == -10.0
    assert figs["equity_nok"] == 490.0
    assert figs["liquid_nok"] == 480.0
    assert figs["settled_count"] == 1
    assert figs["total_bets"] == 3


def test_figures_folded_confirmed_token(sync):
    """Issue 2: underscore/space variants count as open after fold."""
    rows = [
        {"result": "confirmed_placed", "stake_nok": "12", "p_l_nok": ""},
        {"result": "Confirmed Placed", "stake_nok": "8", "p_l_nok": ""},
    ]
    figs = sync.figures_from_rows(rows)
    assert figs["pending_at_risk_nok"] == 20.0
    assert figs["pending_count"] == 2
    assert figs["realized_pl_nok"] == 0.0
    assert figs["equity_nok"] == 500.0


def test_classic_to_luminant_confirmed_empty_pl(sync):
    """Issue 4: ConfirmedPlaced projects with empty p_l_nok / payout_nok."""
    classic = [
        {
            "Date": "2026-07-28",
            "Match": "A vs B",
            "Selection": "A",
            "Decimal_Odds": "2.00",
            "Stake_NOK": "10",
            "Result": "ConfirmedPlaced",
            "P_L_NOK": "",
        },
        {
            "Date": "2026-07-28",
            "Match": "C vs D",
            "Selection": "C",
            "Decimal_Odds": "1.50",
            "Stake_NOK": "12",
            "Result": "Pending",
            "P_L_NOK": "",
        },
    ]
    rows = sync.classic_to_luminant_rows(classic)
    by_sel = {r["selection"]: r for r in rows}
    conf = by_sel["A"]
    assert conf["result"] == "ConfirmedPlaced"
    assert conf["p_l_nok"] == ""
    assert conf["payout_nok"] == ""
    pend = by_sel["C"]
    assert pend["result"] == "Pending"
    assert pend["p_l_nok"] == ""
    assert pend["payout_nok"] == ""


def test_compute_bankroll_figures_open_set(edit, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    log.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n"
        "2026-07-28,A vs B,A,2.0,10,Pending,\n"
        "2026-07-28,C vs D,C,1.5,12,ConfirmedPlaced,\n"
        "2026-07-28,E vs F,E,2.0,50,Abandoned,99\n"
        "2026-07-28,G vs H,G,2.0,10,Win,10\n"
        "2026-07-28,I vs J,I,2.0,15,confirmed_placed,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(edit, "BET_LOG", log)
    figs = edit.compute_bankroll_figures()
    # Pending 10 + ConfirmedPlaced 12 + confirmed_placed 15; Abandoned 99 ignored
    assert figs["pending_risk"] == 37.0
    assert figs["pending_count"] == 3
    assert figs["realized_pl"] == 10.0
    assert figs["equity"] == 510.0
    assert figs["liquid"] == 473.0
