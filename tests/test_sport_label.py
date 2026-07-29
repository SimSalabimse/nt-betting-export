"""Sport labels: odds collection SSOT + heuristic fallback."""
from pathlib import Path

import pytest

from nt_bridge import sport_label
from nt_bridge.sport_label import (
    build_odds_sport_index,
    clear_odds_sport_index_cache,
    guess_sport,
    guess_sport_with_source,
    lookup_sport_from_odds,
    normalize_sport_label,
)


def test_normalize_sport_label():
    assert normalize_sport_label("Football") == "football"
    assert normalize_sport_label("Snooker") == "snooker"
    assert normalize_sport_label("LoL") == "esports"
    assert normalize_sport_label("Baseball") == "baseball"


def test_odds_index_higgins_snooker():
    """Raw dumps tag Higgins as Snooker — must win over tennis heuristic."""
    clear_odds_sport_index_cache()
    idx = build_odds_sport_index()
    # If inbox has Jul 29 dumps, Higgins should be present
    keys = [k for k in idx if "higgins" in k]
    if not keys:
        pytest.skip("no Higgins event in local odds dumps")
    sport = lookup_sport_from_odds(
        "Higgins, John vs Lisowski, Jack",
        "Vinner: Higgins, John",
    )
    assert sport == "snooker"
    s, src = guess_sport_with_source(
        "Higgins, John vs Lisowski, Jack",
        "Vinner: Higgins, John",
    )
    assert s == "snooker"
    assert src == "odds"


def test_odds_index_padres_baseball():
    clear_odds_sport_index_cache()
    sport = lookup_sport_from_odds(
        "San Diego Padres vs Colorado Rockies",
        "Vinner (inkludert ekstra innings): San Diego Padres",
    )
    if not sport:
        pytest.skip("no Padres event in local odds dumps")
    assert sport == "baseball"


def test_odds_index_fortaleza_football():
    clear_odds_sport_index_cache()
    sport = lookup_sport_from_odds(
        "Fortaleza EC CE vs Botafogo FC SP",
        "HUB: Fortaleza EC CE",
    )
    if not sport:
        pytest.skip("no Fortaleza event in local odds dumps")
    assert sport == "football"


def test_heuristic_baseball_when_no_odds():
    assert (
        sport_label._heuristic_sport(
            "Detroit Tigers vs Baltimore Orioles",
            "Vinner (inkludert ekstra innings): Detroit Tigers",
        )
        == "baseball"
    )


def test_baseball_innings_not_football():
    clear_odds_sport_index_cache()
    s = guess_sport(
        "Detroit Tigers vs Baltimore Orioles",
        "Vinner (inkludert ekstra innings): Detroit Tigers",
    )
    assert s == "baseball"


def test_snooker_vinner_not_tennis():
    clear_odds_sport_index_cache()
    s = guess_sport(
        "Higgins, John vs Lisowski, Jack",
        "Vinner: Higgins, John",
    )
    assert s == "snooker"


def test_tennis_brooksby():
    clear_odds_sport_index_cache()
    s = guess_sport(
        "Brooksby, Jenson vs Moutet, Corentin",
        "Vinner: Brooksby, Jenson",
    )
    assert s == "tennis"


def test_football_hub():
    clear_odds_sport_index_cache()
    assert (
        guess_sport(
            "AA Ponte Preta SP vs Athletic Club Sjdr MG",
            "HUB: Athletic Club Sjdr MG",
        )
        == "football"
    )
