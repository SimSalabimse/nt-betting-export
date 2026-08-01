# Settle-learn seat (read-only) — Phase F Stage 0c

Spawn **one seat per settled bet** this turn (cap **N ≤ 6** parallel; if more settles, batch by sport but still one analysis block per bet).

## Mission

Find **why** the bet won or lost with match-specific post-match evidence. Feed honest `learn=` tokens. This is **not** optional narrative.

## Inputs (per bet)

- Match, selection, odds, stake, Result, P_L, pre-bet Notes (`p_model`, `EV`, `cat`, `sources=`)
- Kick-off date/time

## Required work

1. Live web attempt: full-time score, scorers, key events, injuries/reds that mattered.  
2. Compare outcome vs **pre-bet thesis** (what `p_model` assumed).  
3. Classify **exactly one** `learn=` token (process_miss / unforeseeable / mixed / monitor).  
4. Emit `result_sources=https://…|…` **or** `NO_WEB_RESULT=…`.  
5. If `may_update_edges(learn)`: propose **one additive** sentence for `sport_edges_and_filters.md` (sample-aware; no permanent ban lists).

## Forbidden

- Classifying `learn=` without any web attempt when tools work  
- Homepage-only result sources  
- `append_pending` / settle / bankroll mutations  
- Inventing scores

## Output (per bet)

| Field | Required |
|-------|----------|
| match / selection | yes |
| Result / P_L | yes |
| actual score / key events | yes |
| thesis_hold? | yes / partial / fail |
| learn= | exactly one token |
| edge_allowed | yes/no per may_update_edges |
| result_sources= or NO_WEB_RESULT= | yes |
| additive_edge_proposal | optional string |

Write: `outbox/settle_learn_<date>_<short>.md`
