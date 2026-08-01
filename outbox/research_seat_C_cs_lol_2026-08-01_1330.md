# Research seat C — CS + LoL (BLAST SF + LEC + CBLOL) — 2026-08-01 13:30

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Odds SSOT:** `data/odds/collections/collection_20260801_132240.json`  
**Board day:** 2026-08-01 · collected_at `2026-08-01T11:22:40Z` · window 13:30–18:00 (+ live)  
**Rules:** EV = p_model × odds − 1 · max **2** placeable · **EV > 0** required · **NO dog+HC autopilot** — evaluate **fav ML** and **map totals** first · prefer totals / fair ML over short +1.5 dogs · exact NT selection strings · match-specific `sources=`  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger / bankroll edits  

**Placeable count this seat: 0 / 2**

**Structure tags used:** `CSML` · `MAP_HC` · `MAP_TOT` · `LoLML` · `LIVE_DROP`  
**Desk learning applied:** CS2 form-backed fav ML preferred but only at fair price; esports HC variance caution; short LoL +1.5 dogs blocked; short chalk live ML juice-gone → drop.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake* | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|--------|---------|-----|-------|-----|----------|--------|--------------|
| 1a | Astralis - MOUZ | **MOUZ** | 1.30 | 0 | 0.70 | −0.090 | C | CSML | FAV_ML_SHORT | **true** | Need ≥0.769; open/community ~0.67–0.72; price too short |
| 1b | Astralis - MOUZ | Astralis | 3.15 | 0 | 0.30 | −0.055 | C | CSML | DOG_ML | **true** | NT shorter dog than open (~3.42); H2H/MOUZ form vs |
| 1c | Astralis - MOUZ | MOUZ -1.5 | 2.05 | 0 | 0.42 | −0.139 | C | MAP_HC | FAV_HC | **true** | p_map~0.64 → sweep~0.41; need ≥0.488 |
| 1d | Astralis - MOUZ | Astralis +1.5 | 1.62 | 0 | 0.59 | −0.044 | C | MAP_HC | DOG_HC | **true** | No autopilot; cover ~0.58–0.62 ≈ fair/short |
| 1e | Astralis - MOUZ | Over 2.5 | 2.00 | 0 | 0.47 | −0.060 | C | MAP_TOT | O | **true** | iid max O=0.50@p=0.5; p_map~0.64 → O~0.46; CS fair~0.46 |
| 1f | Astralis - MOUZ | Under 2.5 | 1.67 | 0 | 0.53 | −0.115 | C | MAP_TOT | U | **true** | Need ≥0.599; MOUZ not stomp-script this event (2–1 3DMAX) |
| 2a | SK Gaming - Giantx | **Giantx** | 1.45 | 0 | 0.62 | −0.101 | C | LoLML | FAV_ML | **true** | Need ≥0.690; form edge real but price requires ~69% |
| 2b | SK Gaming - Giantx | SK Gaming | 2.60 | 0 | 0.38 | −0.012 | C | LoLML | DOG_ML | **true** | H2H SK lean offset by SK 3L + Spring 2–7; ~fair not soft |
| 2c | SK Gaming - Giantx | Giantx -1.5 | 2.30 | 0 | 0.40 | −0.080 | C | MAP_HC | FAV_HC | **true** | Spring SK 2–0 GX kills sweep confidence; fair HC ~0.40 |
| 2d | SK Gaming - Giantx | SK Gaming +1.5 | 1.50 | 0 | 0.62 | −0.070 | C | MAP_HC | DOG_HC_SHORT | **true** | Short +1.5 blocked; need ≥0.667 |
| 2e | SK Gaming - Giantx | Over 2.5 | 2.00 | 0 | 0.48 | −0.040 | C | MAP_TOT | O | **true** | CS/devig ~0.45; no soft O |
| 2f | SK Gaming - Giantx | Under 2.5 | 1.67 | 0 | 0.52 | −0.132 | C | MAP_TOT | U | **true** | Need ≥0.599 |
| 3a | Furia Esports - Keyd Stars | Furia Esports | 1.80 | 0 | 0.48 | −0.136 | C | LoLML | ML | **true** | NT slightly short vs open FURIA~2.00; form 0–1 Split2 + cold |
| 3b | Furia Esports - Keyd Stars | Keyd Stars | 1.82 | 0 | 0.52 | −0.054 | C | LoLML | ML | **true** | Form lean Keyd; need ≥0.549; open fair~0.52 |
| 3c | Furia Esports - Keyd Stars | Furia Esports -1.5 | 3.10 | 0 | 0.25 | −0.225 | C | MAP_HC | FAV_HC | **true** | Pickem; sweep too low |
| 3d | Furia Esports - Keyd Stars | Keyd Stars +1.5 | 1.27 | 0 | 0.75 | −0.048 | C | MAP_HC | DOG_HC_SHORT | **true** | Short +1.5; need ≥0.787 |
| 3e | Furia Esports - Keyd Stars | Over 2.5 | 1.92 | 0 | 0.50 | −0.040 | C | MAP_TOT | O | **true** | iid max~0.50 at pickem; need ≥0.521 |
| 3f | Furia Esports - Keyd Stars | Under 2.5 | 1.72 | 0 | 0.50 | −0.140 | C | MAP_TOT | U | **true** | Need ≥0.581 |
| 4a | Team Spirit - Faze Clan (LIVE) | Team Spirit | 1.05 | 0 | 0.90 | −0.055 | D | CSML | LIVE_CHALK | **true** | **DROP** — juice gone; series ~locked |
| 4b | Team Spirit - Faze Clan (LIVE) | Team Spirit -1.5 | 1.37 | 0 | 0.68 | −0.068 | C | MAP_HC | LIVE_HC | **true** | **DROP** — need ≥0.730; no clear free edge vs state |
| 4c | Team Spirit - Faze Clan (LIVE) | map/OT props | — | 0 | — | — | D | LIVE | LIVE_PROP | **true** | Prefer drop; no researched map-state edge |

\*stake suggestion only (research-seat does not log); min 10 NOK if mutator picks up.

---

## Market structure (Bo3)

| Side | Wins if… | Loses if… |
|------|----------|-----------|
| **Fav −1.5** | Fav series **2–0** | Fav **2–1** or dog wins series |
| **Dog +1.5** | Dog wins **or** loses **1–2** | Fav sweeps **2–0** |
| **O2.5** | Series **2–1** either way | Any **2–0** |

Break-evens (EV ≥ 0 → p ≥ 1/odds; seat also flags EV ≥ 0.02):

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| MOUZ ML | 1.30 | 0.769 | **0.785** |
| Astralis ML | 3.15 | 0.317 | **0.324** |
| MOUZ −1.5 | 2.05 | 0.488 | **0.498** |
| Astralis +1.5 | 1.62 | 0.617 | **0.630** |
| Ast–MOUZ O2.5 | 2.00 | 0.500 | **0.510** |
| Ast–MOUZ U2.5 | 1.67 | 0.599 | **0.611** |
| Giantx ML | 1.45 | 0.690 | **0.703** |
| SK Gaming ML | 2.60 | 0.385 | **0.392** |
| Giantx −1.5 | 2.30 | 0.435 | **0.443** |
| SK +1.5 | 1.50 | 0.667 | **0.680** |
| SK–GX O2.5 | 2.00 | 0.500 | **0.510** |
| Furia ML | 1.80 | 0.556 | **0.567** |
| Keyd Stars ML | 1.82 | 0.549 | **0.560** |
| Furia −1.5 | 3.10 | 0.323 | **0.329** |
| Keyd +1.5 | 1.27 | 0.787 | **0.803** |
| FUR–VKS O2.5 | 1.92 | 0.521 | **0.531** |
| FUR–VKS U2.5 | 1.72 | 0.581 | **0.593** |
| Spirit live ML | 1.05 | 0.952 | **0.971** |
| Spirit live −1.5 | 1.37 | 0.730 | **0.745** |

---

## Candidate 1 — Astralis vs MOUZ | BLAST Bounty S2 Finals SF | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | Astralis - MOUZ |
| KO | **2026-08-01 15:30** Europe/Oslo |
| competition | Blast Premier Series - BLAST · **Stage 2 semi-final Bo3 LAN** |
| idfoevent | `8580362.1` |
| live | false |
| seed note | Astralis (seed 8) selected MOUZ (seed 4) |

### NT board (collection_20260801_132240)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Astralis | 3.15 |
| Vinner | **MOUZ** | **1.30** |
| Kart handikap 2-veis 1.5 | Astralis +1.5 | 1.62 |
| Kart handikap 2-veis 1.5 | MOUZ -1.5 | 2.05 |
| Totalt antall kart 2.5 | Over 2.5 | 2.00 |
| Totalt antall kart 2.5 | Under 2.5 | 1.67 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 6.8 / 5.3 / 2.9 / 2.05 |

### De-vig / market fair

**ML overround:** 1/3.15 + 1/1.30 ≈ 0.317 + 0.769 = **1.087**  
→ fair P(Astralis) ≈ **0.292** · P(MOUZ) ≈ **0.708**

**MAP_HC:** 1/1.62 + 1/2.05 ≈ 0.617 + 0.488 = **1.105**  
→ fair P(Ast +1.5) ≈ **0.559** · P(MOUZ −1.5) ≈ **0.441**

**Totals:** 1/2.00 + 1/1.67 ≈ 0.500 + 0.599 = **1.099**  
→ fair P(O2.5) ≈ **0.455** · P(U2.5) ≈ **0.545**

**CS normalize (sum ≈ 1.169):**

| Score | Norm p |
|-------|--------|
| Ast 2-0 | 0.126 |
| Ast 2-1 | 0.162 |
| MOUZ 2-1 | 0.295 |
| MOUZ 2-0 | **0.417** |

→ CS-implied P(O2.5) ≈ **0.457** · P(MOUZ −1.5) ≈ **0.417** · P(MOUZ series) ≈ **0.712**

**Open books (Tips.gg multi-brand):** Astralis ~**3.42** (28%) · MOUZ ~**1.31** (72%).  
**HLTV pick-em:** Astralis **33.5%** · MOUZ **66.5%**.  
NT is **not soft** on the dog (3.15 < open 3.42) and **not soft** on fav ML (1.30 ≈ open).

### Form / ranks (match-level)

| Side | VRS / rank (HLTV match page) | Recent series (BLAST + recent) |
|------|------------------------------|--------------------------------|
| **MOUZ** | ~**#7** · 1814 pt | 3-series W streak: **2–1 3DMAX**, 2–0 FOKUS, 2–0 Nuclear TigeRES; Cologne mixed (lost FUT/Vitality/FURIA Swiss) |
| **Astralis** | ~**#19** · 1594 pt | **2–1 paiN** QF, **2–1 HOTU**, 0–2 HEROIC (closed qual); lineup phzy/HooXi/jabbi/Staehr/ryu |

**H2H (HLTV):** MOUZ leads modern sample **4–1** series; EPL S23 Mar 2026 **MOUZ 2–1** (13–3 OVP, 13–1 MRG, lost Ancient OT 14–16); BLAST Bounty 2025 S2 **MOUZ 2–0**.

**Map pool (3mo core, HLTV):** MOUZ **Nuke 69%** (13 maps) vs Astralis **Nuke 12%** (8) — large MOUZ edge if Nuke lives; both solid Mirage/Inferno; Astralis Ancient 62% vs MOUZ 57%.

### Model (evaluate fav ML + totals first)

Independent-map invert of series p:

| p_map MOUZ | P(series MOUZ) | P(sweep) | P(O2.5) |
|------------|----------------|----------|---------|
| 0.62 | 0.676 | 0.384 | 0.471 |
| **0.64** | **0.705** | **0.410** | **0.461** |
| 0.66 | 0.732 | 0.436 | 0.449 |
| 0.70 | 0.784 | 0.490 | 0.420 |

**Base p_model:** P(MOUZ series) = **0.70** (blend open ~0.72, community ~0.67, VRS gap, map Nuke edge, recent non-stomp 2–1 vs 3DMAX).  
→ p_map ≈ **0.64** · P(O2.5) ≈ **0.46** · P(MOUZ −1.5) ≈ **0.41** · P(Ast +1.5) ≈ **0.59**

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| MOUZ ML | 1.30 | 0.70 | **−0.090** | reject (need 0.769) |
| Astralis ML | 3.15 | 0.30 | **−0.055** | reject |
| MOUZ −1.5 | 2.05 | 0.41 | **−0.160** | reject |
| Astralis +1.5 | 1.62 | 0.59 | **−0.044** | reject (no dog+HC auto) |
| O2.5 | 2.00 | 0.46 | **−0.080** | reject (iid O capped ~0.50; price not soft) |
| U2.5 | 1.67 | 0.54 | **−0.098** | reject |

**Conservative / optimistic MOUZ ML:** cons p=0.66 → EV −0.142 · opt p=0.74 → EV −0.038 — **never clears EV0 at 1.30**.

**Reject all.** Fair board; no soft line after fav-ML + totals pass.

**sources=**  
https://www.hltv.org/matches/2396019/astralis-vs-mouz-blast-bounty-2026-season-2-finals  
https://tips.gg/matches/counter-strike/01-08-2026/astralis-vs-mouz/02-30/  
https://tips.gg/archive/astralis-csgo-vs-mousesports-csgo/  
https://www.hltv.org/matches/2391113/mouz-vs-astralis-esl-pro-league-season-23-stage-2  

---

## Candidate 2 — SK Gaming vs Giantx | LEC Summer W2 Bo3 | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | SK Gaming - Giantx |
| KO | **2026-08-01 17:00** Europe/Oslo |
| competition | LEC - Riot LoL · **Summer Regular Season Bo3** |
| idfoevent | `8493489.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | SK Gaming | 2.60 |
| Vinner | **Giantx** | **1.45** |
| Kart handikap 2-veis 1.5 | SK Gaming +1.5 | 1.50 |
| Kart handikap 2-veis 1.5 | Giantx -1.5 | 2.30 |
| Totalt antall kart 2.5 | Over 2.5 | 2.00 |
| Totalt antall kart 2.5 | Under 2.5 | 1.67 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 4.9 / 4.8 / 3.15 / 2.3 |

### De-vig / market fair

**ML:** 1/2.60 + 1/1.45 ≈ 0.385 + 0.690 = **1.075** → fair SK **0.358** · GX **0.642**  
**HC:** 1/1.50 + 1/2.30 ≈ 0.667 + 0.435 = **1.102** → fair SK+1.5 **0.605** · GX−1.5 **0.395**  
**TOT:** fair O **0.455** · U **0.545**  
**CS norm (sum≈1.164):** SK 2-0 **0.175** · SK 2-1 **0.179** · GX 2-1 **0.273** · GX 2-0 **0.373**  
→ P(GX series)≈**0.646** · P(O)≈**0.452** · P(GX−1.5)≈**0.373**

**Open (Tips.gg):** GX ~**1.42** (66%) · SK ~**2.72** (34%). NT SK **2.60** is *slightly shorter* dog (not soft).

### Form / H2H

| Factor | Evidence |
|--------|----------|
| Versus 2026 RR | GX **6–5** (mid) · SK **3–8** (11th) |
| Spring 2026 RR | GX **5–4** · SK **2–7**; GX 4th playoffs (0–3 KC) |
| Summer W1 | Tips: SK **L3**, GX **L1**; early split sample thin |
| **H2H** | LOLTV: **GX 3–4 SK** overall; **Spring 2026 GX 0–2 SK**; Versus SK beat GX |
| Rosters | GX: Lot/ISMA/Jackies/Noah/Jun · SK: Wunder/Skeanz/SlowQ/Jopa/Mikyx |

### Model (fav ML + totals first)

**Quality prior:** GX clearly better season-long → p_GX series ~0.62–0.66.  
**Matchup prior:** recent H2H SK-sided (incl. Spring sweep) → pull p_SK up toward ~0.38–0.42.  
**Form prior:** SK on multi-loss streak → pull p_SK back.

**Base:** p_GX = **0.62** · p_SK = **0.38**  
→ p_map_GX ≈ **0.58** · P(GX −1.5) ≈ **0.34** · P(O2.5) ≈ **0.49** (near coin-flip maps after matchup)

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| **Giantx ML** | 1.45 | 0.62 | **−0.101** | reject first (fav too short) |
| SK Gaming ML | 2.60 | 0.38 | **−0.012** | reject (~fair; H2H not enough vs form/standings) |
| Giantx −1.5 | 2.30 | 0.34–0.40 | **≤ −0.08** | reject (Spring 2–0 loss script) |
| SK +1.5 | 1.50 | 0.62 | **−0.070** | reject short dog HC |
| O2.5 | 2.00 | 0.48 | **−0.040** | reject |
| U2.5 | 1.67 | 0.52 | **−0.132** | reject |

**Optimistic SK ML** p=0.42 → EV **+0.092** — only if fully trust H2H over standings/form; **not** base. Seat requires base EV>0 with honest sources → **reject**.

**sources=**  
https://loltv.gg/match/2026-08-01-giantx-vs-sk-gaming  
https://tips.gg/matches/league-of-legends/01-08-2026/giantx-vs-sk-gaming/04-00/  
https://liquipedia.net/leagueoflegends/LEC/2026/Versus  
https://en.wikipedia.org/wiki/2026_LEC_season  
https://www.redbull.com/gb-en/lec-summer-split-calendar  

---

## Candidate 3 — Furia Esports vs Keyd Stars | CBLOL Split 2 W2 Bo3 | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | Furia Esports - Keyd Stars |
| KO | **2026-08-01 18:00** Europe/Oslo (16:00 UTC) |
| competition | CBLOL - Riot LoL · **Split 2 Regular Season Bo3** |
| idfoevent | `8514473.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Furia Esports | 1.80 |
| Vinner | Keyd Stars | 1.82 |
| Kart handikap 2-veis -1.5 | Furia Esports -1.5 | 3.10 |
| Kart handikap 2-veis -1.5 | Keyd Stars +1.5 | 1.27 |
| Totalt antall kart 2.5 | Over 2.5 | 1.92 |
| Totalt antall kart 2.5 | Under 2.5 | 1.72 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 3.15 / 3.55 / 3.6 / 3.2 |

### De-vig / market fair

**ML:** 1/1.80 + 1/1.82 ≈ 0.556 + 0.549 = **1.105** → fair F **0.503** · K **0.497** (true pickem)  
**HC:** 1/3.10 + 1/1.27 ≈ 0.323 + 0.787 = **1.110** → fair F−1.5 **0.291** · K+1.5 **0.709**  
**TOT:** fair O **0.473** · U **0.527**  
**CS norm (sum≈1.189):** F2-0 **0.267** · F2-1 **0.237** · K2-1 **0.234** · K2-0 **0.263**  
→ P(F series)≈**0.504** · P(O)≈**0.471**

**Open (Tips.gg board refs):** Keyd ~**1.84** · FURIA ~**2.00** — open slight **Keyd** lean; NT slight **Furia** lean → neither side is soft enough for base +EV.

### Form / H2H

| Factor | Evidence |
|--------|----------|
| Split 1 2026 | **FURIA champions** (3–1 LOS GF); VKS ~6th |
| Split 2 W1 | **FURIA 0–2 LOS** (swept); **VKS 2–1 RED** |
| Tips form | FURIA **L5** / 0% 30d; Keyd **W1** / 100% 30d (sample noise + EWC losses vs T1/G2/DK) |
| H2H | LOLTV **7–7** series; last Split1 **FURIA 2–0 VKS** (5 Apr); 12m FURIA 5–1 series |
| Rosters | VKS: ZekaS/Disamis/Mireu/Ceo/scamber · FUR: GUIGO/Tatu/Tutsz/Ayu/Jojo |

### Model (fav ML ≈ pickem + totals first)

True quality ~coin flip after form vs pedigree:  
**Base p_Furia = 0.48** · **p_Keyd = 0.52** · p_map ≈ 0.50 → P(O2.5) ≈ **0.50** (iid max)

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| Furia ML | 1.80 | 0.48 | **−0.136** | reject (NT short vs open) |
| Keyd Stars ML | 1.82 | 0.52 | **−0.054** | reject (need 0.549; open fair~0.52) |
| Furia −1.5 | 3.10 | 0.25 | **−0.225** | reject |
| Keyd +1.5 | 1.27 | 0.75 | **−0.048** | reject short dog HC |
| O2.5 | 1.92 | 0.50 | **−0.040** | reject (need 0.521; no iid +EV) |
| U2.5 | 1.72 | 0.50 | **−0.140** | reject |

**Optimistic Keyd ML** p=0.56 → EV **+0.019** — form-only stretch, fights Split1 champ + H2H; **not base**.  
**Optimistic O** p=0.54 (non-iid map3 bias) → EV **+0.037** — insufficient sources for Bo3 correlation claim → **reject**.

**sources=**  
https://loltv.gg/match/2026-08-01-vivo-keyd-stars-vs-furia  
https://tips.gg/archive/furia-uppercut-lol-vs-vivo-keyd-lol/  
https://loltv.gg/match/2026-07-25-furia-vs-los  
https://loltv.gg/match/2026-07-26-red-canids-vs-vivo-keyd-stars  
https://liquipedia.net/leagueoflegends/CBLOL/2026/Split_2  
https://lol.fandom.com/wiki/CBLOL/2026_Season/Split_2  

---

## Candidate 4 — Team Spirit vs Faze Clan LIVE | **DROP**

| Field | Value |
|-------|--------|
| match | Team Spirit - Faze Clan |
| KO listed | 2026-08-01 12:30 Europe/Oslo |
| competition | Blast Premier Series - BLAST · SF Bo3 |
| idfoevent | `8580381.1` |
| live | **true** |

### NT live board (collection)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Team Spirit | **1.05** |
| Vinner | Faze Clan | 7.0 |
| Kart handikap 2-veis -1.5 | Team Spirit -1.5 | **1.37** |
| Kart handikap 2-veis -1.5 | Faze Clan +1.5 | 2.70 |
| 2./3. Kart - vinner | Spirit | 1.37 / 1.27 |
| 2. Kart OT? | Nei | 1.08 |

### Live read

- Pre/live context: Spirit **VRS #1** vs FaZe **#23**; both ~4–1 recent form; Spirit QF **2–0 Liquid**.  
- Series ML **1.05** → raw need **≥0.952**; any residual uncertainty (map state / pistol variance) eats the last cents. **Juice gone.**  
- Spirit −1.5 **1.37** needs **≥0.730** sweep-or-close path; without verified live score + clear misprice, **no place**.  
- Instruction: *prefer drop if juice gone* → **DROP entire live ticket.**

**sources=**  
https://blast.tv/cs/tournaments/bounty-2026-season-2/match/031891c9/faze-spirit  
https://www.gosugamers.net/counterstrike/tournaments/62991-blast-bounty-summer-2026/matches/658173-team-spirit-vs-faze-clan  
https://www.dust2.us/matches/2396020/faze-vs-spirit  

---

## Placeables

**None.**

| # | Match | Selection | Odds | p_model | EV | structure | stake | reject |
|---|-------|-----------|------|---------|-----|----------|-------|--------|
| — | — | — | — | — | — | — | 0 | all true |

### Near-misses (documented, not placeable)

1. **SK Gaming ML @ 2.60** — H2H-only bull case p≈0.42 → EV≈+0.09; base form/standings p≈0.38 → EV≈−0.01.  
2. **Keyd Stars ML @ 1.82** — form lean p≈0.56 → EV≈+0.02; base/open-fair p≈0.52 → EV≈−0.05.  
3. **Astralis–MOUZ O2.5 @ 2.00** — only works with non-iid map-3 bias above 50%; iid + open series lean fail.

---

## Calculator table (all primary sides)

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| MOUZ ML | 1.30 | 0.70 | −9.0% | 0 | Fav short | CSML |
| Astralis ML | 3.15 | 0.30 | −5.5% | 0 | Dog not soft vs open | CSML |
| Ast–MOUZ O2.5 | 2.00 | 0.46 | −8.0% | 0 | Fair totals | MAP_TOT |
| Ast–MOUZ U2.5 | 1.67 | 0.54 | −9.8% | 0 | Need stomp | MAP_TOT |
| Giantx ML | 1.45 | 0.62 | −10.1% | 0 | Fav short | LoLML |
| SK Gaming ML | 2.60 | 0.38 | −1.2% | 0 | ~fair | LoLML |
| SK–GX O2.5 | 2.00 | 0.48 | −4.0% | 0 | No soft O | MAP_TOT |
| Furia ML | 1.80 | 0.48 | −13.6% | 0 | Brand juice | LoLML |
| Keyd Stars ML | 1.82 | 0.52 | −5.4% | 0 | Thin form only | LoLML |
| FUR–VKS O2.5 | 1.92 | 0.50 | −4.0% | 0 | Pickem fair | MAP_TOT |
| Spirit live ML | 1.05 | 0.90 | −5.5% | 0 | Juice gone | LIVE_DROP |
| Spirit live −1.5 | 1.37 | 0.68 | −6.8% | 0 | Drop | LIVE_DROP |

EV/Stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Seat verdict

| Item | Value |
|------|--------|
| Placeables | **0 / 2** |
| Best structure preference applied | Fav ML + map totals evaluated **before** any dog+HC |
| Dog+HC autopilot | **None** (all +1.5 short/fair rejected) |
| Live Spirit–FaZe | **DROP** (1.05 chalk / no clear −1.5 edge) |
| Ledger | **No mutations** |
| Mutator handoff | Empty seat — no `append_pending` candidates from C |

**Notes strings (if mutator ever revisits near-miss with new odds):**  
- SK path would need SK ≥~2.75 or stronger Summer form proof: `p_model=0.40; EV=…; sources=https://loltv.gg/match/2026-08-01-giantx-vs-sk-gaming|https://tips.gg/matches/league-of-legends/01-08-2026/giantx-vs-sk-gaming/04-00/`  
- Keyd path needs Keyd ≥~1.95 or p≥0.56 with more Split2 sample: `sources=https://loltv.gg/match/2026-08-01-vivo-keyd-stars-vs-furia|https://loltv.gg/match/2026-07-26-red-canids-vs-vivo-keyd-stars`
