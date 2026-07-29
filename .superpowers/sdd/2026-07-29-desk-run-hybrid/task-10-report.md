# Task 10 Report: Desk-run helper smoke

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `tests/test_desk_run_helpers_smoke.py` | Created — freeform dirty, assert-can-bet fixture, parse_oslo_window+filter, may_update_edges |

## Verification

```text
python -m pytest tests/ -q
→ 126 passed, 3 skipped

python run_nt.py assert-can-bet
→ can_bet=False remaining_risk_nok=… exit 1 (live risk; fixture path covered in unit test)

python run_nt.py collect --from 14:00 --to 15:00 --live no
→ ok=True n_events=0 exit 1 (empty board fail-closed; expected for narrow/off-hours window)

python run_nt.py validate
→ Errors: 0
```

No production code changes; no ledger/odds committed.

## Commit

```text
ff4f567 test: desk-run helper smoke without live research
```
