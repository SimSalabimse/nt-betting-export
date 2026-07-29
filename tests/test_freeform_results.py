"""Freeform results.txt blocks + match_date Kick-off resolution."""

from __future__ import annotations

import csv
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SETTLE_PATH = ROOT / "nt-betting-tracker" / "scripts" / "settle_from_results.py"
MATCH_DATE_PATH = ROOT / "nt-betting-tracker" / "scripts" / "match_date.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def settle_mod():
    return _load("settle_from_results_freeform", SETTLE_PATH)


@pytest.fixture
def match_date_mod():
    return _load("match_date_mod", MATCH_DATE_PATH)


def test_parse_freeform_blocks_payout_and_loss(settle_mod):
    raw = """
# comment

Fortaleza EC CE
HUB
Win
19.50 nok payout

San Diego Padres
-1.5
loss

Higgins
Winner
Win
14.70 nok payout
""".splitlines()
    items = settle_mod.parse_freeform_blocks(raw)
    assert len(items) == 3
    assert items[0]["match"] == "Fortaleza EC CE"
    assert items[0]["result"] == "Win"
    assert "19.50" in items[0]["p_l_nok"]
    assert items[1]["result"] == "Loss"
    assert items[2]["result"] == "Win"


def test_find_open_freeform_fuzzy(settle_mod, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    log.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n"
        "2026-07-29,Fortaleza EC CE vs Botafogo FC SP,HUB: Fortaleza EC CE,1.95,10,Pending,\n"
        "2026-07-29,San Diego Padres vs Colorado Rockies,"
        "Handikap 2-veis -1.5 (inkludert ekstra innings): San Diego Padres,1.85,10,Pending,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(settle_mod, "LOG", log)
    open_rows = settle_mod.load_open()
    item = {
        "date": "",
        "match": "Fortaleza EC CE",
        "selection": "HUB",
        "result": "Win",
        "p_l_nok": "19.50 nok payout",
        "format": "freeform",
    }
    row = settle_mod.find_open(open_rows, item)
    assert row is not None
    assert "Fortaleza" in row["Match"]
    pl = settle_mod.resolve_pl(item, row)
    assert float(pl) == pytest.approx(9.5)


def test_parse_results_file_mix_structured_and_freeform(settle_mod):
    raw = """
# header
2026-07-29 | A vs B | HUB: A | Win | 10

C vs D
Winner
loss
""".splitlines()
    items = settle_mod.parse_results_file(raw)
    assert any(i.get("format") == "structured" for i in items)
    assert any(i.get("format") == "freeform" for i in items)


def test_match_date_from_odds_text(match_date_mod, tmp_path):
    odds = tmp_path / "current_odds_test.txt"
    odds.write_text(
        "Kick-off: 2026-07-28 19:00\n"
        "Event: KF Dukagjini - Lugano\n"
        "Competition: UECL\n",
        encoding="utf-8",
    )
    idx = match_date_mod.build_event_kickoff_index([odds])
    day = match_date_mod.resolve_match_date(
        "KF Dukagjini vs Lugano", fallback="2099-01-01", index=idx
    )
    assert day == "2026-07-28"
