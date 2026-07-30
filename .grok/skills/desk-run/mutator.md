# Mutator — Phase F (sole ledger writer for new Pending)

Only this step (main orchestrator acting as mutator) may append Pending seats after portfolio.

## Inputs

- Final portfolio list from portfolio step (match, selection, odds, stake, Notes)
- `hold` / `dry` flags from desk-run args

## Exploration check (before append)

Confirm portfolio obeys desk-run **Exploration mandate**:

- If research returned a placeable zero/thin seat (EV ≥ explore bar + sources) and daily risk allows ≥1 min stake → **that seat must be in the append list** ahead of filling with only familiar HUB/ML/BTTS/O2.5/GamesTotal.
- Refuse to append a slip that is **2× same familiar `cat`** while another thin placeable was available (orchestrator error — fix portfolio first).
- Notes for explore seats must include `explore=zero|thin` and `cat=`.
- PLACE_THESE must state `explore_status: ok|fail|n/a`.

## Steps

1. **If hold or dry:** write `outbox/PLACE_THESE.md` as **proposed** only (no bet_ids or note “not logged”); emit:

   ```powershell
   python run_nt.py desk-event --stage place_these --status skipped --detail "{\"hold\":true}"
   ```

   Do **not** call `append_pending`. Stop mutator path.

2. For each seat: require `sources=` **or** `NO_WEB=` in Notes; else **drop** seat.

3. **Learning mult apply (optional but default when stable):** read `data/state/learning.json` after a quick refresh if needed. Use **sport × market tree** (not global markets):

   ```python
   import json
   from pathlib import Path
   from nt_bridge.learning_mults import resolve_mults

   learning = json.loads(Path("data/state/learning.json").read_text(encoding="utf-8"))
   r = resolve_mults(learning, sport, selection, odds)  # market leaf under sport
   stake = r["stake_nok"]  # geo-mean sport × sport_market × global band; thin leaf = 1.0
   ```

   Append to Notes: `learn_stake=<stake>; learn_mult_sport=…; learn_mult_market=…; learn_mult_band=…; learn_market_key=…`  
   If all mults are 1.0, stake stays **10**.

4. For each remaining seat:

   ```powershell
   python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending <kickoff_date> <match> <selection> <odds> <stake> "<notes>"
   ```

5. `python run_nt.py refresh`

6. Write `outbox/PLACE_THESE.md` with bet_ids from `data/bets.csv` (Pending rows just logged).

7. Write `outbox/DESK_RUN_YYYY-MM-DD.md`.

8. Events:

   ```powershell
   python run_nt.py desk-event --stage auto_log --status ok --detail "{\"n\":N}"
   python run_nt.py desk-event --stage place_these --status ok
   python run_nt.py desk-event --stage done --status ok
   ```

9. Print place-ack checklist:

   ```text
   python run_nt.py place-ack --ids <id>[,<id>…]
   ```

## Forbidden

- Re-research from scratch (use portfolio numbers)
- Logging seats without sources token
- Letting research seats call this path

## Date law

`Date` = Kick-off calendar day from odds (script resolves when possible).
