"""PR3: place-ack Pending→ConfirmedPlaced; settle still works; abandon frees open risk."""
from __future__ import annotations

import csv
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RUN_NT = ROOT / "run_nt.py"
EDIT_PATH = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def edit():
    return _load("safe_bet_log_edit_pr3", EDIT_PATH)


def _write_log(path: Path, rows: list[list[str]]) -> None:
    path.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n",
        encoding="utf-8",
    )
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for r in rows:
            w.writerow(r)


def _patch_edit(edit, tmp_path, monkeypatch):
    log = tmp_path / "bet_log.csv"
    archives = tmp_path / "archives"
    bankroll = tmp_path / "current_bankroll.md"
    archives.mkdir()
    monkeypatch.setattr(edit, "BET_LOG", log)
    monkeypatch.setattr(edit, "ARCHIVES", archives)
    monkeypatch.setattr(edit, "BANKROLL", bankroll)
    monkeypatch.setattr(edit, "_sync_luminant", lambda: None)
    return log


def test_place_ack_pending_to_confirmed(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.00", "10", "Pending", ""],
        ],
    )
    before = edit.compute_bankroll_figures()
    assert before["pending_risk"] == 10.0
    assert before["equity"] == 500.0

    out = edit.place_ack("2026-07-28", "Team A vs Team B", "Team A")
    assert out["ok"] is True
    assert out.get("already") is False

    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "ConfirmedPlaced"
    assert rows[0]["Decimal_Odds"] == "2.00"
    assert rows[0]["Stake_NOK"] == "10"
    assert (rows[0].get("P_L_NOK") or "") == ""

    after = edit.compute_bankroll_figures()
    # Still open risk; equity unchanged
    assert after["pending_risk"] == 10.0
    assert after["equity"] == 500.0
    assert after["pending_count"] == 1


def test_place_ack_then_settle_confirmed(edit, tmp_path, monkeypatch):
    """place-ack → ConfirmedPlaced → settle_bet still works (PR2 open set)."""
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.00", "10", "Pending", ""],
        ],
    )
    edit.place_ack("2026-07-28", "Team A vs Team B", "Team A")
    edit.settle_bet("2026-07-28", "Team A vs Team B", "Team A", "win", "10")

    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "Win"
    assert rows[0]["P_L_NOK"] == "10"

    figs = edit.compute_bankroll_figures()
    assert figs["pending_risk"] == 0.0
    assert figs["realized_pl"] == 10.0
    assert figs["equity"] == 510.0


def test_place_ack_already_confirmed_noop(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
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
    out = edit.place_ack("2026-07-28", "Team A vs Team B", "Team A")
    assert out["ok"] is True
    assert out.get("already") is True
    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "ConfirmedPlaced"
    assert rows[0]["Decimal_Odds"] == "2.00"
    assert rows[0]["Stake_NOK"] == "10"


def test_abandon_frees_open_risk(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "A vs B", "A", "2.0", "10", "Pending", ""],
            ["2026-07-28", "C vs D", "C", "1.5", "12", "ConfirmedPlaced", ""],
            ["2026-07-28", "G vs H", "G", "2.0", "10", "Win", "10"],
        ],
    )
    before = edit.compute_bankroll_figures()
    assert before["pending_risk"] == 22.0  # 10 + 12
    assert before["equity"] == 510.0  # 500 + 10

    edit.abandon("2026-07-28", "A vs B", "A", reason="not_placed")
    mid = edit.compute_bankroll_figures()
    assert mid["pending_risk"] == 12.0
    assert mid["equity"] == 510.0  # equity unchanged (abandon not realized)

    edit.abandon("2026-07-28", "C vs D", "C", reason="missed_prematch")
    after = edit.compute_bankroll_figures()
    assert after["pending_risk"] == 0.0
    assert after["equity"] == 510.0
    assert after["liquid"] == 510.0

    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_match = {r["Match"]: r for r in rows}
    assert by_match["A vs B"]["Result"] == "Abandoned"
    assert by_match["A vs B"]["P_L_NOK"] == "0"
    assert by_match["C vs D"]["Result"] == "Abandoned"
    assert by_match["C vs D"]["P_L_NOK"] == "0"
    assert by_match["G vs H"]["Result"] == "Win"


def test_abandon_rejects_terminal(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [["2026-07-28", "G vs H", "G", "2.0", "10", "Win", "10"]],
    )
    with pytest.raises(ValueError, match="open bet"):
        edit.abandon("2026-07-28", "G vs H", "G")


def test_resolve_bet_ids_from_classic_and_luminant():
    sys.path.insert(0, str(ROOT))
    from nt_bridge.ledger import bet_id, resolve_bet_ids

    classic = [
        {
            "Date": "2026-07-28",
            "Match": "Team A vs Team B",
            "Selection": "Team A",
            "Decimal_Odds": "2.00",
            "Stake_NOK": "10",
            "Result": "Pending",
            "P_L_NOK": "",
        }
    ]
    bid = bet_id("2026-07-28", "Team A vs Team B", "Team A", "2.00")
    luminant = [
        {
            "bet_id": bid,
            "date": "2026-07-28",
            "match": "Team A vs Team B",
            "selection": "Team A",
            "decimal_odds": "2.00",
            "stake_nok": "10",
            "result": "Pending",
        }
    ]
    resolved, missing, desync = resolve_bet_ids(
        [bid], classic_rows=classic, luminant_rows=luminant
    )
    assert missing == []
    assert desync == []
    assert len(resolved) == 1
    assert resolved[0]["bet_id"] == bid
    assert resolved[0]["match"] == "Team A vs Team B"

    # Unknown id
    resolved2, missing2, desync2 = resolve_bet_ids(
        ["deadbeefcafe"], classic_rows=classic, luminant_rows=luminant
    )
    assert resolved2 == []
    assert missing2 == ["deadbeefcafe"]
    assert desync2 == []

    # Desync: luminant only
    fake_id = "abcdef123456"
    luminant_only = [
        {
            "bet_id": fake_id,
            "date": "2026-07-28",
            "match": "Ghost vs Match",
            "selection": "Ghost",
            "decimal_odds": "3.00",
            "result": "Pending",
        }
    ]
    resolved3, missing3, desync3 = resolve_bet_ids(
        [fake_id], classic_rows=classic, luminant_rows=luminant_only
    )
    assert resolved3 == []
    assert missing3 == []
    assert desync3 == [fake_id]


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(RUN_NT), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def test_place_ack_odds_stake_same_pending_row(edit, tmp_path, monkeypatch):
    """Optional --odds/--stake rewrite cols 3/4 on the same Pending row, then Result."""
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.00", "10", "Pending", ""],
            ["2026-07-28", "Other vs Side", "Other", "3.00", "12", "Pending", ""],
        ],
    )
    pre = edit.get_row_count()
    out = edit.place_ack(
        "2026-07-28", "Team A vs Team B", "Team A", odds=1.35, stake=20
    )
    assert out["ok"] is True
    assert out.get("already") is False
    assert edit.get_row_count() == pre

    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2
    assert rows[0]["Decimal_Odds"] == "1.35"
    assert rows[0]["Stake_NOK"] == "20"
    assert rows[0]["Result"] == "ConfirmedPlaced"
    assert (rows[0].get("P_L_NOK") or "") == ""
    assert rows[1]["Decimal_Odds"] == "3.00"
    assert rows[1]["Stake_NOK"] == "12"
    assert rows[1]["Result"] == "Pending"

    after = edit.compute_bankroll_figures()
    assert after["pending_risk"] == 32.0  # 20 + 12
    assert after["pending_count"] == 2


def test_place_ack_refuse_non_pending_does_not_overwrite(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "W vs L", "W", "2.00", "10", "Win", "10"],
            ["2026-07-28", "X vs Y", "X", "1.80", "11", "Loss", "-11"],
        ],
    )
    before = log.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="Pending"):
        edit.place_ack("2026-07-28", "W vs L", "W", odds=1.35, stake=20)
    with pytest.raises(ValueError, match="Pending"):
        edit.place_ack("2026-07-28", "X vs Y", "X", odds=1.35, stake=20)
    assert log.read_text(encoding="utf-8") == before


def test_place_ack_stake_below_min_refused(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.00", "10", "Pending", ""],
        ],
    )
    before = log.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="10"):
        edit.place_ack("2026-07-28", "Team A vs Team B", "Team A", stake=9)
    assert log.read_text(encoding="utf-8") == before
    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "Pending"
    assert rows[0]["Decimal_Odds"] == "2.00"
    assert rows[0]["Stake_NOK"] == "10"


@pytest.mark.parametrize(
    "odds,stake",
    [
        (float("nan"), None),
        (float("inf"), None),
        (float("-inf"), None),
        (1.0, None),
        (None, float("nan")),
        (None, float("inf")),
        (None, float("-inf")),
        (1.35, float("nan")),
        (float("nan"), 20),
    ],
)
def test_place_ack_refuses_nonfinite_or_low_overrides(
    edit, tmp_path, monkeypatch, odds, stake
):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.00", "10", "Pending", ""],
        ],
    )
    before = log.read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="finite"):
        edit.place_ack(
            "2026-07-28", "Team A vs Team B", "Team A", odds=odds, stake=stake
        )
    assert log.read_text(encoding="utf-8") == before
    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "Pending"
    assert rows[0]["Decimal_Odds"] == "2.00"
    assert rows[0]["Stake_NOK"] == "10"


def test_place_ack_odds_min_accepted(edit, tmp_path, monkeypatch):
    log = _patch_edit(edit, tmp_path, monkeypatch)
    _write_log(
        log,
        [
            ["2026-07-28", "Team A vs Team B", "Team A", "2.00", "10", "Pending", ""],
        ],
    )
    out = edit.place_ack(
        "2026-07-28", "Team A vs Team B", "Team A", odds=1.01, stake=10
    )
    assert out["ok"] is True
    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Decimal_Odds"] == "1.01"
    assert rows[0]["Stake_NOK"] == "10"
    assert rows[0]["Result"] == "ConfirmedPlaced"


def test_place_ack_already_confirmed_does_not_rewrite_odds_stake(
    edit, tmp_path, monkeypatch
):
    log = _patch_edit(edit, tmp_path, monkeypatch)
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
    pre = edit.get_row_count()
    out = edit.place_ack(
        "2026-07-28", "Team A vs Team B", "Team A", odds=1.35, stake=20
    )
    assert out["ok"] is True
    assert out.get("already") is True
    assert edit.get_row_count() == pre
    with log.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "ConfirmedPlaced"
    assert rows[0]["Decimal_Odds"] == "2.00"
    assert rows[0]["Stake_NOK"] == "10"


def test_cli_place_ack_help_lists_odds_and_stake():
    r = _run_cli("place-ack", "--help")
    assert r.returncode == 0, r.stderr + r.stdout
    out = r.stdout or ""
    assert "--odds" in out
    assert "--stake" in out


def test_cli_place_ack_accepts_odds_stake_flags():
    r = _run_cli(
        "place-ack", "--ids", "deadbeef0000", "--odds", "1.35", "--stake", "20"
    )
    assert r.returncode == 1
    combined = ((r.stdout or "") + (r.stderr or "")).lower()
    assert "unrecognized arguments" not in combined
    assert "traceback" not in combined
    payload = json.loads(r.stdout)
    assert payload.get("action") == "place-ack"
    assert payload.get("ok") is False


def test_cli_place_ack_overrides_require_single_id():
    r = _run_cli(
        "place-ack",
        "--ids",
        "deadbeef0000,deadbeef0001",
        "--odds",
        "1.35",
        "--stake",
        "20",
    )
    assert r.returncode == 1, r.stdout + r.stderr
    assert "Traceback" not in ((r.stdout or "") + (r.stderr or ""))
    payload = json.loads(r.stdout)
    assert payload.get("ok") is False
    assert payload.get("n") == 0
    assert payload.get("updated") == []
    err = " ".join(payload.get("errors") or [])
    assert "exactly one" in err
    assert "unknown bet_id" not in err


def test_cli_place_ack_multi_id_without_overrides_still_result_only():
    r = _run_cli("place-ack", "--ids", "deadbeef0000,deadbeef0001")
    assert r.returncode == 1
    payload = json.loads(r.stdout)
    err = " ".join(payload.get("errors") or [])
    assert "exactly one" not in err
    assert "unknown bet_id" in err


def test_cli_place_ack_unknown_id_no_traceback():
    r = _run_cli("place-ack", "--ids", "deadbeef0000")
    assert r.returncode == 1, r.stdout + r.stderr
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined
    payload = json.loads(r.stdout)
    assert payload.get("action") == "place-ack"
    assert payload.get("ok") is False
    assert payload.get("errors")


def test_cli_place_ack_underscore_alias():
    """place_ack alias is accepted (not BRIDGE_UNSUPPORTED)."""
    r = _run_cli("place_ack", "--ids", "deadbeef0000")
    assert r.returncode == 1
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert not first.startswith("BRIDGE_UNSUPPORTED"), r.stdout
    payload = json.loads(r.stdout)
    assert payload.get("action") == "place-ack"


def test_cli_abandon_unknown_id():
    r = _run_cli("abandon", "--ids", "deadbeef0000", "--reason", "test")
    assert r.returncode == 1
    assert "Traceback" not in ((r.stdout or "") + (r.stderr or ""))
    payload = json.loads(r.stdout)
    assert payload.get("action") == "abandon"
    assert payload.get("ok") is False
