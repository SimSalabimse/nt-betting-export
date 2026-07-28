---
name: nt-betting-workflow
description: Use for full end-to-end betting round processing. ALWAYS process inbox/results.txt settlements before scanning new odds. Stage 1 rough EV + Stage 2 deep research with betting-value-calculator, diversification, min-stake 10 NOK, bet log updates. Activate on results file, new odds in inbox/odds/, or daily round analysis.
---

# NT Betting Workflow (Local-First)

## Mandatory daily order

**Results before odds — never reverse this.**

### Stage 0 — Settlements (do this first)

**Open-risk settle set:** settle rows with Result `Pending` **or** `ConfirmedPlaced`.  
`Abandoned` is not open risk and is not settled here. Do not treat Stage 0 as Pending-only.

1. Read `nt-betting-tracker/inbox/results.txt` (also via root `inbox/results.txt` junction).
2. If there are non-comment result lines:
   ```bash
   python nt-betting-tracker/scripts/settle_from_results.py
   # optional after clean settle:
   python nt-betting-tracker/scripts/settle_from_results.py --archive
   ```
   Or settle each line with `safe_bet_log_edit.py settle_bet …` (matches Pending **or** ConfirmedPlaced).
3. Re-read `bet_log.csv` + bankroll. Confirm open-risk count dropped (Pending + ConfirmedPlaced).
4. If results file is empty/comments only → note “no settlements” and continue.
5. Only then open odds.

### Stage 1 — Rough EV scan (odds only after Stage 0)

Odds path: **`nt-betting-tracker/inbox/odds/current_odds_*.txt`**  
(not the inbox root; results live at inbox root).

Parse every market. Flag rough positive EV (prob × odds > 1.05+) or misprices.

Shortlist **8–15** candidates with rough EV + why. Never skip a major market category.

### Stage 2 — Deep research + calculator (shortlist only)

H2H, injuries, motivation, script, variance. Invoke **betting-value-calculator**.

Hard filters:

- Max **2** bets per category
- ≥ **2** sports or bet types
- Positive EV + stake **≥ 10 NOK**
- Respect phase stake band and daily / portfolio risk caps (`config.yaml` + `current_bankroll.md`)

### Bet placement (on user confirm)

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending <date> <match> <selection> <odds> <stake> "short"
```

Round notes → `nt-betting-tracker/rounds/YYYY-MM-DD_*.md`  
Sync to LuminaNT is automatic via the edit script.

### Post-settlement learning

After Stage 0 settles: **post-settlement-learning-reviewer** + **nt-learning-reviewer** when batch is meaningful.

## Strict rules

- **Stage 0 before Stage 1** always
- Min stake 10 NOK; diversification HARD
- Short Notes Rule — detail in rounds/
- Complete mutate + validate before reply

## Output discipline

End with: Stage 0 (settled N / none), Stage 1/2 status, diversification, risk vs caps, confirm if logging done.
