# Task 5 report — Evidence links label + match for UI (A2)

**Branch:** `feature/skills-luminant-fidelity`  
**Date:** 2026-07-28  
**Status:** DONE  
**Commit:** `0393d10` — `feat(evidence): expose match label on evidence_links for Lumina list`

## What changed

### 1. `nt_bridge/evidence_from_rounds.py` — `write_evidence_links`

Each `evidence_links.jsonl` line now includes:

| Field | Value |
|-------|--------|
| `bet_id` | payload bet_id or `"unknown"` |
| `path` | `evidence/{bid}.json` |
| `match` | `payload.match` or `""` |
| `selection` | `payload.selection` or `""` |
| `label` | `payload.label` or `match` or `bid` |
| `has_p_model` | `payload.p_model is not None` |
| `updated_at` | ISO UTC via `_now_iso()` |
| `source` | `"classic_bridge_k18"` |
| `round_path` | **optional** — only when payload has truthy `round_path` |

Previously `match`/`selection` could be `null`, `label` was missing, and `round_path` was always present (often `null`).

### 2. `scripts/sync_to_luminant.py` — inline fallback links

Parallel links writer in the K18 fallback path now emits the same shape (`label`, `has_p_model`, empty-string match/selection defaults) so Lumina list UI does not break if the helper import fails.

### 3. `tests/test_evidence_sources.py`

Added `test_evidence_links_include_label`:

- Writes one payload via `write_evidence_links` into a tmp state dir
- Asserts `label` / `match` / `selection` / `has_p_model` / path / source
- Asserts `round_path` omitted when absent

## Tests

```powershell
python -m pytest tests/test_evidence_sources.py tests/test_pr6_capital_evidence.py -q
```

**Result:** `15 passed in 0.52s`

## Commit contents (no data dirt)

| Path | Action |
|------|--------|
| `nt_bridge/evidence_from_rounds.py` | modified |
| `scripts/sync_to_luminant.py` | modified |
| `tests/test_evidence_sources.py` | modified |

**Not committed:** `data/`, `artifacts/`, `bet_log.csv`, `inbox/`, `evidence/`, `outbox/`, `.superpowers/`.

## Checklist

- [x] Extend `write_evidence_links` with match + label + optional round_path
- [x] Fallback links writer in sync_to_luminant aligned
- [x] Test for label on links
- [x] pytest subset green
- [x] Commit without data dirt
