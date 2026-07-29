### Task 5: Evidence links label + match for UI (A2)

**Files:**
- Modify: `nt_bridge/evidence_from_rounds.py` — `write_evidence_links`
- Modify: `scripts/sync_to_luminant.py` if it has a parallel links writer
- Modify: `tests/test_evidence_sources.py` (add link shape test)

**Interfaces:**
- Each evidence_links.jsonl line must include at least:  
  `bet_id`, `path`, `match`, `selection`, `label` (copy of match), `has_p_model`, `updated_at`, `source`

- [ ] **Step 1: Extend write_evidence_links**

```python
# for each payload
rec = {
    "bet_id": bid,
    "path": f"evidence/{bid}.json",
    "match": payload.get("match") or "",
    "selection": payload.get("selection") or "",
    "label": payload.get("label") or payload.get("match") or bid,
    "has_p_model": payload.get("p_model") is not None,
    "updated_at": _now_iso(),
    "source": "classic_bridge_k18",
}
if payload.get("round_path"):
    rec["round_path"] = payload["round_path"]
```

- [ ] **Step 2: Test**

```python
def test_evidence_links_include_label(tmp_path):
    from nt_bridge.evidence_from_rounds import write_evidence_links
    payloads = [{
        "bet_id": "deadbeef0001",
        "match": "Alpha vs Beta",
        "selection": "HUB: Alpha",
        "label": "Alpha vs Beta",
        "p_model": 0.5,
        "sources": [],
    }]
    state = tmp_path / "state"
    state.mkdir()
    path = write_evidence_links(payloads, state_dir=state)
    line = path.read_text(encoding="utf-8").strip().splitlines()[0]
    import json
    rec = json.loads(line)
    assert rec["label"] == "Alpha vs Beta"
    assert rec["match"] == "Alpha vs Beta"
```

- [ ] **Step 3: Commit**

```powershell
git add nt_bridge/evidence_from_rounds.py tests/test_evidence_sources.py
git commit -m "feat(evidence): expose match label on evidence_links for Lumina list"
```

---

