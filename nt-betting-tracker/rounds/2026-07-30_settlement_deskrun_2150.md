# Settlement batch — desk-run 2026-07-30 ~21:50

Settled via `settle_from_results.py --archive` (freeform). **4/4 wins.**

## Outcomes

| Match | Selection | Result | Stake | P/L |
|-------|-----------|--------|-------|-----|
| Hradec Kralove vs Tromsø | Uavgjort tilbakebetales: Hradec Kralove | Win | 10 | +13.0 |
| Tampa Bay Rays vs Texas Rangers | Vinner (EI): Tampa Bay Rays | Win | 10 | +4.8 |
| Derry City vs HNK Rijeka | HUB: HNK Rijeka | Win | 10 | +6.7 |
| Gent vs LNZ Cherkasy | Totalt antall mål O/U 2.5: Under 2.5 | Win | 10 | +6.2 |

**Net batch P/L:** +30.70 NOK  
**Equity after:** 560.13 | **Open risk:** 0.00

## Learning table (`learn=` per bet)

| Match | Selection | Result | P/L | learn= | Edge update allowed? | result_sources / NO_WEB_RESULT |
|-------|-----------|--------|-----|--------|----------------------|--------------------------------|
| Hradec vs Tromsø | DNB Hradec | Win | +13 | monitor | no | result_sources=https://www.uefa.com/uefaeuropaleague/match/2048751--hradec-kralove-vs-tromso/\|https://www.flashscore.com/ |
| Rays vs Rangers | Rays ML (EI) | Win | +4.8 | monitor | no | result_sources=https://www.mlb.com/rays\|https://www.espn.com/mlb/ |
| Derry vs Rijeka | HUB Rijeka | Win | +6.7 | monitor | no | result_sources=https://www.uefa.com/uefaconferenceleague/match/2048768--derry-vs-rijeka/\|https://www.flashscore.com/ |
| Gent vs LNZ | U2.5 | Win | +6.2 | monitor | no | result_sources=https://www.uefa.com/\|https://www.skysports.com/football/aa-gent-vs-lnz-cherkasy/558309 |

### Classification notes

- All four **wins** with pre-match thesis direction → **`learn=monitor`** (small n per family; first **DNB** sample n=1 win — do not promote hard edge yet).
- **No process_miss** on this batch; research depth adequate on all four.
- **Edge proposals:** none (`may_update_edges` false for monitor).

## Research quality flags

- DNB first sample cashed — continue logging DNB when EV/structure support, still small-n.
- Gent U2.5 hit after 0–0 first-leg thesis — still respect totals caution in quals (n small).
- Rays SP mismatch thesis realized — monitor BB ML quality gap only.

## Proposed additive updates

**None** (all monitor).

## Bankroll

- Equity 560.13 | Liquid 560.13 | Pending 0.00 | Phase 1A
