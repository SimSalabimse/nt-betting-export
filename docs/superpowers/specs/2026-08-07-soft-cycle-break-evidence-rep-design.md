# Design: Soft Cycle-Break + Evidence REP (no hard family gates)

| Field | Value |
|-------|-------|
| **Title** | Soft anti-cycle research + sport-weighted evidence (Approach 3, soft-only) |
| **Date** | 2026-08-07 |
| **Status** | Approved for implementation planning |
| **Repos** | `nt-betting-export` (skills primary); optional helpers/UI later |
| **Priorities** | Break pet-angle evil cycles · better evidence weight · **still find** +EV bets |

---

## 1. Problem

Desk-runs tend to **reload a small set of products** after they work (e.g. ExactSets “3”, first-half U0.5). One strong day becomes a multi-day tunnel:

1. Win → narrative solidifies (“this market works”).  
2. Research underweights **contrary** match data.  
3. Same `cat=` reappears while other honest +EV sits unused.  
4. Sample turns → cluster losses → optional soft ban → next pet appears.

### What does **not** stop this

| Mechanism | Actual role |
|-----------|-------------|
| **Learning mult unlock n≥10** | Locks **stake_mult / ev_boost** at 1.0 until sample size — **size**, not **frequency** or product choice |
| **Exploration mandate** | Encourages thin cats when EV≥0.02 — can **increase** pet reload of winning thin leaves |
| **No TODAY DISCIPLINE EV floor** | Correct (don’t raise bar after losses) — does not diversify products |
| **Anti-correlation ≤1 familiar/day** | Helps HUB/GamesTotal stacking — does not cool **hot thin** families (ExactSets, 1H_TOTALS) |

Stake stays ~10 NOK; the leak is **mind-share and one-sided dig**, not mult unlock.

---

## 2. Goals & non-goals

### Goals

1. **Anti-cycle without kill-switches** — process + evidence quality reduce pet reload; **no new hard family bans**.  
2. **Evidence hierarchy per sport** — what data ranks higher; what must be checked before p_model.  
3. **Both-sides + flip** — stronger contrary tier lowers p or flips side; empty only when EV honestly fails.  
4. **Still find volume** — full-board research; place law **EV>0** / explore **≥0.02** unchanged.  
5. **Skills sole pick author** — structure for research seats; optional UI visibility later.

### Non-goals

- Hard cool-down / `portfolio-check` **refuse** on hot families  
- Raising place bar after losses (“prefer ≥0.04 today”)  
- Full black-box auto p_model replacing Grok judgment  
- Blocking thin/explore markets  
- Confusing mult n≥10 with “don’t bet this type”

### Success criteria (soft, operator-judged)

- After a hot ExactSets (or similar) day, seats **search other products first**; still place hot product if it remains best after REP (`hot_still_best`).  
- Placeables include For/Against with tier tags.  
- Fewer multi-day **only-pet** slips when other +EV existed.  
- Volume not crushed: still aim 2–6 when risk allows.

---

## 3. Design principle

| Layer | Rule |
|-------|------|
| **Size** | Mult unlock at n≥10 (unchanged) |
| **Frequency / cycle** | Soft search order + portfolio **preference** when EV close — **not** refuse |
| **Evidence** | Both-sides REP; sport tiers T1>T2>T3; contrary T1 beats supportive T3 |
| **Forbidden** | Global post-loss EV floor hikes |

**Hard gates that remain** are only pre-existing desk laws (match-path sources, max 2/match, mutator monopoly, min stake, existing soft bans such as tennis Games **Over** if kept). **No** new “ExactSets cool-down refuse.”

---

## 4. Architecture

### Flow

```text
collect → coverage / slices
       → research seats dig events
       → REP (tiers + both-sides + soft cycle pressure)
       → honest p_model → EV
       → portfolio prefers diversity when EV near-ties
       → mutator (existing gates only)
```

### Component A — Evidence tiers

| Tier | Role |
|------|------|
| **T1 — decisive** | Can alone cut p_model hard or flip side |
| **T2 — strong** | Main form/structure |
| **T3 — soft** | Context only; cannot outweigh clear T1 contrary |

### Component B — Both-sides card (mandatory per placeable)

| Side | Content |
|------|---------|
| **For** | 2–4 bullets, tagged T1/T2/T3 |
| **Against** | 2–4 bullets, same tags |
| **Net** | Which tier wins · p_model · EV |

If Against has **T1** and For is mostly **T3** → lower p or flip to other side if that side has structure +EV — never “ban family.”

### Component C — Soft cycle pressure

1. **Hot family list** from recent settled log (e.g. last 7–14 days / last ~10 settled on that sport).  
2. **Search order:** dig **non-hot** products first on that sport.  
3. **Still allowed:** if after full REP the hot product has best honest EV → place + `cycle_pressure=hot_still_best`.  
4. **Slip preference:** if two candidates within ~0.03 EV, prefer different `cat=` / sport.

### Component D — Data gathering order

Best-effort, match-path sources:

1. T1 (XI, SP, live state, injury)  
2. T2 (form/H2H/motivation)  
3. T3 only after  

Weight = **tier**, not URL count. Honest `NO_WEB=` / weak T1 → **widen p**, don’t invent.

### Component E — Code/UI (optional, later)

| Deliverable | Behavior |
|-------------|----------|
| `recent_hot_families()` helper | String for seat prompts — **no refuse** |
| Lumina Families / Case File | Show concentration / cycle_pressure — display only |

---

## 5. Sport weight tables

### Football

| Tier | Look for |
|------|----------|
| T1 | Confirmed XI; red card; match state (2L chase, must-win, dead rubber) |
| T2 | L5–8 form at level; H2H; home/away; table/cup motivation |
| T3 | Season averages; tipsters; “strong club”; yesterday’s desk P/L on same cat |

**1H U0.5:** T1 = state + start tempo; never T3 “low scoring league” over T1 chase.  
**HUB:** short chalk needs T1+T2.  
**Totals/BTTS:** T1 attack/GK news; O2.5 thin leaf → don’t overweight raw season O%.

### Tennis

| Tier | Look for |
|------|----------|
| T1 | Injury/RET risk; surface fit; void risk for exact-sets |
| T2 | H2H on surface; recent BO3 length patterns; rank+form together |
| T3 | “Always 3 sets”; tipster Exact3; **desk ExactSets P/L yesterday** |

**ExactSets 3:** T1 injury first; T3 never carries. Soft search order after hot ExactSets volume.

### Baseball

| Tier | Look for |
|------|----------|
| T1 | **Today’s SP** both sides; bullpen after extras; weather for totals |
| T2 | L5–10 form; park; platoon if known |
| T3 | Season W-L; series narrative without SP |

**ML pick’em:** dual soft SP → p≈0.5; no invent home EV from T3.

### Esports (LoL / CS)

| Tier | Look for |
|------|----------|
| T1 | Roster/patch; H2H same roster; Bo format |
| T2 | Recent form; map pool |
| T3 | Global rank hype |

Prefer ML over map HC when structure_balance.

### Sandvolleyball / thin sports

| Tier | Look for |
|------|----------|
| T1 | Seed + entry list; withdrawal |
| T2 | Recent tour results |
| T3 | Stereotypes |

Short fav CS often fails T1 math → honest empty OK.

---

## 6. Seat output shape

Required on each **PLACE**:

```text
## PLACE <match>
selection / odds / p_model / EV / cat / structure / explore?
REP:
  For:  [T1] …  [T2] …
  Against: [T1] …  [T2] …
  Tier_winner: T1|T2|T3 mixed
  cycle_pressure: none | soft_search_order | hot_still_best
sources=… or NO_WEB=
```

Reject rows may stay short. Stage 8 lists `cycle_pressure=` and hot families this week.

---

## 7. Error handling

| Case | Behavior |
|------|----------|
| No T1 source | Widen p; honest NO_WEB; may place if EV holds |
| Only T3 supports pick | Do not place on T3 alone — dig or reject |
| Hot still best | Place + `hot_still_best` |
| No alternate +EV | Single product / empty OK — no invent diversify |
| Live | T1 = score/clock first |
| n&lt;10 | Mult 1.0; soft cycle still applies |

---

## 8. Delivery plan

| Step | Deliverable |
|------|-------------|
| **PR-S1** | Skill: REP template + soft cycle in `desk-run` / `research-seat` (new `evidence-rep.md` or equivalent) |
| **PR-S2** | Sport weight tables in skills |
| **PR-C1** (optional) | Helper print hot families for prompts |
| **PR-U1** (optional) | Lumina display of cycle / concentration |

Order: **S1 → S2**, then optional C1/U1.

### Rollout

1. Skills live on next `/desk-run`.  
2. After 3–5 runs: review Stage 8 diversity + process_miss rate.  
3. Only then optional code/UI.

### Testing / verification

- Placeable without For/Against = process miss in human review.  
- Scenario: hot ExactSets + other tennis +EV close → prefer alternate.  
- Scenario: T1 chase vs 1H U → lower p/reject.  
- Mult unlock still only at n≥10.  
- **No** test for “ExactSets banned.”

---

## 9. Risks

| Risk | Mitigation |
|------|------------|
| Agents ignore REP | Short template + Stage 8 checklist |
| Soft pressure becomes de facto ban | Explicit `hot_still_best` path |
| Over-research / empty slips | Cap REP length; widen p on missing T1 |

---

## 10. Related

- `.grok/skills/desk-run/SKILL.md` — place bar, anti-correlation, no TODAY DISCIPLINE  
- `data/state/learning.json` — mult size lock min_sample  
- Lumina Families — decision analytics (display; not gates)

---

## 11. Approval record

| Section | Status |
|---------|--------|
| 1 Goals / mult floor vs cycle | Approved |
| 2 Architecture soft-only | Approved |
| 3 Sport tables + seat output | Approved |
| 4 Errors / PR / rollout | Approved |

**Next:** user reviews this file → then **writing-plans** for PR-S1/S2 (not implement until plan agreed).
