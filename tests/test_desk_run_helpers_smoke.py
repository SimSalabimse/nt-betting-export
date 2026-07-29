"""Desk-run helper smoke: results dirty, can_bet, window filter, learning edge gate.

No live NT network / research. Combines units used by Stage 0–1 orchestration.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

from nt_bridge.collector import filter_events_by_kickoff, parse_oslo_window
from nt_bridge.learning_tags import may_update_edges, parse_learn_token
from nt_bridge.results_dirty import results_needs_processing

CEST = timezone(timedelta(hours=2))
ROOT = Path(__file__).resolve().parents[1]


def test_results_needs_processing_freeform_sample(tmp_path: Path):
    dirty = tmp_path / "results.txt"
    dirty.write_text(
        "# RESULTS\n"
        "\n"
        "Fortaleza EC CE\n"
        "HUB\n"
        "Win\n"
        "19.50 nok payout\n",
        encoding="utf-8",
    )
    assert results_needs_processing(dirty) is True

    clean = tmp_path / "results_clean.txt"
    clean.write_text(
        "# archive cleared body\n"
        "# only comments\n"
        "\n",
        encoding="utf-8",
    )
    assert results_needs_processing(clean) is False


def test_assert_can_bet_fixture_risk(tmp_path, monkeypatch):
    from nt_bridge.commands import assert_can_bet as acb

    state = tmp_path / "data" / "state"
    state.mkdir(parents=True)
    risk_path = state / "risk.json"
    risk_path.write_text(
        json.dumps(
            {
                "can_bet": True,
                "remaining_risk_nok": 28.0,
                "daily_risk_cap_nok": 40,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(acb, "RISK_PATH", risk_path)
    assert acb.run() == 0

    risk_path.write_text(
        json.dumps(
            {
                "can_bet": False,
                "remaining_risk_nok": 0.0,
                "daily_risk_cap_nok": 40,
            }
        ),
        encoding="utf-8",
    )
    assert acb.run() == 1


def test_parse_oslo_window_and_filter():
    start, end = parse_oslo_window("14:00", "23:00", day="2026-07-29")
    assert start.hour == 14 and end.hour == 23
    assert start.tzinfo is not None

    events = [
        {"event": "early", "kickoff": "2026-07-29T13:00:00+02:00", "markets": []},
        {"event": "in", "kickoff": "2026-07-29T18:00:00+02:00", "markets": []},
        {"event": "late", "kickoff": "2026-07-29T23:30:00+02:00", "markets": []},
    ]
    out = filter_events_by_kickoff(events, start, end)
    names = [e["event"] for e in out]
    assert names == ["in"]


def test_learning_tags_may_update_edges_smoke():
    assert may_update_edges("process_miss") is True
    assert may_update_edges("mixed") is True
    assert may_update_edges("unforeseeable") is False
    assert may_update_edges("monitor") is False
    assert may_update_edges(None) is False
    assert may_update_edges(parse_learn_token("learn=process_miss; grade=B")) is True
    assert may_update_edges(parse_learn_token("learn=unforeseeable")) is False
