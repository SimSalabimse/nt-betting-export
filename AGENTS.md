# NT Betting Tracker — Grok Build + LuminaNT bridge

Always follow this AGENTS.md by the letter.

## Daily order (mandatory)

1. **Results first** — `inbox/results.txt` (junction from repo root `inbox/`)
   ```bash
   python nt-betting-tracker/scripts/settle_from_results.py
   ```
2. **Then odds** — `inbox/odds/current_odds_*.txt` only after settlements
3. Stage 1 + Stage 2 → portfolio → confirm → log

Never scan new odds while unprocessed results sit in `results.txt`.

## Inbox layout

```
nt-betting-tracker/inbox/     (= repo root inbox/ via junction)
  results.txt                 settlements
  odds/                       current_odds_*.txt dumps
  results_archive/            after --archive
```

## Dual compatibility

| Consumer | Root | Needs |
|----------|------|--------|
| Grok skills | this repo | skills + classic log |
| LuminaNT | **this repo root** | `config.yaml` + `data/` |

## Classic mutators

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending ...
python nt-betting-tracker/scripts/safe_bet_log_edit.py settle_bet ...
python nt-betting-tracker/scripts/settle_from_results.py
python scripts/sync_to_luminant.py          # auto after edit
python scripts/inbox_odds_to_structured.py  # odds board for LuminaNT
```

## Bankroll era

```
Equity = 500 + live terminal P/L (Win/Loss/Void/Refunded/Half*; not Abandoned)
Open risk = sum stakes where Result in {Pending, ConfirmedPlaced}
Liquid = Equity - Open risk
```

## Result vocabulary (open risk)

| Result | Open risk | Settleable (Stage 0) | Realized sample |
|--------|-----------|----------------------|-----------------|
| Pending | Yes | Yes | No |
| ConfirmedPlaced | Yes | Yes | No |
| Abandoned | No | No | No |
| Win / Loss / Void / Refunded / Half* | No | — | Yes |

`settle_bet` / `settle_from_results` settle **Pending and ConfirmedPlaced** (not Pending-only).

## Hard rules

- Min stake **10 NOK**; phase 1A band **10–12** (config)
- Max **2** per category; ≥2 sports/types; **no doubles** in 1A
- Daily risk ~**40 NOK** at 500 equity; portfolio open ≤ **18% liquid**
- Short Notes Rule; complete validate before reply

## Guidelines summary

See **`docs/GUIDELINES_OVERVIEW.md`** for max risk, stake bands, phase ladder, and live interpretation.

## Skills

| Skill | When |
|-------|------|
| `nt-betting-workflow` | Full day: Stage 0 results → odds → portfolio |
| `betting-value-calculator` | EV / stakes |
| `nt-bet-log-manager` | Append / settle |
| `nt-bankroll-tracker` | After log changes |
| `post-settlement-learning-reviewer` | After Stage 0 batch |
| `nt-learning-reviewer` | Patterns / edges |
