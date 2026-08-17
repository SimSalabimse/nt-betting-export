"""Sport-split H2H audit: unique n, never-cleared, tennis reverse collapse."""

from __future__ import annotations

from nt_bridge.fotmob import _h2h_home_wins
from nt_bridge.h2h_audit import audit_card, dedupe_h2h_matches, row_date_key
from nt_bridge.h2h_goals import h2h_never_cleared, merge_h2h
from nt_bridge.rates_prefetch import derive_flags


def test_dated_football_one_ones_stay_two():
    card = {
        "sport": "Football",
        "home": "Lommel",
        "away": "Charleroi",
        "h2h": {
            "matches": [
                {
                    "home": "Lommel",
                    "away": "Charleroi",
                    "score": "1-1",
                    "date": "2024-03-01T18:00:00Z",
                },
                {
                    "home": "Charleroi",
                    "away": "Lommel",
                    "score": "1-1",
                    "date": "2025-01-15T18:00:00Z",
                },
            ]
        },
    }
    audit_card(card)
    assert card["h2h_n_raw"] == 2
    assert card["h2h_n_deduped"] == 2
    assert card["h2h"]["played"] == 2


def test_undated_football_same_score_stays_two():
    rows = [
        {"home": "A", "away": "B", "score": "1-1"},
        {"home": "A", "away": "B", "score": "1-1"},
    ]
    assert len(dedupe_h2h_matches(rows, "Football")) == 2


def test_fotmob_gf_plus_fs_matches_never_cleared():
    fotmob = {"played": 3, "wins": 0, "home_gf": [0, 1, 0]}
    flash = {
        "played": 2,
        "wins": 0,
        "matches": [
            {"home": "Lommel", "away": "Charleroi", "score": "0-2"},
            {"home": "Charleroi", "away": "Lommel", "score": "1-1"},
        ],
    }
    merged = merge_h2h(fotmob, flash, sport="Football")
    card = {
        "sport": "Football",
        "home": "Lommel",
        "away": "Charleroi",
        "h2h": merged,
    }
    audit_card(card)
    assert card["h2h"]["home_gf"] == [0, 1, 0]
    assert h2h_never_cleared(card, home=True, thresh=2)


def test_merge_keeps_fotmob_gf_when_both_have_matches():
    """Production FotMob writes oriented gf + matches; empty-name rebuild must not win."""
    fotmob = {
        "played": 3,
        "wins": 0,
        "home_gf": [0, 1, 0],
        "away_gf": [2, 1, 2],
        "matches": [
            {"home": "Lommel", "away": "Charleroi", "score": "0-2", "our": 0, "opp": 2},
            {"home": "Charleroi", "away": "Lommel", "score": "1-1", "our": 1, "opp": 1},
            {"home": "Lommel", "away": "Charleroi", "score": "0-3", "our": 0, "opp": 3},
        ],
    }
    flash = {
        "played": 2,
        "wins": 0,
        "home_gf": [0, 1],
        "matches": [
            {"home": "Lommel", "away": "Charleroi", "score": "0-2"},
            {"home": "Charleroi", "away": "Lommel", "score": "1-1"},
        ],
    }
    merged = merge_h2h(fotmob, flash, sport="Football")
    assert merged["home_gf"] == [0, 1, 0]
    assert merged["away_gf"] == [2, 1, 2]
    card = {
        "sport": "Football",
        "home": "Lommel",
        "away": "Charleroi",
        "h2h": merged,
    }
    audit_card(card)
    assert max(card["h2h"]["home_gf"]) < 2
    assert h2h_never_cleared(card, home=True, thresh=2)


def test_ku_ka_are_not_dates():
    assert row_date_key({"KU": "1", "KA": "Clay"}) is None
    assert row_date_key({"KU": 1, "KA": 1}) is None
    rows = [
        {"home": "A", "away": "B", "score": "1-1", "KU": "1"},
        {"home": "A", "away": "B", "score": "1-1", "KU": "1"},
    ]
    assert len(dedupe_h2h_matches(rows, "Football")) == 2


def test_tennis_undated_reverse_and_dup_two_zero():
    card = {
        "sport": "Tennis",
        "home": "Shang J.",
        "away": "Sonego L.",
        "h2h": {
            "matches": [
                {"home": "Shang J.", "away": "Sonego L.", "score": "2:1"},
                {"home": "Sonego L.", "away": "Shang J.", "score": "1:2"},
                {"home": "Shang J.", "away": "Sonego L.", "score": "2:0"},
                {"home": "Shang J.", "away": "Sonego L.", "score": "2:0"},
            ],
            "home_gf": [2, 2, 2, 2],
            "away_gf": [1, 1, 0, 0],
            "played": 4,
            "wins": 4,
        },
    }
    audit_card(card)
    assert card["h2h_n_raw"] == 4
    assert card["h2h_n_deduped"] == 2
    assert card["h2h"]["played"] == 2
    assert card["h2h"]["home_gf"] == [2, 2]
    assert card["h2h"]["away_gf"] == [1, 0]
    assert card["h2h"]["inflated"] is True
    flags = derive_flags(card, kickoff=None)
    assert "h2h_home_fortress" not in flags


def test_fotmob_keeps_utctime_on_matches():
    rows = _h2h_home_wins(
        [
            {
                "home": {"id": 1, "name": "Home"},
                "away": {"id": 2, "name": "Away"},
                "status": {"scoreStr": "1 - 1", "utcTime": "2024-04-01T15:00:00.000Z"},
            }
        ],
        1,
    )
    assert rows["matches"][0]["date"] == "2024-04-01T15:00:00.000Z"
