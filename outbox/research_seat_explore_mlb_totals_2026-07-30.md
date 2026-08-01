# Research seat — MLB totals / team totals (explore) — 2026-07-30

**Role:** research-seat (read-only) · **No ledger mutations**  
**Scope:** `BB_TOTALS` only (game totals + team totals). Do **not** re-recommend Rays ML (already open elsewhere).  
**Desk rule:** max **1 placeable** · thin family (desk ≈0 BB_TOTALS history) → prefer **EV ≥ 0.04** unless multi-source confirmation supports **≥ 0.02**.  
**Collection:** `data/odds/collections/collection_20260730_180755.json`  
**Formula:** \(EV = p_{model} \times odds - 1\)

**Web:** live sources used · `sources=` on each seat

---

## Board verification (exact NT markets)

| Match | KO Oslo | Market (exact) | Over | Under | Notes |
|-------|---------|----------------|------|-------|-------|
| Minnesota Twins – Kansas City Royals | 19:40 | `Totalt 9.5 (inkludert ekstra innings)` | **1.98** | **1.68** | istradable |
| same | 19:40 | `Minnesota Twins totalt 4.5 (inkludert ekstra innings)` | **1.81** | **1.83** | |
| same | 19:40 | `Kansas City Royals totalt 4.5 (inkludert ekstra innings)` | **2.00** | **1.66** | |
| Chicago White Sox – New York Yankees | 20:10 | `Totalt 7.5 (inkludert ekstra innings)` | **1.89** | **1.75** | istradable |
| same | 20:10 | `Chicago White Sox totalt 3.5 (inkludert ekstra innings)` | **1.84** | **1.79** | |
| same | 20:10 | `New York Yankees totalt 3.5 (inkludert ekstra innings)` | **1.84** | **1.80** | |
| St. Louis Cardinals – Chicago Cubs | 20:15 | `Totalt 8.5 (inkludert ekstra innings)` | **1.88** | **1.76** | still prematch / istradable |
| same | 20:15 | Cards / Cubs team totals 3.5 | O ~1.65–1.67 | U ~1.99–2.02 | |

**Overround note:** Twins game total 9.5 ≈ **10%** hold (1/1.98+1/1.68). Under side heavily juiced vs US books (~−108 U ≈ **1.91**).

---

## Summary table

| # | Match | Selection (exact NT) | Odds | p_model | EV | Grade | Verdict |
|---|--------|----------------------|------|---------|-----|-------|---------|
| 1 | Twins–Royals | `Totalt 9.5 (inkludert ekstra innings): Under 9.5` | 1.68 | 0.58 | **−2.6%** | C+ thesis / D price | **REJECT** |
| 2a | Twins–Royals | `Minnesota Twins totalt 4.5 …: Under 4.5` | 1.83 | 0.58 | **+6.1%** | B− | **PLACE** |
| 2b | Twins–Royals | `Kansas City Royals totalt 4.5 …: Under 4.5` | 1.66 | 0.55 | **−8.7%** | C | **REJECT** |
| 3 | CHW–NYY | `Totalt 7.5 …: Under 7.5` | 1.75 | 0.50 | **−12.5%** | C | **REJECT** |
| 3b | CHW–NYY | `New York Yankees totalt 3.5 …: Under 3.5` | 1.80 | 0.57 | **+2.6%** | B− | **REJECT** (alt; slot used by #2a) |
| 4 | Cards–Cubs | `Totalt 8.5 …: Over 8.5` / Under | 1.88 / 1.76 | ~0.52 / 0.50 | thin / ≤0 | C | **REJECT** |

**Placeable count: 1** (team total under Twins 4.5).

---

## Seat 1 — REJECT (price kill)

### Minnesota Twins vs Kansas City Royals  
**Selection:** `Totalt 9.5 (inkludert ekstra innings): Under 9.5` @ **1.68** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| Kick-off | Thu 2026-07-30 · Target Field · 12:40 CT / **~19:40 Oslo** |
| Records | Twins **54-55** · Royals **46-63** |
| SP home | **Bailey Ober** RHP — 7-3, **4.56 ERA**, 60 K / 81.0 IP, WHIP 1.25 · post-IL stretch ERA ~5.4; xERA ~4.40 |
| SP away | **Noah Cameron** LHP — 5-8, **4.93 ERA**, 100 K / 107.2 IP, WHIP **1.41** · team ~5-15 in his starts |
| Offense | Twins L10 BA ~**.226**; **Buxton → 10-day IL (hip)** Wed; Royals mid-pack runs (≈22nd) |
| Series | KC **4-0** shutout Wed; KC leads season series 6-3 |
| Under trends | Action: only **1/9** Royals games over; only **4/16** Twins games over |
| Weather | ~**86–90°F**, mostly cloudy, **0% precip**, wind ~8 SSW — warm, not a true suppressor |
| Park | Target Field multi-year runs PF ~**103**; **BallparkPal today Runs −5%** (slight suppress day) |
| Bullpens | Both clubs **bottom-five bullpen ERA** → late-inning over risk |
| US market | Total **9.5** ~−112o / −108u (Under ≈ **1.91**) |
| NT implied | \(1/1.68 \approx 59.5\%\) raw · de-vig ~**54%** |
| **p_model** | **0.58** base · cons 0.54 · opt 0.63 |
| **EV** | **−2.6%** base · cons −9.3% · opt +5.8% |
| Grade | C+ (direction) / **D (price)** |
| **reject** | **true** — **right lean, wrong NT number** |

**Thesis**  
Multi-source lean **under** is real: cold Twins bats, Buxton out, getaway day, soft recent over rates, Action Network projects the 9.5 as **~1 full run high** (~8.5). Sport-edges favor “MLB pitching duel unders with confirmation,” but this is a **mediocre** SP pairing (both mid-4s ERA), not a true ace duel.  

**Price kill:** US Under ~**1.91** vs NT **1.68**. Even a healthy 58% true under (slight model edge vs de-vig market ~54%) fails:

\[
EV = 0.58 \times 1.68 - 1 = -0.026
\]

Need \(p \ge 0.607\) for +2% EV and \(p \ge 0.619\) for +4%. That requires treating Action’s “full run high” as near-certainty while ignoring dual bad bullpens + heat — **too aggressive for a 0-sample totals family**.

**Risks**  
Ober/Cameron hard contact + early exits; bullpen collapse; EI (market includes EI); 90° air.

**sources=**  
https://www.actionnetwork.com/mlb/kansas-city-royals-vs-minnesota-twins-prediction-pick-odds-mlb-thursday-july-30  
https://www.thespread.com/mlb-articles/royals-vs-twins-prediction-and-best-bet-for-thursday-july-30-2026/  
https://www.si.com/betting/royals-vs-twins-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30  
https://www.espn.com/mlb/game/_/gameId/401816327/royals-twins  
https://www.mlb.com/twins/roster/probable-pitchers  
https://www.ballparkpal.com/Park-Factors.php  
https://baseballsavant.mlb.com/leaderboard/statcast-park-factors  

**Notes:** `p_model=0.58; EV=-0.026; grade=C; cat=BB_TOTALS; reject=true; reason=under_lean_but_NT_1.68_vs_US_~1.91; sources=https://www.actionnetwork.com/mlb/kansas-city-royals-vs-minnesota-twins-prediction-pick-odds-mlb-thursday-july-30|https://www.thespread.com/mlb-articles/royals-vs-twins-prediction-and-best-bet-for-thursday-july-30-2026/|https://www.si.com/betting/royals-vs-twins-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30|https://www.ballparkpal.com/Park-Factors.php`

---

## Seat 2 — PLACEABLE (only BB_TOTALS seat)

### Minnesota Twins vs Kansas City Royals — **team total**  
**Selection:** `Minnesota Twins totalt 4.5 (inkludert ekstra innings): Under 4.5` @ **1.83** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| Kick-off | Target Field · **~19:40 Oslo** |
| Why team total vs game total | Game Under is juiced to **1.68**; Twins team Under is near-even **1.83** and isolates the **Buxton-out / cold-bat** edge |
| SP vs MIN | **Cameron** LHP 4.93 ERA / 1.41 WHIP — volatile but K-capable (100 K); not a free lunch for Twins bats |
| MIN offense state | L10 ~**.226 BA**; **Buxton IL** (25 HR, primary run driver); **0 runs** Wed vs KC |
| Park / weather | Mild day suppress (−5% runs BPP); warm air offsets some |
| EI clause | Team total **includes EI** — if game goes long, MIN can grind to 5+ even when “cold” |
| Implied | \(1/1.83 \approx 54.6\%\) |
| **p_model** | **0.58** base · cons 0.53 · opt 0.63 |
| **EV** | **+6.1%** base · cons −3.0% · opt +15.3% |
| Grade | **B−** (clear offensive deficit; variance + thin sample) |
| **reject** | **false** |
| stake_hint | Explore band **10 NOK** only (phase min); no size-up — first BB_TOTALS ticket |

**EV table (calculator)**

| Scenario | p | Odds | EV | Stake hint |
|----------|---|------|-----|------------|
| Conservative | 0.53 | 1.83 | −3.0% | skip |
| **Base** | **0.58** | **1.83** | **+6.1%** | **10 NOK** |
| Optimistic | 0.63 | 1.83 | +15.3% | 10–12 NOK |

**Thesis**  
Same under-script as Seat 1, but **priced fairly**. Removing Buxton (season 25 HR / .864 OPS before IL) from an already cold .226 L10 lineup is a discrete, multi-source fact (SI, MLB IL transaction). Cameron is not elite, but he has recent shutdown looks (7 IP 0 ER vs DET 7/25) and MIN just scored **zero** in this series’ prior game. Fair MIN team mean in the **~3.7–4.1** band → \(P(\le 4)\) comfortably above the **54.6%** breakeven for 1.83 when the star CF is out.  

Meets explore bar: multi-source offense/pitcher confirmation + base **EV ≥ 0.04** (thin family).

**Risks / reject-if**  
- Twins put up 5+ early (Cameron walk-inning) → live abandon not available prematch; accept variance.  
- EI / bullpen parade after Ober short outing (SI notes Ober under 90 pitches post-IL) can inflate MIN runs.  
- If Buxton is activated last-minute (unlikely — just placed) → re-price; drop if he’s in.  
- Desk has **0 settled BB_TOTALS** — treat as pure explore; do not stack with game Under.

**sources=**  
https://www.si.com/betting/royals-vs-twins-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30  
https://www.actionnetwork.com/mlb/kansas-city-royals-vs-minnesota-twins-prediction-pick-odds-mlb-thursday-july-30  
https://www.thespread.com/mlb-articles/royals-vs-twins-prediction-and-best-bet-for-thursday-july-30-2026/  
https://www.mlb.com/twins/player/byron-buxton-621439  
https://www.espn.com/mlb/game/_/gameId/401816327/royals-twins  
https://www.mlb.com/twins/roster/probable-pitchers  
https://www.ballparkpal.com/Park-Factors.php  

**Notes tag (mutator):**  
`p_model=0.58; EV=0.061; grade=B-; cat=BB_TOTALS; sources=https://www.si.com/betting/royals-vs-twins-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30|https://www.actionnetwork.com/mlb/kansas-city-royals-vs-minnesota-twins-prediction-pick-odds-mlb-thursday-july-30|https://www.mlb.com/twins/player/byron-buxton-621439|https://www.espn.com/mlb/game/_/gameId/401816327/royals-twins|https://www.ballparkpal.com/Park-Factors.php`

---

## Seat 2b — REJECT (same game, other team total)

### Kansas City Royals totalt 4.5 Under @ **1.66**

| Field | Value |
|-------|--------|
| Implied | 60.2% |
| **p_model** | 0.55 |
| **EV** | **−8.7%** |
| **reject** | **true** — short price; Ober home contact-management not shutdown; KC just scored 4 in shutout win; Cameron-side game script can still put 4–5 on board |

---

## Seat 3 — REJECT

### Chicago White Sox vs New York Yankees  
**Selection:** `Totalt 7.5 (inkludert ekstra innings): Under 7.5` @ **1.75** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| Kick-off | Rate Field · 14:10 ET / **~20:10 Oslo** |
| SP home | **Sean Burke** RHP — **7-5, 3.19 ERA**, WHIP 1.12 · L9 ≈ **2.48 ERA**, velo up |
| SP away | **Ryan Weathers** LHP — 4-7, **4.25 ERA**, 122 K / 108 IP |
| NYY injuries | **Judge 60-day IL**; Stanton 10-day; Bellinger 10-day; Rodón / Schmidt IL |
| Series scores | 9-5, 3-2, **6-5 F/12** → regulation mixed; EI inflated Wed |
| US market | Total often **8.0** (−105o / **−115u**); Action **Under 8** (not Under 7.5) |
| Park | Rate Field multi-year runs ~**99**; BPP today **Runs −1%**, HR −13% |
| Weather | ~84°F Chicago |
| Implied NT U7.5 | \(1/1.75 = 57.1\%\) |
| **p_model** | **0.50** base · cons 0.46 · opt 0.55 |
| **EV** | **−12.5%** base · cons −19.5% · opt −3.8% |
| Grade | C (good low-scoring story, **wrong half-run**) |
| **reject** | **true** |

**Thesis**  
Burke + gutted Yankee lineup + Rate Field **is** a low-scoring profile. Action’s BARTOLO lean is **Under 8** (≤7 wins, push at 8 on .0 lines). NT’s line is **7.5**: same win condition as US Under 8 **only when total ≠ 8**; at **exactly 8 runs NT Under loses while US U8 pushes**. With fair mean near **7.7–8.0**, \(P(\le 7) \approx 0.48–0.52\) — **not** enough for 1.75.

\[
EV = 0.50 \times 1.75 - 1 = -0.125
\]

**Over 7.5 @ 1.89:** no model edge either (depleted NYY + Burke suppress).

**Alt considered — NYY team total Under 3.5 @ 1.80**  
p_model **0.57** → EV **+2.6%**. Structurally attractive (Burke vs 79 wRC+ L30 road lineup) but (a) only **+2.6%** on a thin prop, (b) max-1 seat already used by Twins team total with higher base EV. **Reject for portfolio** (document as next-up if Seat 2 scratched).

**sources=**  
https://www.actionnetwork.com/mlb/new-york-yankees-vs-chicago-white-sox-prediction-pick-odds-mlb-thursday-july-30  
https://www.espn.com/mlb/game/_/gameId/401816328/yankees-white-sox  
https://www.mlb.com/gameday/yankees-vs-white-sox/2026/07/30/824568/preview  
https://www.ballparkpal.com/Park-Factors.php  

**Notes:** `p_model=0.50; EV=-0.125; grade=C; cat=BB_TOTALS; reject=true; reason=US_total_8_NT_7.5_too_tight; sources=https://www.actionnetwork.com/mlb/new-york-yankees-vs-chicago-white-sox-prediction-pick-odds-mlb-thursday-july-30|https://www.espn.com/mlb/game/_/gameId/401816328/yankees-white-sox`

---

## Seat 4 — REJECT (still prematch)

### St. Louis Cardinals vs Chicago Cubs  
**Selection candidates:** `Totalt 8.5 (inkludert ekstra innings): Over 8.5` @ **1.88** · or Under @ **1.76**

| Field | Value |
|-------|--------|
| Kick-off | Busch Stadium · 14:15 ET / **~20:15 Oslo** · **istradable=true** (prematch) |
| SP home | **Andre Pallante** RHP — 11-6, **3.77 ERA**, WHIP 1.21 |
| SP away | **Javier Assad** RHP — 6-1, **3.86 ERA**, WHIP 1.12 · **xERA ~4.66** (29th pct) weak |
| Offense | Cubs **3rd** runs / wRC+ 111; Cards **17th** runs / wRC+ 94; Cards L10 ~**3 RPG** vs Cubs L10 ~**6.7 RPG** |
| Series | Cubs lead 2-1; **two double-digit** combined-run games; Cards walk-off Wed (F/10) |
| Park / wx | Busch multi-year runs PF ~**97**; BPP today **Runs −7%**, HR −15%, **wind blowing in** |
| US market | **8.5** (−108o / −112u); opened ~7.5 → **up to 8.5** after Assad |
| Public picks | SI **Over 8.5** (Assad fade + series overs); Cards season **#1 under team** (counter) |
| **p_model O8.5** | 0.52 → EV **−2.2%** @ 1.88 |
| **p_model U8.5** | 0.50 → EV **−12.0%** @ 1.76 |
| Grade | C |
| **reject** | **true** — split signals (Assad/Cubs bats/series overs vs Busch + wind-in + Cards under profile + similar SP ERAs); no side clears 0.04 (or 0.02 with consensus) |

**Team totals 3.5:** Cards Under 3.5 @ **2.02** is the only theoretically interesting alt (cold Cards bats) but Assad xERA / series volatility keep p ~0.50–0.53 → EV thin/fragile. Skip under max-1.

**sources=**  
https://www.si.com/betting/cubs-vs-cardinals-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30  
https://www.espn.com/mlb/game/_/gameId/401816326/cubs-cardinals  
https://www.mlb.com/cubs/roster/probable-pitchers  
https://www.ballparkpal.com/Park-Factors.php  
https://www.sportsbookreview.com/picks/mlb/cubs-vs-cardinals-prediction-picks-odds-july-30-2026/  

**Notes:** `p_model=0.52; EV=-0.022; grade=C; cat=BB_TOTALS; reject=true; reason=conflicting_over_under_signals_Busch_wind_in; sources=https://www.si.com/betting/cubs-vs-cardinals-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30|https://www.espn.com/mlb/game/_/gameId/401816326/cubs-cardinals|https://www.ballparkpal.com/Park-Factors.php`

---

## Portfolio handoff (BB_TOTALS only)

| Rank | Selection | reject | p_model | odds | EV | cat | Action |
|------|-----------|--------|---------|------|-----|-----|--------|
| **1** | **`Minnesota Twins totalt 4.5 (inkludert ekstra innings): Under 4.5`** | **false** | **0.58** | **1.83** | **+6.1%** | BB_TOTALS | **PLACE (only)** |
| 2 | NYY totalt 3.5 Under | true* | 0.57 | 1.80 | +2.6% | BB_TOTALS | Hold / next-up (*max-1; EV thin for 0-sample) |
| 3 | Twins–Royals Totalt 9.5 Under | true | 0.58 | 1.68 | −2.6% | BB_TOTALS | Drop — juiced |
| 4 | CHW–NYY Totalt 7.5 Under | true | 0.50 | 1.75 | −12.5% | BB_TOTALS | Drop — line vs US 8.0 |
| 5 | Cards–Cubs Totalt 8.5 either side | true | ~0.5 | 1.76–1.88 | ≤0 | BB_TOTALS | Drop |

### Mutator one-liner

```
PLACE: Minnesota Twins - Kansas City Royals | Minnesota Twins totalt 4.5 (inkludert ekstra innings): Under 4.5 @ 1.83 | p_model=0.58; EV=0.061; grade=B-; cat=BB_TOTALS; stake_hint=10
```

### Process notes for learning

- **BB_TOTALS price discipline:** NT game Unders often **shorter** than US (−108 ≈ 1.91). Directional under leans die at 1.65–1.70. Prefer **team totals** near 1.80+ when offense-side info (IL, cold L10) is discrete.  
- **Half-run mismatch:** CHW/NYY US **8.0** vs NT **7.5** — do not auto-translate “Under 8” picks to NT Under 7.5.  
- **Do not stack** Twins team Under with game Under (same-game correlation).  
- Rays ML already handled in baseball seat — out of scope here.

**EV/Stake calculations complete. Ready for portfolio construction or user confirmation.**

---

*Research-seat complete · no ledger mutations · file: `outbox/research_seat_explore_mlb_totals_2026-07-30.md`*
