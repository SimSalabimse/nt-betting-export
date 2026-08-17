"""Stage 1c machine_board: abort, quarantine, tennis p0, football λ, Tauson trap."""
from __future__ import annotations

import json
from pathlib import Path

from nt_bridge.board_coverage import event_key
from nt_bridge.h2h_audit import audit_card
from nt_bridge.line_score import p0_from_odds, score_selection
from nt_bridge.machine_board import (
    HARD_ABORT_S,
    build_machine_board,
    index_machine_board,
    join_machine_line,
    load_machine_board_for_join,
    main,
    quarantine_reason,
    score_mid_line,
)
from nt_bridge.seat_pack import enrich_mid_lines, pack_event_for_seat, selection_string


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
        "three_set_rate": 0.0,
        "three_set_n": 2,
    }
    audit_card(card, event=event)
    event["event_key"] = event_key(event)
    card["event_key"] = event["event_key"]
    return event, card


def _football_event_and_card():
    event = {
        "sport": "Football",
        "event": "Home - Away",
        "home": "Home",
        "away": "Away",
        "markets": [
            {
                "market": "HUB",
                "outcomes": [
                    {"outcome": "Home", "odds": 2.00},
                    {"outcome": "Uavgjort", "odds": 3.40},
                    {"outcome": "Away", "odds": 3.60},
                ],
            }
        ],
    }
    card = {
        "sport": "Football",
        "home": "Home",
        "away": "Away",
        "match": "Home - Away",
        "lambda_home": 1.8,
        "lambda_away": 0.9,
    }
    event["event_key"] = event_key(event)
    card["event_key"] = event["event_key"]
    return event, card


def test_abort_writes_no_file(tmp_path, monkeypatch, capsys):
    event, _card = _tauson_event_and_card()
    col = tmp_path / "collection_20260817_1830.json"
    col.write_text(json.dumps({"events": [event]}), encoding="utf-8")
    out = tmp_path / "machine_board_20260817_1830.json"
    monkeypatch.setattr("nt_bridge.machine_board.HARD_ABORT_S", 0.0)
    rc = main(
        [
            "--collection",
            str(col),
            "--out",
            str(out),
            "--rates",
            str(tmp_path / "missing_rates.json"),
        ]
    )
    assert rc == 0
    assert not out.exists()
    assert "machine_board=aborted" in capsys.readouterr().out
    assert HARD_ABORT_S == 5.0


def test_exception_writes_no_file(tmp_path, monkeypatch, capsys):
    event, _card = _tauson_event_and_card()
    col = tmp_path / "collection_20260817_1830.json"
    col.write_text(json.dumps({"events": [event]}), encoding="utf-8")
    out = tmp_path / "machine_board.json"

    def _boom(*_a, **_k):
        raise RuntimeError("score fail")

    monkeypatch.setattr("nt_bridge.machine_board.build_from_paths", _boom)
    rc = main(["--collection", str(col), "--out", str(out)])
    assert rc == 0
    assert not out.exists()
    assert "machine_board=aborted" in capsys.readouterr().out


def test_quarantine_stamp_mismatch():
    payload = {
        "schema": "machine_board_v1",
        "stamp": "AAA",
        "n_lines": 1,
        "n_trap_h2h_ev": 0,
        "lines": [{"sport": "Tennis", "family": "ML", "trap_h2h_ev": False}],
    }
    assert quarantine_reason(payload, expected_stamp="BBB") == "stamp_mismatch"


def test_quarantine_n_lines_zero():
    payload = {
        "schema": "machine_board_v1",
        "stamp": "X",
        "n_lines": 0,
        "lines": [],
    }
    assert quarantine_reason(payload, expected_stamp="X") == "n_lines"


def test_quarantine_unreadable(tmp_path):
    bad = tmp_path / "machine_board.json"
    bad.write_text("{not-json", encoding="utf-8")
    assert load_machine_board_for_join(bad, "X") is None
    assert load_machine_board_for_join(tmp_path / "missing.json", "X") is None


def test_quarantine_trap_mass():
    lines = [
        {"sport": "Tennis", "family": "ML", "trap_h2h_ev": True},
        {"sport": "Tennis", "family": "ML", "trap_h2h_ev": True},
        {"sport": "Tennis", "family": "ML", "trap_h2h_ev": False},
        {"sport": "Tennis", "family": "ML", "trap_h2h_ev": False},
    ]
    payload = {
        "schema": "machine_board_v1",
        "stamp": "X",
        "n_lines": 4,
        "n_trap_h2h_ev": 2,
        "lines": lines,
    }
    assert quarantine_reason(payload, expected_stamp="X") == "trap_mass"


def test_tennis_ml_stays_at_p0():
    event, card = _tauson_event_and_card()
    board = build_machine_board(
        [event], {event["event_key"]: card}, stamp="20260817_1830"
    )
    dog = [
        ln
        for ln in board["lines"]
        if ln["family"] == "ML" and "Tauson" in str(ln.get("selection") or "")
    ]
    assert dog
    line = dog[0]
    assert line["odds"] == 2.75
    assert line["p0"] == p0_from_odds(2.75)
    assert line["p_model_machine"] == line["p0"]
    assert line["ev_machine"] == 0.0


def test_football_lambda_uses_score_selection():
    event, card = _football_event_and_card()
    board = build_machine_board(
        [event], {event["event_key"]: card}, stamp="20260817_1830"
    )
    hub = [
        ln
        for ln in board["lines"]
        if ln["family"] == "HUB" and str(ln.get("selection") or "").endswith("Home")
    ]
    assert hub
    line = hub[0]
    want = score_selection(line["selection"], line["odds"], card, cat="HUB")
    assert line["p_model_machine"] == want["p_model"]
    assert line["ev_machine"] == want["EV"]
    assert line["p_model_machine"] != line["p0"] or want["p_model"] == want["p0"]
    assert want["quality"] == "medium"


def test_trap_h2h_ev_tauson_dog():
    event, card = _tauson_event_and_card()
    board = build_machine_board(
        [event], {event["event_key"]: card}, stamp="20260817_1830"
    )
    dog = [
        ln
        for ln in board["lines"]
        if ln["family"] == "ML" and "Tauson" in str(ln.get("selection") or "")
    ]
    assert dog
    line = dog[0]
    assert line["naive_h2h_p"] == 1.0
    assert line["naive_h2h_ev"] == round(1.0 * 2.75 - 1.0, 6)
    assert line["naive_h2h_ev"] > 0.08
    assert "favorite_vs_h2h_dog" in (line.get("blocking_flags") or [])
    assert line["trap_h2h_ev"] is True
    assert line["ev_machine"] == 0.0
    assert line["p_model_machine"] == p0_from_odds(2.75)


def test_exactsets_attaches_rate_not_p():
    event, card = _tauson_event_and_card()
    event["markets"].append(
        {
            "market": "Eksakt antall sett",
            "outcomes": [
                {"outcome": "2-0", "odds": 1.90},
                {"outcome": "2-1", "odds": 2.10},
            ],
        }
    )
    row = {
        "family": "ExactSets",
        "market": "Eksakt antall sett",
        "outcome": "2-1",
        "odds": 2.10,
        "selection": selection_string("Eksakt antall sett", "2-1"),
    }
    scored = score_mid_line(row, event=event, card=card, markets=None)
    assert scored["p_model_machine"] == p0_from_odds(2.10)
    assert scored["ev_machine"] == 0.0
    assert scored["three_set_n"] == 2
    assert scored["three_set_rate"] == 0.0


def test_join_does_not_override_card_blocking():
    event, card = _tauson_event_and_card()
    packed = pack_event_for_seat(event, card=card)
    dog = [
        r
        for r in packed["mid_band_lines"]
        if "Tauson" in str(r.get("selection") or "")
    ]
    assert dog
    card_flags = list(dog[0]["blocking_flags"])
    assert "favorite_vs_h2h_dog" in card_flags
    fake = {
        "event_key": event["event_key"],
        "selection": dog[0]["selection"],
        "p_model_machine": 0.99,
        "ev_machine": 1.5,
        "trap_h2h_ev": True,
        "blocking_flags": ["invented_file_flag"],
    }
    idx = index_machine_board({"lines": [fake]})
    joined = enrich_mid_lines(
        [
            {
                "family": "ML",
                "market": "Vinner",
                "outcome": "Tauson C.",
                "odds": 2.75,
            }
        ],
        event=event,
        card=card,
        machine_index=idx,
    )
    assert joined[0]["p_model_machine"] == 0.99
    assert joined[0]["ev_machine"] == 1.5
    assert "invented_file_flag" not in (joined[0].get("blocking_flags") or [])
    assert joined[0]["blocking_flags"] == card_flags


def test_quarantined_file_join_is_card_only(tmp_path):
    event, card = _tauson_event_and_card()
    mb = tmp_path / "machine_board_nope.json"
    mb.write_text(
        json.dumps(
            {
                "schema": "machine_board_v1",
                "stamp": "OTHER",
                "n_lines": 1,
                "lines": [
                    {
                        "event_key": event["event_key"],
                        "selection": "Vinner: Tauson C.",
                        "p_model_machine": 0.99,
                        "blocking_flags": ["from_file"],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    assert load_machine_board_for_join(mb, event["event_key"][:4]) is None
    packed = pack_event_for_seat(event, card=card, machine_index=None)
    dog = [
        r
        for r in packed["mid_band_lines"]
        if "Tauson" in str(r.get("selection") or "")
    ]
    assert dog
    assert "favorite_vs_h2h_dog" in (dog[0].get("blocking_flags") or [])
    assert dog[0].get("p_model_machine") is None


def test_join_machine_line_keeps_card_flags():
    row = {"blocking_flags": ["favorite_vs_h2h_dog"], "selection": "x"}
    rec = {
        "p_model_machine": 0.4,
        "ev_machine": 0.0,
        "trap_h2h_ev": True,
        "blocking_flags": ["from_file"],
    }
    join_machine_line(row, rec)
    assert row["blocking_flags"] == ["favorite_vs_h2h_dog"]
    assert row["p_model_machine"] == 0.4
    assert row["trap_h2h_ev"] is True
