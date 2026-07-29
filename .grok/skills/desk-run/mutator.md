# Mutator — Phase F (sole ledger writer for new Pending)

Only this step (main orchestrator acting as mutator) may append Pending seats after portfolio.

## Inputs

- Final portfolio list from portfolio step (match, selection, odds, stake, Notes)
- `hold` / `dry` flags from desk-run args

## Steps

1. **If hold or dry:** write `outbox/PLACE_THESE.md` as **proposed** only (no bet_ids or note “not logged”); emit:

   ```powershell
   python run_nt.py desk-event --stage place_these --status skipped --detail "{\"hold\":true}"
   ```

   Do **not** call `append_pending`. Stop mutator path.

2. For each seat: require `sources=` **or** `NO_WEB=` in Notes; else **drop** seat.

3. For each remaining seat:

   ```powershell
   python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending <kickoff_date> <match> <selection> <odds> <stake> "<notes>"
   ```

4. `python run_nt.py refresh`

5. Write `outbox/PLACE_THESE.md` with bet_ids from `data/bets.csv` (Pending rows just logged).

6. Write `outbox/DESK_RUN_YYYY-MM-DD.md`.

7. Events:

   ```powershell
   python run_nt.py desk-event --stage auto_log --status ok --detail "{\"n\":N}"
   python run_nt.py desk-event --stage place_these --status ok
   python run_nt.py desk-event --stage done --status ok
   ```

8. Print place-ack checklist:

   ```text
   python run_nt.py place-ack --ids <id>[,<id>…]
   ```

## Forbidden

- Re-research from scratch (use portfolio numbers)
- Logging seats without sources token
- Letting research seats call this path

## Date law

`Date` = Kick-off calendar day from odds (script resolves when possible).
