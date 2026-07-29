"""Unit tests for pure NT dump collector helpers (no network)."""
from nt_bridge.collector import frac_to_decimal, selection_odds, parse_markets, format_nt_dump


def test_frac_to_decimal():
    assert frac_to_decimal(1, 1) == 2.0
    assert frac_to_decimal(4, 5) == 1.8


def test_selection_odds_fields():
    assert selection_odds({"priceup": 4, "pricedown": 5}) == 1.8
    assert selection_odds({"currentpriceup": 1, "currentpricedown": 1}) == 2.0


def test_parse_markets():
    mk = parse_markets([{
        "name": "HUB",
        "selections": [
            {"name": "Home", "priceup": 4, "pricedown": 5},
            {"name": "Uavgjort", "priceup": 5, "pricedown": 2},
            {"name": "Away", "priceup": 3, "pricedown": 1},
        ],
    }])
    assert len(mk) == 1 and len(mk[0]["outcomes"]) == 3


def test_format_dump_has_sport_kickoff_event():
    events = [{
        "idfoevent": "1",
        "event": "Home - Away",
        "home": "Home",
        "away": "Away",
        "sport": "Football",
        "kickoff": "2026-07-28T18:00:00+02:00",
        "is_live": False,
        "markets": [{
            "market": "HUB",
            "outcomes": [
                {"outcome": "Home", "odds": 1.8},
                {"outcome": "Uavgjort", "odds": 3.5},
                {"outcome": "Away", "odds": 4.2},
            ],
        }],
    }]
    dump = format_nt_dump(events)
    assert "Sport: Football" in dump
    assert "Event: Home - Away" in dump
    assert "Kick-off:" in dump
    assert "HUB" in dump
    # Human form YYYY-MM-DD HH:MM when parsing ISO kickoff
    assert "Kick-off: 2026-07-28 18:00" in dump
