# Task 3 report — Settle → learning always

**Branch:** `feature/skills-luminant-fidelity`  
**Date:** 2026-07-28  
**Status:** DONE

## What changed

### 1. `nt-betting-tracker/scripts/settle_from_results.py`

After `Done. settled=…` and when `ok > 0 and not args.dry_run`, print:

```
POST_SETTLE_LEARNING_REQUIRED: run post-settlement-learning-reviewer (+ nt-learning-reviewer if edges change) in this same operator turn before new odds Stage 1.
```

No auto-LLM; agent/operator still runs the skill same turn.

### 2. `docs/LUMINANT_LIMITATIONS.md`

Under **SettleDesk / settle (bridge)**, added one bullet: skills desk must run post-settlement learning same turn after successful settle; script prints `POST_SETTLE_LEARNING_REQUIRED`.

### 3. `AGENTS.md`

No edit — fidelity checklist item 8 already requires same-turn `post-settlement-learning-reviewer` (+ `nt-learning-reviewer` if edges change).

### 4. `nt-betting-tracker/playbook.md`

No edit — already documents always-same-turn post-settlement learning (Task 1).

## Smoke

```powershell
python nt-betting-tracker/scripts/settle_from_results.py --dry-run
```

Result: `No result lines to process (file empty or comments only).` — exit 0.  
`POST_SETTLE_LEARNING_REQUIRED` **not** printed (empty results / no settles; condition requires `ok > 0` and not dry-run).

## Commit

- Message: `docs+chore: require same-turn post-settlement learning after settle`
- Staged only: `settle_from_results.py`, `LUMINANT_LIMITATIONS.md`
- **Not** committed: data dirt (`data/`, bet_log, inbox, evidence, outbox)

## Checklist

- [x] Footer after successful settle when not dry-run
- [x] Dry-run / empty does not print banner
- [x] Limitations settle note
- [x] AGENTS already covered
- [x] No data dirt in commit
