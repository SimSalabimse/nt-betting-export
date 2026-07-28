---
name: nt-bet-log-manager
description: Handle all safe modifications to bet_log.csv including append-only for new pending bets decided by Grok, targeted settlement updates, row count validation, and backups. Integrated with nt-betting-workflow. Grok decides; this ensures accurate local tracking.
---

# NT Bet Log Manager (Local-First)

**Purpose**: Single authoritative path for all `bet_log.csv` modifications. Prevents errors; enforces playbook rules.

**When to use**: After autonomous bet decisions in `nt-betting-workflow`, or when the user reports settlements.

## Schema (current live log)

```
Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK
```

Seven columns. **No Notes column** — put research / settlement detail in `nt-betting-tracker/rounds/*.md` (Short Notes Rule).

## Local mutation tool (required)

From project root:

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py validate
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending <date> <match> <selection> <odds> <stake> "<short note for round file only>"
python nt-betting-tracker/scripts/safe_bet_log_edit.py settle_bet <date> <match> <selection> <Win|Loss|Void|Refunded> <p_l_nok>
# Preferred for batch results (Stage 0 — before odds):
python nt-betting-tracker/scripts/settle_from_results.py
```

Results file: `inbox/results.txt` (formats documented in that file). Odds dumps: `inbox/odds/`.

The script:

1. Creates a timestamped backup under `bet_log_archives/`
2. Appends only at bottom (pending) or updates only Result + P_L_NOK (settle)
3. Validates row counts
4. Recalculates `current_bankroll.md` (post-reset: Equity = 500 + live realized P/L only)

## Instructions

1. **Before change**: read `bet_log.csv` and note row count; read `current_bankroll.md`.
2. **New pending bets**: one `append_pending` per bet. Result=`Pending`, P_L empty.
3. **Settlements**: `settle_bet` with exact Date/Match/Selection match on a Pending row.
4. **After change**: re-read last rows + bankroll; write/update the round file.
5. **Never** hand-edit the CSV; never partial overwrites; never delete history rows.

## Integration

- Trigger `nt-bankroll-tracker` behavior is built into the script (`recalc_bankroll`).
- User places bets on Norsk Tipping; Grok logs Pending then settles when results are reported.

## Best practices

History is sacred. Validate before reply. Supports Grok’s autonomous decisions with perfect local records.
