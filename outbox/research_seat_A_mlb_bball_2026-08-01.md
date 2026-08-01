# Research seat A — MLB + WNBA (04:00–04:10 Oslo) | 2026-08-01

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Board:** `data/odds/collections/collection_20260801_034633.json`  
**Window:** 2026-08-01 04:00–14:00 Europe/Oslo (candidates KO 04:00 / 04:10)  
**Mandate:** EV = p_model × odds − 1 > 0 · explore ≥0.02 OK · match-specific web only · **no dog+HC autopilot** · prefer fav ML / totals · max **2** placeables · stake **10** if placeable  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / bankroll edits  

**Placeable count this seat: 2 / 2**

| Decision | Match | Exact NT selection | Odds | p_model | EV | grade | cat | structure |
|----------|-------|-------------------|------|---------|-----|-------|-----|----------|
| **PLACE** | Portland Fire - Indiana Fever | **Over 186.5** | **1.75** | **0.59** | **+0.033** | B− | BB_TOTALS | total |
| **PLACE** | Los Angeles Dodgers - Boston Red Sox | **Los Angeles Dodgers** | **1.66** | **0.62** | **+0.029** | B− | MLB_ML | fav |
| DROP | Portland Fire - Indiana Fever | Indiana Fever | 1.25 | 0.80 | 0.000 | B | WNBA_ML | fav |
| DROP | Portland Fire - Indiana Fever | Indiana Fever −8.5 | 1.85 | 0.53 | −0.020 | C+ | HC | fav |
| DROP | Portland Fire - Indiana Fever | Portland Fire +8.5 | 1.72 | 0.47 | −0.192 | C | HC | dog |
| DROP | Seattle Mariners - Minnesota Twins | Seattle Mariners | 1.54 | 0.61 | −0.061 | B | MLB_ML | fav |
| DROP | Seattle Mariners - Minnesota Twins | Under 7.5 | 1.84 | 0.52 | −0.043 | C+ | MLB_TOTALS | total |
| DROP | Seattle Mariners - Minnesota Twins | Minnesota Twins +1.5 | 1.58 | 0.58 | −0.084 | C | HC | dog |
| DROP | Los Angeles Dodgers - Boston Red Sox | Under 7.5 | 1.95 | 0.48 | −0.064 | C | MLB_TOTALS | total |
| DROP | Los Angeles Dodgers - Boston Red Sox | Boston Red Sox +1.5 | 1.50 | 0.58 | −0.130 | C | HC | dog |

---

## Summary table (all researched)

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|-----------|--------|--------------|
| 1 | Portland Fire - Indiana Fever | **Over 186.5** | **1.75** | **10** | **0.59** | **+0.033** | B− | BB_TOTALS | total | **false** | Fever 111.5 ppg L4 + soft Fire D → mean ~190 |
| 2 | Los Angeles Dodgers - Boston Red Sox | **Los Angeles Dodgers** | **1.66** | **10** | **0.62** | **+0.029** | B− | MLB_ML | fav | **false** | Best record home; BOS IL tax; ESPN WP 61% holds vs Suarez |
| 3 | Portland Fire - Indiana Fever | Indiana Fever | 1.25 | 0 | 0.80 | 0.000 | B | WNBA_ML | fav | **true** | Fair/ESPN ~0.74–0.79; NT 1.25 needs 0.80 — juice dead |
| 4 | Portland Fire - Indiana Fever | Indiana Fever −8.5 | 1.85 | 0 | 0.53 | −0.020 | C+ | HC | fav | **true** | Prior @POR loss by 16; cover not clearly > BE 0.541 |
| 5 | Portland Fire - Indiana Fever | Portland Fire +8.5 | 1.72 | 0 | 0.47 | −0.192 | C | HC | dog | **true** | dog+HC veto; no clear cover edge |
| 6 | Seattle Mariners - Minnesota Twins | Seattle Mariners | 1.54 | 0 | 0.61 | −0.061 | B | MLB_ML | fav | **true** | Miller≫Matthews but DK/ESPN fair ~0.57–0.60; NT needs 0.649 |
| 7 | Seattle Mariners - Minnesota Twins | Under 7.5 | 1.84 | 0 | 0.52 | −0.043 | C+ | MLB_TOTALS | total | **true** | DK de-vig U≈0.49; Miller HR risk + Matthews gopher |
| 8 | Seattle Mariners - Minnesota Twins | Minnesota Twins +1.5 | 1.58 | 0 | 0.58 | −0.084 | C | HC | dog | **true** | dog+HC; BE 0.633 not supported |
| 9 | Los Angeles Dodgers - Boston Red Sox | Under 7.5 | 1.95 | 0 | 0.48 | −0.064 | C | MLB_TOTALS | total | **true** | DK total **8.0**; U7.5 is short side of market mean |
| 10 | Los Angeles Dodgers - Boston Red Sox | Boston Red Sox +1.5 | 1.50 | 0 | 0.58 | −0.130 | C | HC | dog | **true** | dog+HC autopilot; BE 0.667 |

---

## 1) Portland Fire vs Indiana Fever — WNBA (PLACE total)

### Event

| Field | Value |
|-------|--------|
| match | Portland Fire - Indiana Fever |
| KO | **2026-08-01 04:00** Europe/Oslo (Fri Jul 31, 10:00 p.m. ET) |
| venue | Moda Center, Portland |
| records | **IND 18-10** (W4, 7-5 away) · **POR 11-17** (L3, 6-7 home) |
| idfoevent | `8492744.1` |
| series | 1–1 (IND 90–73 home; POR 100–84 home) |

### Form / context (web)

- Fever **highest-scoring WNBA offense (95.8 ppg)**; L4 scoring ~**111.5 ppg** (105, 123, 108, 110); Clark **30.3 ppg** on streak; Mitchell 23.5 ppg.
- Fire allow **90.9 ppg**, worst rebounding rate (~46.5%), soft vs TO/2nd-chance; L3: 83–98 LV, 97–101 DAL, 93–101 MIN.
- Clark (back) + Boston (leg, 11 min Tue) listed **probable**; Dantas OUT. Fire: Barker/Feagin OFS.
- ESPN matchup predictor: **IND 78.5% / POR 21.5%**.
- Public lean: Covers best bet Fever −8.5 + Over; Forebet model lean lower total (~176) — **split on total**, but pace/form side Over.

### NT board (collection)

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert overtid/straffer) | Portland Fire | 3.1 |
| Vinner (inkludert overtid/straffer) | **Indiana Fever** | **1.25** |
| HUB | Indiana Fever | 1.3 |
| Handikap 8.5 (inkludert overtid) | Portland Fire +8.5 | 1.72 |
| Handikap 8.5 (inkludert overtid) | Indiana Fever −8.5 | 1.85 |
| Totalt 186.5 (inkludert overtid) | **Over 186.5** | **1.75** |
| Totalt 186.5 (inkludert overtid) | Under 186.5 | 1.82 |
| 1. omgang - totalt antall over/under 96.5 | Over / Under 96.5 | 1.77 / 1.80 |

### De-vig anchors (sharp-ish)

- DK-ish ML ~−325/+260 → de-vig **Fever ~0.74** (ESPN **0.785**).
- NT Fever **1.25** BE = **0.800** → ML **no edge** at honest 0.78–0.80.
- Tot 186.5 market ~o−115/u−105 → de-vig O ≈ **0.51**; form/matchup bump to **0.59**.

### EV table

| Selection | Odds | Imp. | p_model | EV | Grade | Place? |
|-----------|------|------|---------|-----|-------|--------|
| **Over 186.5** | **1.75** | 57.1% | **0.59** | **+3.3%** | B− | **YES** |
| Indiana Fever ML | 1.25 | 80.0% | 0.80 | 0.0% | B | NO |
| Indiana Fever −8.5 | 1.85 | 54.1% | 0.53 | −2.0% | C+ | NO |
| Portland Fire +8.5 | 1.72 | 58.1% | 0.47 | −19.2% | C | NO (dog HC) |
| Under 186.5 | 1.82 | 54.9% | 0.41 | −25.4% | D | NO |

**Thesis (PLACE Over)**  
Season combined ~181, but Fever’s L4 totals were **200 / 211 / 196 / 217** and Fire D is a green light (fouls, rebounds, TO points). Projection mean **~188–192** vs line **186.5** → p_over **0.59**.  
EV = 0.59 × 1.75 − 1 = **+0.0325**. Structure = **total** (preferred over dog HC).  

**Risks**  
- Boston/Clark minutes if “probable” becomes limited → total down.  
- Prior @POR total only **184**; home Fire can grind.  
- Forebet-style low models disagree — not a multi-model lock.

**Exact NT selection string:**  
`Portland Fire - Indiana Fever | Totalt 186.5 (inkludert overtid) | Over 186.5`

**sources=**  
https://www.espn.com/wnba/game/_/gameId/401857104/fever-fire  
https://www.covers.com/wnba/fever-vs-fire-prediction-picks-best-bets-parlay-friday-7-31-2026  
https://sports.yahoo.com/articles/fever-vs-fire-prediction-picks-184200755.html  
https://fever.wnba.com/news/game-preview-fever-fire-260731  
https://www.wnba.com/game/ind-vs-pdx-1022600215  

**Notes:** `placeable=true; stake=10; structure=total; p_model=0.59; EV=+0.033; cat=BB_TOTALS; grade=B-`

---

## 2) Seattle Mariners vs Minnesota Twins — MLB (REJECT all)

### Event

| Field | Value |
|-------|--------|
| match | Seattle Mariners - Minnesota Twins |
| KO | **2026-08-01 04:10** Europe/Oslo (Fri Jul 31, 10:10 p.m. ET) |
| venue | T-Mobile Park |
| records | **SEA 53-57** (L2, 30-23 home) · **MIN 55-55** (25-28 away) |
| idfoevent | `8492616.1` |
| SPs | **SEA Bryce Miller** RHP 4-5, **2.75 ERA**, 0.92 WHIP, 68.2 IP · **MIN Zebby Matthews** RHP 4-8, **5.21 ERA**, 1.32 WHIP, **15 HR / 76 IP** |
| injuries | **Buxton 10-day IL** (MIN); SEA Raley DTD, Brash/Donovan IL |

### Form / context (web)

- Pitching mismatch is real (Miller elite WHIP vs Matthews gopher-ball season).
- SEA offense weak (**.230 AVG**, 440 R) — L2 at LAD (2–6, 2–4).
- ESPN WP: **SEA only 56.8%** despite SP gap (offense tax).
- DK ~SEA −164 / MIN +136 → de-vig **SEA ~0.595**; NT SEA **1.54** BE = **0.649**.

### NT board

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert ekstra innings) | **Seattle Mariners** | **1.54** |
| Vinner (inkludert ekstra innings) | Minnesota Twins | 2.22 |
| Handikap 2-veis -1.5 (inkludert ekstra innings) | Seattle Mariners −1.5 | 2.14 |
| Handikap 2-veis -1.5 (inkludert ekstra innings) | Minnesota Twins +1.5 | 1.58 |
| Totalt 7.5 (inkludert ekstra innings) | Over 7.5 | 1.8 |
| Totalt 7.5 (inkludert ekstra innings) | Under 7.5 | 1.84 |
| Seattle Mariners totalt 4.5 | Over / Under 4.5 | 2.06 / 1.62 |
| Minnesota Twins totalt 3.5 | Over / Under 3.5 | 2.0 / 1.67 |

### EV table

| Selection | Odds | Imp. | p_model | EV | Grade | Place? |
|-----------|------|------|---------|-----|-------|--------|
| Seattle Mariners ML | 1.54 | 64.9% | **0.61** | **−6.1%** | B | **NO** |
| Under 7.5 | 1.84 | 54.3% | 0.52 | −4.3% | C+ | NO |
| Minnesota Twins +1.5 | 1.58 | 63.3% | 0.58 | −8.4% | C | NO (dog HC) |
| Minnesota Twins ML | 2.22 | 45.0% | 0.39 | −13.4% | D | NO |
| MIN Under 3.5 | 1.67 | 59.9% | 0.60 | +0.2% | C | NO (thin/var) |

**Thesis (REJECT)**  
SP edge is the best story on the MLB slate, but **NT SEA 1.54 is shorter than DK ~1.61 and needs ~65%** while ESPN/DK de-vig sit **~57–60%**. Honest blend with weak SEA bats + Buxton out (helps SEA) still **~0.61** → EV negative.  
Under 7.5: DK de-vig under **~0.49** (slight over lean); Matthews HR rate keeps over live — p_under **0.52** fails BE **0.543**.  
Dog +1.5 rejected on structure law + negative EV.

**sources=**  
https://www.espn.com/mlb/game/_/gameId/401816345/twins-mariners  
https://www.baseball-reference.com/previews/index.shtml  
https://www.mlb.com/probable-pitchers  

**Notes:** `reject=true; reason=SEA_ML_NT_shorter_than_fair; SP_edge_priced_in; no_total_edge`

---

## 3) Los Angeles Dodgers vs Boston Red Sox — MLB (PLACE fav ML)

### Event

| Field | Value |
|-------|--------|
| match | Los Angeles Dodgers - Boston Red Sox |
| KO | **2026-08-01 04:10** Europe/Oslo (Fri Jul 31, **10:10 p.m. ET** / 7:10 p.m. PT) |
| venue | Dodger Stadium |
| records | **LAD 69-40** (1st NL West, 33-20 home, W2) · **BOS 57-51** (3rd AL East, 32-22 away, W2) |
| idfoevent | `8492613.1` |
| SPs (series G1) | **LAD Edgardo Henriquez** RHP 4-1, **2.79 ERA**, 42.0 IP (**bullpen-game opener**) · **BOS Ranger Suarez** LHP 4-3, **3.02 ERA**, 95.1 IP, 5 HR |
| note | Sat G2 is Yamamoto vs Tolle — **not** this NT KO |

### Form / context (web)

- Dodgers best record in MLB; just took series vs SEA (W6–2, W4–2 after L7–6).
- Red Sox hot vs ATH (W-W-L-W) but IL: **Story, Casas, IKF, Oviedo, Crawford**.
- Henriquez opener = **bullpen game** (variance ↑, innings not traditional SP).
- Suarez solid post-groin return (4 scoreless vs TOR).
- ESPN WP: **LAD 61.0% / BOS 39.0%**.
- DK ~LAD −137 (1.73) / BOS +114 → de-vig **LAD ~0.55–0.56**; NT **1.66** BE = **0.602**.
- Team quality + home + BOS IL supports **0.62** (above raw de-vig; aligns ESPN).

### NT board

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert ekstra innings) | **Los Angeles Dodgers** | **1.66** |
| Vinner (inkludert ekstra innings) | Boston Red Sox | 2.02 |
| Handikap 2-veis -1.5 (inkludert ekstra innings) | Los Angeles Dodgers −1.5 | 2.32 |
| Handikap 2-veis -1.5 (inkludert ekstra innings) | Boston Red Sox +1.5 | 1.50 |
| Totalt 7.5 (inkludert ekstra innings) | Over 7.5 | 1.71 |
| Totalt 7.5 (inkludert ekstra innings) | **Under 7.5** | **1.95** |
| Los Angeles Dodgers totalt 3.5 | Over / Under 3.5 | 1.63 / 2.05 |
| Boston Red Sox totalt 3.5 | Over / Under 3.5 | 1.8 / 1.83 |

### EV table

| Selection | Odds | Imp. | p_model | EV | Grade | Place? |
|-----------|------|------|---------|-----|-------|--------|
| **Los Angeles Dodgers ML** | **1.66** | 60.2% | **0.62** | **+2.9%** | B− | **YES** |
| Under 7.5 | 1.95 | 51.3% | 0.48 | −6.4% | C | NO |
| Over 7.5 | 1.71 | 58.5% | 0.52 | −11.1% | C | NO |
| Boston Red Sox +1.5 | 1.50 | 66.7% | 0.58 | −13.0% | C | NO (dog HC) |
| Boston Red Sox ML | 2.02 | 49.5% | 0.38 | −23.2% | D | NO |

**Thesis (PLACE LAD ML)**  
Best team in baseball at home vs incomplete BOS lineup. Bullpen-game opener **cuts** but does not erase quality/home edge; ESPN **61%** already prices Henriquez/Suarez. Honest **p=0.62** (ESPN + slight IL/home bump, not 0.65+).  
EV = 0.62 × 1.66 − 1 = **+0.029**. Structure = **fav ML** (preferred).  
Totals rejected: sharp total **8.0**; NT U7.5 is the long side of a higher true mean → no under edge; over juice short.

**Risks**  
- True bullpen game → early hooks, leverage chaos, fav ML variance.  
- Suarez can silence LAD for 5–6 IP.  
- If market fair really ~0.55, EV flips negative — model depends on ESPN/team strength over DK de-vig.

**Exact NT selection string:**  
`Los Angeles Dodgers - Boston Red Sox | Vinner (inkludert ekstra innings) | Los Angeles Dodgers`

**sources=**  
https://www.espn.com/mlb/game/_/gameId/401816342/red-sox-dodgers  
https://www.si.com/mlb/dodgers/onsi/dodgers-announce-starting-pitchers-final-series-trade-deadline-red-sox  
https://sports.yahoo.com/articles/dodgers-vs-red-sox-prediction-193807062.html  
https://www.baseball-reference.com/previews/2026/LAN202607310.shtml  
https://forum.soxprospects.com/thread/8715/red-sox-dodgers-series-thread?page=1  

**Notes:** `placeable=true; stake=10; structure=fav; p_model=0.62; EV=+0.029; cat=MLB_ML; grade=B-; SP=Henriquez_opener_vs_Suarez`

---

## Portfolio seat summary

| Rank | Match | Exact NT selection | Odds | stake | p_model | EV | grade | cat | structure | reject |
|------|-------|-------------------|------|-------|---------|-----|-------|-----|-----------|--------|
| 1 | Portland Fire - Indiana Fever | **Over 186.5** *(Totalt 186.5 inkludert overtid)* | **1.75** | **10** | **0.59** | **+0.033** | B− | BB_TOTALS | total | false |
| 2 | Los Angeles Dodgers - Boston Red Sox | **Los Angeles Dodgers** *(Vinner inkludert ekstra innings)* | **1.66** | **10** | **0.62** | **+0.029** | B− | MLB_ML | fav | false |

**Blended EV (equal stake 10+10):** (0.033 + 0.029) / 2 = **+0.031**  
**Sports/types:** WNBA total + MLB fav ML → diversified  
**Rejected slate:** SEA entire card (NT juice kills Miller edge); Fever ML/HC (short/no cover edge); all dog+HC  

### Checklist

- [x] Match-specific web (not homepage roots)
- [x] Exact NT selection strings from collection
- [x] EV = p × odds − 1 on every candidate market family
- [x] No dog+HC autopilot
- [x] Prefer fav ML / totals when edge
- [x] Max 2 placeables (used **2**)
- [x] Stake 10 each if placeable
- [x] No bet_log / append_pending / bankroll edits
- [x] Wrote `outbox/research_seat_A_mlb_bball_2026-08-01.md`

**EV/Stake calculations complete. Ready for portfolio construction or desk confirmation.**
