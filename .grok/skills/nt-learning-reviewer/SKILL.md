---
name: nt-learning-reviewer
description: Use for post-settlement or periodic learning reviews of betting performance. Analyzes settled bets and deep dives to detect patterns, flags insufficient research quality in recent rounds, and proposes additive updates to sport_edges_and_filters.md
---

# NT Learning Reviewer (Local-First)

Periodic or post-settlement review companion to `post-settlement-learning-reviewer`.

## When

- After a settlement batch
- User asks to review learning, update edges, or analyze round performance

## Steps

1. Read local `bet_log.csv`, recent `rounds/`, `sport_edges_and_filters.md`, `current_bankroll.md`
2. Aggregate settled performance by sport / market / category
3. Flag research-quality gaps in recent rounds
4. Propose **additive** edge/filter updates only (sample-size discipline)
5. If user approves, append to `nt-betting-tracker/sport_edges_and_filters.md` and mirror to `docs/` if present

## Output

- Summary stats (hit rate, ROI, sample)
- Promote / pause / monitor recommendations per edge
- Exact markdown blocks for additive updates (or none)

Do not invent hard permanent reject lists. Prefer “monitor” and filters with evidence.
