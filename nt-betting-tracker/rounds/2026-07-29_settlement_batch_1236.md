# Settlement batch 2026-07-29 (~12:41)

## Settled this turn

| Match | Selection | Odds | Stake | Result | P/L |
|-------|-----------|------|-------|--------|-----|
| Fortaleza EC CE vs Botafogo FC SP | HUB: Fortaleza EC CE | 1.95 | 10 | Win | +9.50 |
| San Diego Padres vs Colorado Rockies | HC -1.5: Padres | 1.85 | 10 | Loss | -10 |
| Higgins, John vs Lisowski, Jack | Vinner: Higgins | 1.47 | 10 | Win | +4.70 |
| Brooksby, Jenson vs Moutet, Corentin | Vinner: Brooksby | 1.92 | 10 | Win | +9.20 |
| Starodubtseva vs Stephens | Vinner: Starodubtseva | 1.40 | 10 | **Correction Win→Loss** | was +4.00 → **-10** |

User freeform in results.txt converted to structured pipe lines (parser has no freeform blocks).
Starodubtseva: user reported misread; corrected terminal row (not open) via backup + direct Result/P_L edit + recalc.

## Bankroll after batch

- Equity: **521.45** NOK (baseline 500 + realized 21.45)
- Open risk: **0**
- Liquid: **521.45**
- Phase 1A; daily remaining ~41.72; can_bet true

## Post-settlement learning (same turn)

### Executive summary
n=5 terminal outcomes this batch (4 fresh + 1 correction). Hits: Fortaleza HUB, Higgins ML, Brooksby ML. Misses: Padres -1.5, Starodubtseva ML (corrected). Net from batch (relative to pre-batch open + correction): equity 522.05 → 521.45 (−0.60). Sample still **well below 8–10** for promote/pause.

### Research quality flags
- Freeform results again required manual structured conversion — process flag (parser gap).
- Starodubtseva settled earlier as Win from misread; correction process worked but **prefer wait for clear freeform before first settle**.

### Pattern insights (monitor only)
- **MLB runline / -1.5 favorites**: Padres -1.5 Loss — continues thin-margin baseball HC variance (n small). Prefer ML or totals with pitchers confirmed.
- **Snooker short ML**: Higgins @ 1.47 Win — mid-short chalk OK when form clear; still monitor vs &lt;1.25 tennis chalk losses.
- **Tennis ML mid-band**: Brooksby @ 1.92 Win supports mid-odds tennis preference over ultra-short juice.
- **Football HUB mid-band**: Fortaleza @ 1.95 Win — no new edge claim.

### Proposed additive updates
None hard (n&lt;8). Optional monitor notes only if appending later:
- Corrected short-tennis loss (Starodubtseva) reinforces short-ML caution.
- MLB -1.5: monitor.

### Next
Stage 1+2 on `current_odds_2026-07-29_*` with daily room ~40 NOK.
