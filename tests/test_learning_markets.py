"""Fine-grained learning outcome keys (Over/Under, BTTS Yes/No, …)."""
from __future__ import annotations

from nt_bridge.learning_markets import learning_outcome_key


def test_totals_over_under_split():
    assert (
        learning_outcome_key("Totalt antall mål - Over/Under 2.5: Over 2.5")
        == "Totals Over 2.5"
    )
    assert (
        learning_outcome_key("Totalt antall mål - Over/Under 2.5: Under 2.5")
        == "Totals Under 2.5"
    )


def test_game_totals_line():
    assert (
        learning_outcome_key("Totalt antall games 21.5: Over 21.5")
        == "Game totals Over 21.5"
    )


def test_btts_yes_no():
    assert learning_outcome_key("Begge lag scorer: Ja") == "BTTS Yes"
    assert learning_outcome_key("Begge lag scorer: Nei") == "BTTS No"


def test_handicap_sign():
    assert (
        learning_outcome_key(
            "Handikap 2-veis -1.5 (inkludert ekstra innings): Colorado Rockies +1.5"
        )
        == "Handicap +"
    )
    assert (
        learning_outcome_key("Parti handikap -1.5: Xintong, Zhao -1.5")
        == "Handicap -"
    )


def test_match_result_hub_vinner():
    assert learning_outcome_key("HUB: Sabah Futbol Klubu") == "Match result (HUB)"
    assert learning_outcome_key("Vinner: Paul, Tommy") == "Match result"


def test_meta_market_does_not_merge_sides():
    # RESEARCH_META used to force a single O/U market string — must not merge O and U
    assert (
        learning_outcome_key(
            "Totalt antall mål - Over/Under 2.5: Under 2.5",
            "Totalt antall mål - Over/Under 2.5",
        )
        == "Totals Under 2.5"
    )
    assert (
        learning_outcome_key(
            "Totalt antall mål - Over/Under 2.5: Over 2.5",
            "Totalt antall mål - Over/Under 2.5",
        )
        == "Totals Over 2.5"
    )
