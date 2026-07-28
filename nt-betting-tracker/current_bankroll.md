# Current Bankroll (Local Grok Build - 2026-07-28 PC reset)

**Baseline**: 500.00 NOK (2026-07-28 PC reset - locked in)

**Equity rule**: Equity = 500 + SUM(realized P_L_NOK in live `bet_log.csv`).
Pre-reset files under `bet_log_archives/` are historical only and do not affect Equity.

**Current Equity**: 515.60 NOK
**Total Realized P/L**: 15.60 NOK (3 settled rows)

**Pending at Risk**: 35.00 NOK (3 pending bets)

**Liquid Available**: 480.60 NOK (Equity - Pending)

**Last Updated**: 2026-07-28 19:53:29 via `scripts/safe_bet_log_edit.py`

## Verification Checklist
- [x] bet_log.csv row count: 6 data rows
- [x] Equity from live log only (post-reset era)
- [x] Pending risk from live Pending stakes only
- [x] Backup policy: timestamped copy in bet_log_archives/ before mutations
- [x] Mutations only via this script (append_pending / settle_bet)

**Single source of bet truth**: `bet_log.csv`
**Derived view**: `current_bankroll.md`
**Round detail**: `rounds/*.md` (Short Notes Rule)
