"""Unit tests for pure NT dump collector helpers (no network)."""
from datetime import datetime, timezone, timedelta
from pathlib import Path

from nt_bridge.collector import (
    frac_to_decimal,
    selection_odds,
    parse_markets,
    format_nt_dump,
    filter_events_by_kickoff,
    parse_oslo_window,
)

CEST = timezone(timedelta(hours=2))


def test_frac_to_decimal():
    assert frac_to_decimal(1, 1) == 2.0
    assert frac_to_decimal(4, 5) == 1.8


def test_selection_odds_fields():
    assert selection_odds({"priceup": 4, "pricedown": 5}) == 1.8
    assert selection_odds({"currentpriceup": 1, "currentpricedown": 1}) == 2.0


def test_parse_markets():
    mk = parse_markets([{
        "name": "HUB",
        "selections": [
            {"name": "Home", "priceup": 4, "pricedown": 5},
            {"name": "Uavgjort", "priceup": 5, "pricedown": 2},
            {"name": "Away", "priceup": 3, "pricedown": 1},
        ],
    }])
    assert len(mk) == 1 and len(mk[0]["outcomes"]) == 3


def test_format_dump_has_sport_kickoff_event():
    events = [{
        "idfoevent": "1",
        "event": "Home - Away",
        "home": "Home",
        "away": "Away",
        "sport": "Football",
        "kickoff": "2026-07-28T18:00:00+02:00",
        "is_live": False,
        "markets": [{
            "market": "HUB",
            "outcomes": [
                {"outcome": "Home", "odds": 1.8},
                {"outcome": "Uavgjort", "odds": 3.5},
                {"outcome": "Away", "odds": 4.2},
            ],
        }],
    }]
    dump = format_nt_dump(events)
    assert "Sport: Football" in dump
    assert "Event: Home - Away" in dump
    assert "Kick-off:" in dump
    assert "HUB" in dump
    # Human form YYYY-MM-DD HH:MM when parsing ISO kickoff
    assert "Kick-off: 2026-07-28 18:00" in dump


def test_format_nt_dump_empty():
    dump = format_nt_dump([])
    assert dump.strip() == ""


def test_filter_events_by_kickoff_inclusive():
    events = [
        {"event": "A - B", "kickoff": "2026-07-29T13:00:00+02:00", "markets": []},
        {"event": "C - D", "kickoff": "2026-07-29T20:00:00+02:00", "markets": []},
        {"event": "E - F", "kickoff": "2026-07-29T23:30:00+02:00", "markets": []},
    ]
    start = datetime(2026, 7, 29, 14, 0, tzinfo=CEST)
    end = datetime(2026, 7, 29, 23, 0, tzinfo=CEST)
    out = filter_events_by_kickoff(events, start, end)
    names = [e["event"] for e in out]
    assert "C - D" in names
    assert "A - B" not in names
    assert "E - F" not in names


def test_parse_oslo_window_hhmm():
    start, end = parse_oslo_window("14:00", "23:00", day="2026-07-29")
    assert start.hour == 14 and end.hour == 23
    assert start.tzinfo is not None
    assert start.year == 2026 and start.month == 7 and start.day == 29


def test_filter_inclusive_endpoints():
    events = [
        {"event": "edge-start", "kickoff": "2026-07-29T14:00:00+02:00", "markets": []},
        {"event": "edge-end", "kickoff": "2026-07-29T23:00:00+02:00", "markets": []},
    ]
    start = datetime(2026, 7, 29, 14, 0, tzinfo=CEST)
    end = datetime(2026, 7, 29, 23, 0, tzinfo=CEST)
    out = filter_events_by_kickoff(events, start, end)
    assert len(out) == 2


def test_write_collect_outputs(tmp_path, monkeypatch):
    import json
    from nt_bridge import collector as col

    monkeypatch.setattr(col, "ROOT", tmp_path)
    (tmp_path / "nt-betting-tracker" / "inbox" / "odds").mkdir(parents=True)
    (tmp_path / "data" / "odds").mkdir(parents=True)
    (tmp_path / "artifacts").mkdir(parents=True)
    meta = col.write_collect_outputs(
        [{
            "idfoevent": "1",
            "event": "H - A",
            "home": "H",
            "away": "A",
            "sport": "Football",
            "tournament": "Test League",
            "kickoff": "2026-07-29T18:00:00+02:00",
            "is_live": False,
            "markets": [{
                "market": "HUB",
                "outcomes": [
                    {"outcome": "H", "odds": 1.9},
                    {"outcome": "Uavgjort", "odds": 3.4},
                    {"outcome": "A", "odds": 4.0},
                ],
            }],
        }],
        window_from="14:00",
        window_to="23:00",
        live=False,
        day="2026-07-29",
        now=datetime(2026, 7, 29, 12, 36, tzinfo=CEST),
    )
    assert meta["ok"] is True
    assert meta["n_events"] == 1
    assert Path(meta["dump_path"]).is_file()
    assert Path(meta["dump_path"]).name == "current_odds_2026-07-29_1236.txt"
    assert (tmp_path / "data" / "odds" / "latest.json").is_file()
    assert (tmp_path / "artifacts" / "odds_structured.json").is_file()
    assert (tmp_path / "data" / "odds" / "latest_meta.json").is_file()
    colls = list((tmp_path / "data" / "odds" / "collections").glob("collection_*.json"))
    assert len(colls) == 1
    dump_text = Path(meta["dump_path"]).read_text(encoding="utf-8")
    assert "Event: H - A" in dump_text

    # Structured board must match converter SSOT shape (not raw collector fields only)
    board = json.loads((tmp_path / "data" / "odds" / "latest.json").read_text(encoding="utf-8"))
    assert len(board) == 1
    row = board[0]
    assert "competition" in row
    assert "kickoff_iso" in row
    assert row.get("sport_source")  # e.g. inbox_txt
    assert row.get("kickoff_iso") or row.get("kickoff")
    art = json.loads((tmp_path / "artifacts" / "odds_structured.json").read_text(encoding="utf-8"))
    assert art[0].get("sport_source") == row.get("sport_source")
    # Audit collection keeps rich collector payload
    audit = json.loads(colls[0].read_text(encoding="utf-8"))
    assert "events" in audit and audit["events"][0].get("idfoevent") == "1"
    assert audit.get("board_overwritten") is True


def test_write_collect_outputs_empty_preserves_board(tmp_path, monkeypatch):
    """Empty events must not wipe data/odds/latest.json or artifacts board."""
    import json
    from nt_bridge import collector as col

    monkeypatch.setattr(col, "ROOT", tmp_path)
    (tmp_path / "nt-betting-tracker" / "inbox" / "odds").mkdir(parents=True)
    odds_dir = tmp_path / "data" / "odds"
    odds_dir.mkdir(parents=True)
    art = tmp_path / "artifacts"
    art.mkdir(parents=True)

    prior_board = [
        {
            "event": "Keep - Me",
            "sport": "Football",
            "competition": "Prior League",
            "kickoff_iso": "2026-07-29T18:00:00+02:00",
            "sport_source": "inbox_txt",
            "markets": [],
        }
    ]
    prior_json = json.dumps(prior_board, ensure_ascii=False, indent=2) + "\n"
    latest = odds_dir / "latest.json"
    structured = art / "odds_structured.json"
    latest.write_text(prior_json, encoding="utf-8")
    structured.write_text(prior_json, encoding="utf-8")

    meta = col.write_collect_outputs(
        [],
        window_from="14:00",
        window_to="23:00",
        live=False,
        day="2026-07-29",
        now=datetime(2026, 7, 29, 15, 0, tzinfo=CEST),
    )

    assert meta["ok"] is False
    assert meta["n_events"] == 0
    assert meta["n_events_collected"] == 0
    assert meta.get("board_overwritten") is False
    assert meta.get("error") == "empty_collect"
    assert "not overwritten" in (meta.get("note") or "").lower()

    # Prior board intact
    assert latest.read_text(encoding="utf-8") == prior_json
    assert structured.read_text(encoding="utf-8") == prior_json
    board = json.loads(latest.read_text(encoding="utf-8"))
    assert board[0]["event"] == "Keep - Me"

    # Dump + collection meta still written
    assert Path(meta["dump_path"]).is_file()
    assert Path(meta["collection_path"]).is_file()
    assert (odds_dir / "latest_meta.json").is_file()
    coll = json.loads(Path(meta["collection_path"]).read_text(encoding="utf-8"))
    assert coll["n_events"] == 0
    assert coll.get("board_overwritten") is False
