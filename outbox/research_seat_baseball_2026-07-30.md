# Research seat — Baseball (MLB) — 2026-07-30

**Role:** research-seat (read-only) · **No ledger mutations**  
**Window note:** day games (Oslo ~18:10–20:10) · cat ML / HC  
**Desk rule applied:** max **1 placeable** baseball seat unless two clear +EV → only **one** clear +EV found.

**Web:** live sources used · `sources=` on each seat  
**Formula:** \(EV = p_{model} \times odds - 1\)

---

## Board summary

| # | Match | Market | Odds (NT) | KO Oslo | Cat | Pitchers (official) | Park | Verdict |
|---|--------|--------|-----------|---------|-----|---------------------|------|---------|
| 1 | Rays vs Rangers | Vinner (EI): **Rays** | **1.49** | ~18:10 | ML | **McClanahan** (L, 9-6, 3.09) vs **Winn** (R, 5-3, 6.11, **0 GS / bulk-reliever profile**) | Tropicana Field (PF ~97, pitcher) | **PLACE** |
| 2 | Twins vs Royals | Vinner (EI): **Twins** | **1.65** | ~19:40 | ML | **Ober** (R, 7-3, 4.56) vs **Cameron** (L, 5-8, 4.93) | Target Field (~101–103, mild hit) | **REJECT** |
| 3 | White Sox vs Yankees | Handikap 2-veis **CHW +1.5** (EI) | **1.45** | ~20:10 | HC | **Burke** (R, 7-5, 3.19) vs **Weathers** (L, 4-7, 4.25) | Rate Field | **REJECT** (thin / short vs sharp) |
| 4 | Cardinals vs Cubs | ML optional ~1.77 / 1.86 | — | afternoon US | ML | **Pallante** (R, 11-6, 3.77) vs **Assad** (R, 6-1, 3.86) | Busch (pitcher) | **REJECT** optional — no clear edge |

---

## Seat 1 — PLACEABLE

### Tampa Bay Rays vs Texas Rangers  
**Selection:** Vinner (inkludert ekstra innings): **Tampa Bay Rays** @ **1.49** · cat=**ML**

| Field | Value |
|-------|--------|
| Kick-off | Thu 2026-07-30 · Tropicana Field · 12:10 ET / ~18:10 Oslo |
| Records | **Rays 63-44** (1st AL East) · **Rangers 55-53** |
| SP home | **Shane McClanahan** LHP — 9-6, **3.09 ERA**, 88 K / 96.0 IP, WHIP ~1.14 · L15 starts ERA ~2.65 |
| SP away | **Cole Winn** RHP — 5-3, **6.11 ERA**, 36 K / **35.1 IP**, **39 G, 0 GS** (relief / bulk / emergency start profile — not a rotation ace) |
| Recent McClanahan | 7/24 vs CLE: 5.0 IP, 1 ER · 7/19 @ BOS: 5.0 IP, 5 ER · 7/8 vs NYY: 6.1 IP, 0 ER |
| Series form | Rays shut out Rangers **3-0** (prior day of series); home dome environment favors pitching |
| Park | **Tropicana Field** — Statcast multi-year PF ~**97** (run-suppressing); classic pitcher park post-return |
| Implied | \(1/1.49 \approx 67.1\%\) |
| **p_model** | **0.72** (base) · cons 0.68 · opt 0.76 |
| **EV** | **+7.3%** base · cons +1.3% · opt +13.2% |
| Grade | **B+** (clear SP gap + team quality; short price + Winn-role variance) |
| **reject** | **false** |
| stake_hint | Phase band 10–12 NOK if portfolio slot free (mutator decides) |

**Thesis**  
Official MLB / Savant / starting-lineups still list **Winn @ McClanahan** for this date. McClanahan is a true #1-caliber lefty (season 3.09, strong mid-year stretch). Winn’s 2026 body of work is **short-relief volume with a 6+ ERA**, not a proven multi-inning starter — even if used as opener/bulk, quality and depth for Texas is a mismatch against a 63-win Rays club at home in a pitcher park. Market implies ~67%; model needs only slight edge for +EV and has a **large** pitching delta.

**Risks / reject-if**  
- Late flip to **Nathan Eovaldi** (earlier SI/PitcherList rotation notes had Eovaldi Thu) → re-price; p_model drops toward ~0.62–0.65 → **EV ≤ 0 at 1.49** → drop.  
- Opener script: Winn 1–2 IP then deGrom/Eovaldi-tier bulk (unlikely same day) still reduces edge.  
- Baseball single-game variance; short ML leaves little cushion if Rays’ bats go cold.

**sources=**  
https://www.mlb.com/rangers/roster/probable-pitchers  
https://www.mlb.com/rays/roster/probable-pitchers  
https://www.mlb.com/starting-lineups  
https://baseballsavant.mlb.com/preview?game_pk=822946&game_date=2026-07-30  
https://www.mlb.com/rays/player/shane-mcclanahan-663556  
https://www.mlb.com/rangers/player/cole-winn-668390  
https://baseballsavant.mlb.com/leaderboard/statcast-park-factors  
https://www.baseball-reference.com/teams/TBR/2026.shtml  

**Notes tag (for mutator):**  
`p_model=0.72; EV=0.073; grade=B+; cat=ML; sources=https://www.mlb.com/rangers/roster/probable-pitchers|https://www.mlb.com/rays/roster/probable-pitchers|https://baseballsavant.mlb.com/preview?game_pk=822946&game_date=2026-07-30|https://www.mlb.com/rays/player/shane-mcclanahan-663556|https://www.mlb.com/rangers/player/cole-winn-668390`

---

## Seat 2 — REJECT

### Minnesota Twins vs Kansas City Royals  
**Selection:** Vinner (EI): **Minnesota Twins** @ **1.65** · cat=**ML**

| Field | Value |
|-------|--------|
| Kick-off | Target Field · 12:40 CT / ~19:40 Oslo |
| Records | Twins **54-55** · Royals **46-63** (worst AL Central) |
| SP home | **Bailey Ober** RHP — 7-3, **4.56 ERA**, 60 K / 81.0 IP, WHIP 1.25 |
| SP away | **Noah Cameron** LHP — 5-8, **4.93 ERA**, 100 K / 107.2 IP, WHIP 1.41 · team **~5-15** in his starts |
| Form / news | Ober strong W-L but **post-IL / recent stretch ERA ~5.4**, weak xERA percentiles (SI); **Byron Buxton → IL (hip)** Wed — major OF/offense hit |
| Series | Split first two; KC **4-0** shutout Wed |
| Bullpens | Both clubs **bottom-five bullpen ERA** (SI) → late-inning coin-flip risk |
| Park | Target Field multi-year PF ~**103** (slightly hitter for runs; HR mild suppress) |
| Implied | \(1/1.65 \approx 60.6\%\) |
| **p_model** | **0.57** (base) · cons 0.54 · opt 0.61 |
| **EV** | **−6.0%** base · cons −10.9% · opt +0.7% |
| Grade | C− |
| **reject** | **true** — reason: **no +EV**; home ML priced for healthier offense + better starter narrative than current form supports |

**Thesis**  
Quality gap on paper (Ober > Cameron, home vs last-place road club) but Buxton absence, Ober’s recent/x-metrics, and dual bad bullpens erase the 60%+ win rate needed at 1.65. SI fair-ish Twins ML ~−143 (≈1.70) still not a clear model edge for NT 1.65.

**sources=**  
https://www.mlb.com/twins/roster/probable-pitchers  
https://www.si.com/betting/royals-vs-twins-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30  
https://www.espn.com/mlb/game/_/gameId/401816327/royals-twins  
https://www.nytimes.com/athletic/mlb/game/kansas-city-royals-vs-minnesota-twins/hNtCNDsDPLLUKwD5/  

**Notes:** `p_model=0.57; EV=-0.06; grade=C-; cat=ML; reject=true; reason=thin_form_buxton_IL; sources=https://www.si.com/betting/royals-vs-twins-prediction-odds-probable-pitchers-prop-bets-for-thursday-july-30|https://www.mlb.com/twins/roster/probable-pitchers`

---

## Seat 3 — REJECT

### Chicago White Sox vs New York Yankees  
**Selection:** Handikap 2-veis **1.5** (EI): **Chicago White Sox +1.5** @ **1.45** · cat=**HC**

| Field | Value |
|-------|--------|
| Kick-off | Rate Field · 14:10 ET / ~20:10 Oslo |
| Records | White Sox **56-51** (1st AL Central) · Yankees **61-47** (2nd AL East, −2.5 GB Rays) |
| SP home | **Sean Burke** RHP — **7-5, 3.19 ERA**, 130 K / 118.1 IP, WHIP **1.12** |
| SP away | **Ryan Weathers** LHP — 4-7, **4.25 ERA**, 122 K / 108.0 IP, WHIP 1.27 |
| Injuries NYY | **Aaron Judge 60-day IL**; Stanton 10-day; Bellinger 10-day; Rodón / Schmidt IL — offense + SP depth gutted |
| Series | NYY 9-5, 3-2; CHW **6-5 F/12** (7/29) — competitive; CHW took last |
| Analytics | ESPN matchup predictor **CHW 54.3% / NYY 45.7%** win |
| Sharp price | DK CHW +1.5 ~**−196 (≈1.51)**; NT **1.45** is **shorter** than public sharp |
| Implied NT | \(1/1.45 \approx 69.0\%\) cover |
| **p_model** (cover +1.5) | **0.69** base · cons 0.66 · opt 0.74 |
| **EV** | **~0.0%** base · cons −4.3% · opt +7.3% |
| Grade | C+ thesis / **C− price** |
| **reject** | **true** — reason: **not clear +EV at 1.45**; solid sides case but price ≤ market fair |

**Thesis**  
Pitching (Burke > Weathers) + Yankees star absences + home Central leader → real chance CHW wins outright or loses by 1. Cover p sits near the **breakeven** for 1.45. Sport-edges note: **MLB −1.5 / short handicap caution** until sample; desk prefers confirmed SP MLs. Without a 72%+ cover conviction or better price (≥1.55), skip.

**sources=**  
https://www.espn.com/mlb/game/_/gameId/401816328/yankees-white-sox  
https://www.espn.com/mlb/preview/_/gameId/401816328  
https://www.mlb.com/gameday/yankees-vs-white-sox/2026/07/30/824568/preview  

**Notes:** `p_model=0.69; EV=0.00; grade=C; cat=HC; reject=true; reason=short_vs_market_thin_EV; sources=https://www.espn.com/mlb/game/_/gameId/401816328/yankees-white-sox|https://www.espn.com/mlb/preview/_/gameId/401816328`

---

## Seat 4 — OPTIONAL REJECT (no place)

### St. Louis Cardinals vs Chicago Cubs  
**Markets:** MLs ~**1.77 / 1.86** (side-dependent; not required on NT board)

| Field | Value |
|-------|--------|
| Venue | Busch Stadium · Cubs @ Cardinals |
| Records | Cubs **61-47** · Cardinals **54-54** |
| SP | **Javier Assad** (CHC) 6-1, **3.86 ERA**, WHIP 1.12 vs **Andre Pallante** (STL) 11-6, **3.77 ERA**, WHIP 1.21 |
| Read | Near-even quality SPs; Cubs better season record but road; Busch pitcher-lean |
| **p_model / EV** | No side clears ~55–57% needed for 1.77–1.86 with conviction |
| **reject** | **true** — reason: **no stronger edge than Seat 1**; even duel |

**sources=**  
https://www.mlb.com/cubs/roster/probable-pitchers  
https://www.espn.com/mlb/game/_/gameId/401816326/cubs-cardinals  
https://www.nytimes.com/athletic/mlb/game/chicago-cubs-vs-st.-louis-cardinals/cr3KpsvkqJJx5aFR/  

---

## Portfolio handoff (baseball only)

| Rank | Seat | reject | p_model | odds | EV | cat | Action for portfolio/mutator |
|------|------|--------|---------|------|-----|-----|------------------------------|
| **1** | **Rays ML** | **false** | **0.72** | **1.49** | **+7.3%** | ML | **Only placeable baseball seat** |
| 2 | Twins ML | true | 0.57 | 1.65 | −6.0% | ML | Drop |
| 3 | White Sox +1.5 | true | 0.69 | 1.45 | ~0% | HC | Drop (watch if odds → ≥1.55) |
| 4 | Cards/Cubs ML | true | n/a | ~1.8 | n/a | ML | Drop |

**Placeable count:** **1** (Rays) — second clear +EV **not** found.

**Confirm before log:** re-check Rangers SP still **Winn** (or equivalent non-ace bulk) on MLB lineups within 60–90 min of KO; if Eovaldi/deGrom listed, **void this seat**.

**EV/stake calculations complete. Ready for portfolio construction (mutator only appends).**

---

*Research-seat complete · 2026-07-30 · no bet_log / bankroll writes*
