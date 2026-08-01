# Research seat — LIVE MLB — 2026-07-30 ~21:50 Oslo

**Role:** research-seat (read-only) · **No ledger mutations**  
**Window:** LIVE baseball · board snapshot ~21:25 Oslo · re-verified live score/inning via web **NOW**  
**Desk rule:** score/inning state **mandatory** · Prefer **DROP** if state unclear or juice gone · **Max 1 placeable**

**Web:** live sources used · `sources=` on each seat  
**Formula:** \(EV = p_{model} \times odds - 1\)

**RESULT: placeable = 0** (neither candidate clears true edge vs live NT price / sharp live)

---

## Live board re-verify (web NOW)

| # | Match | Live score | Inning / outs | SPs remaining (state) | NT prices (snapshot) | Sharp live (DK/ESPN widget) | Verdict |
|---|--------|------------|---------------|----------------------|----------------------|-----------------------------|---------|
| 1 | NYY @ CHW | **0–0** | **Bot 4th** · Weathers on mound · Grichuk 1B · C. Montgomery AB | **Burke** done 4.0 (1 H, 0 R, 2 BB, **10 K**, 70 pc) — still available for more; **Weathers** 3.0+ (2 H, 0 R, 2 BB, 3 K, 61 pc) active | CHW ML **~1.60** · NYY ML **~2.15** · Tot **~4.5** · NYY +1.5 **~1.42** | CHW **−158 (~1.63)** · NYY **+121 (~2.21)** · o/u **4.5** (−129/−101) · NYY +1.5 **−234 (~1.43)** | **DROP** |
| 2 | CHC @ STL | **1–1** | **Top 5th, 1 out** · Pallante vs Swanson · bases empty | **Assad** 4.0 (5 H, 1 ER, 2 BB, 5 K, **71 pc**) · **Pallante** 4.1 (5 H, 1 ER, 0 BB, 2 K, **53 pc**) both still in | Cards ML **~1.75** · Cubs ML **~1.90** · Tot **6.5** even **~1.85** | Cards **−127 (~1.79)** · Cubs **−106 (~1.94)** · o/u **6.5** (−107/−122) | **DROP** |

**State quality:** both games have clear score + inning + pitch counts. No ambiguity on state → reject is **price/edge**, not missing state.

---

## Seat 1 — DROP (no edge)

### Chicago White Sox vs New York Yankees (LIVE)
**Markets considered:** Vinner (EI) CHW ~**1.60** / NYY ~**2.15** · Totalt ~**4.5** · Handikap NYY **+1.5** ~**1.42**

| Field | Value |
|-------|--------|
| Venue / KO | Rate Field · day game (14:10 ET) · LIVE mid |
| Records | CHW **56-51** (1st AL Central) · NYY **61-47** (2nd AL East) |
| Live score | **NYY 0, CHW 0** |
| Inning | **Bottom 4th** (Weathers facing C. Montgomery; R. Grichuk on 1B) |
| SP home | **Sean Burke** RHP — **4.0 IP, 1 H, 0 ER, 2 BB, 10 K, 70-45** · season 7-5, **3.09 ERA** · dominant game score ~68 |
| SP away | **Ryan Weathers** LHP — **3.0+ IP, 2 H, 0 ER, 2 BB, 3 K, 61 pc** · season 4-7, 4.25 ERA · still active, man on |
| Bullpen / series tax | **12-inning** CHW 6–5 walk-off win **7/29** — both pens used deep (Hicks/Taylor etc. on CHW side; multi-RP chain for NYY). Prefer starters stay deep; late-inning variance elevated once SPs exit |
| NYY injuries | **Judge 60-day IL**; Stanton 10-day; Bellinger 10-day; Rodón/Schmidt IL — offense gutted vs preseason chalk |
| ESPN WP (earlier mid-game) | **CHW ~57.9%** / NYY ~42% (scoreless mid) |
| Sharp live ML | CHW **~1.63** · NYY **~2.21** — **NT CHW 1.60 and NYY 2.15 both shorter than DK** (juice gone / no lag edge) |
| Sharp live total | **4.5** with u4.5 ≈ **1.99** (−101) · o4.5 ≈ **1.78** (−129) |
| Sharp live RL | NYY +1.5 ≈ **1.43** (−234) vs NT **1.42** — identical juice |

### EV table (base / cons / opt)

| Selection | Odds (NT) | Imp. | p_model base | EV base | p cons / EV | p opt / EV | Grade | Place? |
|-----------|-----------|------|--------------|---------|-------------|------------|-------|--------|
| **CHW ML (EI)** | **1.60** | 62.5% | **0.58** | **−7.2%** | 0.55 / −12.0% | 0.62 / −0.8% | C | **NO** |
| NYY ML (EI) | 2.15 | 46.5% | 0.42 | −9.7% | 0.38 / −18.3% | 0.46 / −1.1% | D+ | **NO** |
| NYY +1.5 (EI) | 1.42 | 70.4% | 0.70 | −0.6% | 0.67 / −4.9% | 0.74 / +5.1% | C | **NO** |
| Under 4.5 (if ~1.90) | ~1.90 | 52.6% | 0.53 | +0.7% | 0.48 / −8.8% | 0.58 / +10.2% | C / thin | **NO** |
| Over 4.5 (if ~1.85) | ~1.85 | 54.1% | 0.47 | −13.1% | 0.42 / −22.3% | 0.52 / −3.8% | D | **NO** |

**Thesis (why no place)**  
Burke’s 10-K/4.0 IP outing is real and tilts the game toward CHW + low total, but **the market has already moved**: sharp live CHW ~1.63, total 4.5, NYY +1.5 ~1.43. NT CHW **1.60** needs ≥62.5% while ESPN mid-game WP sat ~**58%**; even a model bump to 0.60–0.62 for Burke dominance leaves **EV ≤ 0**. Dog ML and short +1.5 are priced to sharp — no lag. Under 4.5 is the only *directional* lean (0–0 through 4 + K-dominant SP), but at ~even/short juice EV is **thin** and **bot-4th baserunner risk is live now**. Desk rule: **prefer DROP if juice gone**.

**Risks / reject-if (already met)**  
- Juice ≤ sharp → **DROP**  
- Baserunner in bot 4th can flip total/ML within one pitch  
- Post-12-inning bullpens: if Burke exits early (70 pc already), late over/under variance spikes either way  

**sources=**  
https://www.espn.com/mlb/game/_/gameId/401816328/yankees-white-sox  
https://www.espn.com/mlb/boxscore/_/gameId/401816328  
https://www.nytimes.com/athletic/mlb/game/chicago-white-sox-vs-new-york-yankees/QicJ14LLfJLD7VDA/  
https://www.mlb.com/news/edgar-quero-walk-off-white-sox-win-yankees  

**Notes tag:**  
`reject=true; placeable=0; live=true; score=0-0; inning=bot4; p_model_CHW=0.58; EV_CHW=-0.072; reason=juice_gone_vs_DK_no_clear_+EV; sources=https://www.espn.com/mlb/game/_/gameId/401816328/yankees-white-sox|https://www.espn.com/mlb/boxscore/_/gameId/401816328`

---

## Seat 2 — DROP (no edge)

### St. Louis Cardinals vs Chicago Cubs (LIVE)
**Markets considered:** Vinner (EI) Cards **~1.75** / Cubs **~1.90** · Totalt **6.5** O/U even **~1.85**

| Field | Value |
|-------|--------|
| Venue / KO | Busch Stadium · day game · LIVE mid |
| Records | Cubs **61-47** · Cardinals **54-54** |
| Live score | **CHC 1, STL 1** |
| Inning | **Top 5th, 1 out** · Pallante vs D. Swanson · bases empty |
| SP away | **Javier Assad** RHP — **4.0 IP, 5 H, 1 ER, 2 BB, 5 K, 71-44** · season ~3.76–3.86 ERA · game score ~51 · pitch count mid (1–2 IP left typical) |
| SP home | **Andre Pallante** RHP — **4.1 IP, 5 H, 1 ER, 0 BB, 2 K, 53-34** · season 11-6, ~3.70–3.77 ERA · **efficient**, can go deep |
| Series | Cubs took early series games (7–3, 10–2); Cards **3–2 F/10** on 7/29 — **both pens taxed** overnight |
| Injuries note | CHC RPs Roberts/Milner/Martin IL list presence; STL JoJo Romero 15-day IL — late leverage thinner than ideal both sides |
| Sharp live ML | Cards **~1.79 (−127)** · Cubs **~1.94 (−106)** — **NT Cards 1.75 / Cubs 1.90 both slightly shorter than DK** |
| Sharp live total | **6.5** o−107 / u−122 |

### EV table

| Selection | Odds (NT) | Imp. | p_model base | EV base | p cons / EV | p opt / EV | Grade | Place? |
|-----------|-----------|------|--------------|---------|-------------|------------|-------|--------|
| **Cards ML (EI)** | **1.75** | 57.1% | **0.52** | **−9.0%** | 0.48 / −16.0% | 0.56 / −2.0% | C− | **NO** |
| Cubs ML (EI) | 1.90 | 52.6% | 0.48 | −8.8% | 0.44 / −16.4% | 0.52 / −1.2% | C− | **NO** |
| Under 6.5 (~1.85) | 1.85 | 54.1% | 0.54 | −0.1% | 0.50 / −7.5% | 0.58 / +7.3% | C | **NO** |
| Over 6.5 (~1.85) | 1.85 | 54.1% | 0.46 | −14.9% | 0.42 / −22.3% | 0.50 / −7.5% | D | **NO** |

**Thesis (why no place)**  
Even duel: both SPs allowing 1 ER, hits 5–5, score tied mid-5th. Pallante more efficient (53 pc) → mild home/starter lean, but **not enough for 57%+ needed at 1.75**. Sharp has Cards ~1.79; NT is **shorter**. Total 6.5 with **2 runs already** leaves ≤4 more for under over ~4.5 remaining innings — plausible with good SPs and pen tax, but u6.5 on DK already juiced (−122) and NT even **1.85** is breakeven-only at p≈0.54. **No true edge.**

**Risks**  
- Assad at 71 may exit → first bullpen arm can blow under or flip ML  
- Busch day game 88°F — slight hit environment vs pure dome script  
- Series volatility (blowouts then extras) → single-inning swings dominate  

**sources=**  
https://www.espn.com/mlb/game/_/gameId/401816326/cubs-cardinals  
https://www.espn.com/mlb/boxscore/_/gameId/401816326  

**Notes tag:**  
`reject=true; placeable=0; live=true; score=1-1; inning=top5_1out; p_model_STL=0.52; EV_STL=-0.09; reason=even_duel_NT_shorter_than_DK; sources=https://www.espn.com/mlb/game/_/gameId/401816326/cubs-cardinals|https://www.espn.com/mlb/boxscore/_/gameId/401816326`

---

## Portfolio seat summary

| Rank | Match | Best market looked | Odds | p_model | EV | reject | placeable |
|------|--------|-------------------|------|---------|-----|--------|-----------|
| 1 | NYY @ CHW | CHW ML (EI) | 1.60 | 0.58 | **−7.2%** | **true** | **0** |
| 2 | CHC @ STL | Cards ML (EI) | 1.75 | 0.52 | **−9.0%** | **true** | **0** |
| alt | NYY @ CHW | U4.5 (if ~1.90) | ~1.90 | 0.53 | **+0.7%** thin | **true** (juice/live risk) | **0** |
| alt | CHC @ STL | U6.5 (~1.85) | 1.85 | 0.54 | **~0%** | **true** | **0** |

### Decision

```
placeable=0
max_1_placeable: N/A (none qualify)
action: DROP both live MLB seats
reason: live state clear, but NT prices ≤ sharp live; no model EV ≥ ~+5% with conviction
```

**Mutator handoff:** do **not** auto-log either MLB live line from this seat. If board later moves CHW ML ≥ **1.72** still 0–0 with Burke in, or U4.5 ≥ **2.00** with score still 0 through 5+, re-open research — **not** current prices.

**EV/ Stake calculations complete. Ready for portfolio construction or user confirmation.**  
*(Research-seat only — no stakes, no bet_log append.)*
