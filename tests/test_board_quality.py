"""Board quality gate unit tests."""
from __future__ import annotations

from nt_bridge.board_quality import assess_board, market_family


def test_market_family_hub():
    assert market_family("HUB") == "HUB"
    assert market_family("Totalt antall mål - Over/Under 2.5") == "TOTALS"
    assert market_family("Begge lag scorer") == "BTTS"
    assert market_family("Vinner") == "ML"
    assert market_family("Handikap 2-veis -1.5") == "HC"
    assert market_family("Totalt antall games 21.5") == "GAMES"


def test_hub_shortlist_rejected_when_board_has_diversify():
    events = [
        {
            "sport": "Football",
            "markets": [
                {"market": "HUB", "outcomes": []},
                {"market": "Begge lag scorer", "outcomes": []},
            ],
        },
        {
            "sport": "Tennis",
            "markets": [
                {"market": "Vinner", "outcomes": []},
                {"market": "Totalt antall games 21.5", "outcomes": []},
            ],
        },
    ]
    shortlist = [{"cat": "HUB"} for _ in range(9)] + [{"cat": "BTTS"}]
    r = assess_board(events, shortlist)
    assert r["ok"] is False
    assert r["action"] == "rebuild_shortlist"
    assert r["shortlist_hub_fraction"] == 0.9


def test_diversified_shortlist_passes():
    events = [
        {"sport": "Football", "markets": [{"market": "HUB"}]},
        {"sport": "Tennis", "markets": [{"market": "Vinner"}]},
    ]
    shortlist = [
        {"cat": "HUB"},
        {"cat": "ML"},
        {"cat": "GamesTotal"},
        {"cat": "Runline"},
    ]
    r = assess_board(events, shortlist)
    assert r["ok"] is True
    assert r["action"] == "pass"


def test_empty_board_stops():
    r = assess_board([])
    assert r["ok"] is False
    assert r["action"] == "stop"
