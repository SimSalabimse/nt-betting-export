---
name: nt-bankroll-tracker
description: Manage bankroll calculations, pending risk tracking, Equity/Liquid updates, and verification checklist after every bet decision or settlement. Supports nt-betting-workflow by keeping accurate financial state in local files.
---

# NT Bankroll Tracker (Local-First)

## Equity rule (PC reset era 2026-07-28+)

```
Equity = 500 + SUM(realized P_L_NOK in live bet_log.csv)
  where Result is terminal (Win/Loss/Void/Refunded/HalfWin/HalfLoss)
  — Abandoned is NOT realized and does NOT change Equity

Open risk (Pending at Risk) = SUM(Stake_NOK where Result in {Pending, ConfirmedPlaced})
  — Abandoned is NOT open risk

Liquid Available = Equity - Open risk
```

Pre-reset archives under `bet_log_archives/` are **historical only** — do not add them into Equity.

### Result / open-risk taxonomy

| Result | Counts as open risk | Counts as realized P/L |
|--------|---------------------|------------------------|
| Pending | Yes | No |
| ConfirmedPlaced | Yes | No |
| Abandoned | No | No |
| Win / Loss / Void / Refunded / Half* | No | Yes |

## Instructions

After any append or settle (script usually does this):

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py recalc_bankroll
```

Checklist:

- [ ] Row count matches expectation
- [ ] Equity uses live log only (post-reset); Abandoned excluded from realized
- [ ] Open risk matches Pending + ConfirmedPlaced stakes
- [ ] Liquid = Equity − open risk

Do not hand-write conflicting Equity figures.
