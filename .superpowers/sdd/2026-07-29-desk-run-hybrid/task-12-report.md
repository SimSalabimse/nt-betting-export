# Task 12 Report: LuminaNT UI copy honesty (skills / desk-run)

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\LuminaNT`

## Goal

User-visible Board / Ready / Recommend (and related Shortlist / Coverage / Help) labels must not claim full engine FEH shortlist behavior when the host is export bridge + skills/`/desk-run`. Odds continues to read structured odds files.

## Grep (Step 1)

| Pattern | Result |
|---------|--------|
| `FEH` | No prior user-visible FEH claim strings in LuminaNT `src/` (engine SSOT / shortlist wording was the real issue). Honest “not engine FEH” labels added where skills mode applies. |
| `engine shortlist` | Not present as literal; Board/Ready implied engine shortlist via “research board · shortlist + coverage”. |
| Misleading engine-only | Ops Recommend “Build place slip”, empty PLACE_THESE “Recommend writes…”, Coverage/Deep “Engine SSOT”, ntSafety “will append Pending”, Help `/daily-run` engine deep queue. |

## Changes (Step 2)

| Path | Honesty update |
|------|----------------|
| `src/views/Ops.tsx` | Board/Ready/Recommend command hints; bridge/skills banner under Core path; empty outbox → skills/`desk-run` write PLACE_THESE; Recommend = guidance only |
| `src/lib/ntSafety.ts` + test | Live Recommend confirm: **does not append Pending**; skills/`desk-run` author PLACE_THESE |
| `src/components/research/CoverageHealthPanel.tsx` | Source-aware subtitle: `classic_skills` / not engine FEH when source matches |
| `src/components/research/DeepQueuePanel.tsx` | Same classic_skills honesty; empty → desk-run Stage 1–2 |
| `src/lib/emptySlip.ts` | Process-miss / no-research / honest-no-edge copy → desk-run / skills, not engine recommend invents picks |
| `src/lib/coverageChip.ts` | Missing coverage tip → desk-run / refresh classic_skills |
| `src/components/research/ShortlistBoard.tsx` | Header: skills/desk-run PLACE_THESE |
| `src/components/layout/HelpOverlay.tsx` | Daily flow + COV chip + `/desk-run` primary skill |
| `src/views/Odds.tsx` | Empty state: structured paths (`data/odds/latest.json` / `artifacts/odds_structured.json`) + collect/desk-run |
| `src/views/Evidence.tsx` | sources= notes + PLACE_THESE; Ops Recommend guidance only |
| `README.md` | Hybrid host / skills-desk-run honesty paragraph |

**Constraint respected:** label/skills-mode honesty only; no engine port. Odds loader paths unchanged (still prefers newer of `data/odds/latest.json` vs `artifacts/odds_structured.json` in Tauri).

## Verification

```text
npm test -- --run src/lib/ntSafety.test.ts
→ 6 passed
```

## Commit (LuminaNT)

```text
7a41808 docs(ui): skills/desk-run honest labels for board/ready/recommend
```

Unrelated local edits (`analytics.ts`, `charts.ts`, `Dashboard.tsx`, era-day tests) left unstaged.

## Short status

**Done.** Board/Ready/Recommend UI copy is bridge + classic_skills / desk-run honest; Recommend no longer claims slip generation or Pending append; Odds still documents structured odds files.
