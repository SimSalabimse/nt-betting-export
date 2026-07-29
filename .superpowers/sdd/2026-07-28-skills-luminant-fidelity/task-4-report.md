# Task 4 report — Odds rebuild on refresh (A1)

**Branch:** `feature/skills-luminant-fidelity`  
**Date:** 2026-07-28  
**Status:** DONE  
**Commit:** `0c4e061` — `feat(odds): rebuild structured odds when raw inbox dumps are newer`

## What changed

### 1. `nt_bridge/state.py`

- Added `inbox_odds_candidates()` — builds candidate odds dirs from **current** `ROOT` (monkeypatch-friendly for tests).
- `resolve_odds_dir()` now uses `inbox_odds_candidates()` instead of the load-time `INBOX_ODDS_CANDIDATES` list.
- Kept module-level `INBOX_ODDS_CANDIDATES` as back-compat snapshot at import.
- `odds_needs_rebuild()` logic unchanged and verified correct:
  - `False` if no `current_odds*.txt`
  - `True` if structured outputs missing
  - `True` if `max(raw mtime) > max(existing structured mtimes)` for `data/odds/latest.json` and `artifacts/odds_structured.json`

### 2. `nt_bridge/commands/refresh.py`

No code change required. Already:
- Calls `odds_needs_rebuild()` → `run_odds_structured(quiet=True)` when needed
- Always reports `odds_structured` in JSON payload (`rebuilt…` / `skipped…` / failure note)

### 3. `scripts/inbox_odds_to_structured.py`

Meta already listed all scanned `files`. Extended `latest_meta.json` with:
- `newest_raw_file`
- `newest_raw_mtime`
- `newest_raw_mtime_iso`

### 4. `nt_bridge/commands/research.py`

`resolve_odds_path` filename fallback now uses `state.inbox_odds_candidates()` so it tracks patched `ROOT`.

### 5. `tests/test_odds_rebuild.py` (new)

- `test_odds_needs_rebuild_when_raw_newer` — primary A1 assertion
- Also: structured newer → False; missing structured → True; no raw → False; candidates follow ROOT

## Tests

```powershell
python -m pytest tests/test_odds_rebuild.py tests/test_bridge_cli.py -q
```

**Result:** `17 passed in 1.00s`

## Live check (pre-commit, not committed)

On workspace tree at implement time: `odds_needs_rebuild()` was already `True` (raw dumps newer than structured outputs). Refresh path will rebuild when operator runs `python run_nt.py refresh`.

## Commit contents (no data dirt)

| Path | Action |
|------|--------|
| `nt_bridge/state.py` | modified |
| `nt_bridge/commands/research.py` | modified |
| `scripts/inbox_odds_to_structured.py` | modified |
| `tests/test_odds_rebuild.py` | created |

**Not committed:** `data/`, `artifacts/`, `bet_log.csv`, `inbox/`, `evidence/`, `outbox/`, `.superpowers/`.

## Checklist

- [x] Failing-then-green style unit test with tmp ROOT/DATA
- [x] `odds_needs_rebuild` True when raw newer
- [x] refresh already wires K12 rebuild + status field
- [x] latest_meta lists files + newest raw mtime
- [x] pytest subset green
- [x] Commit without data dirt
