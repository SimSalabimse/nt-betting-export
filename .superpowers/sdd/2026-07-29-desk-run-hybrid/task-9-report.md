# Task 9 Report: Settle path — learn= classification required

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `.grok/skills/desk-run/SKILL.md` | Stage 0c: required `learn=` table in chat **and** round file; edge gate via `may_update_edges`; block collect until done |
| `.grok/skills/post-settlement-learning-reviewer/SKILL.md` | Required classification table; hard edge gate (`may_update_edges`); structured output includes learning table |

## Decisions

- **`append_note_token` skipped** — optional; working tree already has unclean Notes-column WIP on `safe_bet_log_edit.py` / live bet_log (not committed). Round file remains required SSOT for `learn=` audit; optional Notes append only when clean.
- Edge gate explicitly references `nt_bridge.learning_tags.may_update_edges`.

## Commit

```text
e6771cf feat(learning): desk-run Stage 0 requires learn= classification
```

Owned skill files only (no ledger/odds/bets.csv).
