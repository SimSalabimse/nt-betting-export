"""Learning taxonomy D: learn= tokens and edge-update gate."""

from nt_bridge.learning_tags import (
    LEARN_VALUES,
    format_learn_note,
    may_update_edges,
    parse_learn_token,
)


def test_learn_values_taxonomy():
    assert LEARN_VALUES == frozenset(
        {"process_miss", "unforeseeable", "mixed", "monitor"}
    )


def test_parse_learn():
    assert parse_learn_token("p_model=0.5; learn=process_miss;") == "process_miss"
    assert parse_learn_token("learn=unforeseeable") == "unforeseeable"
    assert parse_learn_token("learn=mixed; grade=B") == "mixed"
    assert parse_learn_token("learn=monitor") == "monitor"
    assert parse_learn_token("p_model=0.5; sources=https://x;") is None
    assert parse_learn_token("") is None
    assert parse_learn_token("learn=bogus") is None
    assert parse_learn_token("learn=PROCESS_MISS") == "process_miss"


def test_edge_gate():
    assert may_update_edges("process_miss") is True
    assert may_update_edges("mixed") is True
    assert may_update_edges("unforeseeable") is False
    assert may_update_edges("monitor") is False
    assert may_update_edges(None) is False
    assert may_update_edges("bogus") is False


def test_format_learn_note():
    s = format_learn_note("process_miss", ["https://example.com/a"])
    assert "learn=process_miss" in s
    assert "https://example.com/a" in s
    assert "result_sources=" in s

    multi = format_learn_note(
        "mixed",
        ["https://example.com/a", "https://example.com/b"],
    )
    assert "learn=mixed" in multi
    assert "https://example.com/a|https://example.com/b" in multi

    no_web = format_learn_note("unforeseeable", None)
    assert "learn=unforeseeable" in no_web
    assert "NO_WEB_RESULT=" in no_web

    empty = format_learn_note("monitor", [])
    assert "learn=monitor" in empty
    assert "NO_WEB_RESULT=" in empty
