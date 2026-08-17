"""Machine p0 → p_sim → p_model. Cards are used; seats do not invent p."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from nt_bridge.line_score import (
    fill_p0,
    p0_from_odds,
    rates_quality,
    rescore_football_placeable,
    score_selection,
)
from nt_bridge.rates_prefetch import apply_card_haircuts, football_lambdas


def test_p0_never_zero_when_odds_valid():
    assert p0_from_odds(2.0) == 0.5
    assert p0_from_odds(1.87) == round(1 / 1.87, 6)
    assert p0_from_odds(1.0) is None
    assert p0_from_odds(0.5) is None
    pl = fill_p0({"odds": 1.87, "p0": 0})
    assert pl["p0"] == round(1 / 1.87, 6)
    assert pl["p0"] > 0


def test_flashscore_lambda_is_medium_not_dead():
    card = {
        "sport": "Football",
        "match": "Home - Away",
        "home": "Home",
        "away": "Away",
        "form_home": {"gf_pg": 1.4, "ga_pg": 1.1, "last": "WWDLW"},
        "form_away": {"gf_pg": 0.9, "ga_pg": 1.6, "last": "LLDWL"},
        "sources": [{"url": "https://www.flashscore.com/match/abc/", "what": "df_hh"}],
    }
    card.update(football_lambdas(card))
    assert card["lambda_home"]
    assert rates_quality(card) == "medium"
    out = score_selection(
        "Totalt antall mål - over/under 2.5: Under 2.5",
        1.85,
        card,
        cat="TOTALS",
    )
    assert out["p0"] == round(1 / 1.85, 6)
    assert out["p_sim"] is not None
    assert out["quality"] == "medium"
    assert out["delta_max"] == 0.05
    assert abs(out["p_model"] - out["p0"]) <= 0.05 + 1e-9
    assert out["EV"] == round(out["p_model"] * 1.85 - 1, 6)


def test_no_lambda_stays_at_p0():
    out = score_selection("HUB: Home", 2.0, {"sport": "Football"}, cat="HUB")
    assert out["p0"] == 0.5
    assert out["p_sim"] is None
    assert out["p_model"] == 0.5
    assert out["EV"] == 0.0


def test_insane_lambda_not_used():
    card = {
        "sport": "Football",
        "home": "Osijek",
        "away": "Lokomotiva",
        "lambda_home": 8.04,
        "lambda_away": 0.77,
    }
    out = score_selection("HUB: Osijek", 1.7, card, cat="HUB")
    assert out["p_sim"] is None
    assert out["p_model"] == out["p0"]


def test_rescore_overwrites_invented_p_model():
    card = {
        "sport": "Football",
        "match": "Home - Away",
        "home": "Home",
        "away": "Away",
        "lambda_home": 1.3,
        "lambda_away": 0.9,
        "xg": "partial",
        "sources": [{"url": "https://www.fotmob.com/api/data/matchDetails?matchId=1"}],
    }
    pl = {
        "match": "Home - Away",
        "selection": "Totalt antall mål - over/under 2.5: Under 2.5",
        "odds": 1.67,
        "p0": 0,
        "p_model": 0.99,
        "EV": 0.65,
        "cat": "TOTALS",
        "sport": "football",
    }
    out = rescore_football_placeable(pl, card)
    assert out["p0"] == round(1 / 1.67, 6)
    assert out["p_model"] < 0.99
    assert abs(out["p_model"] - out["p0"]) <= 0.05 + 1e-9
    assert out["p_model_source"] == "p0_plus_capped_sim"


def test_haircut_uses_machine_p_not_seat_invent():
    card = {
        "sport": "Football",
        "match": "Home - Away",
        "home": "Home",
        "away": "Away",
        "lambda_home": 1.3,
        "lambda_away": 0.9,
        "xg": "partial",
        "t1_against": [],
        "sources": [{"url": "https://www.flashscore.com/match/x/"}],
    }
    pl = {
        "match": "Home - Away",
        "selection": "HUB: Home",
        "odds": 2.05,
        "p0": 0.4878,
        "p_model": 0.80,
        "EV": 0.64,
        "cat": "HUB",
        "sport": "football",
    }
    out = apply_card_haircuts(pl, card)
    assert out["p0"] == round(1 / 2.05, 6)
    assert out["p_model"] <= out["p0"] + 0.05 + 1e-9


def test_real_wanderers_card_scores_hub():
    rates_path = Path("outbox/rates_20260815_235848.json")
    if not rates_path.is_file():
        return
    rates = json.loads(rates_path.read_text(encoding="utf-8"))
    card = next(
        c
        for c in rates["cards"]
        if "Wanderers" in str(c.get("match") or "")
    )
    assert football_lambdas(card).get("lambda_home")
    out = score_selection(
        "HUB: Montevideo Wanderers",
        2.05,
        card,
        cat="HUB",
    )
    assert out["p0"] > 0
    assert out["p_sim"] is not None
    assert out["quality"] == "medium"


def _fb_card(**kw):
    card = {
        "sport": "Football",
        "match": "Home - Away",
        "home": "Home",
        "away": "Away",
        "lambda_home": 1.083,
        "lambda_away": 1.23,
        "xg": "partial",
    }
    card.update(kw)
    return card


def test_1h_over_does_not_use_under_from_over_under_label():
    """NT market is 'over/under 1.5'. Outcome Over must not inherit Under p_sim."""
    card = _fb_card()
    over = score_selection(
        "1. omgang - totalt antall mål - over/under 1.5: Over 1.5",
        2.75,
        card,
        cat="1H_TOTALS",
    )
    under = score_selection(
        "1. omgang - totalt antall mål - over/under 1.5: Under 1.5",
        1.45,
        card,
        cat="1H_TOTALS",
    )
    assert over["p_sim"] is not None
    assert under["p_sim"] is not None
    assert over["p_sim"] + under["p_sim"] == pytest.approx(1.0, abs=0.02)
    # 1H λ ≈ 0.45 * 2.31 ≈ 1.04 → P(O1.5) is a minority, not ~0.72 (FT U1.5)
    assert over["p_sim"] < 0.50
    assert under["p_sim"] > 0.50


def test_ft_over_under_uses_outcome_token_not_market_name():
    card = _fb_card(lambda_home=1.7, lambda_away=1.4)
    over = score_selection(
        "Totalt antall mål - over/under 2.5: Over 2.5",
        1.82,
        card,
        cat="TOTALS",
    )
    under = score_selection(
        "Totalt antall mål - over/under 2.5: Under 2.5",
        1.82,
        card,
        cat="TOTALS",
    )
    assert over["p_sim"] > 0.5
    assert under["p_sim"] < 0.5
    assert abs(over["p_sim"] + under["p_sim"] - 1.0) < 0.02


def test_1h_dnb_away_gets_p_sim_even_if_cat_is_1h():
    card = _fb_card(
        match="Houston Dynamo - Los Angeles Galaxy",
        home="Houston Dynamo",
        away="Los Angeles Galaxy",
        lambda_home=1.559,
        lambda_away=1.486,
    )
    out = score_selection(
        "1. omgang - uavgjort tilbakebetales: Los Angeles Galaxy",
        2.8,
        card,
        cat="1H",
    )
    assert out["p_sim"] is not None
    assert 0.2 < out["p_sim"] < 0.7


def test_rescore_1h_dnb_cat_not_skipped():
    card = _fb_card(
        match="Houston Dynamo - Los Angeles Galaxy",
        home="Houston Dynamo",
        away="Los Angeles Galaxy",
        lambda_home=1.559,
        lambda_away=1.486,
    )
    pl = {
        "match": "Houston Dynamo - Los Angeles Galaxy",
        "selection": "1. omgang - uavgjort tilbakebetales: Los Angeles Galaxy",
        "odds": 2.8,
        "p0": 0.357143,
        "p_model": 0.407143,
        "EV": 0.14,
        "cat": "1H",
        "sport": "football",
    }
    out = rescore_football_placeable(pl, card)
    assert out["p_sim"] is not None
    assert out["p_model_source"] == "p0_plus_capped_sim"


def test_h2h_never_2_caps_team_over_15():
    """Lommel class: last-5 λ says Over 1.5; H2H never scored 2 → no +EV."""
    card = {
        "sport": "Football",
        "match": "Lommel SK - Royal Charleroi SC",
        "home": "Lommel",
        "away": "Sporting Charleroi",
        "lambda_home": 1.6,
        "lambda_away": 1.8,
        "xg": "partial",
        "h2h": {
            "played": 3,
            "wins": 0,
            "home_gf": [0, 1, 0],
            "away_gf": [2, 1, 3],
        },
    }
    over = score_selection(
        "Lommel SK Totalt 1.5: Over 1.5",
        2.4,
        card,
        cat="TEAM_TOTALS",
    )
    under = score_selection(
        "Lommel SK Totalt 1.5: Under 1.5",
        1.5,
        card,
        cat="TEAM_TOTALS",
    )
    assert over["p_sim"] is not None
    assert over["p_sim"] < 0.25
    assert over["EV"] < 0
    assert under["EV"] is None or under["p_sim"] is not None
    from nt_bridge.rates_prefetch import apply_card_haircuts, derive_flags

    flags = derive_flags(card, kickoff=None)
    assert "h2h_home_never_2" in flags
    card["t1_against"] = flags
    packed = apply_card_haircuts(
        {
            "match": "Lommel SK - Royal Charleroi SC",
            "selection": "Lommel SK Totalt 1.5: Over 1.5",
            "odds": 2.4,
            "cat": "TEAM_TOTALS",
            "sport": "football",
        },
        card,
    )
    assert float(packed["EV"]) <= 0


def test_midband_rank_ev_does_not_let_280_crowd_mid_odds():
    from nt_bridge.line_score import midband_rank_ev

    longshot = midband_rank_ev(2.8, 0.14)
    mid = midband_rank_ev(2.3, 0.115)
    assert mid > longshot
    assert midband_rank_ev(2.0, 0.10) == pytest.approx(0.10)
