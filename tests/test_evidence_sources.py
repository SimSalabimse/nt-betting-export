from nt_bridge.evidence_from_rounds import parse_notes_meta, build_evidence_payload


def test_parse_sources_pipe_urls():
    m = parse_notes_meta(
        "p_model=0.55; EV=+0.10; grade=B; "
        "sources=https://example.com/a|https://example.com/b;"
    )
    assert m["sources"] == ["https://example.com/a", "https://example.com/b"]
    assert m.get("no_web") is None


def test_parse_no_web():
    m = parse_notes_meta("p_model=0.5; NO_WEB=timeout;")
    assert m["no_web"] == "timeout"
    assert m.get("sources") in (None, [])


def test_build_evidence_prefers_web_sources():
    row = {
        "bet_id": "abc123",
        "match": "Home vs Away",
        "selection": "HUB: Home",
        "notes": "p_model=0.6; sources=https://news.example/x;",
    }
    payload = build_evidence_payload(row, rounds=[])
    assert payload["match"] == "Home vs Away"
    assert payload.get("label") == "Home vs Away"
    urls = [s["url"] for s in payload["sources"]]
    assert "https://news.example/x" in urls


def test_build_evidence_no_web_flag():
    row = {
        "bet_id": "abc124",
        "match": "A vs B",
        "selection": "ML A",
        "notes": "NO_WEB=no_results;",
    }
    payload = build_evidence_payload(row, rounds=[])
    urls = [s["url"] for s in payload["sources"]]
    assert "NO_WEB" in urls
    take = next(s["takeaway"] for s in payload["sources"] if s["url"] == "NO_WEB")
    assert "no_results" in take
