"""Non-football card facts must reach evidence-floor keys."""
from __future__ import annotations

from nt_bridge.mlb import parse_live_probables, parse_people_era, parse_schedule
from nt_bridge.quality_mode import evidence_floor_reason
from nt_bridge.rates_needed import field_present
from nt_bridge.rates_prefetch import apply_card_haircuts, attach_rates_to_placeable
from nt_bridge.specialty_evidence import (
    finalize_specialty_cards,
    implied_total_from_card,
    starter_from_mlb,
    tennis_set_rates,
)


def _bar(**kw):
    base = {
        "match": "A - B",
        "selection": "X",
        "odds": 1.80,
        "stake": 10,
        "p0": 0.5556,
        "p_model": 0.6056,
        "EV": 0.09,
        "notes": "sources=https://www.flashscore.com/match/abc/",
        "sources_ranked": [{"url": "https://www.flashscore.com/match/abc/", "rank": 1}],
    }
    base.update(kw)
    return base


def test_starter_from_mlb_aliases_home_pitcher():
    card = {"mlb": {"home_pitcher": "Hunter Brown", "away_pitcher": "Bryan Woo"}}
    out = starter_from_mlb(card)
    assert out["starter"] == "Hunter Brown"
    assert out["mlb"]["home_sp"] == "Hunter Brown"
    assert out["mlb"]["probable"] is True


def test_audit_starter_present_when_only_home_pitcher():
    card = {
        "event_key": "Baseball||Houston Astros - Seattle Mariners",
        "mlb": {"home_pitcher": "Hunter Brown", "away_pitcher": "Bryan Woo"},
    }
    assert field_present(card, "starter") is True
    finalize_specialty_cards([card])
    assert card["starter"] == "Hunter Brown"
    assert field_present(card, "starter") is True


def test_implied_total_from_form_gf():
    card = {
        "form_home": {"gf_pg": 4.911},
        "form_away": {"gf_pg": 3.731},
    }
    assert implied_total_from_card(card) == 8.642


def test_gauff_three_set_rate_from_h2h_sets():
    card = {
        "sport": "Tennis",
        "h2h": {
            "played": 8,
            "home_gf": [2, 2, 2, 2, 2, 2, 2, 2],
            "away_gf": [0, 0, 1, 1, 0, 1, 0, 1],
        },
    }
    rates = tennis_set_rates(card)
    assert rates["h2h_bo3"] == 8
    assert rates["three_set_rate"] == 0.5
    finalize_specialty_cards([card])
    pl = attach_rates_to_placeable(
        _bar(
            match="Gauff, Coco - Samsonova, Liudmila",
            selection="Eksakt antall sett (best av 3): 3",
            cat="ExactSets",
            sport="Tennis",
        ),
        card,
    )
    assert pl["three_set_rate"] == 0.5
    assert evidence_floor_reason(pl) == ""


def test_exactsets_n2_is_no_honest_ev():
    pl = attach_rates_to_placeable(
        _bar(
            match="Tirante - Landaluce",
            selection="Eksakt antall sett (best av 3): 3",
            cat="ExactSets",
            sport="Tennis",
            three_set_rate=1.0,
            h2h_bo3=2,
        ),
        None,
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_games_total_n2_is_no_honest_ev():
    pl = _bar(
        match="Blockx - Cobolli",
        selection="Totalt antall games 23.5: Under 23.5",
        cat="GamesTotal",
        sport="Tennis",
        three_set_rate=0.0,
        h2h_bo3=2,
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_exactsets_without_numeric_still_missing():
    pl = _bar(
        selection="Eksakt antall sett (best av 3): 3",
        cat="ExactSets",
        sport="Tennis",
    )
    assert evidence_floor_reason(pl) == "missing_evidence"


def test_astros_totals_survive_after_attach():
    card = {
        "sport": "Baseball",
        "match": "Houston Astros - Seattle Mariners",
        "mlb": {"home_pitcher": "Hunter Brown", "away_pitcher": "Bryan Woo"},
        "form_home": {"gf_pg": 4.911},
        "form_away": {"gf_pg": 3.731},
        "h2h": {"home_gf": [5, 10, 3, 4, 2, 1, 2, 1], "away_gf": [10, 7, 8, 3, 10, 3, 6, 6]},
    }
    finalize_specialty_cards([card])
    raw = _bar(
        match="Houston Astros - Seattle Mariners",
        selection="Totalt 7.5 (inkludert ekstra innings): Over 7.5",
        cat="TOTALS",
    )
    # sport omitted — the last-run bug
    raw.pop("sport", None)
    pl = apply_card_haircuts(raw, card)
    assert pl.get("sport") == "Baseball"
    assert pl.get("starter") == "Hunter Brown"
    assert pl.get("implied_total") == 8.642
    assert evidence_floor_reason(pl) == ""


def test_mercury_totals_use_h2h_pace():
    card = {
        "sport": "Basketball",
        "match": "Phoenix Mercury - Portland Fire",
        "h2h": {
            "home_gf": [78, 73, 75, 61, 73, 60, 69, 68],
            "away_gf": [72, 70, 87, 73, 62, 58, 71, 60],
        },
    }
    finalize_specialty_cards([card])
    assert card["implied_total"] > 130
    assert card["pace"] == card["implied_total"]
    pl = attach_rates_to_placeable(
        _bar(
            match="Phoenix Mercury - Portland Fire",
            selection="Totalt 178.5 (inkludert overtid): Under 178.5",
            cat="TEAM_TOTALS",
            sport="Basketball",
        ),
        card,
    )
    assert evidence_floor_reason(pl) == ""
    pl_1h = attach_rates_to_placeable(
        _bar(
            match="Phoenix Mercury - Portland Fire",
            selection="1. omgang - totalt antall over/under 91.5: Under 91.5",
            cat="1H_TOTALS",
            sport="Basketball",
        ),
        card,
    )
    assert evidence_floor_reason(pl_1h) == ""


def test_mlb_parse_ids_and_era_and_live():
    sched = parse_schedule(
        {
            "dates": [
                {
                    "games": [
                        {
                            "gamePk": 824156,
                            "status": {"detailedState": "Pre-Game"},
                            "teams": {
                                "home": {
                                    "team": {"name": "Houston Astros"},
                                    "probablePitcher": {
                                        "id": 682770,
                                        "fullName": "Hunter Brown",
                                    },
                                },
                                "away": {
                                    "team": {"name": "Seattle Mariners"},
                                    "probablePitcher": {
                                        "id": 693433,
                                        "fullName": "Bryan Woo",
                                    },
                                },
                            },
                        }
                    ]
                }
            ]
        }
    )
    assert sched[0]["home_pitcher_id"] == 682770
    era = parse_people_era(
        {
            "people": [
                {
                    "stats": [
                        {
                            "splits": [
                                {"stat": {"era": "2.45", "inningsPitched": "140.0"}}
                            ]
                        }
                    ]
                }
            ]
        }
    )
    assert era == 2.45
    live = parse_live_probables(
        {
            "gameData": {
                "probablePitchers": {
                    "home": {"id": 1, "fullName": "A"},
                    "away": {"id": 2, "fullName": "B"},
                }
            }
        }
    )
    assert live["home_pitcher"] == "A"
