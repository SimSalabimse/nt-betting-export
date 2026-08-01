# Settlement batch — desk-run 2026-07-30 07:00–13:00

| Match | Selection | Result | P/L | learn= | edge allowed? | result_sources |
|-------|-----------|--------|-----|--------|---------------|----------------|
| Padres vs Rockies | Rockies +1.5 @1.67 | Win | +10 | learn=monitor | no | freeform results.txt (user wrote Padres −1.5; matched open Rockies +1.5) |
| Vasco vs Medellin | HUB Vasco @1.47 | Win | +4.7 | learn=unforeseeable | no | freeform 14.70 payout |
| Vasco vs Medellin | BTTS Ja @1.92 | Loss | −10 | learn=mixed | process half only | freeform Loss; first-leg 2–2 suggested BTTS, final no both-score |
| Michelsen vs Mannarino | Games O21.5 @1.75 | Win | +7.5 | learn=unforeseeable | no | freeform 17.50 payout |

**Batch P/L:** +12.20 NOK · **Equity after:** 528.85 · **Open risk:** 0  
**MISS:** 0

## Edge proposals
- **mixed (BTTS Vasco):** process half — do not double HUB+BTTS on same leg solely from first-leg fireworks without second-leg game-state (away need / low block). Additive note only if sample grows; no hard reject list.
- Rockies freeform label mismatch → improve freeform matching docs (not an edge mult).
