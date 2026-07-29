# Task 7 Report — Live BANKROLL_PLAN + phase equity progress

**Branch:** `feature/skills-luminant-fidelity`  
**Date:** 2026-07-28  
**Status:** DONE

## Summary

Live bankroll plan doc and phase equity progress fields so Lumina can show progress toward the next phase (no longer stuck at 0%).

## Changes

### 1. `nt_bridge/skills_state.py`
- Added `equity_progress_pct(equity, enter, next_enter) -> float`
- Formula: span = next_enter − enter; progress = clamp((equity − enter) / span, 0..1); return round(pct, 1)
- `next_enter is None` or equity ≥ next_enter → 100.0
- Example: equity 531.85, enter 0, next 580 → **91.7**

### 2. `scripts/sync_to_luminant.py`
- **`pick_phase`**: extended phase dict with:
  - `equity_progress_pct` / `progress_pct` (same value)
  - `next_phase_id`
  - `next_phase_enter_equity_nok`
  - `phase_enter_equity_nok`
- **`write_bankroll_plan_doc(figs, phase, risk)`**: rewrites live numbers; preserves `## Manual notes`
- **`write_state`**: returns `risk` dict
- **`sync()`**: calls `write_bankroll_plan_doc` after `write_state`
- Stub for BANKROLL_PLAN includes Manual notes section when file missing

### 3. `docs/BANKROLL_PLAN.md` (generated)
Live block with mode, baseline, equity, pending, liquid, phase, daily cap/remaining, equity progress.

### 4. `tests/test_skills_mode_state.py`
- `test_phase_progress_1a_toward_1b` (531.85 → ~91.7)
- `test_phase_progress_at_next_enter_is_100`
- `test_phase_progress_top_phase_no_next`
- `test_phase_progress_clamped_below_enter`

## Verification

```
pytest tests/test_skills_mode_state.py → 12 passed
sync smoke:
  phase.json: equity_progress_pct=91.7 progress_pct=91.7 next_phase_id=1B
              next_phase_enter_equity_nok=580.0 phase_enter_equity_nok=0.0
  BANKROLL_PLAN.md: Equity 531.85, Phase 1A, progress 91.7% → 1B @ 580.0
```

## Commit

```
feat(state): live BANKROLL_PLAN and phase equity progress for Lumina
```

Files only:
- `scripts/sync_to_luminant.py`
- `nt_bridge/skills_state.py`
- `docs/BANKROLL_PLAN.md`
- `tests/test_skills_mode_state.py`

**No data dirt** (`data/`, bet_log, evidence, inbox) committed.

## STATUS

| Item | Result |
|------|--------|
| equity_progress_pct helper | OK |
| phase.json progress fields | OK (91.7 / 1B / 580) |
| write_bankroll_plan_doc | OK + Manual notes preserve |
| tests | 12 passed |
| commit scoped | code + generated BANKROLL_PLAN only |
