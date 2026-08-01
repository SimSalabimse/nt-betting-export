# Research seat B — LoL + WNBA + Norsk 2.div (SK/GX · FUR/Keyd · Sky/Aces · Lysekloster/Bjarg) — 2026-08-01 16:00

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Odds SSOT:** `data/odds/collections/collection_20260801_153417.json`  
**Board day:** 2026-08-01 · collected_at `2026-08-01T13:34:17Z` · window 16:00–19:00 (+ live audit)  
**Rules:** EV = p_model × odds − 1 · max **2** placeable · **EV > 0** required · **NO dog+HC autopilot** — evaluate **fav ML** and **map/game totals** first · prefer ML/totals over short +1.5 / +6.5 dogs · exact NT selection strings · match-specific `sources=`  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger / bankroll edits  

**Placeable count this seat: 0 / 2**

**Structure tags used:** `LoLML` · `MAP_HC` · `MAP_TOT` · `WNBAML` · `WNBA_HC` · `WNBA_TOT` · `HUB` · `FB_TOT` · `BTTS`  
**Desk learning applied:** short LoL fav / short +1.5 dog caution; esports HC variance; prefer fair ML + map totals; lower-league O3.5 needs λ/intent proof (not autopilot); no dog+HC autopilot on Sky +6.5.

**Odds drift vs seat C 13:30 board:** SK 2.60→**2.55** (worse dog); SK+1.5 1.50→**1.47** (shorter dog HC — caution); Keyd 1.82→**1.85** (mild better); Keyd+1.5 1.27→**1.30**; totals/GX ML unchanged.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake* | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|--------|---------|-----|-------|-----|----------|--------|--------------|
| 1a | SK Gaming - Giantx | **Giantx** | 1.45 | 0 | 0.62 | −0.101 | C | LoLML | fav | **true** | Need ≥0.690; fair~0.64; form edge real but price short |
| 1b | SK Gaming - Giantx | SK Gaming | 2.55 | 0 | 0.38 | −0.031 | C | LoLML | dog | **true** | Worse than 13:30 @2.60; H2H bull case only → not base |
| 1c | SK Gaming - Giantx | Giantx -1.5 | 2.35 | 0 | 0.36 | −0.154 | C | MAP_HC | fav | **true** | CS fair~0.36; Spring H2H not free stomp forever but no +EV |
| 1d | SK Gaming - Giantx | SK Gaming +1.5 | 1.47 | 0 | 0.64 | −0.059 | C | MAP_HC | dog | **true** | **Short dog HC blocked** (need ≥0.694); no autopilot |
| 1e | SK Gaming - Giantx | Over 2.5 | 2.00 | 0 | 0.48 | −0.040 | C | MAP_TOT | total | **true** | CS/devig ~0.45; maps near fair coin after matchup |
| 1f | SK Gaming - Giantx | Under 2.5 | 1.67 | 0 | 0.52 | −0.132 | C | MAP_TOT | total | **true** | Need ≥0.599; no stomp script |
| 2a | Furia Esports - Keyd Stars | Furia Esports | 1.80 | 0 | 0.47 | −0.154 | C | LoLML | mid | **true** | NT short vs open FUR~1.98; brand juice |
| 2b | Furia Esports - Keyd Stars | Keyd Stars | 1.85 | 0 | 0.53 | −0.020 | C | LoLML | mid | **true** | Form lean real; open fair~0.53; need ≥0.541 — thin/fail base |
| 2c | Furia Esports - Keyd Stars | Furia Esports -1.5 | 3.10 | 0 | 0.25 | −0.225 | C | MAP_HC | fav | **true** | Pickem; sweep too low |
| 2d | Furia Esports - Keyd Stars | Keyd Stars +1.5 | 1.30 | 0 | 0.75 | −0.025 | C | MAP_HC | dog | **true** | Short +1.5; need ≥0.785 |
| 2e | Furia Esports - Keyd Stars | Over 2.5 | 1.92 | 0 | 0.50 | −0.040 | C | MAP_TOT | total | **true** | iid max~0.50 at pickem; need ≥0.521 |
| 2f | Furia Esports - Keyd Stars | Under 2.5 | 1.72 | 0 | 0.50 | −0.140 | C | MAP_TOT | total | **true** | Need ≥0.581 |
| 3a | Chicago Sky - Las Vegas Aces | Las Vegas Aces | 1.35 | 0 | 0.72 | −0.028 | C | WNBAML | fav | **true** | Need ≥0.741; open ~0.72 (−258); short juice |
| 3b | Chicago Sky - Las Vegas Aces | Chicago Sky | 2.65 | 0 | 0.28 | −0.258 | D | WNBAML | dog | **true** | Open dog ~3.10; NT shorter dog — not soft |
| 3c | Chicago Sky - Las Vegas Aces | Chicago Sky +6.5 | 1.75 | 0 | 0.48 | −0.160 | C | WNBA_HC | dog | **true** | **No dog+HC autopilot**; H2H lost cover by 8 twice |
| 3d | Chicago Sky - Las Vegas Aces | Las Vegas Aces -6.5 | 1.85 | 0 | 0.52 | −0.038 | C | WNBA_HC | fav | **true** | Prefer ML; cover ~fair at −6.5 open |
| 3e | Chicago Sky - Las Vegas Aces | Over 183.5 | 1.80 | 0 | 0.51 | −0.082 | C | WNBA_TOT | total | **true** | Season mean ~180–182; open total ~184.5–185.5; H2H high but n=2 |
| 3f | Chicago Sky - Las Vegas Aces | Under 183.5 | 1.77 | 0 | 0.49 | −0.133 | C | WNBA_TOT | total | **true** | H2H 206 / 188 both overs; no clean under edge |
| 4a | Lysekloster - Bjarg | Bjarg | 1.60 | 0 | 0.55 | −0.120 | C | HUB | fav | **true** | Need ≥0.625; table gap real but home draw-heavy; fair~0.56 |
| 4b | Lysekloster - Bjarg | Over 3.5 | 1.92 | 0 | 0.46 | −0.117 | C | FB_TOT | total | **true** | FootyStats O3.5~46%; λ~3.2–3.3 → p≪0.52; Bjarg 0 GF last 2 |
| 4c | Lysekloster - Bjarg | Under 3.5 | 1.67 | 0 | 0.54 | −0.098 | C | FB_TOT | total | **true** | Need ≥0.599; only mild under lean |
| 4d | Lysekloster - Bjarg | Over 2.5 | 1.35 | 0 | 0.66 | −0.109 | C | FB_TOT | total | **true** | Short chalk O; break-even 0.741 |
| 4e | Lysekloster - Bjarg | Begge lag scorer Ja | 1.45 | 0 | 0.65 | −0.058 | C | BTTS | mid | **true** | Lys no CS 20; Bjarg score drought last 2 pulls p under BE 0.690 |

\*stake suggestion only (research-seat does not log); min 10 NOK if mutator picks up.

---

## Market structure notes

### LoL Bo3

| Side | Wins if… | Loses if… |
|------|----------|-----------|
| **Fav −1.5** | Fav series **2–0** | Fav **2–1** or dog wins series |
| **Dog +1.5** | Dog wins **or** loses **1–2** | Fav sweeps **2–0** |
| **O2.5** | Series **2–1** either way | Any **2–0** |

### Break-evens (EV=0 → p ≥ 1/odds; flag EV≥0.02)

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| Giantx ML | 1.45 | 0.690 | **0.703** |
| SK Gaming ML | 2.55 | 0.392 | **0.400** |
| SK +1.5 | 1.47 | 0.680 | **0.694** |
| SK–GX O2.5 | 2.00 | 0.500 | **0.510** |
| Furia ML | 1.80 | 0.556 | **0.567** |
| Keyd Stars ML | 1.85 | 0.541 | **0.551** |
| FUR–Keyd O2.5 | 1.92 | 0.521 | **0.531** |
| Aces ML | 1.35 | 0.741 | **0.756** |
| Sky ML | 2.65 | 0.377 | **0.385** |
| Sky +6.5 | 1.75 | 0.571 | **0.583** |
| O183.5 | 1.80 | 0.556 | **0.567** |
| U183.5 | 1.77 | 0.565 | **0.576** |
| Bjarg HUB | 1.60 | 0.625 | **0.638** |
| O3.5 Lys–Bjarg | 1.92 | 0.521 | **0.531** |
| BTTS Ja | 1.45 | 0.690 | **0.703** |

---

## Candidate 1 — SK Gaming vs Giantx | LEC Summer W2 Bo3 | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | SK Gaming - Giantx |
| KO | **2026-08-01 17:00** Europe/Oslo (15:00 UTC) |
| competition | LEC - Riot LoL · **Summer Regular Season Bo3** |
| idfoevent | `8493489.1` |
| live | false |

### NT board (collection_20260801_153417)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | SK Gaming | **2.55** |
| Vinner | **Giantx** | **1.45** |
| Kart handikap 2-veis 1.5 | SK Gaming +1.5 | **1.47** |
| Kart handikap 2-veis 1.5 | Giantx -1.5 | 2.35 |
| Totalt antall kart 2.5 | Over 2.5 | 2.00 |
| Totalt antall kart 2.5 | Under 2.5 | 1.67 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 4.8 / 4.7 / 3.15 / 2.35 |

### De-vig / market fair

**ML:** 1/2.55 + 1/1.45 ≈ 0.392 + 0.690 = **1.082** → fair SK **0.362** · GX **0.638**  
**HC:** 1/1.47 + 1/2.35 ≈ 0.680 + 0.426 = **1.106** → fair SK+1.5 **0.615** · GX−1.5 **0.385**  
**TOT:** 1/2.00 + 1/1.67 ≈ 0.500 + 0.599 = **1.099** → fair O **0.455** · U **0.545**  
**CS norm (sum ≈ 1.168):** SK 2-0 **0.179** · SK 2-1 **0.182** · GX 2-1 **0.272** · GX 2-0 **0.367**  
→ P(GX series)≈**0.639** · P(O)≈**0.454** · P(GX−1.5)≈**0.367**

### Form / H2H (match-level)

| Factor | Evidence |
|--------|----------|
| Strafe form | GX **2/5** (4/10) · SK **1/5** (3/10) |
| Community vote | Strafe **~78% GX** (public fav bias) |
| H2H series | LOLTV **GX 3–4 SK** overall; **Spring 2026 GX 2–0 SK** (5 Apr) |
| Rosters | GX: Lot/ISMA/Jackies/Noah/Jun · SK: Wunder/Skeanz/SlowQ/Jopa/Mikyx |
| Summer sample | Early split; prior Versus/Spring standings still favour GX mid-pack over SK bottom |

### Model (fav ML + totals first)

**Base:** p_GX series = **0.62** · p_SK = **0.38**  
(blend fair~0.64, form gap, H2H SK historical lean pulled by Spring GX sweep + SK cold form)  
→ p_map_GX ≈ **0.58** · P(GX −1.5) ≈ **0.34–0.36** · P(O2.5) ≈ **0.48**

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| **Giantx ML** | 1.45 | 0.62 | **−0.101** | reject first (fav short) |
| SK Gaming ML | 2.55 | 0.38 | **−0.031** | reject (odds *worse* vs 13:30) |
| Giantx −1.5 | 2.35 | 0.36 | **−0.154** | reject |
| SK +1.5 | 1.47 | 0.64 | **−0.059** | **reject short dog HC** |
| O2.5 | 2.00 | 0.48 | **−0.040** | reject |
| U2.5 | 1.67 | 0.52 | **−0.132** | reject |

**Optimistic SK ML** p=0.42 @2.55 → EV **+0.071** — H2H-only stretch vs form/standings; **not base**.  
**Reject all.**

**sources=**  
https://www.strafe.com/match/giantx-vs-sk-gaming-round-1-lec-summer-2026-e407bf/  
https://loltv.gg/match/2026-08-01-giantx-vs-sk-gaming  
https://rft.gg/match/69007-giantx-vs-sk-gaming-2026-08-01  
https://lol.fandom.com/wiki/LEC/2026_Season  

---

## Candidate 2 — Furia Esports vs Keyd Stars | CBLOL Split 2 W2 Bo3 | **NO PLACEABLE**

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
| Vinner | Keyd Stars | **1.85** |
| Kart handikap 2-veis -1.5 | Furia Esports -1.5 | 3.10 |
| Kart handikap 2-veis -1.5 | Keyd Stars +1.5 | 1.30 |
| Totalt antall kart 2.5 | Over 2.5 | 1.92 |
| Totalt antall kart 2.5 | Under 2.5 | 1.72 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 3.1 / 3.55 / 3.6 / 3.25 |

### De-vig / market fair

**ML:** 1/1.80 + 1/1.85 ≈ 0.556 + 0.541 = **1.096** → fair F **0.507** · K **0.493** (true pickem on NT)  
**HC:** 1/3.10 + 1/1.30 ≈ 0.323 + 0.769 = **1.092** → fair F−1.5 **0.295** · K+1.5 **0.705**  
**TOT:** fair O **0.473** · U **0.527**  
**CS norm (sum ≈ 1.188):** F2-0 **0.271** · F2-1 **0.237** · K2-1 **0.234** · K2-0 **0.258**  
→ P(F series)≈**0.508** · P(O)≈**0.471**

**Open (Tips.gg multi-brand):** Keyd **1.76 (53%)** · FURIA **1.98 (47%)**.  
→ NT **shorter on FURIA** (1.80 vs 1.98) and **slightly longer on Keyd** (1.85 vs 1.76) — soft *direction* Keyd, not soft enough for base +EV.

### Form / H2H

| Factor | Evidence |
|--------|----------|
| Split 1 2026 | **FURIA champions** (3–1 LOS GF) |
| Split 2 W1 table | **Keyd 1–0** (2–1 RED) · **FURIA 0–1** (0–2 LOS) |
| Strafe form | Keyd **3/5** · FURIA **0/5** (L5 incl EWC vs T1/G2/DK) |
| Tips.gg streak | Keyd **W1** / 100% 30d (tiny sample) · FURIA **L5** / 0% 30d |
| H2H | LOLTV **7–7**; last Split1 **FURIA 2–0 Keyd** (5 Apr) |
| Community | Strafe vote Keyd **~55%** · FUR **~45%** |
| Rosters | VKS: ZekaS/Disamis/Mireu/Ceo/scamber · FUR: GUIGO/Tatu/Tutsz/Ayu/Jojo |

### Model (mid ML + totals first)

True quality after form vs pedigree:  
**Base p_Keyd = 0.53** · **p_Furia = 0.47**  
(open 0.53, form +0.03–0.04, H2H/champ pedigree −0.03–0.04)  
→ p_map ≈ 0.50 → P(O2.5) ≈ **0.50** (iid)

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| Furia ML | 1.80 | 0.47 | **−0.154** | reject (NT short vs open) |
| **Keyd Stars ML** | **1.85** | **0.53** | **−0.020** | reject (need 0.541; open-fair only) |
| Furia −1.5 | 3.10 | 0.25 | **−0.225** | reject |
| Keyd +1.5 | 1.30 | 0.75 | **−0.025** | reject short dog HC |
| O2.5 | 1.92 | 0.50 | **−0.040** | reject |
| U2.5 | 1.72 | 0.50 | **−0.140** | reject |

**Optimistic Keyd** p=0.56 (full form weight, ignore H2H/champ) → EV **+0.036** — **not base**; Split2 n=1 series each side.  
**Reject all.** Closest near-miss of seat; needs Keyd ≥~1.95 or more Split2 sample.

**sources=**  
https://tips.gg/matches/league-of-legends/01-08-2026/keyd-stars-vs-furia/05-00/  
https://www.strafe.com/match/vivo-keyd-stars-vs-furia-esports-round-1-cblol-split-2-2026-776824/  
https://loltv.gg/match/2026-08-01-vivo-keyd-stars-vs-furia  
https://lol.fandom.com/wiki/CBLOL/2026_Season/Split_2  

---

## Candidate 3 — Chicago Sky vs Las Vegas Aces | WNBA | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | Chicago Sky - Las Vegas Aces |
| KO | **2026-08-01 19:00** Europe/Oslo (13:00 ET / Wintrust Arena) |
| competition | WNBA - USA |
| idfoevent | `8493588.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner (inkl. OT) | Chicago Sky | 2.65 |
| Vinner (inkl. OT) | **Las Vegas Aces** | **1.35** |
| HUB | Sky 2.85 / Uavg 14.5 / Aces 1.40 | — |
| Handikap 6.5 (inkl. OT) | Chicago Sky +6.5 | **1.75** |
| Handikap 6.5 (inkl. OT) | Las Vegas Aces -6.5 | 1.85 |
| Totalt 183.5 (inkl. OT) | Over 183.5 | **1.80** |
| Totalt 183.5 (inkl. OT) | Under 183.5 | **1.77** |
| 1. omgang O/U 91.5 | Over 91.5 1.82 / Under 1.75 | — |

### De-vig / open context

**ML NT:** 1/2.65 + 1/1.35 ≈ 0.377 + 0.741 = **1.118** → fair Sky **0.337** · Aces **0.663** (viggy)  
**HC:** 1/1.75 + 1/1.85 ≈ 0.571 + 0.541 = **1.112** → fair Sky+6.5 **0.514** · Aces−6.5 **0.486**  
**TOT:** 1/1.80 + 1/1.77 ≈ 0.556 + 0.565 = **1.121** → fair O **0.496** · U **0.504**

**Open (ESPN/Action/Covers snapshot):** Aces **−6.5** · ML ~**−258 (~1.39)** · Sky ~**+210–223 (~3.10–3.23)** · total **o/u ~184.5–185.5**.  
Covers model score **Aces 92.8 – Sky 88.5** (proj total **~181.3**).  
NT is **not soft** on Sky ML (2.65 ≪ open ~3.10) and **slightly short** on Aces ML vs open.

### Form / H2H (match-level)

| Side | Record | Notes |
|------|--------|-------|
| **Aces** | **20–8** · 2nd West · W2 | ~91.7 PPG; Wilson historic line vs Sky Jun 28 |
| **Sky** | **10–18** · 6th East · W1 | ~87.8 PPG; home 6–7 |
| H2H 2026 | **Aces 107–99** (Jun 28, CHI) | Wilson 30/15/4/3 |
| H2H 2026 | **Aces 98–90 OT** (Jul 3, LVA) | Smith 29; Gray late OT |
| Margin | Aces by **8** both times | Sky **+6.5 failed cover** both |

### Model (fav ML + total first; **no Sky +6.5 autopilot**)

**Base p_Aces ML = 0.72** (blend open ~0.72, table gap, H2H 2–0; home slight Sky bump).  
**Total mean blend:** season add ~**179–182** · open market ~**184–185** · H2H avg **197** (n=2, high-var) → **base mean ~183–184**.  
With σ≈13: P(O183.5) ≈ **0.50–0.52** · P(U183.5) ≈ **0.48–0.50**.  
**p_Sky +6.5 cover ≈ 0.48** (H2H 0/2 cover; ATS public note not enough vs two recent 8-pt losses).

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| **Aces ML** | 1.35 | 0.72 | **−0.028** | reject (need 0.741) |
| Sky ML | 2.65 | 0.28 | **−0.258** | reject (NT short dog) |
| Sky +6.5 | 1.75 | 0.48 | **−0.160** | **reject dog HC** |
| Aces −6.5 | 1.85 | 0.52 | **−0.038** | reject (prefer ML; fair) |
| O183.5 | 1.80 | 0.51 | **−0.082** | reject |
| U183.5 | 1.77 | 0.49 | **−0.133** | reject (H2H both overs) |

**Optimistic Aces ML** p=0.76 → EV **+0.026** — requires trusting table gap over home + open vig; **not base** at 1.35 juice.  
**Optimistic O** p=0.58 (full H2H weight) → EV **+0.044** — n=2 sample vs season/open mean under; **not base**.  
**Reject all.**

**sources=**  
https://www.espn.com/wnba/game/_/gameId/401857105/aces-sky  
https://www.wnba.com/game/lva-vs-chi-1022600216  
https://www.espn.com/wnba/game/_/gameId/401857032/aces-sky  
https://www.espn.com/wnba/game/_/gameId/401857038/sky-aces  
https://www.actionnetwork.com/wnba-game/las-vegas-aces-chicago-sky/285958  
https://www.covers.com/sport/basketball/wnba/matchup/374058  
https://www.cbssports.com/wnba/gametracker/preview/WNBA_20260801_LVA@CHI/  

---

## Candidate 4 — Lysekloster vs Bjarg | Norge 2.div avd.1 | **NO PLACEABLE**

| Field | Value |
|-------|--------|
| match | Lysekloster - Bjarg |
| KO | **2026-08-01 16:00** Europe/Oslo |
| competition | Norge - 2. divisjon, avdeling 1 · Round 14 |
| idfoevent | `8574976.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| HUB | Lysekloster 3.95 / Uavgjort 4.10 / **Bjarg 1.60** | — |
| Handikap 3-veis 1:0 | Lys +1 2.15 / Uavg +1 3.75 / Bjarg −1 2.40 | — |
| O/U 2.5 | Over 1.35 / Under 2.60 | — |
| **O/U 3.5** | **Over 3.5 1.92** / Under 3.5 1.67 | — |
| O/U 4.5 | Over 3.05 / Under 1.27 | — |
| BTTS | Ja 1.45 / Nei 2.35 | — |
| Team totals | Lys O1.5 2.40 · Bjarg O2.5 2.25 | — |

### De-vig HUB

1/3.95 + 1/4.10 + 1/1.60 ≈ 0.253 + 0.244 + 0.625 = **1.122**  
→ fair Lys **0.226** · X **0.217** · Bjarg **0.557**

### Form / table (match-level)

| Side | Table | GF–GA | PPG / profile |
|------|-------|-------|---------------|
| **Bjarg** | **5th** 7-1-5 **22 pts** (13 GP) | 22–20 | Overall AVG goals **3.23** · SF 1.69 · SA 1.54 · away SF **1.50** |
| **Lysekloster** | **11th** 3-5-5 **14 pts** | 17–25 | Overall AVG **3.23** · SF 1.31 · SA 1.92 · home AVG **2.50** · **0 CS in 20** |

**Recent:**  
- Lys: 1–2 Jerv (A W), 1–1 Brattvåg, 2–3 Sandviken (A W), 0–2 Notodden, 4–0 Kvik (L) — **6 GF last 5**.  
- Bjarg: **0–1 Pors**, **1–0 Mjøndalen (L)**, 3–1 Vidar, 2–3 Traeff (A W), 2–0 Eik — **haven't scored last 2** (FotMob).  
- H2H 2026: **Bjarg 2–2 Lys** (2 May). Historical H2H O3.5 **4/6 (67%)**, BTTS **4/6**.  
- Forebet: 1/X/2 **26/36/38**, pred **2–3**, avg goals **3.25** — actually *not* strong Bjarg ML lean.

### Model (totals first per seat note; then mid-fav HUB)

**λ total:** Lys home ~2.5 GPG games + Bjarg away ~2.7 → blend **λ ≈ 3.1–3.3** (not 3.8+).  
Poisson P(≥4 | λ=3.25) ≈ **0.40–0.43**. FootyStats season O3.5 rates **~46%** both sides.  
Bjarg score drought + two recent 1-goal games → **cut O3.5 further** to base **0.46**.

**p_Bjarg win base = 0.55** (table gap + away record; haircut for home draws + Forebet 38% and recent 2L).

**p_BTTS:** Lys sieve (no CS 20, BTTS 77%) vs Bjarg drought → base **0.65** (below BE 0.690).

| Bet | Odds | p_model | EV | Call |
|-----|------|---------|-----|------|
| **Bjarg HUB** | 1.60 | 0.55 | **−0.120** | reject (need 0.625) |
| **Over 3.5** | 1.92 | 0.46 | **−0.117** | reject (λ / season rate fail) |
| Under 3.5 | 1.67 | 0.54 | **−0.098** | reject |
| Over 2.5 | 1.35 | 0.66 | **−0.109** | reject short |
| BTTS Ja | 1.45 | 0.65 | **−0.058** | reject (drought + BE 0.69) |

**Optimistic O3.5** p=0.54 (full H2H weight, ignore drought) → EV **+0.037** — blocked by lower-league O caution + current form.  
**Reject all.**

**sources=**  
https://www.forebet.com/en/football/matches/lysekloster-il-bjarg-2449729  
https://footystats.org/norway/lysekloster-il-vs-idrettslaget-bjarg-h2h-stats  
https://www.fotmob.com/matches/eiger-vs-bjarg/6arqaxc  
https://www.sofascore.com/football/match/lysekloster-il-bjarg/kmoscECb  
https://www.aiscore.com/tournament-norwegian-2-divisjon/0ndkz6i1nugq3z1  

---

## Placeables

**None.**

| # | Match | Selection | Odds | p_model | EV | structure | stake | reject |
|---|-------|-----------|------|---------|-----|----------|-------|--------|
| — | — | — | — | — | — | — | 0 | all true |

### Near-misses (documented, not placeable)

1. **Keyd Stars ML @ 1.85** — open 53% + form lean; base p=0.53 → EV **−0.020**. Opt p=0.56 → +0.036 needs more Split2 sample / longer price (~≥1.95).  
2. **Aces ML @ 1.35** — quality real; juice needs ≥0.741; open~0.72 only.  
3. **SK Gaming ML @ 2.55** — H2H bull p≈0.42 → +EV; form/standings base p=0.38 → −EV (and worse price than 13:30).  
4. **Lys–Bjarg O3.5 @ 1.92** — H2H 67% O3.5; season/λ/drought → base 0.46 fail.  
5. **Sky +6.5 @ 1.75** — public ATS note; **blocked** dog+HC + H2H non-cover.

---

## Calculator table (all primary sides)

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| Giantx ML | 1.45 | 0.62 | −10.1% | 0 | Fav short | LoLML |
| SK Gaming ML | 2.55 | 0.38 | −3.1% | 0 | Dog ~fair/worse | LoLML |
| SK +1.5 | 1.47 | 0.64 | −5.9% | 0 | Short dog HC blocked | MAP_HC |
| SK–GX O2.5 | 2.00 | 0.48 | −4.0% | 0 | Fair totals | MAP_TOT |
| Furia ML | 1.80 | 0.47 | −15.4% | 0 | Brand juice vs open | LoLML |
| Keyd Stars ML | 1.85 | 0.53 | −2.0% | 0 | Form lean thin vs BE | LoLML |
| FUR–Keyd O2.5 | 1.92 | 0.50 | −4.0% | 0 | Pickem fair | MAP_TOT |
| Aces ML | 1.35 | 0.72 | −2.8% | 0 | Short chalk | WNBAML |
| Sky ML | 2.65 | 0.28 | −25.8% | 0 | NT short dog | WNBAML |
| Sky +6.5 | 1.75 | 0.48 | −16.0% | 0 | No dog+HC auto | WNBA_HC |
| O183.5 | 1.80 | 0.51 | −8.2% | 0 | Season mean ≤ line | WNBA_TOT |
| U183.5 | 1.77 | 0.49 | −13.3% | 0 | H2H overs | WNBA_TOT |
| Bjarg HUB | 1.60 | 0.55 | −12.0% | 0 | Need 0.625 | HUB |
| O3.5 Lys–Bjarg | 1.92 | 0.46 | −11.7% | 0 | λ / drought | FB_TOT |
| BTTS Ja | 1.45 | 0.65 | −5.8% | 0 | Below BE 0.69 | BTTS |

EV/Stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Seat verdict

| Item | Value |
|------|--------|
| Placeables | **0 / 2** |
| Structure preference applied | Fav/mid **ML** + **totals** evaluated before any dog HC |
| Dog+HC autopilot | **None** (SK +1.5 @1.47, Keyd +1.5 @1.30, Sky +6.5 @1.75 all rejected) |
| Best near-miss | Keyd Stars ML @1.85 (form + mild soft vs open; base fails EV0) |
| Ledger | **No mutations** |
| Mutator handoff | Empty seat — no `append_pending` candidates from research seat B |

**Notes strings (if mutator revisits with better odds):**  
- Keyd path @ ≥1.95 or p≥0.56 with more Split2 sample: `p_model=0.56; EV=…; sources=https://tips.gg/matches/league-of-legends/01-08-2026/keyd-stars-vs-furia/05-00/|https://www.strafe.com/match/vivo-keyd-stars-vs-furia-esports-round-1-cblol-split-2-2026-776824/|https://loltv.gg/match/2026-08-01-vivo-keyd-stars-vs-furia`  
- Aces ML only if NT ≥~1.42 or injury softens Sky further: `sources=https://www.espn.com/wnba/game/_/gameId/401857105/aces-sky|https://www.actionnetwork.com/wnba-game/las-vegas-aces-chicago-sky/285958`  
- Lys–Bjarg O3.5 only if λ proof ≥3.8 or Bjarg scoring resumes midweek signal: `sources=https://footystats.org/norway/lysekloster-il-vs-idrettslaget-bjarg-h2h-stats|https://www.forebet.com/en/football/matches/lysekloster-il-bjarg-2449729|https://www.fotmob.com/matches/eiger-vs-bjarg/6arqaxc`
