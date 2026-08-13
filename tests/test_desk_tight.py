"""Tight-clock + dual results sync."""

from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from nt_bridge.desk_tight import (
    TIGHT_MINUTES,
    is_dirty_results,
    is_tight,
    sync_dirty_results,
)

OSLO = ZoneInfo("Europe/Oslo")


def test_tight_when_ko_under_12_min():
    now = datetime(2026, 8, 13, 18, 50, tzinfo=OSLO)
    ko = now + timedelta(minutes=10)
    assert TIGHT_MINUTES == 12
    assert is_tight(now, ko) is True


def test_not_tight_when_ko_15_min():
    now = datetime(2026, 8, 13, 18, 45, tzinfo=OSLO)
    ko = now + timedelta(minutes=15)
    assert is_tight(now, ko) is False


def test_operator_tight_always():
    now = datetime(2026, 8, 13, 12, 0, tzinfo=OSLO)
    ko = now + timedelta(hours=6)
    assert is_tight(now, ko, operator_tight=True) is True


def test_comment_only_results_not_dirty(tmp_path: Path):
    p = tmp_path / "results.txt"
    p.write_text("# Freeform\n# archived.\n\n", encoding="utf-8")
    assert is_dirty_results(p) is False


def test_sync_dirty_root_to_tracker(tmp_path: Path):
    root_inbox = tmp_path / "inbox"
    tr_inbox = tmp_path / "nt-betting-tracker" / "inbox"
    root_inbox.mkdir(parents=True)
    tr_inbox.mkdir(parents=True)
    body = "# hdr\n\nG2\nO2.5\nWin\n"
    (root_inbox / "results.txt").write_text(body, encoding="utf-8")
    (tr_inbox / "results.txt").write_text("# clean\n", encoding="utf-8")
    src = sync_dirty_results(tmp_path)
    assert src is not None
    assert "G2" in (tr_inbox / "results.txt").read_text(encoding="utf-8")
