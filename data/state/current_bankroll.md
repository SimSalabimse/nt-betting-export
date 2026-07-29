# Current Bankroll (Local Grok Build - 2026-07-28 PC reset)

**Baseline**: 500.00 NOK (2026-07-28 PC reset - locked in)

**Equity rule**: Equity = 500 + SUM(realized P_L_NOK in live `bet_log.csv`).
Pre-reset files under `bet_log_archives/` are historical only and do not affect Equity.

**Current Equity**: 516.65 NOK
**Total Realized P/L**: 16.65 NOK (18 settled rows)

**Pending at Risk**: 40.00 NOK (4 open bets: Pending + ConfirmedPlaced)

**Liquid Available**: 476.65 NOK (Equity - open risk)

**Last Updated**: 2026-07-29 22:08:48 via `scripts/safe_bet_log_edit.py`

## Verification Checklist
- [x] bet_log.csv row count: 28 data rows
- [x] Equity from live log only (post-reset era)
- [x] Open risk from Pending + ConfirmedPlaced stakes (Abandoned excluded)
- [x] Backup policy: timestamped copy in bet_log_archives/ before mutations
- [x] Mutations only via this script (append_pending / settle_bet / place_ack / abandon)

**Single source of bet truth**: `bet_log.csv`
**Derived view**: `current_bankroll.md`
**Round detail**: `rounds/*.md` (Short Notes Rule)
