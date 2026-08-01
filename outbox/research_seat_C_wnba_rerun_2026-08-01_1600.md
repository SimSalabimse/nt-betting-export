# Research seat C — WNBA rerun | Chicago Sky vs Las Vegas Aces | 2026-08-01 ~16:00 Oslo

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** single WNBA match · prematch only · **EV > 0** required for placeable  
**Odds SSOT:** `data/odds/collections/collection_20260801_155111.json`  
**Collected:** 2026-08-01T13:51:11Z · window 16:00–19:00 · `istradable: true`  
**Kick-off:** 2026-08-01 **19:00** Europe/Oslo (13:00 ET · Wintrust Arena, Chicago)  
**Mandate:** match-specific sources · prefer **Aces ML / total** over **Sky +6.5 dog HC** · max **1–2** placeables · no dog+HC autopilot  
**Learning:** `data/state/learning.json` basketball **n=1 thin** (Handicap + leaf only) · stake_mult 1.0 · no unlock  
**sport_edges:** no WNBA-specific filters (prior explore seat 2026-07-30 noted NT ~12% O/U hold)  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / bankroll / ledger edits  

**Placeable count this seat: 0 / 2**

---

## Board verification (exact NT markets)

### Chicago Sky – Las Vegas Aces · idfoevent `8493588.1` · WNBA - USA · istradable

| Market (exact NT) | Outcome | Odds | Imp. |
|-------------------|---------|------|------|
| Vinner (inkludert overtid/straffer) | Chicago Sky | **2.65** | 37.7% |
| Vinner (inkludert overtid/straffer) | Las Vegas Aces | **1.35** | 74.1% |
| HUB | Chicago Sky / Uavgjort / Las Vegas Aces | 2.85 / 14.5 / 1.40 | — |
| Handikap 6.5 (inkludert overtid) | Chicago Sky +6.5 | **1.75** | 57.1% |
| Handikap 6.5 (inkludert overtid) | Las Vegas Aces -6.5 | **1.85** | 54.1% |
| 1. omgang - totalt antall over/under 91.5 | Over 91.5 | 1.82 | 54.9% |
| 1. omgang - totalt antall over/under 91.5 | Under 91.5 | 1.75 | 57.1% |
| Totalt 183.5 (inkludert overtid) | Over 183.5 | **1.80** | 55.6% |
| Totalt 183.5 (inkludert overtid) | Under 183.5 | **1.77** | 56.5% |

**Overround (2-way ML):** 1/1.35 + 1/2.65 ≈ **1.118** (~11.8% hold).  
**Overround (O/U 183.5):** 1/1.80 + 1/1.77 ≈ **1.121** (~12.1% hold).  
US books ~−110 (~4.8%). NT needs a **true** edge, not a mild narrative lean.

---

## Summary table (all candidates)

| # | Selection (exact NT) | Odds | p_model | EV | grade | cat | place? | one-line why |
|---|----------------------|------|---------|-----|-------|-----|--------|--------------|
| 1 | Vinner …: **Las Vegas Aces** | 1.35 | 0.70 | **−0.055** | C | BasketballML | **no** | Prefer path; ESPN ~66.6%, injury-adj ~68–72% still below BE **74.1%** |
| 2 | Totalt 183.5 …: **Under 183.5** | 1.77 | 0.55 | **−0.027** | C | BasketballTotal | **no** | Season blend ~178 / Covers ~181; market fair mid-183; NT juice |
| 3 | Totalt 183.5 …: **Over 183.5** | 1.80 | 0.45 | **−0.190** | D | BasketballTotal | **no** | Recent O-heavy form already in line; no soft over |
| 4 | Handikap 6.5 …: **Las Vegas Aces -6.5** | 1.85 | 0.52 | **−0.038** | C | BasketballHC | **no** | Prefer vs dog HC; model margin ~5–8 → cover ~0.50–0.54; BE 54.1% |
| 5 | Handikap 6.5 …: **Chicago Sky +6.5** | 1.75 | 0.48 | **−0.160** | D | BasketballHC | **no** | Dog+HC autopilot veto + public/picks lean; NT **worse** than US ~1.85–1.91 |
| 6 | Vinner …: Chicago Sky | 2.65 | 0.30 | **−0.205** | D | BasketballML | **no** | 10-18 vs 20-8; H2H 0-2 season; NT dog ML shorter than US ~+198–210 |
| 7 | 1. omgang … 91.5: Under 91.5 | 1.75 | 0.52 | **−0.090** | D | BasketballTotal | **no** | Half of ~181–183; coin + juice |
| 8 | 1. omgang … 91.5: Over 91.5 | 1.82 | 0.48 | **−0.127** | D | BasketballTotal | **no** | No 1H edge |

**PLACEABLE SEAT: none.** Combined new risk if placed: **0 NOK**.

---

## PLACEABLE SEAT

**None (0 / 2).**

### Why zero (mandate bar EV > 0)

1. **Aces ML @ 1.35 (preferred family)** — break-even **p ≥ 0.741**. ESPN Analytics win% **66.6%** → EV **−0.101**. Injury-adjusted honest band **0.68–0.72** (Diggins OUT, Stevens OUT, Aces 11-3 away, but road + same-day rest after Wilson 33/Young 29 vs Liberty) still peaks EV **−0.028 to −0.055**. Need ~75% to clear 0 — not supported without forcing.
2. **Totals @ 183.5** — season four-factor blend ≈ **178**; Covers pred score **92.8–88.5 ≈ 181**; consensus US total **183.5–184.5**. True mean **180–183** → P(U183.5) ≈ **0.52–0.56**. Under @ **1.77** needs **≥0.565** for EV≥0; base **0.55 → −0.027**. Over worse. Recent combined high-scoring games already priced.
3. **Aces −6.5 @ 1.85** — better structure than short ML but still fair coin at −6.5 books. Expected margin after Sky outs ~**6–8**; cover rate **~0.50–0.54** vs BE **0.541**. Sky **ATS 5-0 L5** and public expert dog leans are **risk flags**, not +EV for the favorite side. Opt p=0.56 → EV +0.036 is **stretch**, not base.
4. **Sky +6.5 @ 1.75** — explicitly deprioritized (dog HC). NT price **1.75** is **worse** than US (~−118 / 1.85). SportsGambler / Action public pick dog → reverse-softness, not soft NT number. Season H2H both losses by **8** (failed +6.5). Still EV-negative at honest p~0.48–0.50.
5. **NT hold ~12%** on ML/HC/O/U — same structural fail as basketball explore seat 2026-07-30. No half-point gift vs DraftKings/FanDuel openers.

First honest +EV not found → **pass** (selection law: EV>0 required; do not force preferred side into negative EV).

---

## Deep research — Chicago Sky vs Las Vegas Aces

### Context (live web, match-specific)

| Item | Detail |
|------|--------|
| **Venue / KO** | Wintrust Arena, Chicago · 1:00 PM ET / **19:00 Oslo** · CBS |
| **Records** | Aces **20-8** (2nd West, **11-3 Away**) · Sky **10-18** (6th East, **6-7 Home**) |
| **Season PPG / PA (ESPN)** | Aces **91.7 / 86.7** · Sky **87.8 / 89.7** |
| **Net** | Aces ~**+5.0** · Sky ~**−1.9** |
| **Rest** | Both played **Jul 30** (1 day rest). Aces home vs NYL then travel to CHI. |
| **Form L5** | Aces: W104-99 NYL, W98-83 POR, L99-100 @ WAS, W109-83 @ TOR, L75-109 IND · Sky: W94-88 CON, L94-95 @ NYL, L91-93 @ ATL, W96-82 LA, W95-90 SEA |
| **H2H 2026** | Aces lead **2-0**: **107-99** @ CHI (Jun 28) · **98-90 OT** @ LV (Jul 3). Margins both **8**. |
| **ESPN Analytics** | Aces win **66.6%** / Sky **33.4%** |
| **Covers model (search)** | Pred ~**LV 92.8 – CHI 88.5** (margin ~**4.3**, total ~**181**) |
| **US market** | Spread **LV −6.5** (−104 to −112) · Total **183.5–184.5** · ML **LV −250/−258** (~1.39–1.40) / CHI **+198/+210** |
| **NT vs US** | Aces ML **1.35 shorter** than US ~1.39 · Sky +6.5 **1.75 worse** than US ~1.85–1.91 · Aces −6.5 **1.85** ≈ US mid · total line matches US |

### Injuries (cross-checked)

| Team | Player | Status | Source weight |
|------|--------|--------|---------------|
| **Aces** | Cheyenne Parker-Tyus (F) | **OUT** concussion | ESPN + Covers (Out for Sat) |
| **Aces** | Kierstan Bell (F) | OUT/Q leg | ESPN Out; Covers Q |
| **Aces** | Janiah Barker (F) | OFS leg | ESPN / Covers |
| **Aces** | Chelsea Gray (G) | **Conflict** — Action lists Out (leg); ESPN/Covers game pages **do not** list Out (played 34 min Jul 30) | **Assume available** unless later confirm; flag risk |
| **Sky** | Skylar Diggins (G) | **OUT** knee (week-to-week) | ESPN / Covers / Action |
| **Sky** | Azura Stevens (F) | **OUT** personal | ESPN / Covers |
| **Sky** | Rickea Jackson (F) | OFS ACL | ESPN / Covers |
| **Sky** | Natasha Cloud (G) | DTD illness (Action) | Soft flag |
| **Sky** | Courtney Vandersloot (G) | DTD knee (Action) | Soft flag |
| **Sky** | DiJonai Carrington (G/F) | Returned Jul 30 (9 pts, restricted minutes after foot surgery / 27 games missed) | Covers / WNBA.com |

**Net injury read:** Sky missing **Diggins + Stevens** is a larger starter-level hit than Aces missing Parker-Tyus/Bell (bench depth). Aces core **Wilson / Young / (Gray?)** intact. Favors Aces **win probability and margin**, but **already in** −6.5 / −250 market.

### Season total projection

\[
\frac{91.7+89.7}{2}+\frac{87.8+86.7}{2} \approx 90.7 + 87.25 = \mathbf{177.95}
\]

Injury/form adjust: Diggins out suppresses Sky ceiling; Wilson 33 + Young 29 last night inflate Aces; both L10 combined averages ~**181–183** (SportsGambler). **True mean ~180–183** vs NT **183.5** → mild under lean, **not** 57%+ after juice.

### ATS / totals form notes

- Sky **ATS 5-0 L5** (Action) / **7-2 L10** (Covers) — strong cover machine lately → **hurts Aces −6.5**.
- Aces season ATS ~**15-14** (Action) / **13-14** (Covers table) — not a cover machine.
- Sky O/U **19-9** season (Action) / overs frequent L5 → under needs cleaner injury script than available.
- SportsGambler pick: **Sky +7.5** (dog HC — deprioritized). SGP also Over 182.5.
- Action public picks mixed: CHI +6.5 (Bitler), Over 183.5 (Wags), LVA −6 (Hinton).

### Candidate EV math (calculator)

EV = p_model × odds − 1. BE = 1/odds.

| Selection | Odds | BE | p_cons | EV_c | p_base | EV_b | p_opt | EV_o | Verdict |
|-----------|------|-----|--------|------|--------|------|-------|------|---------|
| Aces ML | 1.35 | 0.741 | 0.66 | **−0.109** | 0.70 | **−0.055** | 0.74 | **−0.001** | FAIL |
| Under 183.5 | 1.77 | 0.565 | 0.52 | **−0.080** | 0.55 | **−0.027** | 0.58 | **+0.027** | FAIL (base) |
| Over 183.5 | 1.80 | 0.556 | 0.42 | −0.244 | 0.45 | **−0.190** | 0.50 | −0.100 | FAIL |
| Aces −6.5 | 1.85 | 0.541 | 0.48 | **−0.112** | 0.52 | **−0.038** | 0.56 | **+0.036** | FAIL (base) |
| Sky +6.5 | 1.75 | 0.571 | 0.44 | −0.230 | 0.48 | **−0.160** | 0.52 | −0.090 | FAIL + mandate deprioritize |
| Sky ML | 2.65 | 0.377 | 0.26 | −0.311 | 0.30 | **−0.205** | 0.34 | −0.099 | FAIL |
| 1H U 91.5 | 1.75 | 0.571 | 0.50 | −0.125 | 0.52 | **−0.090** | 0.55 | −0.038 | FAIL |

**Only optimistic tails clear EV>0** (Under / Aces −6.5). Protocol: use **base** p after research, not forced opt. **No placeable.**

### Preference application (Aces ML/total over Sky +6.5)

| Rank | Path | Result |
|------|------|--------|
| 1 | Aces ML | Preferred family · **closest narrative** · **fails math** @ 1.35 |
| 2 | Totals (Under lean) | Preferred family · mild model lean · **fails juice** |
| 3 | Aces −6.5 | Acceptable fav HC · borderline only at opt p · **base fail** |
| 4 | Sky +6.5 | Explicit **last** · public dog HC · NT worse price · drop |

---

## Sources (match-specific)

- https://www.espn.com/wnba/game/_/gameId/401857105/aces-sky  
- https://www.covers.com/sport/basketball/wnba/matchup/374058  
- https://www.sportsgambler.com/betting-tips/basketball/las-vegas-aces-vs-chicago-sky-prediction-odds-2026-08-01/  
- https://www.actionnetwork.com/wnba-game/las-vegas-aces-chicago-sky/285958  
- https://www.wnba.com/game/lva-vs-chi-1022600216  
- https://bleacherreport.com/game/las-vegas-aces-vs-chicago-sky-2026-8-1-11-00  
- Odds SSOT: `data/odds/collections/collection_20260801_155111.json` (idfoevent `8493588.1`)

Notes token if mutator later logs (not this seat):  
`sources=https://www.espn.com/wnba/game/_/gameId/401857105/aces-sky|https://www.covers.com/sport/basketball/wnba/matchup/374058|https://www.sportsgambler.com/betting-tips/basketball/las-vegas-aces-vs-chicago-sky-prediction-odds-2026-08-01/|https://www.actionnetwork.com/wnba-game/las-vegas-aces-chicago-sky/285958`

---

## Seat handoff

| Field | Value |
|-------|--------|
| placeables | **0** |
| stake proposed | **0 NOK** |
| ledger | **no mutations** |
| best rejected (preferred) | Aces ML @ **1.35** · p_base **0.70** · EV **−0.055** |
| best rejected (total) | Under 183.5 @ **1.77** · p_base **0.55** · EV **−0.027** |
| dog HC | Sky +6.5 **rejected** (mandate + EV) |
| re-check if | Gray confirmed OUT (Aces) → re-price ML/spread down for LV; Cloud/Vandersloot OUT (Sky) → slight re-open Aces −6.5 only if p_cover ≥0.55 |

**Research seat C WNBA rerun complete. Placeable=0. No ledger writes.**
