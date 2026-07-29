# Task 8 Report: PLACE_THESE + DESK_RUN templates

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `docs/templates/PLACE_THESE_TEMPLATE.md` | Created |
| `docs/templates/DESK_RUN_TEMPLATE.md` | Created |
| `.grok/skills/desk-run/SKILL.md` | Stage 7 references both templates |

## Template sections (DESK_RUN)

- Args (from/to/live/date/hold/odds)
- Stage 0 settle count + learning table (`learn=` per bet)
- can_bet + remaining risk
- Collect meta (n_events, dump path)
- Portfolio table + bet_ids
- place-ack command
- Halt reason if stopped early

Skill must write `outbox/PLACE_THESE.md` and `outbox/DESK_RUN_YYYY-MM-DD.md` each run (copy structure from templates).

## Commit

```text
d5cb70d docs: PLACE_THESE and DESK_RUN output templates
```

Owned files only (no ledger/odds/bets.csv).
