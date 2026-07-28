---
name: post-settlement-learning-reviewer
description: Use for post-settlement learning reviews of betting performance after settlements are processed and bankroll verified. ALWAYS run in the same turn as the settle batch (Stage 0 or any settle) — not optional. Analyzes settled bets and deep dives to detect patterns, flags research quality gaps in recent rounds, and proposes additive updates to sport_edges_and_filters.md. Trigger after every settle batch same turn, on phrases like post-settlement review, analyze learning from settled bets, update edges from recent outcomes, or flag research gaps.
---

# Post-Settlement Learning Reviewer (Local-First)

**Always after every settle batch in the same turn** (Stage 0 via `settle_from_results`, bridge `settle`, or `settle_bet`). Not optional; do not defer to a later message or only when the batch “feels meaningful.”

Use immediately after settlements are recorded in `bet_log.csv`, the Post-Settlement Deep Dive is in the round file, and bankroll verification via `safe_bet_log_edit.py` / nt-bankroll-tracker has completed. Learning only — no new recommendations. If no bets settled this turn, skip with a one-line note.

## Mandatory fresh state (always first)

Read local files (not GitHub):

- `nt-betting-tracker/bet_log.csv` (settled rows)
- Latest `nt-betting-tracker/rounds/*.md` with the deep dive
- `nt-betting-tracker/current_bankroll.md`
- `nt-betting-tracker/sport_edges_and_filters.md`

Never rely on cached conversation state alone.

## Core analysis

1. **Outcome vs expectation** — EV projection vs Result/P_L; research quality; slippage causes
2. **Pattern detection** — by sport / bet type / edge; only claim patterns with sample ≥ 8–10; else “monitor”
3. **Research quality flags** — missing tools, incomplete Stage 1/2, checklist gaps
4. **Additive-only proposals** to `sport_edges_and_filters.md` (never delete existing edges)

## Structured output (exact order)

1. Executive Summary  
2. Research Quality Flags  
3. Pattern Insights  
4. Proposed Additive Updates (ready-to-paste markdown or “None”)  
5. Bankroll/Process Notes  
6. Next Actions & Handoff  

## Guardrails

- Conservative on small samples
- Evidence-based, additive-only
- Local Successful Edit Workflow if writing edges file
- Stay strictly post-settlement
