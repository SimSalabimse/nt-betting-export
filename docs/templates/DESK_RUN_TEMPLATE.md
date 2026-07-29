# DESK_RUN {{YYYY-MM-DD}}

Checklist artifact written by `/desk-run` each full run.

## Args

| Arg | Value |
|-----|-------|
| from | {{FROM}} |
| to | {{TO}} |
| live | {{LIVE}} |
| date | {{DATE}} |
| hold | {{HOLD}} |
| odds | {{ODDS_PATH_OR_none}} |

## Stage 0 — Settle

| Field | Value |
|-------|-------|
| results dirty | yes / no |
| settled count | {{N}} |
| MISS lines | {{MISS_OR_none}} |
| bankroll verified | yes / no |

### Learning table (`learn=` per bet)

| Match | Selection | Result | P/L | learn= | Edge update allowed? | result_sources / NO_WEB_RESULT |
|-------|-----------|--------|-----|--------|----------------------|--------------------------------|
| {{MATCH}} | {{SEL}} | {{RESULT}} | {{PL}} | process_miss \| unforeseeable \| mixed \| monitor | yes only process_miss / process half of mixed | … |

**Learning summary (chat must mirror this):**

- Executive one-liner: {{SUMMARY}}
- Edge proposals: {{NONE_OR_LIST}}

## can_bet

| Field | Value |
|-------|-------|
| can_bet | true / false |
| remaining_risk_nok | {{R}} |
| daily_risk_cap_nok | {{CAP}} |
| halt after learning? | yes if can_bet false |

## Collect meta

| Field | Value |
|-------|-------|
| mode | network collect / --odds / skipped (halt) |
| n_events | {{N_EVENTS}} |
| dump path | `{{DUMP_PATH}}` |
| structured | `data/odds/latest.json` |
| empty board? | fail closed if yes |

## Portfolio + bet_ids

| # | bet_id | Match | Selection | Odds | Stake | EV | sources token |
|---|--------|-------|-----------|------|-------|----|---------------|
| 1 | {{ID}} | … | … | … | … | … | sources=… / NO_WEB=… |

**Logged:** yes / hold / none  
**Diversification:** sports/types listed; max 2/cat OK?

## place-ack

```text
python run_nt.py place-ack --ids {{ID1}},{{ID2}}
```

## Halt reason (if stopped early)

{{none | settle MISS | can_bet false | empty collect | missing args | other}}

## Operator next

1. Place tickets on Oddsen (if logged and not hold).
2. Run place-ack with bet_ids above.
3. LuminaNT → Refresh Data if needed.
