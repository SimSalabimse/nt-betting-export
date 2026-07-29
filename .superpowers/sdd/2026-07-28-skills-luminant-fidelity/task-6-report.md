# Task 6 report — Honest coverage_health + deep_queue (A3)

**Branch:** `feature/skills-luminant-fidelity`  
**Date:** 2026-07-28  
**Status:** DONE  
**Commit:** `d909aae` — `feat(state): skills-mode coverage_health and deep_queue from open pending`

## What changed

### 1. `nt_bridge/skills_state.py` (new)

Pure builders for skills-mode Lumina state (never FEH engine semantics):

| Function | Role |
|----------|------|
| `open_rows(rows)` | Open set = Result Pending / ConfirmedPlaced (case-insensitive) via `ledger.OPEN_RESULTS` |
| `build_coverage_health(rows, *, now_iso)` | Honest shortlist / deep / mid_unresearched counts |
| `build_deep_queue(rows, *, day, now_iso)` | Open picks as preferred queue entries |

**coverage_health semantics:**

- `source` / `mode`: `classic_skills`
- `shortlist_n`: open count
- `shortlist_with_deep_n` / `deep_n` / `deep_survivable_n`: open with `sources=` http URLs in notes
- `mid_unresearched_n`: open with `NO_WEB` or neither (or sources without http)
- `empty_slip_risk`: open_n == 0
- `level`: `thin` if empty or deep share &lt; 0.5; else `ok`
- `reasons` explicitly: not engine FEH deep queue
- `force_coverage_active` / `soft_gate`: False

**deep_queue semantics:**

- `source`: `classic_skills`
- Entries: `bet_id`, `match`, `selection`, `grade` (notes or `research_grade`), `has_web_sources`
- Composition: all preferred (`preferred_n = n`, `short_main_n = 0`)

### 2. `scripts/sync_to_luminant.py`

- Removed stub zero writers for `coverage_health.json` / `deep_queue.json` from `write_state`
- After learning write in `sync()`: call builders on luminant rows and write both JSON files
- `learning_proposals.json` `last_narrative` now:

```text
Skills learning updates sport_edges_and_filters.md (additive).
Lumina mult proposals stay empty until min_sample=10 per bucket; mults locked at 1.0.
```

### 3. `tests/test_skills_mode_state.py` (new)

Eight unit tests covering open-set case-insensitivity, empty/thin, sources vs NO_WEB counts, majority-sourced ok, queue grade/flags, empty queue, research_grade fallback, never FEH source.

## Tests

```powershell
python -m pytest tests/test_skills_mode_state.py -v
```

**Result:** `8 passed in 0.05s`

## Commit contents (no data dirt)

| Path | Action |
|------|--------|
| `nt_bridge/skills_state.py` | created |
| `scripts/sync_to_luminant.py` | modified |
| `tests/test_skills_mode_state.py` | created |

**Not committed:** `data/`, `artifacts/`, `bet_log.csv`, `inbox/`, `evidence/`, `outbox/`, `.superpowers/`.

## Checklist

- [x] Pure builders in `nt_bridge/skills_state.py`
- [x] Open set = Pending + ConfirmedPlaced
- [x] shortlist_with_deep from `sources=` http URLs
- [x] mid_unresearched from NO_WEB / neither
- [x] deep_queue entries with grade + has_web_sources
- [x] source/mode always `classic_skills`
- [x] Wire sync; replace zero stubs
- [x] learning_proposals narrative (edges md + min_sample=10)
- [x] pytest green
- [x] Commit without data dirt
