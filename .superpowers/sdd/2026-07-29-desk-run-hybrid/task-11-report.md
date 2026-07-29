# Task 11 Report: Lumina P1 bridge honesty

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `docs/LUMINANT_LIMITATIONS.md` | Matrix + quick table: desk-run, collect live, Board/Ready soft honesty, Recommend zero mutations, P2 soft-refuse callouts |
| `nt_bridge/commands/research.py` | Board: structured path + `n_events`; collect/desk-run remediation; PLACE_THESE pointer. Ready: open pending sources/NO_WEB inventory |
| `nt_bridge/commands/recommend.py` | desk-run checklist; skills PLACE_THESE only; explicit never append_pending |

## Verification

```text
python -m pytest tests/ -q
→ 126 passed, 3 skipped (incl. test_recommend_invariant)

python run_nt.py research board
→ BOARD_OK … structured_odds: path=data/odds/latest.json n_events=…

python run_nt.py research ready
→ open_pending: N (sources=… NO_WEB=… neither=…)

python run_nt.py recommend --dry-run
→ NO_ENGINE_RECOMMEND; zero ledger mutations; never append_pending
```

Recommend remains zero mutations (`test_recommend_invariant` green). No ledger/odds committed.

## Commit

```text
20d25a9 feat(bridge): Board/Ready/Recommend honesty for desk-run parity P1
```
