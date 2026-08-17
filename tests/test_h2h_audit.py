"""Sport-split H2H audit: unique n, never-cleared, tennis reverse collapse."""

from __future__ import annotations

from nt_bridge.fotmob import _h2h_home_wins
from nt_bridge.h2h_audit import (
    audit_card,
    blocking_for_selection,
    dedupe_h2h_matches,
    form_win_rate,
    row_date_key,
)
from nt_bridge.h2h_goals import h2h_never_cleared, merge_h2h
from nt_bridge.rates_prefetch import attach_rates_to_placeable, derive_flags
from nt_bridge.seat_pack import pack_event_for_seat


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


def _tauson_event_and_card():
    event = {
        "sport": "Tennis",
        "event": "Noskova L. - Tauson C.",
        "home": "Noskova L.",
        "away": "Tauson C.",
        "is_live": False,
        "markets": [
            {
                "market": "Vinner",
                "outcomes": [
                    {"outcome": "Noskova L.", "odds": 1.42},
                    {"outcome": "Tauson C.", "odds": 2.75},
                ],
            },
            {
                "market": "Totalt antall games 21.5",
                "outcomes": [
                    {"outcome": "Over 21.5", "odds": 1.85},
                    {"outcome": "Under 21.5", "odds": 1.90},
                ],
            },
        ],
    }
    card = {
        "sport": "Tennis",
        "home": "Noskova, Linda",
        "away": "Tauson, Clara",
        "match": "Noskova L. - Tauson C.",
        "ok": True,
        "form_home": {"last": "WLWWW"},
        "form_away": {"last": "WLLLW"},
        "h2h": {
            "matches": [
                {"home": "Noskova, Linda", "away": "Tauson, Clara", "score": "0-2"},
                {"home": "Tauson, Clara", "away": "Noskova, Linda", "score": "2-0"},
                {"home": "Noskova, Linda", "away": "Tauson, Clara", "score": "0-2"},
                {"home": "Tauson, Clara", "away": "Noskova, Linda", "score": "2-0"},
            ]
        },
    }
    return event, card


def test_favorite_outside_midband_still_flags_h2h_dog():
    event, card = _tauson_event_and_card()
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is True
    assert card["ml_pair"]["home_odds"] == 1.42
    assert card["ml_pair"]["away_odds"] == 2.75
    assert card["blocking_by_side"]["h2h_dog"] == ["favorite_vs_h2h_dog"]
    assert card["blocking_by_side"]["favorite"] == []
    packed = pack_event_for_seat(event, card=card)
    dog_rows = [
        r
        for r in packed["mid_band_lines"]
        if "Tauson" in str(r.get("selection") or "")
    ]
    # 1.42 favorite is outside mid-band; dog @ 2.75 is inside and still flagged.
    assert not any(
        abs(float(r.get("odds") or 0) - 1.42) < 1e-9 for r in packed["mid_band_lines"]
    )
    assert dog_rows
    assert "favorite_vs_h2h_dog" in (dog_rows[0].get("blocking_flags") or [])
    assert card.get("h2h_n_deduped") is not None
    assert dog_rows[0].get("h2h_n_deduped") == card["h2h_n_deduped"]
    assert packed.get("h2h_n_deduped") == card["h2h_n_deduped"]


def test_hub_draw_skipped():
    event = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "markets": [
            {
                "market": "HUB",
                "outcomes": [
                    {"outcome": "Alpha", "odds": 1.55},
                    {"outcome": "Uavgjort", "odds": 3.40},
                    {"outcome": "X", "odds": 3.40},
                    {"outcome": "Beta", "odds": 2.40},
                ],
            }
        ],
    }
    card = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "h2h": {
            "matches": [
                {"home": "Alpha", "away": "Beta", "score": "2-0"},
                {"home": "Alpha", "away": "Beta", "score": "2-1"},
            ]
        },
    }
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is True
    assert card["ml_pair"]["home_odds"] == 1.55
    assert card["ml_pair"]["away_odds"] == 2.40
    assert card["ml_pair"]["favorite"] == "Alpha"


def test_ml_pair_incomplete_sets_no_flag():
    event = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "markets": [
            {
                "market": "Vinner",
                "outcomes": [{"outcome": "Alpha", "odds": 1.42}],
            }
        ],
    }
    card = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "h2h": {
            "matches": [
                {"home": "Alpha", "away": "Beta", "score": "2-0"},
                {"home": "Alpha", "away": "Beta", "score": "2-1"},
            ]
        },
    }
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is False
    assert card["ml_pair"]["reason"] == "ml_pair_incomplete"
    assert card["blocking_by_side"].get("h2h_dog") in (None, [])
    assert "favorite_vs_h2h_dog" not in (card.get("audit_flags") or [])


def test_h2h_tie_sets_no_favorite_flag():
    event = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "markets": [
            {
                "market": "Vinner",
                "outcomes": [
                    {"outcome": "Alpha", "odds": 1.60},
                    {"outcome": "Beta", "odds": 2.20},
                ],
            }
        ],
    }
    card = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "h2h": {
            "matches": [
                {"home": "Alpha", "away": "Beta", "score": "2-0"},
                {"home": "Beta", "away": "Alpha", "score": "2-0"},
            ]
        },
    }
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is True
    assert card["ml_pair"]["h2h_leader"] is None
    assert card["blocking_by_side"]["h2h_dog"] == []
    assert "favorite_vs_h2h_dog" not in (card.get("audit_flags") or [])


def test_form_win_rate_drops_draws():
    assert form_win_rate("WWDLD") == 0.5
    assert form_win_rate("WLWWW") == 0.8
    assert form_win_rate("WLLLW") == 0.4
    assert form_win_rate({"last": "WLWWW"}) == 0.8


def test_g9_form_conflict_on_leader_only():
    event, card = _tauson_event_and_card()
    audit_card(card, event=event)
    assert card["blocking_by_side"]["h2h_leader"] == ["h2h_vs_form_conflict"]
    assert "h2h_vs_form_conflict" not in (card["blocking_by_side"].get("h2h_dog") or [])
    assert card["blocking_by_side"]["favorite"] == []
    assert card["blocking_by_side"]["h2h_dog"] == ["favorite_vs_h2h_dog"]


def test_football_hub_dog_stores_pair_not_blocking():
    event = {
        "sport": "Football",
        "home": "Lommel",
        "away": "Charleroi",
        "markets": [
            {
                "market": "HUB",
                "outcomes": [
                    {"outcome": "Lommel", "odds": 1.42},
                    {"outcome": "Uavgjort", "odds": 4.00},
                    {"outcome": "Charleroi", "odds": 2.75},
                ],
            }
        ],
    }
    card = {
        "sport": "Football",
        "home": "Lommel",
        "away": "Charleroi",
        "h2h": {
            "matches": [
                {"home": "Lommel", "away": "Charleroi", "score": "0-2", "date": "2024-03-01"},
                {"home": "Charleroi", "away": "Lommel", "score": "2-0", "date": "2025-01-15"},
            ]
        },
    }
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is True
    assert card["ml_pair"]["away_odds"] == 2.75
    assert card["blocking_by_side"] == {}
    pl = attach_rates_to_placeable(
        {
            "selection": "HUB: Charleroi",
            "sport": "Football",
            "odds": 2.75,
        },
        card,
    )
    assert pl.get("ml_pair", {}).get("ok") is True
    assert pl.get("blocking_by_side") == {}
    assert "blocking_flags" not in pl
    assert blocking_for_selection(pl, card) == []


def test_set_winner_does_not_replace_match_vinner():
    event = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "markets": [
            {
                "market": "Vinner",
                "outcomes": [
                    {"outcome": "Alpha", "odds": 1.70},
                    {"outcome": "Beta", "odds": 2.10},
                ],
            },
            {
                "market": "Vinner 1. sett",
                "outcomes": [
                    {"outcome": "Alpha", "odds": 1.20},
                    {"outcome": "Beta", "odds": 4.20},
                ],
            },
        ],
    }
    card = {
        "sport": "Tennis",
        "home": "Alpha",
        "away": "Beta",
        "h2h": {
            "matches": [
                {"home": "Alpha", "away": "Beta", "score": "2-0"},
                {"home": "Alpha", "away": "Beta", "score": "2-1"},
            ]
        },
    }
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is True
    assert card["ml_pair"]["market"] == "Vinner"
    assert card["ml_pair"]["home_odds"] == 1.70
    assert card["ml_pair"]["away_odds"] == 2.10


def test_kart_vinner_does_not_replace_match_vinner():
    event = {
        "sport": "LoL",
        "home": "Unicorns of Love Sexy Edition",
        "away": "TeamOrangeGaming",
        "markets": [
            {
                "market": "Vinner",
                "outcomes": [
                    {"outcome": "Unicorns of Love Sexy Edition", "odds": 1.18},
                    {"outcome": "TeamOrangeGaming", "odds": 3.9},
                ],
            },
            {
                "market": "1. Kart - vinner",
                "outcomes": [
                    {"outcome": "Unicorns of Love Sexy Edition", "odds": 1.10},
                    {"outcome": "TeamOrangeGaming", "odds": 5.3},
                ],
            },
        ],
    }
    card = {
        "sport": "LoL",
        "home": "Unicorns of Love Sexy Edition",
        "away": "TeamOrangeGaming",
    }
    audit_card(card, event=event)
    assert card["ml_pair"]["ok"] is True
    assert card["ml_pair"]["market"] == "Vinner"
    assert card["ml_pair"]["home_odds"] == 1.18
    assert card["ml_pair"]["away_odds"] == 3.9
