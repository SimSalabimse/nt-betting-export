# PLACE_THESE

Classic skills bridge — place on **Norsk Tipping Oddsen manually**, then:

```text
python run_nt.py place-ack --ids e53fa3e2cf6f,2793ca0bf788,aa5eddf96671,499843d02317
```

If a ticket was not placed:

```text
python run_nt.py abandon --ids <bet_id> --reason not_placed
```

**Run window:** from=`22:10` to=`01:00` live=`yes` date=`2026-07-29`  
**Hold:** no — auto-logged Pending (place mode B)

| # | bet_id | Match | Selection | Odds | Stake NOK | EV | Grade | Kick-off date | Status |
|---|--------|-------|-----------|------|-----------|----|-------|---------------|--------|
| 1 | e53fa3e2cf6f | CR Vasco da Gama RJ vs Independiente Medellin | HUB: CR Vasco da Gama RJ | 1.47 | 10 | +0.058 | B | 2026-07-30 | **PLACE NOW** |
| 2 | 2793ca0bf788 | CR Vasco da Gama RJ vs Independiente Medellin | Begge lag scorer: Ja | 1.92 | 10 | +0.056 | B | 2026-07-30 | **PLACE NOW** |
| 3 | aa5eddf96671 | Michelsen, Alex vs Mannarino, Adrian | Totalt antall games 21.5: Over 21.5 | 1.75 | 10 | +0.050 | B | 2026-07-30 | **PLACE NOW** |
| 4 | 499843d02317 | San Diego Padres vs Colorado Rockies | Handikap 2-veis -1.5 (inkludert ekstra innings): Colorado Rockies +1.5 | 1.67 | 10 | +0.085 | B | 2026-07-29 | **PLACE NOW** |

## Notes

- All four seats auto-logged as **Pending** with `sources=` (desk-run place mode B).
- Min stake 10 NOK; cats: HUB, BTTS, GamesTotal, Runline; sports: Football, Tennis, Baseball.
- No NT auto-place — operator places on Oddsen, then place-ack.

### Sources
1. Vasco HUB: https://www.sportsmole.co.uk/football/vasco/preview/vasco-vs-medellin-prediction-team-news-lineups_602005.html | https://www.sportytrader.com/en/betting-tips/vasco-da-gama-independiente-medellin-361645/
2. Vasco BTTS: https://www.sportytrader.com/en/betting-tips/vasco-da-gama-independiente-medellin-361645/ | https://scores24.live/en/soccer/m-27-07-2026-vasco-da-gama-independiente-medellin-prediction
3. Michelsen O21.5: https://www.sportskeeda.com/tennis/alex-michelsen-vs-adrian-mannarino-preview-head-to-head-odds-prediction-betting-tips-mubadala-dc-open-2026 | https://lastwordonsports.com/tennis/2026/07/28/atp-washington-predictions-fritz-majchrzak/
4. Rockies +1.5: https://pickdawgz.com/mlb-picks/colorado-rockies-vs-san-diego-padres-prediction-7-29-2026-todays-mlb-picks/ | https://www.thespread.com/mlb-articles/rockies-vs-padres-prediction-july-29-can-san-diego-win-5-in-a-row/

## Portfolio risk snapshot

| Metric | Value |
|--------|-------|
| Equity | 516.65 |
| Open risk | 40.00 |
| New stakes sum | 40.00 |
| Remaining daily risk | ~1.33 (can_bet=false — room full) |
