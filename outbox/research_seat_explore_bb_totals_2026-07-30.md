# Research seat — BB_TOTALS explore (zero family) — 2026-07-30

**Role:** research-seat (read-only) · **No ledger mutations**  
**Scope:** `BB_TOTALS` only (game totals + team totals) · night MLB prematch from `collection_20260730_213715`  
**Desk rule:** family **n=0** in log · tag **`explore=zero cat=BB_TOTALS`** · max **1 placeable** · EV floor **≥ 0.02** (prefer ≥0.04 without multi-source; allow ≥0.02 with multi-source)  
**Collection:** `data/odds/collections/collection_20260730_213715.json`  
**Formula:** \(EV = p_{model} \times odds - 1\)

**Web:** live sources used · `sources=` on each seat

---

## Board verification (exact NT markets)

| Match | KO Oslo | Market (exact) | Over | Under | Notes |
|-------|---------|----------------|------|-------|-------|
| Atlanta Braves – Washington Nationals | ~01:15 (+1) | `Totalt 9.5 (inkludert ekstra innings)` | **1.75** | **1.89** | istradable |
| same | | `Atlanta Braves totalt 5.5 (inkludert ekstra innings)` | **2.03** | **1.65** | |
| same | | `Washington Nationals totalt 4.5 (inkludert ekstra innings)` | **1.89** | **1.75** | |
| Cincinnati Reds – Pittsburgh Pirates | ~01:10 (+1) | `Totalt 9.5 (inkludert ekstra innings)` | **1.80** | **1.84** | istradable |
| same | | `Cincinnati Reds totalt 4.5 (inkludert ekstra innings)` | **1.86** | **1.78** | |
| same | | `Pittsburgh Pirates totalt 4.5 (inkludert ekstra innings)` | **1.72** | **1.93** | |
| New York Mets – Miami Marlins | ~01:10 (+1) | `Totalt 7.5 (inkludert ekstra innings)` | **2.00** | **1.67** | istradable |
| same | | `New York Mets totalt 3.5 (inkludert ekstra innings)` | **1.86** | **1.78** | |
| same | | `Miami Marlins totalt 3.5 (inkludert ekstra innings)` | **1.97** | **1.69** | |

**Overround notes**  
- Braves game 9.5: \(1/1.75+1/1.89 \approx 0.571+0.529 = 1.10\) (~10% hold). NT **Under 1.89** is *slightly better* than US Under ~−118 (≈1.85).  
- Reds game 9.5: near-even NT (1.80 / 1.84); US ~−112o / −108u.  
- Mets game 7.5: Under heavily juiced (1.67); US books are at **total 7.0** not 7.5 — NT Under 7.5 is the “easier” number but still short.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | p_model | EV | Grade | Verdict |
|---|--------|----------------------|------|---------|-----|-------|---------|
| 1 | ATL–WSH | `Totalt 9.5 …: Under 9.5` | 1.89 | 0.52 | **−1.7%** | C | **REJECT** |
| 1b | ATL–WSH | `Washington Nationals totalt 4.5 …: Under 4.5` | 1.75 | 0.56 | **−2.0%** | C+ | **REJECT** |
| 2 | CIN–PIT | `Totalt 9.5 …: Over 9.5` | 1.80 | 0.55 | **−1.0%** | C+ | **REJECT** |
| 2b | CIN–PIT | `Totalt 9.5 …: Under 9.5` | 1.84 | 0.48 | **−11.7%** | D | **REJECT** |
| 2c | CIN–PIT | `Pittsburgh Pirates totalt 4.5 …: Over 4.5` | 1.72 | 0.56 | **−3.7%** | C | **REJECT** |
| 3 | NYM–MIA | `Totalt 7.5 …: Under 7.5` | 1.67 | 0.59 | **−1.5%** | C+ thesis / D price | **REJECT** |
| 3b | NYM–MIA | `Totalt 7.5 …: Over 7.5` | 2.00 | 0.42 | **−16.0%** | D | **REJECT** |
| **3c** | **NYM–MIA** | **`New York Mets totalt 3.5 …: Under 3.5`** | **1.78** | **0.58** | **+3.2%** | **B−** | **PLACE** |
| 3d | NYM–MIA | `Miami Marlins totalt 3.5 …: Under 3.5` | 1.69 | 0.57 | **−3.7%** | C | **REJECT** |

**Placeable count: 1** (Mets team total Under 3.5).  
**Tags:** `explore=zero` · `cat=BB_TOTALS`

---

## Seat 1 — REJECT

### Atlanta Braves vs Washington Nationals  
**Selection:** `Totalt 9.5 (inkludert ekstra innings): Under 9.5` @ **1.89** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| Kick-off | Thu 2026-07-30 · **Truist Park** · 7:15 ET / **~01:15 Oslo Fri** |
| Records | Braves **63-45** · Nationals **55-54** |
| SP home | **Grant Holmes** RHP — 6-4, **3.79 ERA**, 83 K / 97.1 IP, WHIP **1.36** |
| SP away | **Jake Irvin** RHP — 2-4, **5.23 ERA**, 58 K / 51.2 IP, WHIP **1.35** |
| Offense | Nats **596 R** (~5.47 RPG) · Braves **526 R** (~4.87) · Braves team ERA **3.71** |
| Recent | ATL 1-0 W + 2-3 L vs NYM (low-scoring stretch); WSH mixed 5-2 L / 8-6 W vs TOR |
| Weather | Gametime ~**86–90°F**, wind light–moderate **out to CF/RC** (BPP) |
| Park | Truist multi-year ~neutral (**PF ~100**); **BallparkPal today Runs +5% / HR +8%** |
| US market | Total **9.5** ~−102o / −118u (Under ≈ **1.85**); some books float to 10 |
| NT implied | \(1/1.89 \approx 52.9\%\) raw |
| **p_model** | **0.52** base · cons 0.48 · opt 0.56 |
| **EV** | **−1.7%** base · cons −9.3% · opt +5.8% |
| Grade | C |
| **reject** | **true** — mixed signals; heat + Irvin + out-blowing wind offset Holmes quality |

**Thesis**  
Holmes is a real mid-rotation stabilizer; Irvin is a soft undercard that invites Nats bats. Truist tonight is a **mild over park** (+5% runs, wind out, 90°). OddsIndex low-confidence Under and BetMGM home-over trends conflict. NT Under price is *not* a kill vs US, but true under edge is ≤2 pts — insufficient for 0-sample BB_TOTALS.

**Risks**  
Holmes early exit; Nats road bats (Abrams/Wood); EI clause; Truist heat carry.

**Team-total alt (also reject):** Nats Under 4.5 @ 1.75 → \(0.56 \times 1.75 - 1 = -0.02\).

**sources=**  
https://www.mlb.com/braves/roster/probable-pitchers  
https://www.baseball-reference.com/previews/index.shtml  
https://www.espn.com/mlb/game/_/gameId/401816325/nationals-braves  
https://sports.betmgm.com/en/blog/mlb/nationals-braves-prediction-odds-player-prop-bets-picks-jul-30-2026-jaa-mlb/  
https://oddsindex.com/sports/mlb/game-previews/45170428-washington-nationals-at-atlanta-braves  
https://www.ballparkpal.com/Park-Factors.php  
https://baseballsavant.mlb.com/leaderboard/statcast-park-factors  

**Notes:** `p_model=0.52; EV=-0.017; grade=C; cat=BB_TOTALS; explore=zero; reject=true; reason=mixed_over_under_heat_Irvin_vs_Holmes; sources=https://www.espn.com/mlb/game/_/gameId/401816325/nationals-braves|https://www.ballparkpal.com/Park-Factors.php|https://sports.betmgm.com/en/blog/mlb/nationals-braves-prediction-odds-player-prop-bets-picks-jul-30-2026-jaa-mlb/`

---

## Seat 2 — REJECT

### Cincinnati Reds vs Pittsburgh Pirates  
**Selection:** `Totalt 9.5 (inkludert ekstra innings): Over 9.5` @ **1.80** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| Kick-off | **Great American Ball Park** · 7:10 ET / **~01:10 Oslo Fri** |
| Records | Reds **50-57** · Pirates **55-54** |
| SP home | **Rhett Lowder** RHP — 3-7, **5.61 ERA**, 65 K / 77.0 IP, WHIP **1.57** · ~23 ER last 5 GS |
| SP away | **Yohan Ramírez** RHP — 6-3, **3.21 ERA**, 62 K / 56.0 IP · **opener** (1st career “start”; bulk **Hunter Barco** expected) |
| Offense | PIT **563 R** · CIN **440 R / .229 BA** (anemic) · PIT Oneil Cruz on 60-day IL |
| Weather | ~**82–88°F**, light wind out RF |
| Park | GABP small OF; multi-year HR elevated; **BallparkPal today Runs +10% / HR +11%** (2nd-best run env on slate) |
| US market | Total **9.5** ~−112o / −108u |
| NT implied | \(1/1.80 \approx 55.6\%\) |
| **p_model** | **0.55** base · cons 0.50 · opt 0.60 |
| **EV** | **−1.0%** base · cons −10.0% · opt +8.0% |
| Grade | C+ (script) / C− (price + CIN offense) |
| **reject** | **true** — over *script* real, but need p≥0.567 for +2% at 1.80; CIN bats too weak; SportsGrid prefers Under |

**Thesis**  
Classic GABP over cocktail: terrible home SP (Lowder) + **bullpen game / opener** (Ramírez → Barco) + park + heat. Counterweight is decisive: Reds season offense is bottom-tier (440 runs). Market already prices ~55–56% over; SportsGrid model top pick is **U 9.5**. For 0-sample family, do not force Over when model EV ≤0 after that drag.

**Team-total alts (reject):**  
- PIT Over 4.5 @ 1.72 → \(0.56 \times 1.72 - 1 = -0.037\) (juiced).  
- CIN Under 4.5 @ 1.78 → \(0.57 \times 1.78 - 1 = +0.015\) (<0.02).

**Risks**  
Barco bulk quality; Reds shutout script (2-0 style); PIT L2; Cruz absence.

**sources=**  
https://www.mlb.com/probable-pitchers  
https://www.espn.com/mlb/game/_/gameId/401816323/pirates-reds  
https://fieldlevelmedia.com/mlb/pirates-need-to-feel-right-going-into-4-game-series-at-reds/  
https://www.cbssports.com/fantasy/baseball/news/pirates-yohan-ramirez-serving-as-opener-thursday/  
https://pickdawgz.com/mlb-picks/pittsburgh-pirates-vs-cincinnati-reds-prediction-7-30-2026-todays-mlb-picks/  
https://www.sportsgrid.com/mlb/game/pittsburgh-pirates-cincinnati-reds-scores-odds-picks-props-july-30-2026/545496ad-50aa-4898-8cf3-c3128a2aeb87  
https://www.ballparkpal.com/Park-Factors.php  

**Notes:** `p_model=0.55; EV=-0.010; grade=C; cat=BB_TOTALS; explore=zero; reject=true; reason=GABP_over_script_but_CIN_offense_kills_EV_at_1.80; sources=https://www.espn.com/mlb/game/_/gameId/401816323/pirates-reds|https://www.ballparkpal.com/Park-Factors.php|https://fieldlevelmedia.com/mlb/pirates-need-to-feel-right-going-into-4-game-series-at-reds/`

---

## Seat 3 — PLACEABLE (only BB_TOTALS seat)

### New York Mets vs Miami Marlins — **team total**  
**Selection:** `New York Mets totalt 3.5 (inkludert ekstra innings): Under 3.5` @ **1.78** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| Kick-off | **Citi Field** · 7:10 ET / **~01:10 Oslo Fri** |
| Records | Mets **46-63** · Marlins **55-54** |
| SP home | **Nolan McLean** RHP — 7-7, **3.32 ERA**, **142 K** / 119.1 IP, WHIP **1.11** · July / L10 stretch elite (~1.50–2.17 ERA notes) |
| SP away | **Eury Pérez** RHP — 5-8, **3.56 ERA**, 106 K / 98.2 IP, WHIP **1.11** · 9.7 K/9 |
| Mets offense state | Season **449 R**, **.234 BA** · **Juan Soto + Mark Vientos on 10-day IL** (ESPN; neither on BPP expected hitter list) · recent scores 0, 2, 3, 14, 8 (volatile but dual-SP tonight) |
| Marlins | W3 vs PHI; still mid-pack run env; cold vs McLean historically (NRFI notes hitless sample) |
| Weather | **~76–81°F** first pitch, cooling to low 70s · high humidity · not a heat boost |
| Park | Citi multi-year mild pitcher; **BallparkPal today Runs −4%** (singles/XB down) |
| US market | **Total 7.0** (not 7.5) ~−112/−114o · −105u — sharp low number |
| Why team vs game | Game Under 7.5 @ **1.67** fails price test (see Seat 3-reject); team Under 3.5 @ **1.78** isolates **Mets missing stars + Pérez** without buying juiced game Under |
| EI clause | Includes EI — late Mets grind is the main variance |
| Implied | \(1/1.78 \approx 56.2\%\) |
| **p_model** | **0.58** base · cons 0.53 · opt 0.63 |
| **EV** | **+3.2%** base · cons −5.7% · opt +12.1% |
| Grade | **B−** (discrete IL + dual SP + park; 0-sample family) |
| **reject** | **false** |
| stake_hint | Explore band **10 NOK** only (phase min); no size-up — `explore=zero` first BB_TOTALS ticket |

**EV table (calculator)**

| Scenario | p | Odds | EV | Stake hint |
|----------|---|------|-----|------------|
| Conservative | 0.53 | 1.78 | −5.7% | skip |
| **Base** | **0.58** | **1.78** | **+3.2%** | **10 NOK** |
| Optimistic | 0.63 | 1.78 | +12.1% | still 10 (explore) |

\[
EV_{base} = 0.58 \times 1.78 - 1 = +0.0324
\]

Need \(p \ge 0.573\) for +2% EV — base clears; cons fails (standard explore band).

**Thesis**  
Best BB_TOTALS structure on this board: US sharp total sits at **7.0** with two true mid-3 ERA / 1.11 WHIP arms (McLean + Pérez). Citi suppresses runs tonight (−4%). Mets lineup is missing **Soto** and **Vientos** — discrete offensive deficit vs a K-heavy road ace. That maps cleanly onto **Mets team Under 3.5** at a near-even 1.78, whereas the game Under at 1.67 is the familiar NT juice trap (same pattern as earlier Twins Totalt 9.5 Under @ 1.68). Multi-source lean under (Gleaner U7, Hellorookie U7 SGP, NRFI boards) supports direction; team total is the price-efficient expression.

**Risks / reject-if**  
- Soto/Vientos surprise activation (unlikely given Aug return dates) → re-price.  
- McLean early exit + bullpen collapse.  
- EI / walk-off sequences push Mets to 4+.  
- Marlins bullpen if Mets stack late vs soft arms.

**sources=**  
https://www.mlb.com/probable-pitchers  
https://www.espn.com/mlb/game/_/gameId/401816322/marlins-mets  
https://www.baseball-reference.com/previews/index.shtml  
https://www.thegleaner.com/story/sports/mlb/2026/07/30/marlins-at-mets-odds-picks-and-predictions/91101696007/  
https://hellorookie.com/marlins-vs-mets-same-game-parlay-strikeout-props-and-a-low-scoring-bet-for-july-30/  
https://www.sportsbookreview.com/picks/mlb/best-nrfi-bets-picks-today-july-30-2026/  
https://www.ballparkpal.com/Park-Factors.php  
https://baseballsavant.mlb.com/leaderboard/statcast-park-factors  
https://www.cbssports.com/fantasy/baseball/probable-pitchers/  

**Notes:** `p_model=0.58; EV=0.032; grade=B-; cat=BB_TOTALS; explore=zero; stake_hint=10; sources=https://www.espn.com/mlb/game/_/gameId/401816322/marlins-mets|https://www.mlb.com/probable-pitchers|https://www.ballparkpal.com/Park-Factors.php|https://www.thegleaner.com/story/sports/mlb/2026/07/30/marlins-at-mets-odds-picks-and-predictions/91101696007/|https://hellorookie.com/marlins-vs-mets-same-game-parlay-strikeout-props-and-a-low-scoring-bet-for-july-30/`

---

## Seat 3-side — REJECT (price kill)

### New York Mets vs Miami Marlins — game total  
**Selection:** `Totalt 7.5 (inkludert ekstra innings): Under 7.5` @ **1.67** · cat=**BB_TOTALS**

| Field | Value |
|-------|--------|
| US total | **7.0** (Under ≈ 1.95) |
| NT | Under **7.5** @ **1.67** (implied **59.9%**) |
| **p_model** | **0.59** (direction strong; number is “easy” vs 7.0) |
| **EV** | \(0.59 \times 1.67 - 1 = \mathbf{-0.015}\) |
| **reject** | **true** — right lean, wrong NT price (need \(p \ge 0.611\) for +2%) |

Same lesson as afternoon Twins Under 9.5 @ 1.68: **do not buy juiced game Unders** when team totals express the edge cleaner.

**Over 7.5 @ 2.00:** p≈0.42 → EV −16% · **reject**.

---

## Portfolio handoff (BB_TOTALS only)

| Rank | Selection | reject | p_model | odds | EV | cat | Action |
|------|-----------|--------|---------|------|-----|-----|--------|
| **1** | **`New York Mets totalt 3.5 (inkludert ekstra innings): Under 3.5`** | **false** | **0.58** | **1.78** | **+3.2%** | BB_TOTALS | **PLACE (only)** |
| 2 | CIN–PIT Totalt 9.5 Over | true | 0.55 | 1.80 | −1.0% | BB_TOTALS | Drop |
| 3 | ATL–WSH Totalt 9.5 Under | true | 0.52 | 1.89 | −1.7% | BB_TOTALS | Drop |
| 4 | NYM–MIA Totalt 7.5 Under | true | 0.59 | 1.67 | −1.5% | BB_TOTALS | Drop — juiced |
| 5 | WSH totalt 4.5 Under | true | 0.56 | 1.75 | −2.0% | BB_TOTALS | Drop |
| 6 | PIT totalt 4.5 Over | true | 0.56 | 1.72 | −3.7% | BB_TOTALS | Drop |

### Mutator one-liner

```
PLACE: New York Mets - Miami Marlins | New York Mets totalt 3.5 (inkludert ekstra innings): Under 3.5 @ 1.78 | p_model=0.58; EV=0.032; grade=B-; cat=BB_TOTALS; explore=zero; stake_hint=10
```

### Structured place / reject

| Decision | Match | Exact NT selection | Odds | p_model | EV | Grade | explore | cat |
|----------|-------|-------------------|------|---------|-----|-------|---------|-----|
| **PLACE** | New York Mets – Miami Marlins | `New York Mets totalt 3.5 (inkludert ekstra innings): Under 3.5` | 1.78 | 0.58 | +0.032 | B− | zero | BB_TOTALS |
| REJECT | Atlanta Braves – Washington Nationals | `Totalt 9.5 (inkludert ekstra innings): Under 9.5` | 1.89 | 0.52 | −0.017 | C | zero | BB_TOTALS |
| REJECT | Cincinnati Reds – Pittsburgh Pirates | `Totalt 9.5 (inkludert ekstra innings): Over 9.5` | 1.80 | 0.55 | −0.010 | C | zero | BB_TOTALS |
| REJECT | New York Mets – Miami Marlins | `Totalt 7.5 (inkludert ekstra innings): Under 7.5` | 1.67 | 0.59 | −0.015 | C+ | zero | BB_TOTALS |
| REJECT | New York Mets – Miami Marlins | `Totalt 7.5 (inkludert ekstra innings): Over 7.5` | 2.00 | 0.42 | −0.160 | D | zero | BB_TOTALS |

### Learning flags (for later reviewer; no ledger write)

- **BB_TOTALS price discipline (reinforced):** NT game Unders often **shorter** than US. Directional under leans die at 1.65–1.70. Prefer **team totals** ~1.78+ when offense-side info is discrete (IL, cold L10).  
- **Opener/bullpen games at GABP:** Over script needs the *home* offense to contribute; CIN 440 R kills Over EV even with Lowder +10% park.  
- **Line mismatch check:** Always compare NT total half-run (7.5 vs US 7.0) before pricing Under.

---

EV/ Stake calculations complete. Ready for portfolio construction or user confirmation.

**No ledger mutations performed.**
