# Research seat (read-only) — Phase F

Spawn up to **N ≤ 4** concurrent seats. Parent orchestrator assigns candidates.

## Inputs

- 1–3 candidates: match, selection options, odds lines, sport, competition, kick-off
- Optional: `sport_edges_and_filters.md` excerpts for that sport

## Outputs (per seat)

| Field | Required |
|-------|----------|
| match | yes |
| selection | yes (exact NT market string when placing) |
| odds | yes (from board, not invented) |
| stake | yes, ≥ **10 NOK** |
| p_model | yes |
| EV | yes |
| grade | A/B/C |
| cat | HUB / BTTS / TOTALS / ML / HC / GamesTotal / Runline / … |
| sources= or NO_WEB= | **yes** (one of them) |
| reject | true + reason if dropped |

Example Notes token:

```text
p_model=0.60; EV=+0.050; grade=B; cat=GamesTotal; sources=https://example.com/a|https://example.com/b
```

or:

```text
p_model=0.55; EV=+0.04; grade=B; cat=HUB; NO_WEB=timeout
```

## Forbidden

- `append_pending`, `place-ack`, `abandon`, `settle`
- Editing `bet_log.csv` or `data/bets.csv`
- Inventing odds not on the board
- Skipping sources token (prefer **drop seat**)

## Isolation

Prefer `capability_mode=read-only`. No shell mutators.
