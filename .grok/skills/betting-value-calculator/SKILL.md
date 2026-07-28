---
name: betting-value-calculator
description: Use for all EV calculations staking suggestions portfolio math and min-stake enforcement on betting odds. Activate on value bet identification stake sizing or math verification steps in any betting workflow. Include when processing odds files or deep research on high-EV candidates.
---

# Betting Value Calculator

## Core Formulas (use these exactly)

Calculate single-bet EV exactly as (estimated_true_probability × decimal_odds) − 1. Report as percentage and absolute.

Implied probability from market odds is 1 / decimal_odds (note overround if multiple outcomes sum >1).

For overround adjustment if needed: normalize probs so they sum to 1.

## Portfolio and Diversification Math

Compute blended portfolio EV as weighted average of individual EVs (use stake weights).

Track category counts: max 2 bets per category (e.g. HUB win, BTTS, player to score, corners, cards) and require at least 2 different sports or bet types per portfolio.

Flag any violation immediately.

## Staking Rules (enforce strictly)

Base stake suggestions on flat 1-2% of liquid bankroll or fractional Kelly (0.25 × (EV / odds-1) × bankroll) but never below hard minimum 10 NOK.

If calculated stake < 10 NOK then either raise to 10 NOK (if bankroll allows and EV positive) or skip the bet entirely and note reason.

Always cross-check current liquid available from current_bankroll.md before sizing.

Output a clear markdown table for every analyzed bet: Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category

## Integration with nt-betting-workflow

Run this calculator on every candidate from Stage 1 rough scan before any deep research or recommendation.

Re-run after any odds movement or new info in Stage 2.

Provide EV ranges (optimistic/base/conservative) when true prob is uncertain.

Never propose a bet without full table output from this calculator.

Include variance notes for high-variance bets (e.g. player props, correct score).

## Post-Calc Validation

After every use verify: all EVs positive for recommended bets, diversification satisfied, min stake respected, bankroll not over-committed (pending risk + new stakes < 20-25% liquid typically).

## Output Format

Always end with explicit "EV/ Stake calculations complete. Ready for portfolio construction or user confirmation." 

Use KaTeX for any formulas if rendered.