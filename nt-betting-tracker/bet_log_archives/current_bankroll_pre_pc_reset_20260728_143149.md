# Current Bankroll (Local Grok Build - Full Data Rule)

**Baseline**: 500.00 NOK (2026-06-28 Full Clean Restart - Locked In)

**IMPORTANT - FULL DATA RULE**: Equity = 500 + realized P/L from `bankroll_archive_up_to_2026_07_01.csv` (non-overlapping keys) + realized P/L from live `bet_log.csv`. Pending stakes are tracked separately and do not change Equity until settlement. NEVER use live-only equity as the authoritative figure when the archive is present.

**Current Equity**: 599.27 NOK
**Total Realized P/L**: 99.27 NOK (archive 53.77 + live 45.50; archive rows counted 47, live realized 162, key-overlap dropped from archive 0)

**Pending at Risk**: 0.00 NOK (0 pending bets)

**Liquid Available**: 599.27 NOK (Equity - Pending)

**Reference (live-only, not authoritative)**: 545.50 NOK

**Last Updated**: 2026-07-28 14:24:59 via `scripts/safe_bet_log_edit.py`

## Verification Checklist
- [x] bet_log.csv row count: 162 data rows
- [x] Full Data Rule equity recomputed
- [x] Pending risk from live Pending stakes only
- [x] Backup policy: timestamped copy in bet_log_archives/ before mutations
- [x] Mutations only via this script (append_pending / settle_bet)

**Single source of bet truth**: `bet_log.csv`
**Derived view**: `current_bankroll.md`
**Round detail**: `rounds/*.md` (Short Notes Rule)
