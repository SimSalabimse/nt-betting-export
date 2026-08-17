"""Flashscore feed parser + H2H (no network)."""

from __future__ import annotations

from nt_bridge.flashscore import match_fs_row, parse_feed, parse_hh_facts, sport_id_for
from nt_bridge.h2h_audit import audit_card


def test_parse_feed_event_row():
    raw = "SA÷2¬~AA÷QeAIovLG¬AE÷Shang J.¬AF÷Sonego L.¬AD÷1786661700¬~"
    rows = parse_feed(raw)
    ev = next(r for r in rows if r.get("AA") == "QeAIovLG")
    assert ev["AE"] == "Shang J."
    assert ev["AF"] == "Sonego L."


def test_parse_hh_form_and_h2h():
    raw = (
        "KB÷Last matches: Shang J.¬~"
        "KJ÷*Shang J.¬KK÷Foo A.¬KL÷2:0¬~"
        "KJ÷Shang J.¬KK÷*Bar B.¬KL÷0:2¬~"
        "KB÷Head-to-heads¬~"
        "KJ÷*Shang J.¬KK÷Sonego L.¬KL÷2:1¬~"
        "KJ÷Sonego L.¬KK÷*Shang J.¬KL÷1:2¬~"
        "KJ÷*Shang J.¬KK÷Sonego L.¬KL÷2:0¬~"
        "KJ÷*Shang J.¬KK÷Sonego L.¬KL÷2:0¬~"
    )
    facts = parse_hh_facts(raw, home="Shang J.", away="Sonego L.")
    assert facts["form_home"].startswith("WL")
    assert facts["gf_pg_home"] == 1.0
    # Parser still counts raw feed rows; card SSOT after audit is unique n.
    assert facts["h2h_n"] == 4
    assert facts["h2h_home_wins"] == 4  # three listed home wins + one as away *
    assert facts["h2h_home_gf"] == [2, 2, 2, 2]
    card = {
        "sport": "Tennis",
        "home": "Shang J.",
        "away": "Sonego L.",
        "h2h": {
            "played": facts["h2h_n"],
            "wins": facts["h2h_home_wins"],
            "home_gf": facts["h2h_home_gf"],
            "away_gf": facts["h2h_away_gf"],
            "matches": facts["h2h"],
        },
    }
    audit_card(card)
    assert card["h2h_n_raw"] == 4
    assert card["h2h_n_deduped"] == 2
    assert card["h2h"]["played"] == 2


def test_parse_hh_keeps_date_keys_when_present():
    raw = (
        "KB÷Head-to-heads¬~"
        "KJ÷*Home¬KK÷Away¬KL÷1:1¬AD÷1700000000¬KU÷1¬KA÷1¬KC÷1700000000¬~"
    )
    facts = parse_hh_facts(raw, home="Home", away="Away")
    row = facts["h2h"][0]
    assert row["AD"] == "1700000000"
    assert row["KU"] == "1"
    assert row["KA"] == "1"
    assert row["KC"] == "1700000000"
    assert row["unix"] == "1700000000"


def test_surname_match_tennis():
    rows = [{"fs_id": "x", "home": "Shang J.", "away": "Sonego L."}]
    row, score = match_fs_row("Shang, Juncheng", "Sonego, Lorenzo", rows)
    assert row is not None
    assert score >= 0.8


def test_stub_zero_is_empty():
    assert parse_feed("0") == []
    assert parse_feed("") == []


def test_sport_id_for_nt_labels():
    assert sport_id_for("Football") == 1
    assert sport_id_for("Tennis") == 2
    assert sport_id_for("Basketball") == 3
    assert sport_id_for("Amerikansk fotball") == 5
    assert sport_id_for("Baseball") == 6
    assert sport_id_for("Håndball") == 7
    assert sport_id_for("Darts") == 14
    assert sport_id_for("Snooker") == 15
    assert sport_id_for("Sandvolleyball") == 25
    assert sport_id_for("Formel 1") == 32
    assert sport_id_for("Motorsport") == 32
    assert sport_id_for("Counter-Strike") == 36
    assert sport_id_for("Dota 2") == 36
    assert sport_id_for("LoL") == 36
    assert sport_id_for("Friidrett") is None
