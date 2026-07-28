"""PR2: settle eligibility — ConfirmedPlaced settleable; open set in settle_from_results."""

from __future__ import annotations

import csv
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
EDIT_PATH = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"
SETTLE_PATH = ROOT / "nt-betting-tracker" / "scripts" / "settle_from_results.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def edit():
    return _load("safe_bet_log_edit_settle", EDIT_PATH)


@pytest.fixture
def settle_mod():
    return _load("settle_from_results_mod", SETTLE_PATH)


def _write_log(path: Path, rows: list[list[str]]) -> None:
    path.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n",
        encoding="utf-8",
    )
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for r in rows:
            w.writerow(r)


def test_settle_bet_accepts_confirmed(edit, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    archives = tmp_path / "archives"
    bankroll = tmp_path / "current_bankroll.md"
    archives.mkdir()
    _write_log(
        log,
        [
            [
                "2026-07-28",
                "Team A vs Team B",
                "Team A",
                "2.00",
                "10",
                "ConfirmedPlaced",
                "",
            ],
        ],
    )
    monkeypatch.setattr(edit, "BET_LOG", log)
    monkeypatch.setattr(edit, "ARCHIVES", archives)
    monkeypatch.setattr(edit, "BANKROLL", bankroll)
    monkeypatch.setattr(edit, "_sync_luminant", lambda: None)

    edit.settle_bet("2026-07-28", "Team A vs Team B", "Team A", "win", "10")

    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1
    assert rows[0]["Result"] == "Win"
    assert rows[0]["P_L_NOK"] == "10"

    figs = edit.compute_bankroll_figures()
    assert figs["pending_risk"] == 0.0
    assert figs["realized_pl"] == 10.0
    assert figs["equity"] == 510.0


def test_settle_bet_still_accepts_pending(edit, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    archives = tmp_path / "archives"
    bankroll = tmp_path / "current_bankroll.md"
    archives.mkdir()
    _write_log(
        log,
        [
            [
                "2026-07-28",
                "X vs Y",
                "Over 2.5",
                "1.80",
                "12",
                "Pending",
                "",
            ],
        ],
    )
    monkeypatch.setattr(edit, "BET_LOG", log)
    monkeypatch.setattr(edit, "ARCHIVES", archives)
    monkeypatch.setattr(edit, "BANKROLL", bankroll)
    monkeypatch.setattr(edit, "_sync_luminant", lambda: None)

    edit.settle_bet("2026-07-28", "X vs Y", "Over 2.5", "loss", "-12")

    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "Loss"
    assert rows[0]["P_L_NOK"] == "-12"


def test_settle_bet_rejects_abandoned(edit, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    archives = tmp_path / "archives"
    bankroll = tmp_path / "current_bankroll.md"
    archives.mkdir()
    _write_log(
        log,
        [
            [
                "2026-07-28",
                "P vs Q",
                "P",
                "2.00",
                "10",
                "Abandoned",
                "0",
            ],
        ],
    )
    monkeypatch.setattr(edit, "BET_LOG", log)
    monkeypatch.setattr(edit, "ARCHIVES", archives)
    monkeypatch.setattr(edit, "BANKROLL", bankroll)
    monkeypatch.setattr(edit, "_sync_luminant", lambda: None)

    with pytest.raises(ValueError, match="open bet"):
        edit.settle_bet("2026-07-28", "P vs Q", "P", "win", "10")


def test_settle_from_results_open_set(settle_mod, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    _write_log(
        log,
        [
            ["2026-07-28", "A vs B", "A", "2.0", "10", "Pending", ""],
            ["2026-07-28", "C vs D", "C", "1.5", "12", "ConfirmedPlaced", ""],
            ["2026-07-28", "E vs F", "E", "2.0", "50", "Abandoned", "0"],
            ["2026-07-28", "G vs H", "G", "2.0", "10", "Win", "10"],
            ["2026-07-28", "I vs J", "I", "2.0", "8", "confirmed_placed", ""],
        ],
    )
    monkeypatch.setattr(settle_mod, "LOG", log)

    open_rows = settle_mod.load_open()
    results = {(r["Match"], r["Result"]) for r in open_rows}
    assert ("A vs B", "Pending") in results
    assert ("C vs D", "ConfirmedPlaced") in results
    assert ("I vs J", "confirmed_placed") in results
    assert len(open_rows) == 3
    # Abandoned and terminal must not appear
    assert all(
        settle_mod.norm_result_token(r.get("Result")) in settle_mod.OPEN_RESULTS
        for r in open_rows
    )

    # Legacy alias
    assert len(settle_mod.load_pending()) == 3


def test_find_open_matches_confirmed(settle_mod, tmp_path, monkeypatch):
    """Issue 6: Stage 0 match path finds ConfirmedPlaced from a results line."""
    log = tmp_path / "bet_log.csv"
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.0", "10", "ConfirmedPlaced", ""],
            ["2026-07-28", "X vs Y", "Over 2.5", "1.8", "12", "Pending", ""],
        ],
    )
    monkeypatch.setattr(settle_mod, "LOG", log)
    open_rows = settle_mod.load_open()
    item = {
        "date": "2026-07-28",
        "match": "Team A vs Team B",
        "selection": "Team A",
        "result": "win",
        "p_l_nok": "10",
    }
    row = settle_mod.find_open(open_rows, item)
    assert row is not None
    assert row["Result"] == "ConfirmedPlaced"
    assert row["Match"] == "Team A vs Team B"
