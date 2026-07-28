"""Sport label heuristics for Lumina projection."""
from nt_bridge.sport_label import guess_sport


def test_baseball_innings_not_football():
    s = guess_sport(
        "Detroit Tigers vs Baltimore Orioles",
        "Vinner (inkludert ekstra innings): Detroit Tigers",
    )
    assert s == "baseball"


def test_baseball_mlb_team_tokens():
    assert (
        guess_sport("Miami Marlins vs Philadelphia Phillies", "Vinner: Marlins")
        == "baseball"
    )


def test_tennis_vinner_colon():
    assert (
        guess_sport(
            "Starodubtseva, Yuliia vs Stephens, Sloane",
            "Vinner: Starodubtseva, Yuliia",
        )
        == "tennis"
    )


def test_football_hub():
    assert (
        guess_sport(
            "AA Ponte Preta SP vs Athletic Club Sjdr MG",
            "HUB: Athletic Club Sjdr MG",
        )
        == "football"
    )


def test_football_totals():
    assert (
        guess_sport(
            "CA Banfield vs CA Sarmiento Junin",
            "Totalt antall mål - Over/Under 2.5: Under 2.5",
        )
        == "football"
    )


def test_bare_vs_not_auto_football():
    # No market markers — unknown is safer than wrong sport
    assert guess_sport("Something vs Otherthing", "Winner") in ("", "tennis", "baseball")
