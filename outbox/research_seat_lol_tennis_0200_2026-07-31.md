# Research seat — MAP explore (n=0) + tennis mid fallback | 2026-07-31 02:00 window

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** LoL **MAP** (Kart handikap ±1.5 / Totalt kart O2.5) primary · tennis ML mid only if MAP fails  
**Learning:** desk n(**MAP_HC**)=0 · explore bar **EV ≥ 0.02** · max **1** placeable  
**Odds SSOT:** `data/odds/collections/collection_20260731_014502.json` (+ inbox `current_odds_2026-07-31_0145.txt`)  
**Rules:** EV = p_model × odds − 1 · prefer MAP over short ML juice · exact NT selection strings  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log edits  

**Placeable count this seat: 0 / 1**

**explore_status:** fail — no MAP (HC or maps total) clears honest EV ≥ 0.02 after form/H2H/league + de-vig; tennis mid all short chalk −EV  
**reason:** NT MAP lines sit at or against open-style fair after de-vig; H2H sweep scripts (DRX–Brion, KT–Soopers, CNV–DOG) do not reprice past break-even + explore bar without over-weighting history vs current peer level

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1a | Conviction vs Dorado Gaming | Dorado Gaming +1.5 | 1.92 | 0 | 0.50 | −0.040 | C | MAP_HC | **true** | Fair no-sweep ~0.47–0.50; need ≥0.531; H2H 2–0 CNV + Spring pedigree |
| 1b | Conviction vs Dorado Gaming | Conviction −1.5 | 1.72 | 0 | 0.50 | −0.140 | C | MAP_HC | **true** | Need ≥0.593; CNV Summer 0–2 Cupid kills −1.5 |
| 1c | Conviction vs Dorado Gaming | Over 2.5 kart | 2.35 | 0 | 0.42 | −0.013 | C | MAP_TOT | **true** | CS-implied ~0.40; U priced 1.50; no O edge |
| 2a | Drx Challengers vs Brion Challengers | Brion Challengers +1.5 | 1.47 | 0 | 0.58 | −0.147 | C | MAP_HC | **true** | Short dog HC chalk; need ≥0.694; fair ~0.62 |
| 2b | Drx Challengers vs Brion Challengers | Drx Challengers −1.5 | 2.40 | 0 | 0.41 | −0.016 | C | MAP_HC | **true** | Best MAP near-miss; H2H sweeps vs Trial parity → base 0.41 < 0.425 |
| 2c | Drx Challengers vs Brion Challengers | Over 2.5 kart | 2.00 | 0 | 0.46 | −0.080 | C | MAP_TOT | **true** | Fair ~0.46; H2H 2–0 scripts under-lean |
| 3a | Soopers Challengers vs KT Rolster Challengers | Soopers Challengers | 2.10 | 0 | 0.42 | −0.118 | C | LoLML | **true** | Fair ~0.43; H2H 1–11 series; form lift not enough |
| 3b | Soopers Challengers vs KT Rolster Challengers | KT Rolster Challengers −1.5 | 2.65 | 0 | 0.36 | −0.046 | C | MAP_HC | **true** | Need ≥0.385; H2H sweeps vs Soopers R1-2 surge → base 0.36 |
| 3c | Soopers Challengers vs KT Rolster Challengers | Over 2.5 kart | 1.95 | 0 | 0.48 | −0.064 | C | MAP_TOT | **true** | Need ≥0.523; H2H 2–0 KT kills O thesis |
| T1 | Cerundolo vs Gea | Cerundolo, Francisco | 1.47 | 0 | 0.64 | −0.059 | C | TennisML | **true** | Short chalk; Dimers ~63–64%; need ≥0.694 |
| T2 | Wong vs Brooksby | Brooksby, Jenson | 1.45 | 0 | 0.66 | −0.043 | C | TennisML | **true** | Prefer reject short chalk; no edge past 0.703 BE |
| T3 | Shapovalov vs Svrcina | Shapovalov, Denis | 1.42 | 0 | 0.68 | −0.034 | C | TennisML | **true** | Shortest of three; need ≥0.718 |

---

## Market structure (Bo3 MAP ±1.5)

| Side | Wins MAP_HC if… | Loses if… |
|------|-----------------|-----------|
| **Fav −1.5** | Fav wins series **2–0** | Fav 2–1 **or** dog wins series |
| **Dog +1.5** | Dog wins series **or** loses **1–2** | Fav sweeps **2–0** |
| **O2.5** | Series goes **2–1** either way | Any **2–0** |

Break-evens (explore EV ≥ 0.02 → p ≥ 1.02 / odds):

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| Dorado +1.5 | 1.92 | 0.521 | **0.531** |
| Conviction −1.5 | 1.72 | 0.581 | **0.593** |
| Brion +1.5 | 1.47 | 0.680 | **0.694** |
| Drx −1.5 | 2.40 | 0.417 | **0.425** |
| O2.5 (DRX–Brion) | 2.00 | 0.500 | **0.510** |
| KT −1.5 | 2.65 | 0.377 | **0.385** |
| O2.5 (Soopers–KT) | 1.95 | 0.513 | **0.523** |
| Soopers ML | 2.10 | 0.476 | **0.486** |
| Cerundolo | 1.47 | 0.680 | **0.694** |
| Brooksby | 1.45 | 0.690 | **0.703** |
| Shapovalov | 1.42 | 0.704 | **0.718** |

---

## Candidate 1 — Conviction vs Dorado Gaming | NACL Summer Week 3

| Field | Value |
|-------|--------|
| match | Conviction - Dorado Gaming |
| KO | **2026-07-31 02:00** Europe/Oslo (00:00 UTC) |
| competition | NACL - Riot LoL · Regular season **Bo3** |
| idfoevent | `8525236.1` |
| live | false |

### NT board (collection_20260731_014502)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Conviction | **1.17** |
| Vinner | Dorado Gaming | 4.10 |
| **Kart handikap 2-veis −1.5** | **Conviction −1.5** | **1.72** |
| **Kart handikap 2-veis −1.5** | **Dorado Gaming +1.5** | **1.92** |
| Totalt antall kart 2.5 | Over 2.5 | 2.35 |
| Totalt antall kart 2.5 | Under 2.5 | 1.50 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 1.65 / 2.95 / 7.60 / 8.60 |

### De-vig / market fair

**MAP_HC overround:** 1/1.72 + 1/1.92 ≈ 0.581 + 0.521 = **1.102**  
- Fair **P(CNV −1.5)** ≈ **0.527**  
- Fair **P(DOG +1.5)** ≈ **0.473**

**Correct score raw → normalize (sum≈1.193):**

| Score | Raw 1/odds | Norm p |
|-------|------------|--------|
| CNV 2-0 | 0.606 | **0.508** |
| CNV 2-1 | 0.339 | 0.284 |
| DOG 2-1 | 0.132 | 0.111 |
| DOG 2-0 | 0.116 | 0.097 |

→ CS-implied **P(DOG +1.5)** ≈ **0.492** · **P(O2.5)** ≈ **0.395**

### League / form

- **NACL Summer 2026** · online RS · Bo3  
- **Conviction:** Spring 2026 **champions** (3–0 CCG GF). Summer opener: **0–2 vs Cupid Esports** (16 Jul) — form blot on residual Spring juice.  
- **Dorado:** Summer **2–1 Maryville** (17 Jul). Spring weak vs top (0–2 CNV, 0–2 CCG, 0–2 Winthrop).  
- LOLTV aggregate WR tags: **CNV ~61.8%** vs **DOG ~36.0%**.  
- Rosters: CNV Sniper/Tomio/Insanity/Cody Sun–Tactical/Zyko–Bounty · DOG Dec0y/Lojaz/aadurrr/Hub/Redemption.

### H2H

| Date | Event | Score |
|------|-------|-------|
| 2026-05-14 | NACL Spring RS | **Conviction 2–0 Dorado** |
| 2025-08-01 | NACL Split 2 RS | Conviction 1–0 Dorado |

**Series H2H lean hard CNV; last Bo3 clean sweep.**

### Edge assessment (MAP)

| Factor | Favours | Note |
|--------|---------|------|
| Talent / Spring | CNV | Champions; higher WR tag |
| Summer last result | DOG slightly | CNV 0–2 Cupid; DOG 2–1 MU |
| H2H | **CNV** | 2–0 last Bo3 |
| Fair DOG +1.5 | ~0.47–0.50 | Need **≥0.531** |
| Prior seat (2026-07-30) | reject | Same lines; no new form delta |

**p_model:** DOG +1.5 **0.50** (range 0.45–0.55) → EV **−0.040**  
CNV −1.5 **0.50** → EV **−0.140**  
O2.5 **0.42** → EV **−0.013**

**reject all · stake 0**

### Notes token (do not place)

```text
p_model=0.50; EV=-0.040; grade=C; cat=MAP_HC; reject=true; reason=fair_no_sweep_~0.47-0.50_need_0.531_H2H_2-0_CNV_Summer_Cupid_0-2; explore=zero; sources=https://loltv.gg/match/2026-07-31-conviction-vs-dorado-gaming|https://rft.gg/match/69185-conviction-vs-dorado-gaming-2026-07-31|https://liquipedia.net/leagueoflegends/North_American_Challengers_League/2026/Summer
```

---

## Candidate 2 — Drx Challengers vs Brion Challengers | LCK CL Rounds 3–4 Trial

| Field | Value |
|-------|--------|
| match | Drx Challengers - Brion Challengers |
| KO | **2026-07-31 07:00** Europe/Oslo (05:00 UTC) |
| competition | LCK CL - KeSPA LoL · Rounds 3–4 **Trial Group** · **Bo3** |
| idfoevent | `8527715.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Drx Challengers | **1.45** |
| Vinner | Brion Challengers | 2.40 |
| **Kart handikap 2-veis −1.5** | **Drx Challengers −1.5** | **2.40** |
| **Kart handikap 2-veis −1.5** | **Brion Challengers +1.5** | **1.47** |
| Totalt antall kart 2.5 | Over 2.5 | **2.00** |
| Totalt antall kart 2.5 | Under 2.5 | 1.67 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 2.35 / 3.10 / 4.50 / 4.60 |

### De-vig / market fair

**MAP_HC overround:** 1/2.40 + 1/1.47 ≈ 0.417 + 0.680 = **1.097**  
- Fair **P(DRX −1.5)** ≈ **0.380**  
- Fair **P(Brion +1.5)** ≈ **0.620**

**ML de-vig:** 1/1.45 + 1/2.40 ≈ 1.107 → fair DRX ML ≈ **0.623**

**CS normalize (sum≈1.188):**

| Score | Norm p |
|-------|--------|
| DRX 2-0 | **0.358** |
| DRX 2-1 | 0.272 |
| Brion 2-1 | 0.187 |
| Brion 2-0 | 0.183 |

→ CS **P(DRX −1.5)** ≈ **0.358** · **P(O2.5)** ≈ **0.459**

### League / form

- LCK CL 2026 Rounds 3–4 · **Trial Group** (bottom half after R1–2) · double RR carry-over · Bo3  
- **DRX.C recent (R1–2 tail):** 2–1 FEARX Youth; **2–0 Brion** (×2 same week entries); 0–2 Dplus.C  
- **Brion.C recent:** 1–2 HLE.C; **0–2 DRX**; 0–2 T1.EA — poor late form  
- Early R3–4 Trial snapshot (Liquipedia crawl): both sides ~**1–1 series / 3–3 maps** — peer band, not hierarchy gap  
- Rosters: DRX Frog/Winner/AKaJe/Jiwoo/Minous · Brion DDahyuk/Dinai/Tempester/OddEye/PlanB

### H2H (critical)

| Date | Event | Score |
|------|-------|-------|
| 2026-05-25 | LCK CL R1–2 | **DRX 2–0 Brion** (logged twice on RFT week-9 entries) |
| 2026-04-23 | LCK CL R1–2 | **DRX 2–0 Brion** |
| 2026 Kickoff | Play-in / Week 2 | **DRX 2–0 Brion** (multiple) |

RFT aggregate series **KRX.C 24 – BRO.C 4**; **every 2026 Bo3 shown is a DRX sweep**. Matchup script is extreme 2–0.

### Edge assessment (MAP) — prefer MAP over ML 1.45

| Factor | Favours | Note |
|--------|---------|------|
| H2H / sweep rate | **DRX −1.5** | Pure 2–0 script 2026 |
| Peer / Trial band | ~even | Both mid-bottom Trial |
| Late form | DRX | Brion losses to HLE/T1/DRX |
| Market fair DRX −1.5 | **~0.36–0.38** | Need **≥0.425** for EV0.02 |
| Brion +1.5 @1.47 | short chalk | Need 0.694; only ~0.58–0.62 honest |
| Desk esports HC caution | reduce | Prior Dota/HUB HC variance; demand form+H2H without overfit |

**Model build for DRX −1.5:**

| Scenario | P(DRX series) | P(2–0 \| win) | P(−1.5) | EV @2.40 |
|----------|---------------|---------------|---------|----------|
| Market-aligned | 0.62 | 0.57 | **0.35** | −0.160 |
| **Base (H2H + Trial haircut)** | **0.66** | **0.62** | **0.41** | **−0.016** |
| Optimistic pure H2H | 0.68 | 0.65 | 0.44 | +0.061 |

Base stays **below** explore bar (0.425). Optimistic only works if we ignore Trial parity and price every series as historical sweep — process reject.

**Brion +1.5:** p_model **0.58** → EV **−0.147** (short chalk dog HC)  
**O2.5 @2.00:** p_model **0.46** → EV **−0.080** (H2H under-lean)

**reject all · stake 0** · best MAP near-miss of seat = DRX −1.5 (EV −0.016)

### Notes token (do not place)

```text
p_model=0.41; EV=-0.016; grade=C; cat=MAP_HC; reject=true; reason=DRX-1.5_base_0.41_need_0.425_H2H_sweeps_vs_Trial_parity_no_force; explore=zero; sources=https://rft.gg/match/69143-drx-challengers-vs-brion-challengers-2026-07-31|https://www.sofascore.com/esports/match/hanjin-brion-challengers-kiwoom-drx-challengers/mDZcsnDZc|https://liquipedia.net/leagueoflegends/LCK_CL/2026|https://escorenews.com/en/lol/lck-cl-2026/group-stage/drx-challengers-vs-brion-challengers-657877
```

---

## Candidate 3 — Soopers Challengers vs KT Rolster Challengers | LCK CL Rounds 3–4 Challenge

| Field | Value |
|-------|--------|
| match | Soopers Challengers - KT Rolster Challengers |
| KO | **2026-07-31 07:00** Europe/Oslo (05:00 UTC) |
| competition | LCK CL - KeSPA LoL · Rounds 3–4 **Challenge Group** · **Bo3** |
| idfoevent | `8527719.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Soopers Challengers | **2.10** |
| Vinner | KT Rolster Challengers | **1.60** |
| **Kart handikap 2-veis 1.5** | **Soopers Challengers +1.5** | **1.37** |
| **Kart handikap 2-veis 1.5** | **KT Rolster Challengers −1.5** | **2.65** |
| Totalt antall kart 2.5 | Over 2.5 | **1.95** |
| Totalt antall kart 2.5 | Under 2.5 | 1.70 |
| Korrekt resultat (Kart) | 2-0 / 2-1 / 1-2 / 0-2 | 3.85 / 4.00 / 3.25 / 2.65 |

*(CS labels on NT are fav-oriented map score strings; de-vig below uses raw prices.)*

### De-vig / market fair

**MAP_HC overround:** 1/1.37 + 1/2.65 ≈ 0.730 + 0.377 = **1.107**  
- Fair **P(Soopers +1.5)** ≈ **0.659**  
- Fair **P(KT −1.5)** ≈ **0.341**

**ML de-vig:** 1/2.10 + 1/1.60 ≈ 1.101 → fair KT ≈ **0.568** · Soopers ≈ **0.432**

**CS normalize (sum≈1.195):**

| Score (Soopers first) | Norm p |
|-----------------------|--------|
| Soopers 2-0 | 0.218 |
| Soopers 2-1 | 0.209 |
| KT 2-1 | 0.258 |
| KT 2-0 | **0.315** |

→ **P(KT −1.5)** ≈ **0.315** · **P(O2.5)** ≈ **0.467** · **P(Soopers +1.5)** ≈ **0.685**

### League / form

- Challenge Group (top half after R1–2).  
- **KT.C R1–2:** ~11–8 band (top-5 / Challenge). Late: 1–2 T1.EA (×2), 2–0 Gen.G GA, 2–1 FEARX Youth.  
- **Soopers (DNS.C) late R1–2 surge:** 2–0 Gen.G GA, 2–0 Nongshim Academy, 2–0 HLE.C — form improved hard into cut.  
- Rosters: KT Sero/Sylvie/Hwichan/FenRir/Pollu · Soopers Lancer/DDoiV/Flip/Enosh/Quantum

### H2H (critical)

| Date | Event | Score |
|------|-------|-------|
| 2026-04-30 | LCK CL R1–2 | **KT 2–0 Soopers** (×2 RFT entries) |
| 2026-03-30 | LCK CL R1–2 | **KT 2–0 Soopers** (×2) |
| 2025-09-22 | LCK CL (legacy Freecs.C) | KT 3–1 |

RFT aggregate **KT.C 11 – DNS.C 1**; **2026 Bo3s all KT sweeps**. Script is 2–0 KT until Soopers form proves otherwise in this matchup.

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| H2H / sweep | **KT −1.5 / U2.5** | All 2026 series 2–0 KT |
| Late form | Soopers | Closing R1–2 on multi-sweep run |
| Peer Challenge band | ~even-ish | Market only 57% KT |
| Soopers ML @2.10 | market ~43% | Need ≥48.6% for EV0.02 |
| KT −1.5 fair | ~0.34 | Need ≥0.385 |
| O2.5 fair | ~0.47 | Need ≥0.523; H2H opposes |
| Soopers +1.5 @1.37 | short chalk | Need 0.745 |

**p_model:**

| Selection | p_model | EV |
|-----------|---------|-----|
| Soopers ML @2.10 | **0.42** (0.38–0.48) | **−0.118** |
| KT −1.5 @2.65 | **0.36** (0.32–0.42) | **−0.046** |
| O2.5 @1.95 | **0.48** (0.44–0.52) | **−0.064** |
| Soopers +1.5 @1.37 | **0.62** | **−0.151** |

H2H-only optimistic KT −1.5 (p=0.40) would print +EV but **ignores Soopers surge + Challenge parity** — not base. O2.5 cannot clear with historical 2–0 script.

**reject all · stake 0**

### Notes token (do not place)

```text
p_model=0.48; EV=-0.064; grade=C; cat=MAP_TOT; reject=true; reason=O2.5_need_0.523_fair_~0.47_H2H_KT_2-0_sweeps_Soopers_form_not_enough; explore=zero; sources=https://rft.gg/match/69142-kt-rolster-challengers-vs-soopers-challengers-2026-07-31|https://www.sofascore.com/esports/match/dn-soopers-challengers-kt-rolster-challengers/rDZcspopj|https://lol.fandom.com/wiki/LCK_CL/2026_Season|https://liquipedia.net/leagueoflegends/LCK_CL/2026
```

---

## Tennis mid fallback (MAP fail only) — prefer reject short chalk

All three are ATP Los Cabos QF-band shorts. Desk learning: **short tennis ML juice caution** (Paul @1.22, Starodubtseva @1.40 losses) · prefer mid-band ~1.8–2.3.

### T1 — Cerundolo, Francisco vs Gea, Arthur | ML 1.47

| Field | Value |
|-------|--------|
| KO | 2026-07-31 **03:00** Europe/Oslo |
| competition | ATP Los Cabos |
| idfoevent | `8573726.1` |

- Dimers model ~**63–64%** Cerundolo; Gea **15–2 hard 2026** / strong Cabos form (recent 2–1).  
- Cerundolo R16 path soft (Boyer retired / stomach).  
- p_model **0.64** → EV **0.64×1.47−1 = −0.059** (need ≥0.694 for EV0.02)  
**reject** short chalk

### T2 — Brooksby, Jenson vs Wong, Coleman | ML 1.45

| Field | Value |
|-------|--------|
| KO | 2026-07-31 **04:00** Europe/Oslo |
| idfoevent | `8573727.1` |

- No honest reprice above ~0.66 without injury/form delta; BE for explore **0.703**.  
- p_model **0.66** → EV **−0.043**  
**reject** (desk prefer reject short chalk)

### T3 — Shapovalov, Denis vs Svrcina, Dalibor | ML 1.42

| Field | Value |
|-------|--------|
| KO | 2026-07-31 **04:10** Europe/Oslo |
| idfoevent | `8573728.1` |

- Shortest of the three; BE **0.718**.  
- p_model **0.68** → EV **−0.034**  
**reject**

### Tennis notes (do not place)

```text
p_model=0.64; EV=-0.059; grade=C; cat=TennisML; reject=true; reason=short_chalk_need_0.694_dimers_~0.64_Gea_hard_form; sources=https://www.dimers.com/tennis/news/francisco-cerundolo-vs-arthur-gea-tennis-prediction-atp-los-cabos-open-2026-ac|https://www.sportytrader.com/us/picks/francisco-cerundolo-arthur-gea-362366/
```

---

## Calculator table (all seat candidates)

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| Dorado +1.5 | 1.92 | 0.50 | **−0.040** | **0** | Fair no-sweep; H2H CNV | MAP_HC |
| Conviction −1.5 | 1.72 | 0.50 | **−0.140** | **0** | Cupid 0–2 kills −1.5 | MAP_HC |
| CNV–DOG O2.5 | 2.35 | 0.42 | **−0.013** | **0** | CS ~0.40 | MAP_TOT |
| Brion +1.5 | 1.47 | 0.58 | **−0.147** | **0** | Short dog HC | MAP_HC |
| **Drx −1.5** | **2.40** | **0.41** | **−0.016** | **0** | **Best near-miss; <0.425 bar** | MAP_HC |
| DRX–Brion O2.5 | 2.00 | 0.46 | **−0.080** | **0** | H2H under-lean | MAP_TOT |
| Soopers ML | 2.10 | 0.42 | **−0.118** | **0** | H2H 1–11 | LoLML |
| KT −1.5 | 2.65 | 0.36 | **−0.046** | **0** | Need 0.385 | MAP_HC |
| Soopers–KT O2.5 | 1.95 | 0.48 | **−0.064** | **0** | H2H 2–0 KT | MAP_TOT |
| Cerundolo | 1.47 | 0.64 | **−0.059** | **0** | Short chalk | TennisML |
| Brooksby | 1.45 | 0.66 | **−0.043** | **0** | Short chalk | TennisML |
| Shapovalov | 1.42 | 0.68 | **−0.034** | **0** | Short chalk | TennisML |

EV / stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Decision

| Item | Value |
|------|--------|
| **Placeable seats** | **0** |
| **Best near-miss** | **Drx Challengers −1.5 @2.40** — base p=0.41 · EV=−0.016 · need 0.425; H2H 2–0 script vs Trial peer band stops the lift |
| **Second near-miss** | KT Rolster Challengers −1.5 @2.65 — base 0.36 · need 0.385; Soopers late surge blocks H2H-only reprice |
| **Tennis mid** | all **reject** short chalk (−EV vs explore bar) |
| **Desk learning tags** | `explore=zero` · `cat=MAP_HC` · `n=0` · `prefer_reject_short_tennis` |
| **Ledger** | unchanged (research-seat read-only) |
| **Return code** | **0** |
