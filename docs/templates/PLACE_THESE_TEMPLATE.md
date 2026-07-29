# PLACE_THESE

Classic skills bridge — place on **Norsk Tipping Oddsen manually**, then:

```text
python run_nt.py place-ack --ids <bet_id>[,<bet_id>…]
```

If a ticket was not placed:

```text
python run_nt.py abandon --ids <bet_id> --reason not_placed
```

**Run window:** from=`{{FROM}}` to=`{{TO}}` live=`{{LIVE}}` date=`{{DATE}}`  
**Hold:** `{{HOLD}}` (yes = research only; not logged)

| # | bet_id | Match | Selection | Odds | Stake NOK | EV | Grade | Kick-off date | Notes tokens |
|---|--------|-------|-----------|------|-----------|----|-------|---------------|--------------|
| 1 | {{BET_ID}} | {{MATCH}} | {{SELECTION}} | {{ODDS}} | {{STAKE}} | {{EV}} | {{GRADE}} | {{KO_DATE}} | sources=… or NO_WEB=… |
| — | — | NO BETS | — | — | — | — | — | — | — |

## Notes

- Date on ledger = **Kick-off calendar day** (Europe/Oslo), not session day.
- Min stake 10 NOK; max 2/category; ≥2 sports/types.
- Skills sole pick author — no NT auto-place.
- After place-ack: `python run_nt.py refresh` if Lumina open-risk looks stale (usually auto via edit path).

## Portfolio risk snapshot

| Metric | Value |
|--------|-------|
| Equity | {{EQUITY}} |
| Open risk (pre) | {{OPEN_RISK}} |
| New stakes sum | {{NEW_STAKES}} |
| Remaining daily risk | {{REMAINING_DAILY}} |
