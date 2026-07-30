"""build_learning_state nests markets under sports (no global mash)."""
from __future__ import annotations

from scripts.sync_to_luminant import build_learning_state


def _row(sport, selection, result, stake, pl, odds_band="1.5-1.8"):
    return {
        "sport": sport,
        "selection": selection,
        "result": result,
        "stake_nok": stake,
        "p_l_nok": pl,
        "odds_band": odds_band,
        "market_type": "",
    }


def test_build_nests_markets_no_global_markets_key():
    rows = [
        _row("football", "HUB: Team A", "Win", 10, 7),
        _row("football", "HUB: Team B", "Loss", 10, -10),
        _row("tennis", "Vinner: Player A", "Win", 10, 5),
        _row("tennis", "Vinner: Player B", "Loss", 10, -10),
    ]
    # Pad to show structure even when thin
    state = build_learning_state(rows)
    assert state["version"] == 2
    assert "markets" not in state or not state.get("markets")
    assert "football" in state["sports"]
    assert "tennis" in state["sports"]
    assert "markets" in state["sports"]["football"]
    assert "markets" in state["sports"]["tennis"]
    # Same coarse family must not be one global bag
    fb = state["sports"]["football"]["markets"]
    tn = state["sports"]["tennis"]["markets"]
    assert fb  # has some HUB/match key
    assert tn
    # Mults thin
    for bag in (fb, tn):
        for b in bag.values():
            assert b["stake_mult"] == 1.0


def test_build_independent_counts_same_outcome_label():
    """If both sports key as Match result, n is per sport."""
    rows = []
    for _ in range(5):
        rows.append(_row("football", "HUB: Home", "Win", 10, 6))
    for _ in range(3):
        rows.append(_row("tennis", "Vinner: Fav", "Loss", 10, -10))
    state = build_learning_state(rows)
    assert state["sports"]["football"]["n"] == 5
    assert state["sports"]["tennis"]["n"] == 3
    assert sum(b["n"] for b in state["sports"]["football"]["markets"].values()) == 5
    assert sum(b["n"] for b in state["sports"]["tennis"]["markets"].values()) == 3
