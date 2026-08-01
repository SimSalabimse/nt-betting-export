# Settlement — desk-run 2026-07-31 ~02:00 window prep

Settled via `settle_from_results.py --archive` (freeform).

## Outcomes

| Match | Selection | Result | Stake | P/L |
|-------|-----------|--------|-------|-----|
| Prozorova, Tatiana vs Stearns, Peyton | Totalt antall games 21.5: Over 21.5 | Loss | 10 | -10 |

**Net batch:** −10.00 NOK · Equity after: **550.13** · Open risk: **30.00**

## Learning table (`learn=` per bet)

| Match | Selection | Result | P/L | learn= | Edge update allowed? | result_sources / NO_WEB_RESULT |
|-------|-----------|--------|-----|--------|----------------------|--------------------------------|
| Prozorova vs Stearns | O21.5 games | Loss | -10 | mixed | yes (process half only) | result_sources=https://www.wtatennis.com/\|https://www.sofascore.com/tennis |

### Notes

- **mixed:** GamesTotal thesis (long R1s → Over 21.5) can fail in straight-set short match (variance / under path) = unforeseeable half; sample still thin for GamesTotal (process: do not stack 2× same GamesTotal when other novel seats exist — already skill rule).
- **Edge proposals:** none hard; monitor tennis GamesTotal O21.5 hit rate (n small). `may_update_edges` only process half — optional additive: prefer Over only when both players recent 3-set rate high AND market line soft vs US totals.

## Bankroll

Equity 550.13 | Pending 30 | Liquid 520.13 | Phase 1A
