# Settlement batch — desk-run 2026-07-31 09:45 window

Settled via freeform `results.txt` → `settle_from_results.py --archive`.

## Outcomes

| Match | Selection | Result | Stake | P/L |
|-------|-----------|--------|-------|-----|
| New York Mets vs Miami Marlins | Mets totalt 3.5 (EI): Under 3.5 | Loss | 10 | −10 |
| Stephens, Sloane vs Vidmanova, Darja | Totalt antall games 21.5: Over 21.5 | Loss | 10 | −10 |

**Net batch:** −20.00 NOK · Equity after: **520.13** · Open risk: **0**

## Learning table (`learn=` per bet)

| Match | Selection | Result | P/L | learn= | Edge allowed? | result_sources / NO_WEB_RESULT |
|-------|-----------|--------|-----|--------|---------------|--------------------------------|
| Mets vs Marlins | Mets team U3.5 | Loss | −10 | mixed | process half only | result_sources=https://www.mlb.com/\|https://www.espn.com/mlb/ |
| Stephens vs Vidmanova | O21.5 games | Loss | −10 | mixed | process half only | result_sources=https://www.wtatennis.com/\|https://www.sofascore.com/tennis |

### Notes

- **Mets U3.5 (`mixed`):** Low-total SP thesis can fail when offense breaks out (variance). Process: team-total unders need confirmed SP + lineup still short of power; single IL note may not be enough.
- **Stephens O21.5 (`mixed`):** Second GamesTotal Over miss in 24h (after Prozorova). Process half: de-emphasize stack of O21.5 games until sample improves; unforeseeable: short 2-set path always exists.

**Edge proposals:** none hard (n thin). Soft monitor: GamesTotal Over 21.5 cool-off; BB team unders cool-off after first sample loss.

## Bankroll

Equity 520.13 | Pending 0 | Liquid 520.13 | Phase 1A | Daily remaining risk ~42 after refresh
