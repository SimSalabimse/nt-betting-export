"""FotMob rates prefetch — name match, flags, haircut-then-EV (no family ban)."""
from __future__ import annotations

from datetime import datetime, timezone

from nt_bridge.fotmob import flatten_day_matches, match_roster_player, parse_detail_facts
from nt_bridge.market_family import infer_family
from nt_bridge.rates_prefetch import (
    apply_card_haircuts,
    attach_player_stats,
    derive_flags,
    extract_player_names,
    match_fotmob_row,
    name_score,
    pair_score,
    prefetch_collection,
)


DAY = {
    "leagues": [
        {
            "name": "Eliteserien",
            "ccode": "NOR",
            "matches": [
                {
                    "id": 5104979,
                    "home": {"id": 8422, "name": "Rosenborg"},
                    "away": {"id": 8478, "name": "Viking"},
                    "status": {"utcTime": "2026-08-14T17:00:00.000Z"},
                }
            ],
        }
    ]
}

DETAIL = {
    "general": {
        "matchId": "5104979",
        "leagueName": "Eliteserien",
        "coverageLevel": "xG",
        "matchTimeUTCDate": "2026-08-14T17:00:00.000Z",
        "homeTeam": {"name": "Rosenborg", "id": 8422},
        "awayTeam": {"name": "Viking", "id": 8478},
    },
    "content": {
        "matchFacts": {
            "teamForm": [
                [
                    {
                        "resultString": "W",
                        "tooltipText": {
                            "homeTeamId": 8422,
                            "homeScore": "2",
                            "awayScore": "0",
                        },
                    }
                ]
                * 5,
                [
                    {
                        "resultString": "L",
                        "linkToMatch": "/matches/viking-vs-roma-europa",
                        "date": {"utcTime": "2026-08-07T19:00:00.000Z"},
                        "tooltipText": {
                            "homeTeamId": 8478,
                            "homeScore": "0",
                            "awayScore": "2",
                        },
                    }
                ],
            ],
            "insights": [],
        },
        "h2h": {
            "summary": [4, 1, 1],
            "matches": [
                {
                    "home": {"id": 8422},
                    "away": {"id": 8478},
                    "status": {"scoreStr": "2 - 0"},
                }
            ]
            * 5,
        },
    },
}


def test_flatten_and_name_match():
    rows = flatten_day_matches(DAY)
    assert len(rows) == 1
    assert rows[0]["fotmob_id"] == 5104979
    assert pair_score("Rosenborg", "Viking", "Rosenborg", "Viking") == 1.0
    ev = {
        "sport": "Football",
        "event": "Rosenborg - Viking",
        "home": "Rosenborg",
        "away": "Viking",
        "kickoff": "2026-08-14T19:00:00+02:00",
    }
    row, score = match_fotmob_row(ev, rows)
    assert row is not None
    assert score >= 0.9
    assert name_score("Rosenborg BK", "Rosenborg") >= 0.5
    assert pair_score("AA Ponte Preta SP", "Nautico PE", "Ponte Preta", "Nautico") >= 0.55
    # NT long name contains FotMob short name (Chile Everton CD)
    assert (
        pair_score(
            "CD Everton Vina del Mar",
            "Audax Italiano",
            "Everton CD",
            "Audax Italiano",
        )
        >= 0.55
    )
    # Women's AGF (W) vs NT AGF Aarhus — distinctive token subset
    assert pair_score("AGF Aarhus", "Brøndby IF", "AGF (W)", "Brøndby IF (W)") >= 0.55


def test_h2h_fortress_and_europa_flags():
    facts = parse_detail_facts(DETAIL)
    assert facts["ok"]
    assert facts["h2h"]["wins"] >= 4
    assert facts["h2h"]["home_gf"]
    assert all(g >= 2 for g in facts["h2h"]["home_gf"])
    ko = datetime(2026, 8, 14, 17, 0, tzinfo=timezone.utc)
    flags = derive_flags(facts, kickoff=ko)
    assert "h2h_home_fortress" in flags
    assert "europa_midweek" in flags
    assert "home_attack_vs_team_under" in flags  # 2.0 gf/pg


def test_haircut_then_ev_does_not_ban():
    facts = parse_detail_facts(DETAIL)
    flags = derive_flags(facts, kickoff=datetime(2026, 8, 14, 17, 0, tzinfo=timezone.utc))
    card = {
        "sport": "Football",
        "match": "Rosenborg - Viking",
        "home": "Rosenborg",
        "away": "Viking",
        "lambda_home": 1.0,
        "lambda_away": 1.8,
        "xg": "partial",
        "t1_against": flags,
        "sources": [{"url": "https://www.fotmob.com/api/data/matchDetails?matchId=1"}],
    }
    # Strong away DNB still +EV after 0.03+0.03 cut
    pl = apply_card_haircuts(
        {
            "match": "Rosenborg - Viking",
            "selection": "Uavgjort tilbakebetales: Viking",
            "odds": 1.85,
            "p_model": 0.62,
            "EV": 0.62 * 1.85 - 1,
            "cat": "DNB",
        },
        card,
    )
    assert "europa_midweek" in pl["t1_applied"]
    assert "h2h_home_fortress" in pl["t1_applied"]
    assert pl.get("p_model_pre_t1") is not None
    assert pl["p_model"] < pl["p_model_pre_t1"]
    # Machine p0+Δ, not seat invent 0.62. Haircut is a cut, not a family ban.
    assert pl["cat"] == "DNB"
    assert "t1_applied" in pl


def test_haircut_applies_to_1h_dnb_when_seat_cat_is_1h():
    card = {
        "sport": "Football",
        "match": "Houston Dynamo - Los Angeles Galaxy",
        "home": "Houston Dynamo",
        "away": "Los Angeles Galaxy",
        "lambda_home": 1.559,
        "lambda_away": 1.486,
        "xg": "partial",
        "t1_against": ["h2h_home_fortress"],
        "sources": [{"url": "https://www.flashscore.com/match/x/"}],
    }
    pl = apply_card_haircuts(
        {
            "match": "Houston Dynamo - Los Angeles Galaxy",
            "selection": "1. omgang - uavgjort tilbakebetales: Los Angeles Galaxy",
            "odds": 2.8,
            "p0": 0.357143,
            "p_model": 0.407143,
            "EV": 0.14,
            "cat": "1H",
            "sport": "football",
        },
        card,
    )
    assert "h2h_home_fortress" in pl["t1_applied"]
    assert pl["p_model"] < pl["p_model_pre_t1"]


def test_prefetch_uses_injected_fetchers():
    events = [
        {
            "sport": "Football",
            "event": "Rosenborg - Viking",
            "home": "Rosenborg",
            "away": "Viking",
            "kickoff": "2026-08-14T19:00:00+02:00",
        },
        {
            "sport": "Tennis",
            "event": "Shang, Juncheng - Sonego, Lorenzo",
            "kickoff": "2026-08-14T21:20:00+02:00",
        },
    ]

    def fake_day(_day):
        return DAY

    def fake_detail(_mid):
        return DETAIL

    payload = prefetch_collection(
        events,
        fetch_day=fake_day,
        fetch_detail=fake_detail,
        allow_network=True,
        use_flashscore=False,
    )
    assert payload["n_football"] == 1
    fb = next(c for c in payload["cards"] if c["sport"] == "Football")
    assert fb["ok"] is True
    assert fb["fotmob_id"] == 5104979
    assert "h2h_home_fortress" in fb["t1_against"]
    ten = next(c for c in payload["cards"] if c["sport"] == "Tennis")
    assert ten["reason"] == "sport_not_in_v1_fotmob"


def test_extract_player_names_and_roster_match():
    ev = {
        "markets": [
            {
                "market": "Spiller gjør en assist",
                "outcomes": [
                    {"outcome": "Amin Chiakha Ja", "odds": 6.6},
                    {"outcome": "Zlatko Tripic Ja", "odds": 5.4},
                ],
            }
        ]
    }
    names = extract_player_names(ev)
    assert "Amin Chiakha" in names
    assert infer_family("Spiller gjør en assist") == "PLAYER_PROP"
    roster = [
        {
            "id": "1555050",
            "name": "Amin Chiakha",
            "first": "Amin",
            "last": "Chiakha",
            "season_goals": 8,
            "season_assists": 1,
        }
    ]
    assert match_roster_player("Amin Chiakha", roster)["id"] == "1555050"
    attached = attach_player_stats(names, roster, allow_network=False)
    assert attached["Amin Chiakha"]["matched"] is True
    assert attached["Amin Chiakha"]["goals"] == 8
    assert attached["Zlatko Tripic"]["matched"] is False
