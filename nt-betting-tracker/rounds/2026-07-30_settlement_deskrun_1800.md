# Settlement batch — desk-run 2026-07-30 ~18:00 window prep

Settled via `settle_from_results.py --archive` (freeform blocks).

## Outcomes

| Match | Selection | Result | Stake | P/L |
|-------|-----------|--------|-------|-----|
| Tobol Kostanay vs FK Panevezys | Totalt antall mål O/U 2.5: Over 2.5 | Loss | 11 | -11 |
| Atletic Club Escaldes vs FC Vaduz | HUB: FC Vaduz | Win | 11 | +7.7 |
| Atletic Club Escaldes vs FC Vaduz | Begge lag scorer: Nei | Win | 10 | +7.38 |

**Net batch P/L:** +4.08 NOK  
**Equity after:** 529.43 | **Open risk:** 0.00

## Learning table (`learn=` per bet)

| Match | Selection | Result | P/L | learn= | Edge update allowed? | result_sources / NO_WEB_RESULT |
|-------|-----------|--------|-----|--------|----------------------|--------------------------------|
| Tobol Kostanay vs FK Panevezys | O2.5 Over | Loss | -11 | mixed | yes (process half only) | result_sources=https://www.xscores.com/soccer/match/international/tobol-kostanay-vs-fk-panevezys/2026-2027/2805671\|https://www.sofascore.com/football/match/fk-panevezys-fc-tobol/mhcsnfCb |
| Atletic Club Escaldes vs FC Vaduz | HUB: FC Vaduz | Win | +7.7 | monitor | no | result_sources=https://www.flashscore.com/match/football/atletic-escaldes-hQcdh3te/vaduz-G6Ih9GOj/\|https://www.sofascore.com/football/match/atletic-club-escaldes-fc-vaduz/nZsmjp |
| Atletic Club Escaldes vs FC Vaduz | BTTS: Nei | Win | +7.38 | monitor | no | result_sources=https://www.flashscore.com/match/football/atletic-escaldes-hQcdh3te/vaduz-G6Ih9GOj/\|https://www.sofascore.com/football/match/atletic-club-escaldes-fc-vaduz/nZsmjp |

### Classification notes

- **Tobol O2.5 (`mixed`):** Pre-match Notes had `NO_WEB=limited_preview` + generic UEFA page only — thin totals research is a **process** half (should have match-level form/xG before O2.5). Final U2.5 / low total is also ordinary goal variance (**unforeseeable** half). Edge proposal: process half only.
- **Vaduz HUB / BTTS No (`monitor`):** Both cashed with model direction; small sample, no additive edge from wins alone. Note same-match stack (HUB + BTTS) concentrated Andorra/Liechtenstein UEFA path risk.

## Research quality flags

- Tobol O2.5 placed with incomplete Stage 2 web (limited_preview) — flag for future Conference League totals.
- Escaldes/Vaduz sources were stronger (tips.gg + scores24).

## Proposed additive updates (edge-gated)

From Tobol process half only (`may_update_edges=true` for mixed process clause):

```markdown
### Football — Conference League / low-info totals (additive 2026-07-30)
- Do **not** place match O2.5/U2.5 when Stage 2 only has competition homepage + `NO_WEB=limited_preview`.
- Require ≥1 match-level source with recent form / goal rates (Sofascore/Flashscore/club site) before logging totals seats.
```

(Apply only if operator wants edges file edit this turn; not auto-written.)

## Bankroll

- Equity 529.43 | Liquid 529.43 | Pending 0.00 | Phase 1A
- Remaining daily risk cap ~42 NOK after settle
