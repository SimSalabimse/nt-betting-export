# Task 7 Report: `/desk-run` skill (primary orchestrator)

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `.grok/skills/desk-run/SKILL.md` | Created |
| `AGENTS.md` | Daily order leads with desk-run; skills table + CLI helpers |
| `.grok/skills/nt-betting-workflow/SKILL.md` | Full day → desk-run cross-link |
| `nt-betting-tracker/playbook.md` | One-paragraph desk-run entry |

## Skill contract

- YAML name: `desk-run`
- Required: `from`, `to`, `live`
- Optional: `date`, `hold`, `odds`
- Stages 0a–8 with real commands:
  - `settle_from_results.py --archive`
  - `run_nt.py refresh`
  - `run_nt.py assert-can-bet` (exit 1 → stop after learning)
  - `run_nt.py collect --from --to --live`
  - Stage 1–2 research narrative + auto-log via `append_pending` unless `--hold`
  - PLACE_THESE + place-ack checklist
- Learning D, sources rules, anti-patterns (no invent board, no confirm wait, no NT auto-place)

## Commit

```text
3f18953 docs(skill): add /desk-run orchestrator as primary daily entry
```

Owned files only (no ledger/odds/bets.csv).
