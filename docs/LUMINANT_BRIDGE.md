# LuminaNT bridge

Point LuminaNT **Tracker repository** at:

`C:\Users\Sander\Documents\GitHub\nt-betting-export`

Requirements met: `config.yaml` + `data/bets.csv` + `data/state/*`.

After classic log edits, run `python scripts/sync_to_luminant.py` (automatic from safe_bet_log_edit.py).

**Note:** CLI buttons that run `python -m nt …` need the full engine repo (`nt-betting-tracker` with `nt/` package). Dashboard, ledger, bankroll, and charts work from this bridge.
