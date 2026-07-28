---
name: nt-bankroll-tracker
description: Manage bankroll calculations, pending risk tracking, Equity/Liquid updates, and verification checklist after every bet decision or settlement. Supports nt-betting-workflow by keeping accurate financial state in local files.
---

# NT Bankroll Tracker (Local-First)

## Equity rule (PC reset era 2026-07-28+)

```
Equity = 500 + SUM(realized P_L_NOK in live bet_log.csv)
Pending at Risk = SUM(Stake_NOK where Result = Pending)
Liquid Available = Equity - Pending at Risk
```

Pre-reset archives under `bet_log_archives/` are **historical only** — do not add them into Equity.

## Instructions

After any append or settle (script usually does this):

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py recalc_bankroll
```

Checklist:

- [ ] Row count matches expectation
- [ ] Equity uses live log only (post-reset)
- [ ] Pending matches open Pending stakes
- [ ] Liquid = Equity − Pending

Do not hand-write conflicting Equity figures.
