# Research seat — BB_TOTALS / Runline / Snooker explore (thin) — 2026-07-31 ~02:00 Oslo

**Role:** research-seat (read-only) · **No ledger mutations**  
**Scope:** explore priorities **BB_TOTALS** (n≈1 thin) · **Snooker** (n thin) · **Runline** (n thin)  
**Board:** `collection_20260731_014502` · prematch West-Coast MLB ~03:40–04:10 + Shanghai Masters SF ~08:00  
**Desk rule:** max **1 placeable** across seat · EV floor **≥ 0.02** (prefer ≥0.04; allow ≥0.02 with multi-source) · tag `explore=thin`  
**Formula:** \(EV = p_{model} \times odds - 1\)

**Web:** live sources used · `sources=` on each seat  
**RESULT: placeable = 0**

---

## Gap / sample tags

| Family | Learning / log state | Tag this seat |
|--------|----------------------|---------------|
| BB_TOTALS | n≈1 (Mets team U3.5 Pending) · no settled leaf yet | `explore=thin cat=BB_TOTALS` |
| Baseball Handicap / Runline | Handicap − n=1 loss · Handicap + n=1 win · edges note −1.5 caution | `explore=thin cat=Runline` |
| Snooker | sport n=3 · ML n=2 · prior FramesHC sample | `explore=thin cat=Snooker*` |

---

## Board verification (exact NT markets)

### Baseball

| Match | KO (Oslo) | Market (exact) | Side A | Side B |
|-------|-----------|----------------|--------|--------|
| San Diego Padres – San Francisco Giants | 2026-07-31 **03:40** | `Vinner (inkludert ekstra innings)` | Padres **1.53** | Giants **2.24** |
| same | | `Handikap 2-veis -1.5 (inkludert ekstra innings)` | Padres −1.5 **2.10** | Giants +1.5 **1.61** |
| same | | `Totalt 8.5 (inkludert ekstra innings)` | Over **1.91** | Under **1.74** |
| same | | `San Diego Padres totalt 4.5 (inkludert ekstra innings)` | Over **1.91** | Under **1.74** |
| same | | `San Francisco Giants totalt 3.5 (inkludert ekstra innings)` | Over **1.87** | Under **1.77** |
| Athletics – Boston Red Sox | 2026-07-31 **03:40** | `Vinner (inkludert ekstra innings)` | ATH **2.40** | BOS **1.46** |
| same | | `Handikap 2-veis 1.5 (inkludert ekstra innings)` | ATH +1.5 **1.89** | BOS −1.5 **1.75** |
| same | | `Totalt 9.5 (inkludert ekstra innings)` | Over **1.72** | Under **1.93** |
| same | | `Athletics totalt 3.5 (inkludert ekstra innings)` | Over **1.66** | Under **2.01** |
| same | | `Boston Red Sox totalt 5.5 (inkludert ekstra innings)` | Over **1.77** | Under **1.87** |
| Los Angeles Dodgers – Seattle Mariners | 2026-07-31 **04:10** | `Vinner (inkludert ekstra innings)` | LAD **1.58** | SEA **2.14** |
| same | | `Handikap 2-veis -1.5 (inkludert ekstra innings)` | LAD −1.5 **2.15** | SEA +1.5 **1.57** |
| same | | `Totalt 8.5 (inkludert ekstra innings)` | Over **1.77** | Under **1.87** |
| same | | `Los Angeles Dodgers totalt 4.5 (inkludert ekstra innings)` | Over **1.85** | Under **1.78** |
| same | | `Seattle Mariners totalt 3.5 (inkludert ekstra innings)` | Over **1.74** | Under **1.90** |

### Snooker

| Match | KO | Market (exact) | Side A | Side B |
|-------|-----|----------------|--------|--------|
| Trump, Judd – Yize, Wu | 2026-07-31 **08:00** | `Vinner` | Trump **1.57** | Wu **2.15** |
| same · Shanghai Masters SF · **best of 19** | | `Antall partier 16.5` | Over **1.85** | Under **1.77** |
| same | | `Parti handikap -1.5` | Trump −1.5 **1.80** | Wu +1.5 **1.85** |
| same | | `1. Parti - Vinner` | Trump **1.75** | Wu **1.90** |

**Overround notes**  
- SD–SF 8.5: \(1/1.91+1/1.74 \approx 0.524+0.575 = 1.10\) (~10% hold). Under **juiced** vs US U8.5 ≈1.85 (−118).  
- ATH–BOS 9.5: O **1.72** / U **1.93** — US consensus total **10.0–10.5** (not 9.5). NT Over is the “easy number” at short juice.  
- LAD–SEA 8.5: near-even; US ~−110 both sides (~1.91). NT slightly shorter both ways.  
- Snooker frames 16.5: \(1/1.85+1/1.77 \approx 0.541+0.565 = 1.106\). Under juiced; Over is the only price-side.

---

## Pitchers / form (critical)

| Game | Venue | Home SP | Away SP | Notes |
|------|-------|---------|---------|-------|
| SD–SF | **Petco** (suppress) | **JP Sears** LHP 3-3, **3.86 ERA** (small sample ~6 G) | **Robbie Ray** LHP 9-6, **3.16 ERA**, WHIP ~1.31; 2 ER last 3 starts | Padres 55-53 hot streak; Giants 46-62, **20-35 road** |
| ATH–BOS | **Sutter Health** (inflate / top run park) · heat ~90°F+ | **Mason Barnett** RHP 1-1, **4.74 ERA**, weak K-BB | **Sonny Gray** RHP **12-2, 2.78 ERA**, FIP ~3.70 | US total **10–10.5**; BOS 56-51; ATH 45-63 |
| LAD–SEA | Dodger Stadium | **Roki Sasaki** RHP 4-5, **4.71 ERA** (recent: 1 ER last 2 GS per preview) | **SP conflict:** SI/MLB-series → **Bryce Miller** 2.75 ERA · other previews → **Bryan Woo** (poor road ERA) | LAD 68-40; SEA 53-56. **Do not size totals without SP lock** |

**Snooker form**  
- **Trump:** QF **6-0 Higgins** (5 centuries; 515-point unanswered streak reported); R16 6-4 Hawkins. Only **4 frames dropped** in two matches. World #1. H2H vs Wu **3–2**.  
- **Wu Yize:** defending **World Champion**; home Shanghai; QF beat Murphy in **decider**; R1 6-2 Si Jiahui. Prior comeback vs Trump (2025 Int’l: down 0-4, won 6-4).  
- Format SF: **best of 19** (two sessions). UK tip sheet prices Trump ML ~**8/13 (1.615)** — NT **1.57 shorter** (no lag value).

---

## Summary table (all candidates)

| # | Match | Selection (exact NT) | Odds | p_model | EV | Grade | Verdict |
|---|--------|----------------------|------|---------|-----|-------|---------|
| 1 | ATH–BOS | `Totalt 9.5 …: Over 9.5` | 1.72 | 0.58 | **−2.2%** | C+ thesis / D price | **REJECT** |
| 2 | ATH–BOS | `Totalt 9.5 …: Under 9.5` | 1.93 | 0.44 | **−15.1%** | D | **REJECT** |
| 3 | ATH–BOS | `Athletics totalt 3.5 …: Under 3.5` | 2.01 | 0.48 | **−3.5%** | C | **REJECT** |
| 4 | ATH–BOS | `Athletics totalt 3.5 …: Over 3.5` | 1.66 | 0.60 | **−0.4%** | C | **REJECT** |
| 5 | ATH–BOS | `Boston Red Sox totalt 5.5 …: Over 5.5` | 1.77 | 0.52 | **−8.0%** | D | **REJECT** |
| 6 | ATH–BOS | `Handikap …: Athletics +1.5` | 1.89 | 0.52 | **−1.7%** | C | **REJECT** |
| 7 | ATH–BOS | `Vinner …: Boston Red Sox` | 1.46 | 0.62 | **−9.5%** | D | **REJECT** |
| 8 | SD–SF | `Totalt 8.5 …: Under 8.5` | 1.74 | 0.54 | **−6.0%** | C | **REJECT** |
| 9 | SD–SF | `Totalt 8.5 …: Over 8.5` | 1.91 | 0.46 | **−12.1%** | D | **REJECT** |
| 10 | SD–SF | `San Diego Padres totalt 4.5 …: Under 4.5` | 1.74 | 0.55 | **−4.3%** | C | **REJECT** |
| 11 | SD–SF | `San Francisco Giants +1.5` | 1.61 | 0.60 | **−3.4%** | C | **REJECT** |
| 12 | SD–SF | `Vinner …: San Diego Padres` | 1.53 | 0.60 | **−8.2%** | D | **REJECT** |
| 13 | LAD–SEA | `Totalt 8.5 …: Under 8.5` | 1.87 | 0.53 | **−0.9%** | C | **REJECT** |
| 14 | LAD–SEA | `Los Angeles Dodgers totalt 4.5 …: Under 4.5` | 1.78 | 0.52 | **−7.4%** | D | **REJECT** |
| 15 | LAD–SEA | `Seattle Mariners totalt 3.5 …: Under 3.5` | 1.90 | 0.52 | **−1.2%** | C | **REJECT** |
| 16 | LAD–SEA | `Seattle Mariners +1.5` | 1.57 | 0.60 | **−5.8%** | D | **REJECT** |
| 17 | LAD–SEA | `Vinner …: Los Angeles Dodgers` | 1.58 | 0.58 | **−8.4%** | D | **REJECT** |
| 18 | Trump–Wu | `Vinner: Trump, Judd` | 1.57 | 0.58 | **−8.9%** | D | **REJECT** |
| 19 | Trump–Wu | `Parti handikap -1.5: Trump, Judd -1.5` | 1.80 | 0.50 | **−10.0%** | D | **REJECT** |
| 20 | Trump–Wu | `Parti handikap -1.5: Yize, Wu +1.5` | 1.85 | 0.52 | **−3.8%** | C | **REJECT** |
| 21 | Trump–Wu | `Antall partier 16.5: Over 16.5` | 1.85 | 0.55 | **+1.75%** | C+ / thin | **REJECT** (&lt;0.02 bar) |
| 22 | Trump–Wu | `Antall partier 16.5: Under 16.5` | 1.77 | 0.48 | **−15.0%** | D | **REJECT** |

**Placeable count: 0**  
**Closest miss:** Snooker frames Over 16.5 @ 1.85 (EV **+1.75%** base) — fails explore bar 0.02 without stronger multi-source frame lean.

---

## Seat deep-dives (shortlist only)

### Seat A — REJECT (BB_TOTALS) — ATH–BOS Totalt 9.5 Over

| Field | Value |
|-------|--------|
| Kick-off | Thu 2026-07-30 local · **Sutter Health Park** · ~03:40 Oslo Fri |
| SP | Gray **2.78 ERA / 12-2** vs Barnett **4.74 ERA** |
| Park / wx | Sutter = high run environment · heat **~90°F+** |
| US market | Total **10.0** (SI/ESPN/Action cluster) to **10.5** (some books/Dimers) |
| NT | `Totalt 9.5 …: Over 9.5` @ **1.72** · imp **58.1%** |
| **p_model** | **0.58** base · cons 0.55 · opt 0.62 |
| **EV** | **−2.2%** base · cons −5.4% · opt **+6.6%** |
| Grade | C+ thesis / **D price** |
| **reject** | **true** |

**Thesis**  
Direction is real: weak home SP + inflated park + heat → mean total ~10.0–10.3. That makes **Over 9.5** the structurally “easy” side vs US 10/10.5. But NT prices it at **1.72** (need **p ≥ 0.593** for +2% EV). Normal approx with μ=10.0–10.2, σ≈3 → p(over 9.5) ≈ **0.56–0.59** — base lands **below** juice. Same pattern as prior BB_TOTALS seat (Mets game U7.5 @ 1.67 rejected as juiced easy number).

**Risks**  
Gray complete-game under script; total board already moved with park; EI clause.

**sources=**  
https://www.actionnetwork.com/mlb/boston-red-sox-vs-athletics-prediction-pick-odds-mlb-thursday-july-30  
https://www.si.com/betting/red-sox-vs-athletics-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30  
https://www.thespread.com/mlb-articles/red-sox-vs-athletics-prediction-and-best-bet-for-thursday-july-30-2026/  
https://www.espn.com/mlb/game/_/gameId/401816329/red-sox-athletics  
https://www.dimers.com/mlb/news/boston-red-sox-vs-athletics-prediction-07-30-2026-ac  

**Notes:** `p_model=0.58; EV=-0.022; grade=C; cat=BB_TOTALS; explore=thin; reject=true; reason=US_total_10to10.5_but_NT_O9.5_juiced_1.72; sources=https://www.actionnetwork.com/mlb/boston-red-sox-vs-athletics-prediction-pick-odds-mlb-thursday-july-30|https://www.si.com/betting/red-sox-vs-athletics-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30|https://www.espn.com/mlb/game/_/gameId/401816329/red-sox-athletics`

---

### Seat B — REJECT (BB_TOTALS) — ATH team Under 3.5 @ 2.01

| Field | Value |
|-------|--------|
| Selection | `Athletics totalt 3.5 (inkludert ekstra innings): Under 3.5` @ **2.01** |
| Thesis pull | Gray elite → suppress ATH |
| Counter | Sutter run park + heat; mean ATH runs likely **~4.0–4.5** even vs Gray |
| **p_model** | **0.48** base (mean≈4.2) · cons 0.42 · opt 0.54 |
| **EV** | **−3.5%** base · opt **+8.5%** only if mean ≤3.3 |
| **reject** | **true** — price looks fat; true under rate at hitter park fails 0.50 |

**sources=** same as Seat A + Gray form tables on Action Network.

**Notes:** `p_model=0.48; EV=-0.035; grade=C; cat=BB_TOTALS; explore=thin; reject=true; reason=Sutter_inflation_kills_team_U3.5_vs_Gray; sources=https://www.actionnetwork.com/mlb/boston-red-sox-vs-athletics-prediction-pick-odds-mlb-thursday-july-30|https://www.si.com/betting/red-sox-vs-athletics-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30`

---

### Seat C — REJECT (BB_TOTALS / Runline) — SD–SF Petco

| Field | Value |
|-------|--------|
| SPs | Ray **3.16** vs Sears **3.86** · both LHP · **Petco** |
| US | SD **−161 (~1.62)** · total **8.5** O−102 / U−118 · SF +1.5 **−163 (~1.61)** |
| NT vs sharp | Padres ML **1.53 &lt; US** (no favorite lag) · SF +1.5 **1.61 = sharp** · U8.5 **1.74 &lt; US ~1.85** (juiced) |
| Best lean | Under / Ray team-suppress / SF dog RL — **all fail price** |
| Padres U4.5 @ 1.74 | YouTube/public lean exists; need p≥0.586 for +2% — base **0.55** → **−4.3%** |
| Giants +1.5 @ 1.61 | p_cover base **0.60** → EV **−3.4%** (need ≥0.634) |
| **reject** | **true** entire card |

**sources=**  
https://www.si.com/betting/giants-vs-padres-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30  
https://www.espn.com/mlb/game/_/gameId/401816331/giants-padres  
https://www.nytimes.com/athletic/mlb/game/san-diego-padres-vs-san-francisco-giants/DBlH5SXWlrz5fU67/  
https://sports.betmgm.com/en/blog/mlb/giants-padres-prediction-odds-player-prop-bets-picks-jul-30-2026-jaa-mlb/  

**Notes:** `reject=true; placeable=0; cat=BB_TOTALS|Runline; explore=thin; reason=Petco_under_lean_but_NT_U_and_ML_juiced_vs_US; sources=https://www.si.com/betting/giants-vs-padres-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30|https://www.espn.com/mlb/game/_/gameId/401816331/giants-padres`

---

### Seat D — REJECT (BB_TOTALS) — LAD–SEA Under / team unders

| Field | Value |
|-------|--------|
| SP issue | **Miller vs Woo conflict** across SI/MLB-series vs Yahoo/Winnersandwhiners/Athletic |
| Directional | One outlet likes **Under 8.5**; Sasaki “trending up”; SEA road offense soft |
| NT U8.5 @ 1.87 | need p≥0.545 for +2%; base **0.53** → **−0.9%** |
| SEA U3.5 @ 1.90 | need p≥0.537; base **0.52** → **−1.2%** |
| LAD ML 1.58 | Dimers WP ~**58%** → EV **−8%** |
| SEA +1.5 @ 1.57 | need p≥0.650; RL cover ~0.58–0.62 → **fail** |
| **reject** | **true** — SP uncertainty + no price edge vs US |

**sources=**  
https://www.mlb.com/gameday/mariners-vs-dodgers/2026/07/30/823921/preview  
https://www.si.com/mlb/mariners/onsi/mariners-probable-starters-vs-dodgers-for-pivotal-july-28-30-series  
https://winnersandwhiners.com/free-picks/mlb/seattle-mariners-vs-los-angeles-dodgers-picks-prediction-odds-and-line-movement-for-thursday-july-30-2026  
https://sports.yahoo.com/articles/mlb-expert-picks-baseball-predictions-140725417.html  
https://www.dimers.com/mlb/predictions/2026_128_lad_sea  

**Notes:** `reject=true; cat=BB_TOTALS; explore=thin; reason=SP_conflict_Miller_vs_Woo_and_U8.5_EV_lt_0.02; sources=https://www.mlb.com/gameday/mariners-vs-dodgers/2026/07/30/823921/preview|https://winnersandwhiners.com/free-picks/mlb/seattle-mariners-vs-los-angeles-dodgers-picks-prediction-odds-and-line-movement-for-thursday-july-30-2026`

---

### Seat E — REJECT (Snooker) — Trump ML / −1.5 / frames

| Field | Value |
|-------|--------|
| Event | Shanghai Masters **SF** · best of **19** · KO **08:00** Oslo |
| Trump ML @ 1.57 | imp **63.7%** · UK ~**1.615** · NT **shorter** · fair base **~0.58** (home world champ Wu) → EV **−8.9%** |
| Trump −1.5 @ 1.80 | need win by **≥2 frames** (not 10-9) · base p **0.50** → EV **−10%** |
| Wu +1.5 @ 1.85 | base p **0.52** → EV **−3.8%** |
| Frames O16.5 @ 1.85 | competitive SF mean often 17+; Trump form pulls short · base **0.55** → EV **+1.75%** **&lt; 0.02 bar** |
| Frames U16.5 @ 1.77 | form lean but juiced · base **0.48** → **−15%** |
| **reject** | **true** all snooker |

**Thesis**  
Trump’s QF demolition is real, but pricing already embeds it (NT ML tighter than UK). Wu is not a soft SF opponent: world title + home crowd + proven Trump comeback. Frame total is a coin-flip-ish 16.5 with slight Over price-side only — not enough multi-source conviction to force a thin-sample snooker explore at +1.75% EV.

**sources=**  
https://news.bet365.com/en-gb/article/snooker-judd-trump-wu-yize-prediction-and-tips/2026073017253282269  
https://etusuora.com/en/news/snooker-shanghai-masters-quarter-finals-wu-trump-higgins-murphy-2026-7-30  
https://etusuora.com/en/snooker/wst/shanghai-masters  
https://scores24.live/en/snooker/m-31-07-2026-trump-judd-yize-wu-prediction  

**Notes:** `p_model_O16.5=0.55; EV_O16.5=+0.0175; p_model_TrumpML=0.58; EV_TrumpML=-0.089; grade=C; cat=SnookerFrames|SnookerML; explore=thin; reject=true; reason=ML_juiced_vs_UK_frames_EV_below_0.02_bar; sources=https://news.bet365.com/en-gb/article/snooker-judd-trump-wu-yize-prediction-and-tips/2026073017253282269|https://etusuora.com/en/snooker/wst/shanghai-masters|https://etusuora.com/en/news/snooker-shanghai-masters-quarter-finals-wu-trump-higgins-murphy-2026-7-30`

---

## EV / stake math (calculator)

| Candidate | Odds | Imp. | p base | EV base | p for EV=0 | p for EV≥0.02 | Clears? |
|-----------|------|------|--------|---------|------------|---------------|---------|
| ATH–BOS O9.5 | 1.72 | 58.1% | 0.58 | −2.2% | 0.581 | 0.593 | **NO** |
| ATH U3.5 | 2.01 | 49.8% | 0.48 | −3.5% | 0.498 | 0.508 | **NO** |
| SD–SF U8.5 | 1.74 | 57.5% | 0.54 | −6.0% | 0.575 | 0.586 | **NO** |
| SD–SF Padres U4.5 | 1.74 | 57.5% | 0.55 | −4.3% | 0.575 | 0.586 | **NO** |
| SF +1.5 | 1.61 | 62.1% | 0.60 | −3.4% | 0.621 | 0.634 | **NO** |
| LAD–SEA U8.5 | 1.87 | 53.5% | 0.53 | −0.9% | 0.535 | 0.545 | **NO** |
| SEA U3.5 | 1.90 | 52.6% | 0.52 | −1.2% | 0.526 | 0.537 | **NO** |
| Trump ML | 1.57 | 63.7% | 0.58 | −8.9% | 0.637 | 0.650 | **NO** |
| Trump −1.5 | 1.80 | 55.6% | 0.50 | −10.0% | 0.556 | 0.567 | **NO** |
| **Frames O16.5** | **1.85** | **54.1%** | **0.55** | **+1.75%** | **0.541** | **0.551** | **NO** (bar) |

EV/Stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Portfolio handoff

| Rank | Selection | reject | p_model | odds | EV | cat | Action |
|------|-----------|--------|---------|------|-----|-----|--------|
| — | *(none)* | — | — | — | — | — | **PLACE none** |
| 1 closest | Frames 16.5 Over (Trump–Wu) | true | 0.55 | 1.85 | +1.75% | SnookerFrames | Drop — bar |
| 2 | ATH–BOS Totalt 9.5 Over | true | 0.58 | 1.72 | −2.2% | BB_TOTALS | Drop — juice |
| 3 | LAD–SEA Totalt 8.5 Under | true | 0.53 | 1.87 | −0.9% | BB_TOTALS | Drop — SP noise |

### Structured result

```
PLACEABLE: 0
PLACE: none
explore=thin
cats_scanned=BB_TOTALS|Runline|SnookerML|SnookerFrames|SnookerHC
best_near_miss=Trump-Wu Antall partier 16.5 Over 16.5 @ 1.85 | p_model=0.55; EV=+0.0175; reject=bar
reason=no_candidate_clears_EV_0.02_with_pitcher_or_multi_source_confirmation
file=outbox/research_seat_bb_snooker_0200_2026-07-31.md
```

**Tags:** `explore=thin` · `placeable=0` · pitchers confirmed for SD–SF (Ray/Sears) and ATH–BOS (Gray/Barnett) · LAD–SEA SP **unconfirmed** (Miller vs Woo) · snooker SF best-of-19 verified.

---

## Research quality checklist

- [x] Collection odds verified vs `collection_20260731_014502.json`
- [x] Live web per shortlist seat (`sources=` on each)
- [x] Pitchers checked (critical) · SP conflict documented for LAD–SEA
- [x] NT vs US/UK price lag checked (no free juice)
- [x] EV formula \(p \times odds - 1\) · ranges base/cons/opt
- [x] Max 1 placeable rule → empty set preferred over forced C-grade
- [x] No ledger mutation (research-seat read-only)
