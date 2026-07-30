"""append_pending refuses duplicate open seats (Phase F enforcement)."""
from __future__ import annotations

import csv
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
EDIT_PATH = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"


def _load_edit():
    spec = importlib.util.spec_from_file_location("safe_bet_log_edit_dup", EDIT_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def tmp_log(tmp_path, monkeypatch):
    edit = _load_edit()
    log = tmp_path / "bet_log.csv"
    arch = tmp_path / "archives"
    arch.mkdir()
    bank = tmp_path / "current_bankroll.md"
    log.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK,Notes\n",
        encoding="utf-8",
    )
    bank.write_text("# bankroll\n", encoding="utf-8")
    monkeypatch.setattr(edit, "BET_LOG", log)
    monkeypatch.setattr(edit, "ARCHIVES", arch)
    monkeypatch.setattr(edit, "BANKROLL", bank)
    monkeypatch.setattr(edit, "_sync_luminant", lambda: None)
    monkeypatch.setattr(
        edit,
        "_resolve_append_date",
        lambda date, match: (date or "2026-07-30").strip(),
    )
    return edit, log


def test_second_append_same_open_refused(tmp_log):
    edit, log = tmp_log
    edit.append_pending(
        "2026-07-30",
        "Home vs Away",
        "HUB: Home",
        "1.50",
        "10",
        "sources=https://example.com",
        apply_learning_mults_flag=False,
    )
    with pytest.raises(ValueError, match="DUPLICATE_OPEN_REFUSED"):
        edit.append_pending(
            "2026-07-30",
            "Home vs Away",
            "HUB: Home",
            "1.50",
            "10",
            "sources=https://example.com",
            apply_learning_mults_flag=False,
        )
    # only one data row
    rows = list(csv.reader(log.open(encoding="utf-8")))
    assert len(rows) == 2  # header + 1


def test_abandoned_does_not_block_relog(tmp_log):
    edit, log = tmp_log
    edit.append_pending(
        "2026-07-30",
        "A vs B",
        "HUB: A",
        "1.60",
        "10",
        "sources=https://a.example",
        apply_learning_mults_flag=False,
    )
    # mark abandoned manually
    rows = list(csv.reader(log.open(encoding="utf-8")))
    rows[1][5] = "Abandoned"
    rows[1][6] = "0"
    with log.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    # re-log allowed
    edit.append_pending(
        "2026-07-30",
        "A vs B",
        "HUB: A",
        "1.60",
        "10",
        "sources=https://a.example",
        apply_learning_mults_flag=False,
    )
    data = [r for r in csv.reader(log.open(encoding="utf-8"))][1:]
    assert len(data) == 2
    assert data[-1][5] == "Pending"


def test_append_pending_applies_resolve_mults_from_learning(tmp_log):
    """Auto-log always resolves stake from learning.json sport×market tree."""
    edit, log = tmp_log
    learning = {
        "version": 2,
        "sports": {
            "football": {
                "n": 14,
                "stake_mult": 1.10,
                "ev_boost": 0.02,
                "markets": {
                    "Match result (HUB)": {
                        "n": 11,
                        "stake_mult": 1.05,
                        "ev_boost": 0.01,
                        "status": "stable",
                    }
                },
            }
        },
        "bands": {
            "1.5-1.8": {"n": 12, "stake_mult": 1.05, "ev_boost": 0.01},
        },
    }
    edit.append_pending(
        "2026-07-30",
        "Home vs Away",
        "HUB: Home",
        "1.60",
        "10",
        "sources=https://example.com/a",
        learning=learning,
        sport="football",
    )
    rows = list(csv.reader(log.open(encoding="utf-8")))
    assert len(rows) == 2
    stake = rows[1][4]
    notes = rows[1][7] if len(rows[1]) > 7 else ""
    assert "learn_stake=" in notes
    assert "learn_mult_sport=" in notes
    assert "learn_market_key=" in notes
    assert "sources=https://example.com/a" in notes
    # Mults > 1 → stake in 10–12 band, typically 11
    assert float(stake) >= 10
    assert float(stake) <= 12
    assert float(stake) > 10  # football unlocked should scale above unit
