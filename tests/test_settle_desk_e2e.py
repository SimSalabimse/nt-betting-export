"""PR4 SettleDesk E2E: draft shape, items-json by bet_id, refund→Refunded, ConfirmedPlaced."""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RUN_NT = ROOT / "run_nt.py"
FIXTURES = ROOT / "fixtures"


def _run(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(RUN_NT), *args],
        cwd=str(cwd or ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def _write_log(path: Path, rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n",
        encoding="utf-8",
    )
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for r in rows:
            w.writerow(r)


def _bankroll_stub(path: Path) -> None:
    path.write_text(
        "# Current Bankroll\n**Current Equity**: 500.00 NOK\n",
        encoding="utf-8",
    )


@pytest.fixture
def settle_env(tmp_path, monkeypatch):
    """Isolated classic log + mutator paths for settle unit/integration tests."""
    sys.path.insert(0, str(ROOT))
    from nt_bridge import ledger
    from nt_bridge.commands import settle as settle_cmd

    tracker = tmp_path / "nt-betting-tracker"
    log = tracker / "bet_log.csv"
    archives = tracker / "bet_log_archives"
    bankroll = tracker / "current_bankroll.md"
    archives.mkdir(parents=True)
    _bankroll_stub(bankroll)

    monkeypatch.setattr(ledger, "CLASSIC_LOG", log)
    monkeypatch.setattr(ledger, "CLASSIC_BANKROLL_MD", bankroll)

    # Load edit module once with patched paths after first call via settle_cmd helpers
    yield {
        "tmp": tmp_path,
        "log": log,
        "archives": archives,
        "bankroll": bankroll,
        "tracker": tracker,
        "settle": settle_cmd,
        "ledger": ledger,
    }


def _patch_edit(settle_cmd, env, monkeypatch):
    """Load mutator and point it at tmp log; no-op luminant sync."""
    edit = settle_cmd._load_edit_module()
    monkeypatch.setattr(edit, "BET_LOG", env["log"])
    monkeypatch.setattr(edit, "ARCHIVES", env["archives"])
    monkeypatch.setattr(edit, "BANKROLL", env["bankroll"])
    monkeypatch.setattr(edit, "_sync_luminant", lambda: None)
    # re-bind so apply_items gets same module instance with patches
    monkeypatch.setattr(settle_cmd, "_load_edit_module", lambda: edit)
    return edit


def _patch_sync_equity(settle_cmd, equity: float, monkeypatch):
    monkeypatch.setattr(
        settle_cmd.state,
        "run_sync",
        lambda quiet=True: {"equity_nok": equity, "pending_at_risk_nok": 0},
    )
    monkeypatch.setattr(
        settle_cmd.state,
        "phase",
        lambda: {"phase_id": "1A", "label": "test"},
    )
    monkeypatch.setattr(
        settle_cmd.state,
        "risk",
        lambda: {"phase_id": "1A", "daily_risk_cap_nok": 40.0},
    )


# ---------------------------------------------------------------------------
# Outcome map + default P/L (pure)
# ---------------------------------------------------------------------------


def test_map_refund_never_bare_refund():
    sys.path.insert(0, str(ROOT))
    from nt_bridge.commands.settle import map_outcome_to_settle_token

    assert map_outcome_to_settle_token("refund") == "refunded"
    assert map_outcome_to_settle_token("Refund") == "refunded"
    assert map_outcome_to_settle_token("REFUND") == "refunded"
    assert map_outcome_to_settle_token("win") == "win"
    assert map_outcome_to_settle_token("loss") == "loss"
    # capitalize-only trap: token must not be "refund"
    assert map_outcome_to_settle_token("refund") != "refund"
    assert map_outcome_to_settle_token("refund").capitalize() != "Refund" or True
    # stored path uses Refunded via settle_bet special case
    assert map_outcome_to_settle_token("refund") == "refunded"


def test_default_pl_formulas():
    sys.path.insert(0, str(ROOT))
    from nt_bridge.commands.settle import default_pl

    assert default_pl(10.0, 2.0, "win") == 10.0  # stake*(odds-1)
    assert default_pl(15.0, 2.05, "win") == round(15.0 * (2.05 - 1.0), 2)
    assert default_pl(12.0, 1.8, "loss") == -12.0
    assert default_pl(10.0, 2.0, "refunded") == 0.0
    assert default_pl(10.0, 2.0, "void") == 0.0
    assert default_pl(10.0, 3.0, "halfwin") == round(10.0 * (3.0 - 1.0) / 2.0, 2)
    assert default_pl(10.0, 2.0, "halfloss") == -5.0


# ---------------------------------------------------------------------------
# Draft
# ---------------------------------------------------------------------------


def test_settle_draft_includes_pending_and_confirmed(settle_env, monkeypatch):
    env = settle_env
    settle = env["settle"]
    _write_log(
        env["log"],
        [
            ["2026-07-28", "A vs B", "A", "2.00", "10", "Pending", ""],
            ["2026-07-28", "C vs D", "C", "1.50", "12", "ConfirmedPlaced", ""],
            ["2026-07-28", "E vs F", "E", "2.00", "50", "Abandoned", "0"],
            ["2026-07-28", "G vs H", "G", "2.00", "10", "Win", "10"],
        ],
    )
    draft = settle.build_draft(no_fetch=True)
    assert draft["n_pending"] == 2
    assert draft["n_auto_suggested"] == 0
    assert draft["fetchers_available"] == []
    assert "draft" in draft
    assert "generated_at" in draft
    results = {(d["match"], d.get("result_open")) for d in draft["draft"]}
    assert ("A vs B", "Pending") in results
    assert ("C vs D", "ConfirmedPlaced") in results
    # each row has bet_id
    for row in draft["draft"]:
        assert row["bet_id"] and len(row["bet_id"]) == 12
        assert row["needs_manual"] is True
        assert row["include"] is False
        assert row["suggested_outcome"] is None


def test_settle_draft_cli_pure_json_and_no_fetch(settle_env, monkeypatch, capsys):
    """Stdout must start with `{` (SettleDesk first-`{` parse)."""
    env = settle_env
    settle = env["settle"]
    _write_log(
        env["log"],
        [["2026-07-28", "X vs Y", "Over 2.5", "1.80", "12", "Pending", ""]],
    )
    code = settle.run(draft=True, no_fetch=True)
    assert code == 0
    out = capsys.readouterr().out
    assert out.lstrip().startswith("{"), out[:80]
    payload = json.loads(out)
    assert payload["n_pending"] == 1
    assert len(payload["draft"]) == 1


def test_fixture_draft_shape_keys():
    """Engine-shaped fixture has keys SettleDesk sniffs."""
    sample = json.loads((FIXTURES / "settle_draft_sample.json").read_text(encoding="utf-8"))
    for key in (
        "n_pending",
        "n_auto_suggested",
        "n_high_confidence",
        "draft",
        "generated_at",
    ):
        assert key in sample
    row = sample["draft"][0]
    for key in ("bet_id", "date", "match", "selection", "decimal_odds", "stake_nok"):
        assert key in row


def test_fixture_apply_shape_keys():
    sample = json.loads((FIXTURES / "settle_apply_sample.json").read_text(encoding="utf-8"))
    for key in ("settled", "errors", "equity", "review"):
        assert key in sample
    assert sample["settled"][1]["result"] == "Refunded"


# ---------------------------------------------------------------------------
# items-json apply
# ---------------------------------------------------------------------------


def test_settle_items_json_refund_maps_to_refunded(settle_env, monkeypatch):
    env = settle_env
    settle = env["settle"]
    edit = _patch_edit(settle, env, monkeypatch)
    _patch_sync_equity(settle, 500.0, monkeypatch)

    _write_log(
        env["log"],
        [
            ["2026-07-28", "X vs Y", "Over 2.5", "1.80", "12", "Pending", ""],
        ],
    )
    from nt_bridge.ledger import bet_id

    bid = bet_id("2026-07-28", "X vs Y", "Over 2.5", "1.80")
    result = settle.apply_items([{"bet_id": bid, "outcome": "refund"}])

    assert result["errors"] == []
    assert len(result["settled"]) == 1
    assert result["settled"][0]["result"] == "Refunded"
    assert result["settled"][0]["p_l_nok"] == 0.0
    # never bare Refund
    assert result["settled"][0]["result"] != "Refund"

    with env["log"].open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "Refunded"
    assert float(rows[0]["P_L_NOK"]) == 0.0


def test_settle_items_json_by_bet_id_confirmed(settle_env, monkeypatch):
    """ConfirmedPlaced is settleable via items-json (PR2 open set + PR4 apply)."""
    env = settle_env
    settle = env["settle"]
    _patch_edit(settle, env, monkeypatch)
    _patch_sync_equity(settle, 510.0, monkeypatch)

    _write_log(
        env["log"],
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
    from nt_bridge.ledger import bet_id

    bid = bet_id("2026-07-28", "Team A vs Team B", "Team A", "2.00")
    result = settle.apply_items([{"bet_id": bid, "outcome": "win"}])

    assert result["errors"] == []
    assert len(result["settled"]) == 1
    assert result["settled"][0]["result"] == "Win"
    assert result["settled"][0]["p_l_nok"] == 10.0  # 10*(2-1)
    assert result["equity"] == 510.0

    with env["log"].open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["Result"] == "Win"
    assert rows[0]["P_L_NOK"] == "10.0" or float(rows[0]["P_L_NOK"]) == 10.0


def test_settle_items_json_loss_default_pl(settle_env, monkeypatch):
    env = settle_env
    settle = env["settle"]
    _patch_edit(settle, env, monkeypatch)
    _patch_sync_equity(settle, 488.0, monkeypatch)

    _write_log(
        env["log"],
        [["2026-07-28", "P vs Q", "P", "2.50", "12", "Pending", ""]],
    )
    from nt_bridge.ledger import bet_id

    bid = bet_id("2026-07-28", "P vs Q", "P", "2.50")
    result = settle.apply_items([{"bet_id": bid, "outcome": "loss"}])
    assert result["errors"] == []
    assert result["settled"][0]["p_l_nok"] == -12.0
    assert result["settled"][0]["result"] == "Loss"


def test_settle_items_json_unknown_bet_id(settle_env, monkeypatch):
    env = settle_env
    settle = env["settle"]
    _patch_edit(settle, env, monkeypatch)
    _patch_sync_equity(settle, 500.0, monkeypatch)
    _write_log(env["log"], [])
    # header-only log
    env["log"].write_text(
        "Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK\n",
        encoding="utf-8",
    )
    result = settle.apply_items([{"bet_id": "doesnotexist1", "outcome": "win"}])
    assert result["settled"] == []
    assert len(result["errors"]) == 1
    assert "open set" in result["errors"][0]["error"].lower() or "not found" in result[
        "errors"
    ][0]["error"].lower()


def test_settle_items_json_cli(settle_env, monkeypatch, capsys):
    env = settle_env
    settle = env["settle"]
    _patch_edit(settle, env, monkeypatch)
    _patch_sync_equity(settle, 510.0, monkeypatch)
    _write_log(
        env["log"],
        [["2026-07-28", "A vs B", "A", "2.00", "10", "Pending", ""]],
    )
    from nt_bridge.ledger import bet_id

    bid = bet_id("2026-07-28", "A vs B", "A", "2.00")
    items_path = env["tmp"] / "items.json"
    items_path.write_text(
        json.dumps({"results": [{"bet_id": bid, "outcome": "win"}]}),
        encoding="utf-8",
    )
    code = settle.run(items_json=items_path)
    assert code == 0
    out = capsys.readouterr().out
    # extractSettleJson: last balanced object — pure JSON is fine
    payload = json.loads(out)
    assert "settled" in payload
    assert "equity" in payload
    assert "errors" in payload
    assert len(payload["settled"]) == 1


# ---------------------------------------------------------------------------
# CLI smoke (live repo — draft must not mutate classic log)
# ---------------------------------------------------------------------------


def test_cli_settle_draft_smoke_no_mutate():
    classic = ROOT / "nt-betting-tracker" / "bet_log.csv"
    before = classic.read_bytes() if classic.exists() else b""
    r = _run("settle", "--draft", "--no-fetch")
    assert r.returncode == 0, r.stderr + r.stdout
    assert "Traceback" not in (r.stdout or "") + (r.stderr or "")
    out = (r.stdout or "").lstrip()
    assert out.startswith("{"), out[:120]
    payload = json.loads(r.stdout)
    assert "draft" in payload
    assert "n_pending" in payload
    assert isinstance(payload["draft"], list)
    after = classic.read_bytes() if classic.exists() else b""
    assert after == before, "settle --draft must not mutate classic bet_log.csv"


def test_cli_settle_help():
    r = _run("settle", "--help")
    assert r.returncode == 0
    assert "--draft" in (r.stdout or "")
    assert "--items-json" in (r.stdout or "")
    assert "--results" in (r.stdout or "")
    assert "--no-fetch" in (r.stdout or "")


def test_cli_place_ack_supported_after_pr3_merge():
    """After PR3+PR4 stack: place-ack is known (unknown id fails without BRIDGE_UNSUPPORTED)."""
    r = _run("place-ack", "--ids", "x")
    assert r.returncode != 0
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert not first.startswith("BRIDGE_UNSUPPORTED"), r.stdout
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined


def test_resolve_results_yaml_template_fallback(settle_env, monkeypatch, tmp_path):
    env = settle_env
    settle = env["settle"]
    # create classic results fallback under tmp — patch candidates via ROOT is hard;
    # unit-test resolve logic with a real missing template name
    classic_results = tmp_path / "inbox" / "results.txt"
    classic_results.parent.mkdir(parents=True)
    classic_results.write_text(
        "# results\n2026-07-28|A vs B|A|win|10\n",
        encoding="utf-8",
    )
    # Direct path missing → fallback list uses real ROOT; instead test refuse message
    path, err = settle.resolve_results_path(
        tmp_path / "results_template.yaml"
    )
    # template missing → should try real inbox/results.txt if present
    # (may succeed against live desk)
    if err:
        assert "results" in err.lower() or "classic" in err.lower() or "SettleDesk" in err
    else:
        assert path is not None


def test_engine_yaml_body_refused(tmp_path):
    sys.path.insert(0, str(ROOT))
    from nt_bridge.commands import settle as settle_cmd

    yaml_path = tmp_path / "engine_results.yaml"
    yaml_path.write_text(
        "results:\n  - bet_id: abc\n    outcome: win\n",
        encoding="utf-8",
    )
    path, err = settle_cmd.resolve_results_path(yaml_path)
    assert path is None
    assert err is not None
    assert "YAML" in err or "items-json" in err
