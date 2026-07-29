### Task 2: Parse sources/NO_WEB into evidence (B2)

**Files:**
- Modify: `nt_bridge/evidence_from_rounds.py` — extend `parse_notes_meta` and `build_evidence_payload`
- Create: `tests/test_evidence_sources.py`
- Modify: `scripts/sync_to_luminant.py` only if evidence write path needs `label` on links (see Task 4 if deferred)

**Interfaces:**
- Consumes: notes string  
- Produces: `parse_notes_meta(notes) -> dict` including:
  - existing: `p_model`, `ev`, `grade`
  - new: `sources: list[str]` (URLs)
  - new: `no_web: str | None` (reason)
- Produces: evidence payload with `sources: list[{url, takeaway}]`, `match`, `label` (= match), `selection`

- [ ] **Step 1: Write failing tests**

Create `tests/test_evidence_sources.py`:

```python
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
```

- [ ] **Step 2: Run tests — expect FAIL**

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/test_evidence_sources.py -v
```

Expected: FAIL (missing keys / `label` / NO_WEB handling).

- [ ] **Step 3: Implement parse_notes_meta extensions**

In `parse_notes_meta`:

```python
# after grade parse
out["sources"] = []
out["no_web"] = None
m = re.search(r"sources\s*=\s*([^;]+)", text, re.I)
if m:
    raw = m.group(1).strip()
    out["sources"] = [u.strip() for u in raw.split("|") if u.strip().startswith("http")]
m = re.search(r"NO_WEB\s*=\s*([A-Za-z0-9_\-]+)", text, re.I)
if m:
    out["no_web"] = m.group(1).strip()
```

- [ ] **Step 4: Implement build_evidence_payload source merge**

After round sources / fallback stubs, if `note_meta["sources"]`:

```python
for url in note_meta["sources"]:
    sources.insert(0, {"url": url, "takeaway": "Stage 2 web source"})
```

Elif `note_meta["no_web"]`:

```python
sources.insert(0, {
    "url": "NO_WEB",
    "takeaway": f"Web research not available: {note_meta['no_web']}",
})
```

Set `payload["label"] = match` (same as match).

Ensure `sources` is never empty (keep existing classic_skills_bridge fallback last).

- [ ] **Step 5: Run tests — expect PASS**

```powershell
python -m pytest tests/test_evidence_sources.py -v
```

- [ ] **Step 6: Commit**

```powershell
git add nt_bridge/evidence_from_rounds.py tests/test_evidence_sources.py
git commit -m "feat(evidence): parse sources= and NO_WEB from notes into evidence packs"
```

---

