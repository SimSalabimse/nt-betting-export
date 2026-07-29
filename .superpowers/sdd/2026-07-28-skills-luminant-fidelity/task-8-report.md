# Task 8 Report — Docs matrix + full regression

**Branch:** `feature/skills-luminant-fidelity`  
**Date:** 2026-07-28  
**Status:** DONE  
**Commit:** `e23ce57` — `docs: update Lumina fidelity matrix for skills-mode state panels`

## Summary

Updated the Lumina bridge fidelity matrix and CLI shim notes to document skills-mode state panels (odds rebuild, evidence labels/sources, coverage/deep_queue shortlist semantics, learning mult lock + edges file, live BANKROLL_PLAN/phase progress, POST_SETTLE_LEARNING_REQUIRED). Full pytest suite green.

## Changes

### 1. `docs/LUMINANT_LIMITATIONS.md`

**Bridge fidelity matrix** — new/updated rows:

| Capability | Fidelity note |
|------------|---------------|
| Odds board | `refresh` rebuilds structured when raw `current_odds*.txt` mtime newer than structured outputs |
| Coverage Health | **skills shortlist semantics** (`classic_skills`); open Pending+ConfirmedPlaced; deep share from `sources=` vs `NO_WEB` — not empty FEH mystery |
| Deep queue | **skills shortlist semantics**; open picks with match/selection/grade/`has_web_sources` |
| Learnings | mult lock `min_sample=10`; proposals empty; narrative → `sport_edges_and_filters.md` |
| Evidence | match/label/selection on links; `sources=` / `NO_WEB=` into pack `sources[]` |
| Bankroll plan / phase progress | live `BANKROLL_PLAN.md` + `equity_progress_pct` on sync |
| Ops Settle / SettleDesk | `POST_SETTLE_LEARNING_REQUIRED` after successful settle batch |
| Ops refresh | dual-ledger + conditional odds + evidence/coverage/deep_queue/learning/bankroll plan |

**Feature quick table** aligned with the same rows.

**Settle section** — expanded same-turn learning banner wording (dry-run / zero settles do not print banner).

**New subsection** — Coverage Health / Deep queue (skills mode) table.

**Learnings min 10** — plus skills edges file note.

**After sync / refresh** — documents full skills-mode rebuild surface.

### 2. `docs/LUMINANT_CLI_SHIM.md`

`refresh` row extended: raw-vs-structured mtime paths; evidence match/label + sources/NO_WEB; coverage/deep_queue `classic_skills`; learning min_sample=10; live BANKROLL_PLAN / phase equity progress.

## Verification

### Full regression

```powershell
python -m pytest tests/ -q
```

**Result:** `87 passed in 2.57s`

### Commit scope (no data dirt)

| Path | Action |
|------|--------|
| `docs/LUMINANT_LIMITATIONS.md` | modified |
| `docs/LUMINANT_CLI_SHIM.md` | modified |

**Not committed:** `data/`, `artifacts/`, `evidence/`, `inbox/`, `bet_log.csv`, `outbox/`, `.superpowers/`.

### Manual operator checklist (smoke notes)

| Check | Notes |
|-------|-------|
| `python run_nt.py refresh` after newest odds | Documented: rebuild when raw newer |
| Lumina Refresh Data | Operator step after refresh |
| Evidence list match names | Matrix: match/label on `evidence_links.jsonl` |
| Coverage/deep queue non-zero if open pending | Matrix: classic_skills shortlist from open set |
| BANKROLL_PLAN equity matches status | Matrix: live rewrite on sync |

Live Lumina UI click-through left to operator environment; docs + automated suite cover this task’s deliverable.

## Checklist

- [x] Fidelity matrix rows: odds / evidence / coverage / deep_queue / learning / bankroll plan / settle banner
- [x] CLI shim refresh/odds notes updated
- [x] Full pytest green (`87 passed`)
- [x] Commit docs only, message as specified
- [x] No data dirt in commit

## STATUS COMMIT SUMMARY

| Item | Result |
|------|--------|
| **STATUS** | DONE |
| **COMMIT** | `e23ce57` `docs: update Lumina fidelity matrix for skills-mode state panels` |
| **pytest** | `87 passed in 2.57s` |
| **Files** | 2 docs only |
| **Data dirt** | none in commit |
