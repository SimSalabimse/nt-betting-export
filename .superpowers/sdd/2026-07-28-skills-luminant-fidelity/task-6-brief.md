### Task 6: Honest coverage_health + deep_queue (A3)

**Files:**
- Modify: `scripts/sync_to_luminant.py` — replace stub writers with skills-mode builders
- Create: `tests/test_skills_mode_state.py`

**Interfaces:**
- Produces `coverage_health.json`:

```python
{
  "schema_version": 1,
  "source": "classic_skills",
  "mode": "classic_skills",
  "updated_at": iso,
  "shortlist_n": <open pending count>,
  "shortlist_with_deep_n": <open with sources= in notes>,
  "shortlist_deep_pct": float,
  "deep_n": same as shortlist_with_deep_n for skills semantics,
  "deep_survivable_n": deep_n,
  "deep_survivable_pct": 1.0 if deep_n else 0.0,
  "mid_unresearched_n": <open with NO_WEB or neither>,
  "empty_slip_risk": open_n == 0,
  "level": "ok" | "thin",
  "reasons": ["classic skills shortlist — not engine FEH deep queue", ...],
  "force_coverage_active": False,
  "soft_gate": False,
}
```

- Produces `deep_queue.json`:

```python
{
  "schema_version": 1,
  "source": "classic_skills",
  "updated_at": iso,
  "day": "YYYY-MM-DD",
  "deep_queue": [
    {"bet_id": "...", "match": "...", "selection": "...", "grade": "B", "has_web_sources": True}
  ],
  "deep_queue_composition": {
    "n": len(queue),
    "preferred_n": n,
    "short_main_n": 0,
    "preferred_share": 1.0 if n else 0.0,
    "short_main_share": 0.0,
    "meets_preferred_floor": True,
    "meets_short_main_cap": True,
  },
  "preferred_share": ...,
  "short_main_share": 0.0,
}
```

Open set = Result in Pending/ConfirmedPlaced (use existing OPEN_RESULTS / figures helpers).

- [ ] **Step 1: Write failing tests** for builder functions (extract pure functions if needed, e.g. `build_coverage_health(rows)`, `build_deep_queue(rows)` in sync module or small `nt_bridge/skills_state.py`)

Prefer new file `nt_bridge/skills_state.py` to avoid bloating sync:

```python
# nt_bridge/skills_state.py
def build_coverage_health(rows: list[dict], *, now_iso: str) -> dict: ...
def build_deep_queue(rows: list[dict], *, day: str, now_iso: str) -> dict: ...
```

Where `rows` are luminant-shaped dicts with `result`, `match`, `selection`, `bet_id`, `notes`.

- [ ] **Step 2: Implement + call from sync() after rows written**

Replace the stub block that always writes zeros for coverage_health/deep_queue.

- [ ] **Step 3: Learning proposals narrative**

When writing `learning_proposals.json`, set:

```python
"last_narrative": [
  "Skills learning updates sport_edges_and_filters.md (additive).",
  "Lumina mult proposals stay empty until min_sample=10 per bucket; mults locked at 1.0.",
]
```

- [ ] **Step 4: pytest**

```powershell
python -m pytest tests/test_skills_mode_state.py -v
```

- [ ] **Step 5: Commit**

```powershell
git add nt_bridge/skills_state.py scripts/sync_to_luminant.py tests/test_skills_mode_state.py
git commit -m "feat(state): skills-mode coverage_health and deep_queue from open pending"
```

---

