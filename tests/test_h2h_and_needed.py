"""H2H goal lists stay on the card and drive needed-facts audit."""

from __future__ import annotations

from nt_bridge.h2h_goals import h2h_never_cleared, merge_h2h, team_h2h_gf
from nt_bridge.rates_needed import audit_cards, needed_fields


def test_team_h2h_gf_from_lists_and_rows():
    card = {
        "home": "Lommel",
        "away": "Charleroi",
        "h2h": {
            "home_gf": [0, 1, 0],
            "matches": [
                {"home": "Lommel", "away": "Charleroi", "score": "0-2"},
                {"home": "Charleroi", "away": "Lommel", "score": "1-1"},
            ],
        },
    }
    assert team_h2h_gf(card, home=True) == [0, 1, 0]
    assert h2h_never_cleared(card, home=True, thresh=2)


def test_merge_h2h_keeps_scores_when_wdl_overwrites():
    fotmob = {"played": 3, "wins": 0, "home_gf": [0, 1, 0]}
    flash = {"played": 3, "wins": 0, "matches": [{"home": "A", "score": "0-1"}]}
    out = merge_h2h(fotmob, flash, sport="Football")
    assert out["home_gf"] == [0, 1, 0]
    assert out["matches"]


def test_needed_fields_football_includes_h2h():
    ev = {"sport": "Football", "event": "A - B"}
    assert "h2h_scores" in needed_fields(ev)
    assert "starter" in needed_fields({"sport": "Baseball", "event": "X - Y"})


def test_audit_flags_missing_h2h_scores():
    events = [{"sport": "Football", "event": "Lommel SK - Royal Charleroi SC"}]
    cards = [
        {
            "event_key": "Football||Lommel SK - Royal Charleroi SC",
            "sport": "Football",
            "ok": True,
            "lambda_home": 1.6,
            "lambda_away": 1.8,
            "form_home": {"last": "WWDLD", "gf_pg": 1.4},
            "h2h": {"played": 3, "wins": 0},
        }
    ]
    audit = audit_cards(events, cards)
    assert audit["n_events_with_holes"] == 1
    assert "h2h_scores" in audit["missing"][0]["missing"]
