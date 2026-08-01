# Settlement — desk-run Stage 0 (before 16:00–21:00)

Operator freeform in `inbox/results.txt` (partial freeform parser hit 1/3; WE + DRX settled via `settle_bet`).

## learn= table

| Match | Selection | Result | P/L | learn= | edge allowed? | result_sources / NO_WEB_RESULT |
|-------|-----------|--------|-----|--------|---------------|--------------------------------|
| Gen.g Esports vs T1 | Kart handikap 2-veis -1.5: T1 +1.5 | Win | +4.5 | learn=monitor | No | result_sources=https://www.sofascore.com/esports/match/t1-geng/IFVcsqMVc\|operator freeform Win +14.50 payout |
| Bilibili Gaming vs Team WE | Kart handikap 2-veis -1.5: Team WE +1.5 | Loss | −10 | learn=mixed | process_miss half only | result_sources=https://www.strafe.com/match/team-we-vs-bilibili-gaming-round-1-lpl-split-3-2026-241ec5/\|operator freeform Loss (BLG 2-0 style sweep risk known) |
| Brion vs DRX | Vinner: DRX | Win | +11.5 | learn=monitor | No | result_sources=https://lol.fandom.com/wiki/DRX\|operator freeform Win +21.50 payout |

**Net this batch:** +4.5 −10 +11.5 = **+6.0** · Equity **526.13** · Open remaining: Mongolz O2.5 maps Pending 10

### Notes
- T1 +1.5 worked as rivalry map-steal structure.
- WE +1.5 failed under heavy BLG fav — expected variance / underdog map cover miss; process half: short sample on MAP_HC dog covers.
- DRX ML paid as priced.

No permanent edge bans. Additive only if process_miss half later shows pattern at n≥8.
