"""K12: rebuild structured odds when raw inbox dumps are newer than outputs."""
from __future__ import annotations

import time
from pathlib import Path

import nt_bridge.state as state


def _patch_odds_root(monkeypatch, root: Path) -> None:
    """Point ROOT/DATA (and derived candidates) at a tmp tree."""
    monkeypatch.setattr(state, "ROOT", root)
    monkeypatch.setattr(state, "DATA", root / "data")
    # INBOX_ODDS_CANDIDATES is a load-time list; keep it consistent for importers
    monkeypatch.setattr(
        state,
        "INBOX_ODDS_CANDIDATES",
        [
            root / "nt-betting-tracker" / "inbox" / "odds",
            root / "inbox" / "odds",
            root / "inbox",
        ],
    )


def test_odds_needs_rebuild_when_raw_newer(tmp_path, monkeypatch):
    root = tmp_path
    odds_dir = root / "nt-betting-tracker" / "inbox" / "odds"
    odds_dir.mkdir(parents=True)
    data_odds = root / "data" / "odds"
    data_odds.mkdir(parents=True)
    structured = data_odds / "latest.json"
    structured.write_text("{}", encoding="utf-8")
    time.sleep(0.05)
    raw = odds_dir / "current_odds_test.txt"
    raw.write_text("HUB\nA\n2.0\nUavgjort\n3.0\nB\n4.0\n", encoding="utf-8")

    _patch_odds_root(monkeypatch, root)
    assert state.odds_needs_rebuild() is True


def test_odds_needs_rebuild_false_when_structured_newer(tmp_path, monkeypatch):
    root = tmp_path
    odds_dir = root / "nt-betting-tracker" / "inbox" / "odds"
    odds_dir.mkdir(parents=True)
    data_odds = root / "data" / "odds"
    data_odds.mkdir(parents=True)
    raw = odds_dir / "current_odds_test.txt"
    raw.write_text("HUB\nA\n2.0\n", encoding="utf-8")
    time.sleep(0.05)
    structured = data_odds / "latest.json"
    structured.write_text("[]", encoding="utf-8")
    art = root / "artifacts"
    art.mkdir(parents=True)
    (art / "odds_structured.json").write_text("[]", encoding="utf-8")

    _patch_odds_root(monkeypatch, root)
    assert state.odds_needs_rebuild() is False


def test_odds_needs_rebuild_true_when_structured_missing(tmp_path, monkeypatch):
    root = tmp_path
    odds_dir = root / "nt-betting-tracker" / "inbox" / "odds"
    odds_dir.mkdir(parents=True)
    (root / "data" / "odds").mkdir(parents=True)
    raw = odds_dir / "current_odds_test.txt"
    raw.write_text("HUB\nA\n2.0\n", encoding="utf-8")

    _patch_odds_root(monkeypatch, root)
    assert state.odds_needs_rebuild() is True


def test_odds_needs_rebuild_false_when_no_raw(tmp_path, monkeypatch):
    root = tmp_path
    odds_dir = root / "nt-betting-tracker" / "inbox" / "odds"
    odds_dir.mkdir(parents=True)
    data_odds = root / "data" / "odds"
    data_odds.mkdir(parents=True)
    (data_odds / "latest.json").write_text("[]", encoding="utf-8")

    _patch_odds_root(monkeypatch, root)
    assert state.odds_needs_rebuild() is False


def test_inbox_odds_candidates_follow_root(tmp_path, monkeypatch):
    root = tmp_path
    monkeypatch.setattr(state, "ROOT", root)
    cands = state.inbox_odds_candidates()
    assert cands[0] == root / "nt-betting-tracker" / "inbox" / "odds"
    assert cands[1] == root / "inbox" / "odds"
