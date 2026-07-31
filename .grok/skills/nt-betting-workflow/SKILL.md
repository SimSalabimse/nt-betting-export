---
name: nt-betting-workflow
description: Use for Stage 1–2 research detail and partial betting rounds. ALWAYS process inbox/results.txt settlements before scanning new odds. Stage 1 rough EV + Stage 2 deep research with mandatory live web attempt (sources= or NO_WEB= on Notes), betting-value-calculator, diversification, min-stake 10 NOK, bet log updates. After every settle batch same turn run post-settlement-learning-reviewer. For a full day with kick-off window (from/to/live), prefer desk-run. Activate on results file, new odds in inbox/odds/, or daily round analysis.
---

# NT Betting Workflow (Local-First)

## Full day → desk-run

When the operator wants a **full day run** with an explicit kick-off window (`from`, `to`, `live`), use skill **`desk-run`** (`/desk-run`) as the primary orchestrator (settle → learn D → can_bet halt → collect → this workflow’s Stage 1–2 → auto-log → PLACE_THESE + place-ack). This skill remains the Stage 1–2 narrative detail and the fallback for partial days (settle-only, research-only, already-collected odds).

## Mandatory daily order

**Results before odds — never reverse this.**

### Stage 0 — Settlements (do this first)

**Open-risk settle set:** settle rows with Result `Pending` **or** `ConfirmedPlaced`.  
`Abandoned` is not open risk and is not settled here. Do not treat Stage 0 as Pending-only.

1. Read `nt-betting-tracker/inbox/results.txt` (also via root `inbox/results.txt` junction).
2. **Freeform multi-line blocks are the default user format** (also pipe/CSV). Parser must accept both.
3. If there is non-comment content:
   ```bash
   python nt-betting-tracker/scripts/settle_from_results.py --archive
   ```
   Or settle each with `safe_bet_log_edit.py settle_bet …` (Pending **or** ConfirmedPlaced).
4. Re-read `bet_log.csv` + bankroll. Confirm open-risk count dropped.
5. **Surface settlement table + post-settlement learning summary in the user reply** (never silent).
6. If results file is empty/comments only → note “no settlements” and continue.
7. Only then open odds.

### Stage 1 — Rough EV scan (odds only after Stage 0)

Odds path: **`nt-betting-tracker/inbox/odds/current_odds_*.txt`**  
(not the inbox root; results live at inbox root).

Parse every market. Flag rough positive EV (**prob × odds &gt; 1.05+**, ~+5%+) or misprices.

Shortlist **8–15** candidates with rough EV + why. Never skip a major market category.

### Stage 2 — Deep research + calculator (shortlist only)

H2H, injuries, motivation, script, variance. Invoke **betting-value-calculator**.

**Mandatory live web attempt per shortlisted pick** (best-effort: web_search / browse / Firecrawl as available).  
**Web is for evidence (`sources=`) — not a hard veto.** Do **not** reject solely because NT is shorter than US/Pinnacle/open books; that is a risk note only.

Before portfolio log, every candidate Notes string must append either:

- `sources=https://…|https://…` — pipe-separated absolute https URLs used as evidence, **or**
- `NO_WEB=timeout|no_results|offline|user_skip` — when web failed or was skipped

If both tokens appear, prefer `sources=` and ignore `NO_WEB` for evidence. Auto-log does **not** skip the web attempt or these tokens.

Hard filters:

- Max **2** bets per category
- ≥ **2** sports or bet types (when risk allows ≥2 seats)
- **Positive EV** after calculator + stake **≥ 10 NOK** (playbook: borderline ~+5% post-adjust; do **not** invent a +4% hard floor that empties the slip)
- Respect phase stake band and daily / portfolio risk caps (`config.yaml` + `current_bankroll.md`)
- **Volume:** aim **2–6** quality singles on a mixed board when risk allows (protocol). 0–1 seats when several honest +EV candidates remain = process miss.

### Bet placement (**auto-log permanent**)

**Do not wait for Confirm A.** After Stage 2 portfolio is ready, append immediately unless user said hold / dry-run.

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending <match_kickoff_date> <match> <selection> <odds> <stake> "p_model=…; EV=…; sources=https://…|…"
```

- **Date** = Kick-off day from odds dump (auto-resolved by script when possible), **not** session “today”
- Notes land in bet_log `Notes` column + rounds
- Round notes → `nt-betting-tracker/rounds/YYYY-MM-DD_*.md`
- Sync to LuminaNT is automatic via the edit script

### Post-settlement learning

**Always same turn as Stage 0 / any settle batch** — not optional, not deferred to a later message.

After settlements land in `bet_log.csv` and bankroll is verified: run **post-settlement-learning-reviewer** in this turn. Then **nt-learning-reviewer** if edges/tracker change.

## Strict rules

- **Stage 0 before Stage 1** always; freeform results always supported
- Min stake 10 NOK; diversification HARD
- Short Notes Rule — detail in rounds/; logged picks need `sources=` or `NO_WEB=`
- Same-turn post-settlement learning after every settle batch — **print learning in reply**
- **Auto-log** portfolio; Date = match played day
- Complete mutate + validate before reply

## Output discipline

End with: Stage 0 (settled N + learning summary), Stage 1/2 status, diversification, risk vs caps, **logged** portfolio (or explicit hold).
