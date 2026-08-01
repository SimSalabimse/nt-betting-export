# Research seat B — Elite LoL rerun + Real friendly (SK/GX · FUR/Keyd · RMA/FIO) — 2026-08-01 16:00

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Odds SSOT:** `data/odds/collections/collection_20260801_155111.json`  
**Board day:** 2026-08-01 · collected_at `2026-08-01T13:51:11Z` · window 16:00–19:00 (+ live audit)  
**Rules:** EV = p_model × odds − 1 · max **2** placeable · **EV > 0** required · **NO dog+HC autopilot** — evaluate **fav ML** and **map/goal totals** first · prefer fair ML + totals over short +1.5 dogs · exact NT selection strings · match-specific `sources=`  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger / bankroll edits  

**Placeable count this seat: 0 / 2**

**Structure tags used:** `HUB` · `FB_TOT` · `BTTS` · `FB_HC` · `LoLML` · `MAP_HC` · `MAP_TOT`  
**Desk learning applied:** short LoL fav caution; esports HC variance; no dog+HC autopilot; friendlies high rotation variance; prefer de-vig + multi-source over public vote.

**Odds drift vs prior seats (15:34 / seat A FB):**

| Market | Prior | This SSOT | Note |
|--------|-------|-----------|------|
| Real HUB | 1.87 | **1.90** | mild better chalk |
| RMA O2.5 / U2.5 | 1.42 / 2.40 | **1.40 / 2.45** | O shorter; U longer |
| BTTS Ja | 1.42 | **1.40** | worse |
| Furia ML | 1.80 | **1.75** | **worse** (NT brand juice up) |
| Keyd ML | 1.85 | **1.87** | mild better dog/mid |
| SK / GX ML | 2.55 / 1.45 | **2.55 / 1.45** | flat |
| SK +1.5 | 1.47 | **1.47** | flat short dog HC |

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake* | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|--------|---------|-----|-------|-----|----------|--------|--------------|
| 1a | Real Madrid - Fiorentina | **Real Madrid** | 1.90 | 0 | 0.50 | −0.050 | B | HUB | fav | **true** | BE 0.526; SM 48% / fair~0.47; ST 55% still ≤BE |
| 1b | Real Madrid - Fiorentina | Fiorentina | 3.20 | 0 | 0.29 | −0.072 | C | HUB | dog | **true** | SM 28.6% ≪ BE 0.312 |
| 1c | Real Madrid - Fiorentina | Over 2.5 | 1.40 | 0 | 0.57 | −0.202 | C | FB_TOT | total | **true** | Need ≥0.714; SM 59% / ST 56% |
| 1d | Real Madrid - Fiorentina | Under 2.5 | 2.45 | 0 | 0.41 | +0.005 | C | FB_TOT | total | **true** | Flat/noise only; friendly rot kills confidence |
| 1e | Real Madrid - Fiorentina | Ja | 1.40 | 0 | 0.58 | −0.188 | C | BTTS | mid | **true** | Need 0.714; SM 60% / ST 55% |
| 1f | Real Madrid - Fiorentina | Fiorentina +1 | 1.80 | 0 | — | — | D | FB_HC | dog | **true** | **dog+HC veto** |
| 2a | SK Gaming - Giantx | **Giantx** | 1.45 | 0 | 0.62 | −0.101 | C | LoLML | fav | **true** | Need ≥0.690; fair~0.64; form edge real, price short |
| 2b | SK Gaming - Giantx | SK Gaming | 2.55 | 0 | 0.38 | −0.031 | C | LoLML | dog | **true** | Open SK~2.73; NT shorter dog; H2H bull only |
| 2c | SK Gaming - Giantx | Giantx -1.5 | 2.35 | 0 | 0.36 | −0.154 | C | MAP_HC | fav | **true** | CS fair~0.37; Spring SK sweep script |
| 2d | SK Gaming - Giantx | SK Gaming +1.5 | 1.47 | 0 | 0.64 | −0.059 | C | MAP_HC | dog | **true** | **Short dog HC blocked** (need ≥0.680) |
| 2e | SK Gaming - Giantx | Over 2.5 | 2.00 | 0 | 0.48 | −0.040 | C | MAP_TOT | total | **true** | CS/devig ~0.45; maps near coin |
| 2f | SK Gaming - Giantx | Under 2.5 | 1.67 | 0 | 0.52 | −0.132 | C | MAP_TOT | total | **true** | Need ≥0.599; no stomp script |
| 3a | Furia Esports - Keyd Stars | Furia Esports | 1.75 | 0 | 0.47 | −0.178 | C | LoLML | mid | **true** | NT short vs open FUR~1.98; brand juice worse |
| 3b | Furia Esports - Keyd Stars | Keyd Stars | 1.87 | 0 | 0.53 | −0.009 | C | LoLML | mid | **true** | Soft dir vs open 1.76; need ≥0.535 — thin fail base |
| 3c | Furia Esports - Keyd Stars | Furia Esports -1.5 | 3.00 | 0 | 0.25 | −0.250 | C | MAP_HC | fav | **true** | Pickem; sweep too low |
| 3d | Furia Esports - Keyd Stars | Keyd Stars +1.5 | 1.30 | 0 | 0.75 | −0.025 | C | MAP_HC | dog | **true** | Short +1.5; need ≥0.769 |
| 3e | Furia Esports - Keyd Stars | Over 2.5 | 1.92 | 0 | 0.50 | −0.040 | C | MAP_TOT | total | **true** | iid max~0.50; need ≥0.521 |
| 3f | Furia Esports - Keyd Stars | Under 2.5 | 1.72 | 0 | 0.50 | −0.140 | C | MAP_TOT | total | **true** | Need ≥0.581 |

\*stake suggestion only (research-seat does not log); min 10 NOK if mutator picks up.

---

## Market structure notes

### Football 1X2 / totals

| Side | Wins if… |
|------|----------|
| **HUB Real** | Real wins in 90 |
| **O2.5** | ≥3 goals |
| **BTTS Ja** | Both score ≥1 |
| **Fio +1 (3-way 0:1)** | Fio win or draw by exact 1 (dog HC path) |

### LoL Bo3

| Side | Wins if… | Loses if… |
|------|----------|-----------|
| **Fav −1.5** | Fav series **2–0** | Fav **2–1** or dog wins series |
| **Dog +1.5** | Dog wins **or** loses **1–2** | Fav sweeps **2–0** |
| **O2.5** | Series **2–1** either way | Any **2–0** |

### Break-evens (EV=0 → p ≥ 1/odds)

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| Real Madrid | 1.90 | 0.526 | **0.537** |
| Fiorentina | 3.20 | 0.312 | **0.319** |
| RMA O2.5 | 1.40 | 0.714 | **0.729** |
| RMA U2.5 | 2.45 | 0.408 | **0.416** |
| BTTS Ja | 1.40 | 0.714 | **0.729** |
| Giantx ML | 1.45 | 0.690 | **0.703** |
| SK Gaming ML | 2.55 | 0.392 | **0.400** |
| SK +1.5 | 1.47 | 0.680 | **0.694** |
| SK–GX O2.5 | 2.00 | 0.500 | **0.510** |
| Furia ML | 1.75 | 0.571 | **0.583** |
| Keyd Stars ML | 1.87 | 0.535 | **0.545** |
| FUR–Keyd O2.5 | 1.92 | 0.521 | **0.531** |

---

## Candidate 1 — Real Madrid vs Fiorentina | Club friendly | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | Real Madrid - Fiorentina |
| KO | **2026-08-01 18:00** Europe/Oslo |
| venue | Sportpark / Wörthersee area Klagenfurt (friendly stop; SM lists Bernabéu in error) |
| competition | Internasjonal - Privatkamp |
| idfoevent | `8581994.1` |
| live | false |

### NT board (collection_20260801_155111)

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| HUB | **Real Madrid** | **1.90** |
| HUB | Uavgjort | 3.60 |
| HUB | Fiorentina | 3.20 |
| Handikap 3-veis 0:1 | Real Madrid -1 | 3.25 |
| Handikap 3-veis 0:1 | Fiorentina +1 | 1.80 |
| Totalt antall mål - Over/Under 2.5 | Over 2.5 | **1.40** |
| Totalt antall mål - Over/Under 2.5 | Under 2.5 | **2.45** |
| Totalt antall mål - Over/Under 3.5 | Over 3.5 / Under 3.5 | 2.00 / 1.60 |
| Begge lag scorer | **Ja** / Nei | **1.40** / 2.70 |
| 1. omgang - HUB | Real / Uavg / Fio | 2.40 / 2.35 / 3.60 |

### De-vig / open context

**HUB:** 1/1.90 + 1/3.60 + 1/3.20 ≈ 0.526 + 0.278 + 0.312 = **1.117**  
→ fair Real **≈0.471** · Draw **0.249** · Fio **0.280**

**O/U 2.5:** 1/1.40 + 1/2.45 ≈ 0.714 + 0.408 = **1.122** → fair O **≈0.637** · U **0.364**

**Open (Sportytrader multi-book):** Real ~**1.86–1.99** (open was **1.35** → pre-match ~**1.99**, +47% drift). NT **1.90** sits inside open band — not soft chalk.

### Form / match facts

| Factor | Evidence |
|--------|----------|
| Real | Mourinho preseason; **4–1 Leganés** first prep; rotation / new faces expected |
| Fiorentina | Grosso; preseason **Watford 0–1 W**, **Gubbio 1–0 W**, **QPR 3–2 L**; 15th Serie A 25/26 |
| SM model | Real **48%** / Draw 23.4% / Fio **28.6%** · BTTS **60.4%** · O2.5 **59.1%** / U **40.9%** |
| ST algo | Real **55.3%** · O2.5 **55.6%** · BTTS **54.8%** (tips BTTS @ short books) |
| Friendly script | High rotation → outcome noise; open devalued Real hard |

### Model (fav HUB + totals first; **no Fio +1 autopilot**)

**Base p_Real = 0.50** (blend SM 0.48 / ST 0.55 / open ~0.50; rotation haircut).  
**Base p_O2.5 = 0.57** (SM 0.59 / ST 0.56; friendly open game but short juice).  
**Base p_U2.5 = 0.41** · **p_BTTS = 0.58**.

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| **Real Madrid** | 1.90 | 0.50 | **−0.050** | reject (need 0.526) |
| Fiorentina | 3.20 | 0.29 | **−0.072** | reject |
| Over 2.5 | 1.40 | 0.57 | **−0.202** | reject (need 0.714) |
| Under 2.5 | 2.45 | 0.41 | **+0.005** | **reject** — flat noise, friendly variance |
| BTTS Ja | 1.40 | 0.58 | **−0.188** | reject |
| Fiorentina +1 | 1.80 | — | — | **dog+HC veto** |

**Optimistic Real** p=0.54 @1.90 → EV **+0.026** — requires full ST weight + no rotation haircut; **not base**.  
**Optimistic U2.5** p=0.43 @2.45 → EV **+0.054** — needs trusting ST last-6 unders over SM/open O lean; **not base** for Privatkamp.

**Reject all.**

**sources=**  
https://www.sportsmole.co.uk/football/friendlies-1/real-madrid-vs-fiorentina_game_252802.html  
https://www.sportytrader.com/en/betting-tips/real-madrid-fiorentina-362290/  
https://www.realmadrid.com/en-US/news/football/first-team/fixtures/fiorentina-real-madrid-arranca-el-real-madrid-2026-27-01-08-2026  

---

## Candidate 2 — SK Gaming vs Giantx | LEC Summer W2 Bo3 | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | SK Gaming - Giantx |
| KO | **2026-08-01 17:00** Europe/Oslo (15:00 UTC) |
| competition | LEC - Riot LoL · **Summer Regular Season Bo3** |
| idfoevent | `8493489.1` |
| live | false |

### NT board (collection_20260801_155111)

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| Vinner | SK Gaming | **2.55** |
| Vinner | **Giantx** | **1.45** |
| Kart handikap 2-veis 1.5 | SK Gaming +1.5 | **1.47** |
| Kart handikap 2-veis 1.5 | Giantx -1.5 | 2.35 |
| Totalt antall kart 2.5 | Over 2.5 | **2.00** |
| Totalt antall kart 2.5 | Under 2.5 | **1.67** |
| Korrekt resultat (Kart) (Best av 3) | 2-0 / 2-1 / 1-2 / 0-2 | 4.8 / 4.7 / 3.15 / 2.35 |
| 1. Kart - vinner | SK / Giantx | 2.25 / 1.52 |
| 2. Kart - vinner | SK / Giantx | 2.20 / 1.55 |

### De-vig / market fair

**ML:** 1/2.55 + 1/1.45 ≈ 0.392 + 0.690 = **1.082** → fair SK **0.362** · GX **0.638**  
**HC:** 1/1.47 + 1/2.35 ≈ 0.680 + 0.426 = **1.106** → fair SK+1.5 **0.615** · GX−1.5 **0.385**  
**TOT:** 1/2.00 + 1/1.67 ≈ 0.500 + 0.599 = **1.099** → fair O **0.455** · U **0.545**  
**CS norm (sum ≈ 1.168):** SK 2-0 **0.179** · SK 2-1 **0.182** · GX 2-1 **0.272** · GX 2-0 **0.367**  
→ P(GX series)≈**0.639** · P(O)≈**0.454** · P(GX−1.5)≈**0.367**

**Open (Tips.gg 4 brands):** GX **1.42 (66%)** · SK **2.73 (34%)**. NT SK **2.55** is *shorter* dog (not soft). EGW snapshot had GX even shorter (~1.37/3.00) earlier.

### Form / H2H (match-level)

| Factor | Evidence |
|--------|----------|
| Open lean | Tips bookmakers **GX 66% / SK 34%**; expert tipster cluster heavily GX (public bias) |
| H2H series | LOLTV **GX 3–4 SK** overall; **Spring 2026 SK 2–0 GX** (5 Apr — SK sweep) |
| Rosters | GX: Lot/ISMA/Jackies/Noah/Jun · SK: Wunder/Skeanz/SlowQ/Jopa/Mikyx |
| Quality prior | Season-long mid-pack GX over bottom SK → GX series ~0.62–0.66 |
| Matchup prior | H2H SK-sided historically + Spring sweep → pull p_SK toward ~0.38–0.42 |
| Summer sample | Early W2; form feeds thin; no free stomp script |

### Model (fav ML + totals first; **no SK +1.5 autopilot**)

**Base:** p_GX series = **0.62** · p_SK = **0.38**  
(blend fair~0.64, quality gap, H2H/SK Spring pull, early-split noise)  
→ p_map_GX ≈ **0.58** · P(GX −1.5) ≈ **0.34–0.36** · P(O2.5) ≈ **0.48**

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| **Giantx ML** | 1.45 | 0.62 | **−0.101** | reject first (fav short) |
| SK Gaming ML | 2.55 | 0.38 | **−0.031** | reject (~fair; open longer dog) |
| Giantx −1.5 | 2.35 | 0.36 | **−0.154** | reject |
| SK +1.5 | 1.47 | 0.64 | **−0.059** | **reject short dog HC** |
| O2.5 | 2.00 | 0.48 | **−0.040** | reject |
| U2.5 | 1.67 | 0.52 | **−0.132** | reject |

**Optimistic SK ML** p=0.42 @2.55 → EV **+0.071** — full H2H/Spring weight vs standings; **not base**.  
**Reject all.**

**sources=**  
https://tips.gg/matches/league-of-legends/01-08-2026/giantx-vs-sk-gaming/04-00/predictions/  
https://loltv.gg/match/2026-08-01-giantx-vs-sk-gaming  
https://egamersworld.com/lol/tip/hL0EsQWSt/giantx-vs-sk-gaming-m7TgWf7mH  
https://rft.gg/match/69007-giantx-vs-sk-gaming-2026-08-01  
https://liquipedia.net/leagueoflegends/Match:ID_LEC26SumW2_0003  

---

## Candidate 3 — Furia Esports vs Keyd Stars | CBLOL Split 2 W2 Bo3 | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | Furia Esports - Keyd Stars |
| KO | **2026-08-01 18:00** Europe/Oslo (16:00 UTC) |
| competition | CBLOL - Riot LoL · **Split 2 Regular Season Bo3** |
| idfoevent | `8514473.1` |
| live | false |

### NT board (collection_20260801_155111)

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| Vinner | Furia Esports | **1.75** |
| Vinner | Keyd Stars | **1.87** |
| Kart handikap 2-veis -1.5 | Furia Esports -1.5 | 3.00 |
| Kart handikap 2-veis -1.5 | Keyd Stars +1.5 | 1.30 |
| Totalt antall kart 2.5 | Over 2.5 | **1.92** |
| Totalt antall kart 2.5 | Under 2.5 | **1.72** |
| Korrekt resultat (Kart) (Best av 3) | 2-0 / 2-1 / 1-2 / 0-2 | 3.05 / 3.50 / 3.65 / 3.30 |
| 1. Kart - vinner | Furia / Keyd | 1.75 / 1.82 |
| 2. Kart - vinner | Furia / Keyd | 1.75 / 1.82 |

### De-vig / market fair

**ML:** 1/1.75 + 1/1.87 ≈ 0.571 + 0.535 = **1.106** → fair F **0.517** · K **0.483** (NT slight **Furia** lean)  
**HC:** 1/3.00 + 1/1.30 ≈ 0.333 + 0.769 = **1.102** → fair F−1.5 **0.302** · K+1.5 **0.698**  
**TOT:** 1/1.92 + 1/1.72 ≈ 0.521 + 0.581 = **1.102** → fair O **0.473** · U **0.527**  
**CS norm (sum ≈ 1.184):** F2-0 **0.277** · F2-1 **0.241** · K2-1 **0.231** · K2-0 **0.256**  
→ P(F series)≈**0.518** · P(O)≈**0.472**

**Open (Tips.gg 4 brands):** Keyd **1.76 (53%)** · FURIA **1.98 (47%)**.  
→ NT **shorter on FURIA** (1.75 vs 1.98) and **longer on Keyd** (1.87 vs 1.76) — soft *direction* Keyd, still **below** place bar after honest base p.

### Form / H2H

| Factor | Evidence |
|--------|----------|
| Split 1 2026 | **FURIA champions** |
| Split 2 table (Tips) | **Keyd 1–0** (2–1 RED) · **FURIA 0–1** (0–2 LOS) |
| Streak | Keyd **W1** / 100% 30d (tiny n) · FURIA **L5** / 0% 30d (incl EWC vs T1/G2/DK) |
| H2H | LOLTV **7–7**; last Split1 **FURIA 2–0 VKS** (5 Apr) |
| Rosters | VKS: ZekaS/Disamis/Mireu/Ceo/scamber · FUR: GUIGO/Tatu/Tutsz/Ayu/Jojo |

### Model (mid ML + totals first; **no Keyd +1.5 autopilot**)

True quality after form vs pedigree:  
**Base p_Keyd = 0.53** · **p_Furia = 0.47**  
(open 0.53, form +0.02–0.03, H2H/champ −0.02–0.03)  
→ p_map ≈ 0.50 → P(O2.5) ≈ **0.50** (iid)

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| Furia ML | 1.75 | 0.47 | **−0.178** | reject (NT short vs open; worse than 1.80) |
| **Keyd Stars ML** | **1.87** | **0.53** | **−0.009** | reject (need 0.535; open-fair only) |
| Furia −1.5 | 3.00 | 0.25 | **−0.250** | reject |
| Keyd +1.5 | 1.30 | 0.75 | **−0.025** | reject short dog HC |
| O2.5 | 1.92 | 0.50 | **−0.040** | reject |
| U2.5 | 1.72 | 0.50 | **−0.140** | reject |

**Optimistic Keyd** p=0.56 (full form weight, ignore H2H/champ) → EV **+0.047** — **not base**; Split2 n=1 series each side.  
**Reject all.** Closest near-miss of seat; needs Keyd ≥~1.95 or more Split2 sample.

**sources=**  
https://tips.gg/matches/league-of-legends/01-08-2026/keyd-stars-vs-furia/05-00/  
https://loltv.gg/match/2026-08-01-vivo-keyd-stars-vs-furia  
https://lol.fandom.com/wiki/CBLOL/2026_Season/Split_2  

---

## Placeables

**None.**

| # | Match | Selection | Odds | p_model | EV | structure | stake | reject |
|---|-------|-----------|------|---------|-----|----------|-------|--------|
| — | — | — | — | — | — | — | 0 | all true |

### Near-misses (documented, not placeable)

1. **Keyd Stars ML @ 1.87** — soft direction vs open Keyd 1.76; base p≈0.53 → EV≈**−0.009**; form-only p≈0.56 → EV≈**+0.047**. Needs longer price or more Split2 sample.  
2. **RMA Under 2.5 @ 2.45** — SM 40.9% → EV≈**+0.005** (flat); friendly rotation + open O lean → **not base**.  
3. **SK Gaming ML @ 2.55** — H2H/Spring bull p≈0.42 → EV≈**+0.071**; base form/standings p≈0.38 → EV≈**−0.031**. Open dog still longer (~2.73).  
4. **SK +1.5 @ 1.47** — blocked by **no dog+HC autopilot**; short HC −EV at honest p.

---

## Calculator table (all primary sides)

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| Real Madrid | 1.90 | 0.50 | −5.0% | 0 | Fair/juice; open not soft | HUB |
| Fiorentina | 3.20 | 0.29 | −7.2% | 0 | SM under BE | HUB |
| RMA O2.5 | 1.40 | 0.57 | −20.2% | 0 | Extreme short O | FB_TOT |
| RMA U2.5 | 2.45 | 0.41 | +0.5% | 0 | Flat noise / friendly | FB_TOT |
| BTTS Ja | 1.40 | 0.58 | −18.8% | 0 | Need 71% | BTTS |
| Giantx ML | 1.45 | 0.62 | −10.1% | 0 | Fav short | LoLML |
| SK Gaming ML | 2.55 | 0.38 | −3.1% | 0 | ~fair; open longer | LoLML |
| SK–GX O2.5 | 2.00 | 0.48 | −4.0% | 0 | No soft O | MAP_TOT |
| Furia ML | 1.75 | 0.47 | −17.8% | 0 | Brand juice vs open | LoLML |
| Keyd Stars ML | 1.87 | 0.53 | −0.9% | 0 | Soft dir, fail base BE | LoLML |
| FUR–Keyd O2.5 | 1.92 | 0.50 | −4.0% | 0 | Pickem fair | MAP_TOT |

EV/Stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Seat checklist

- [x] Odds SSOT only: `collection_20260801_155111.json`
- [x] Exact NT strings + odds from JSON
- [x] EV = p × odds − 1; base EV>0 required for place
- [x] Max 2 placeables → **0 used** (empty preferred over forced C-grade)
- [x] NO dog+HC autopilot (SK +1.5, Keyd +1.5, Fio +1 vetoed)
- [x] Match-specific sources= (no homepage fakes)
- [x] Structure tags on every row
- [x] No ledger / bet_log / bankroll / append_pending mutations

**Tags:** `placeable=0` · `explore=rerun` · `cat=HUB|FB_TOT|BTTS|LoLML|MAP_HC|MAP_TOT`  
**File:** `outbox/research_seat_B_elite_lol_rerun_2026-08-01_1600.md`

*Research-seat complete · no ledger mutations.*
