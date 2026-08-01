# Research seat — LoL MAP explore (n=0) | 2026-07-31 ~09:45

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** MAP_HC / MAP_TOTALS primary · LoLML allowed · desk learning **n(MAP)=0** · explore bar **EV ≥ 0.02**  
**Odds SSOT:** `data/odds/collections/collection_20260731_092916.json` (+ inbox `current_odds_2026-07-31_0929.txt`)  
**Board:** collection_20260731_092916 · KO window ~10:00–12:00 Europe/Oslo  
**Rules:** EV = p_model × odds − 1 · max **2** placeable · **avoid short +1.5 dogs** unless real edge · exact NT selection strings  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger edits  

**Placeable count this seat: 1 / 2**

**explore_status (MAP family):** fail — no MAP_HC or MAP_TOTALS clears honest base EV ≥ 0.02 after form/H2H/league + de-vig; short +1.5 dogs blocked  
**explore_status (seat overall):** pass — **1** placeable **LoLML** (soft NT line vs open/H2H on Rise Group)  
**reason_MAP:** HC/totals sit near or against fair; DRX +1.5 @1.40 needs ≥0.729 (fragile short dog); O2.5 lines need ~0.51–0.52 while close Bo3 map model tops ~0.50

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1a | Gen.g Esports - T1 | Gen.g Esports -1.5 | 2.35 | 0 | 0.34 | −0.201 | C | MAP_HC | **true** | Fair sweep ~0.37; need ≥0.434; recent H2H not GenG stomp |
| 1b | Gen.g Esports - T1 | T1 +1.5 | 1.47 | 0 | 0.64 | −0.059 | C | MAP_HC | **true** | Short +1.5 dog; need ≥0.694; fair ~0.62–0.63 |
| 1c | Gen.g Esports - T1 | Over 2.5 | 2.00 | 0 | 0.49 | −0.020 | C | MAP_TOT | **true** | Fair ~0.46; equal-ish map model ~0.49–0.50; under bar |
| 1d | Gen.g Esports - T1 | Under 2.5 | 1.67 | 0 | 0.51 | −0.148 | C | MAP_TOT | **true** | Need ≥0.611; no domination script |
| 1e | Gen.g Esports - T1 | Vinner: Gen.g Esports | 1.45 | 0 | 0.58 | −0.159 | D | LoLML | **true** | Short LoL fav; need ≥0.703; fair ~0.63 |
| 1f | Gen.g Esports - T1 | Vinner: T1 | 2.45 | 0 | 0.40 | −0.020 | C | LoLML | **true** | Mild lean vs fair 0.37; base 0.40 fails EV0.02 |
| 1g | Gen.g Esports - T1 | Korrekt 2-0 (GenG) | 2.30 | 0 | 0.34 | −0.218 | D | MAP_CS | **true** | Same as −1.5; CS juice |
| 2a | Bilibili Gaming - Team WE | Bilibili Gaming -1.5 | 2.00 | 0 | 0.44 | −0.120 | C | MAP_HC | **true** | Need ≥0.510; WE recent PO maps kill 51% sweep |
| 2b | Bilibili Gaming - Team WE | Team WE +1.5 | 1.67 | 0 | 0.56 | −0.065 | C | MAP_HC | **true** | Short +1.5 dog; need ≥0.611; fair ~0.54–0.56 |
| 2c | Bilibili Gaming - Team WE | Over 2.5 | 2.10 | 0 | 0.45 | −0.055 | C | MAP_TOT | **true** | Fair ~0.43; BLG quality → more 2–0 not O |
| 2d | Bilibili Gaming - Team WE | Under 2.5 | 1.60 | 0 | 0.55 | −0.120 | C | MAP_TOT | **true** | Need ≥0.638; WE can steal map |
| 2e | Bilibili Gaming - Team WE | Vinner: Bilibili Gaming | 1.27 | 0 | 0.74 | −0.060 | D | LoLML | **true** | Short chalk; desk LoL fav caution; need ≥0.803 |
| 3a | Brion - DRX | Brion -1.5 | 2.65 | 0 | 0.28 | −0.258 | C | MAP_HC | **true** | H2H + open lean against BRO sweep |
| 3b | Brion - DRX | DRX +1.5 | 1.40 | 0 | 0.72 | +0.008 | C | MAP_HC | **true** | Soft-line thesis real but short dog; base EV &lt; 0.02 |
| 3c | Brion - DRX | Over 2.5 | 1.95 | 0 | 0.50 | −0.025 | C | MAP_TOT | **true** | Fair ~0.47; equal map ~0.50; need ≥0.523 |
| 3d | Brion - DRX | Under 2.5 | 1.70 | 0 | 0.50 | −0.150 | C | MAP_TOT | **true** | Recent Bo3 H2H often 2–1 |
| 3e | Brion - DRX | Vinner: Brion | 1.57 | 0 | 0.48 | −0.246 | C | LoLML | **true** | NT chalk vs open/H2H; no |
| **3f** | **Brion - DRX** | **Vinner: DRX** | **2.15** | **10*** | **0.50** | **+0.075** | **B** | **LoLML** | **false** | **Soft NT vs open ~DRX fav + H2H lean + BRO 5L standings streak** |

\*stake suggestion only (research-seat does not log); min 10 NOK if mutator picks up.

---

## Market structure (Bo3)

| Side | Wins if… | Loses if… |
|------|----------|-----------|
| **Fav −1.5** | Fav series **2–0** | Fav **2–1** or dog wins series |
| **Dog +1.5** | Dog wins **or** loses **1–2** | Fav sweeps **2–0** |
| **O2.5** | Series **2–1** either way | Any **2–0** |

Break-evens (EV ≥ 0.02 → p ≥ 1.02 / odds):

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| GenG −1.5 | 2.35 | 0.426 | **0.434** |
| T1 +1.5 | 1.47 | 0.680 | **0.694** |
| GenG–T1 O2.5 | 2.00 | 0.500 | **0.510** |
| GenG ML | 1.45 | 0.690 | **0.703** |
| T1 ML | 2.45 | 0.408 | **0.416** |
| BLG −1.5 | 2.00 | 0.500 | **0.510** |
| WE +1.5 | 1.67 | 0.599 | **0.611** |
| BLG ML | 1.27 | 0.787 | **0.803** |
| Brion −1.5 | 2.65 | 0.377 | **0.385** |
| DRX +1.5 | 1.40 | 0.714 | **0.729** |
| Brion–DRX O2.5 | 1.95 | 0.513 | **0.523** |
| **DRX ML** | **2.15** | **0.465** | **0.474** |
| Brion ML | 1.57 | 0.637 | **0.650** |

---

## Candidate 1 — Gen.g Esports vs T1 | LCK Rounds 3–4 Legend Group

| Field | Value |
|-------|--------|
| match | Gen.g Esports - T1 |
| KO | **2026-07-31 10:00** Europe/Oslo (08:00 UTC) |
| competition | LCK - Riot LoL · **Rounds 3–4 Legend Group** · **Bo3** |
| idfoevent | `8494431.1` |
| live | false |

### NT board (collection_20260731_092916)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Gen.g Esports | **1.45** |
| Vinner | T1 | 2.45 |
| Kart handikap 2-veis −1.5 | Gen.g Esports −1.5 | **2.35** |
| Kart handikap 2-veis −1.5 | T1 +1.5 | **1.47** |
| Totalt antall kart 2.5 | Over 2.5 | **2.00** |
| Totalt antall kart 2.5 | Under 2.5 | 1.67 |
| Korrekt resultat (Kart) (Best av 3) | 2-0 | **2.30** |
| Korrekt resultat (Kart) (Best av 3) | 2-1 | 3.10 |
| Korrekt resultat (Kart) (Best av 3) | 1-2 | 4.60 |
| Korrekt resultat (Kart) (Best av 3) | 0-2 | 4.70 |

### De-vig / market fair

**ML overround:** 1/1.45 + 1/2.45 ≈ 0.690 + 0.408 = **1.098**  
→ fair P(GenG) ≈ **0.628** · P(T1) ≈ **0.372**

**MAP_HC overround:** 1/2.35 + 1/1.47 ≈ 0.426 + 0.680 = **1.106**  
→ fair P(GenG −1.5) ≈ **0.385** · P(T1 +1.5) ≈ **0.615**

**Totals:** 1/2.00 + 1/1.67 ≈ 0.500 + 0.599 = **1.099**  
→ fair P(O2.5) ≈ **0.455** · P(U2.5) ≈ **0.545**

**CS normalize (sum≈1.188):**

| Score | Norm p |
|-------|--------|
| GenG 2-0 | **0.366** |
| GenG 2-1 | 0.272 |
| T1 2-1 | 0.183 |
| T1 2-0 | 0.179 |

→ CS-implied P(GenG −1.5) ≈ **0.366** · P(T1 +1.5) ≈ **0.634** · P(O2.5) ≈ **0.455**

**Open-style snapshot (egamers/tips research-time):** GenG ~**1.52–1.55** / T1 ~**2.35** — NT GenG slightly shorter; no soft dog HC.

### League / form

- **Legend Group** double RR Bo3; cumulative season into R3–4 (Leaguepedia-style snapshot):  
  - **Gen.G** ~**14–4** series · **30–11** maps · strong overall · recent form mixed (KeSPA L’s, EWC 3rd)  
  - **T1** ~**14–5** series · **30–12** maps · nearly peer · last-5 competitive  
- Strafe form scores both **6/10**; last-5 wins ~**2/5 GenG**, **3/5 T1**  
- Strafe community ~**55% GenG / 45% T1** (closer than NT de-vig)

### H2H (2026 sample)

| Date | Event | Score |
|------|-------|-------|
| 21 Jul 2026 | KeSPA Cup | **T1 1–0** Gen.G |
| 19 Jul 2026 | EWC 3rd place | **Gen.G 2–1** T1 |
| 14 Jun 2026 | LCK Road to MSI | **T1 3–2** Gen.G |
| 16 May 2026 | LCK R1–2 | **T1 2–1** Gen.G |
| 08 Apr 2026 | LCK R1–2 | **Gen.G 2–0** T1 |

**Recent series lean competitive / slight T1 in KO-ish contexts; not a free GenG 2–0 script.**

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| Season standing | ~even / GenG | 14–4 vs 14–5 |
| Recent H2H | **T1** slight | MSI path + May + KeSPA |
| Talent residual | GenG | Market 63% series |
| MAP −1.5 GenG | against | Need 43%+ sweep; model ~34–38% |
| T1 +1.5 short | avoid | Need 69%+; only ~62–64% fair |
| O2.5 | thin | Competitive → ~0.49–0.50 vs need 0.51 |
| Desk LoL short-fav | reject GenG ML | post-Weibo process_miss |

**p_model base:**

| Selection | p_model | EV |
|-----------|---------|-----|
| GenG −1.5 @2.35 | 0.34 | **−0.201** |
| T1 +1.5 @1.47 | 0.64 | **−0.059** |
| O2.5 @2.00 | 0.49 | **−0.020** |
| GenG ML @1.45 | 0.58 | **−0.159** |
| T1 ML @2.45 | 0.40 | **−0.020** |

**reject all · stake 0**

### Notes token (rejected)

```text
p_model=0.40; EV=-0.020; grade=C; cat=LoLML; reject=true; reason=T1_ML_near_fair_no_MAP_edge_short_+1.5_blocked; explore=zero; sources=https://www.strafe.com/match/gen-g-vs-t1-round-1-lck-2026-6479bd/|https://egamersworld.com/lol/history/geng-vs-t1-WZDNc0qq-|https://lol.fandom.com/wiki/LCK/2026_Season/Rounds_3-4|https://tips.gg/matches/league-of-legends/31-07-2026/gen-g-vs-t1/09-00/|https://www.sofascore.com/esports/match/t1-geng/IFVcsqMVc
```

---

## Candidate 2 — Bilibili Gaming vs Team WE | LPL Split 3 Group Ascend

| Field | Value |
|-------|--------|
| match | Bilibili Gaming - Team WE |
| KO | **2026-07-31 11:00** Europe/Oslo (09:00 UTC) |
| competition | LPL - TJ Sports · **Split 3 Group Ascend** · **Bo3** |
| idfoevent | `8525238.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Bilibili Gaming | **1.27** |
| Vinner | Team WE | 3.15 |
| Kart handikap 2-veis −1.5 | Bilibili Gaming −1.5 | **2.00** |
| Kart handikap 2-veis −1.5 | Team WE +1.5 | **1.67** |
| Totalt antall kart 2.5 | Over 2.5 | 2.10 |
| Totalt antall kart 2.5 | Under 2.5 | **1.60** |
| Korrekt resultat (Kart) | 2-0 | **1.92** |
| Korrekt resultat (Kart) | 2-1 | 2.95 |
| Korrekt resultat (Kart) | 1-2 | 5.70 |
| Korrekt resultat (Kart) | 0-2 | 6.30 |

### De-vig / market fair

**ML:** 1/1.27 + 1/3.15 ≈ 1.105 → fair BLG **~0.713** · WE **~0.287**  
**MAP_HC:** 1/2.00 + 1/1.67 ≈ 1.099 → fair −1.5 **~0.455** · +1.5 **~0.545**  
**Totals:** 1/2.10 + 1/1.60 ≈ 1.101 → fair O **~0.432** · U **~0.568**  

**CS normalize (sum≈1.194):** 2-0 **0.436** · 2-1 0.284 · 1-2 0.147 · 0-2 0.133  
→ P(BLG −1.5)≈**0.436** · P(WE +1.5)≈**0.564** · P(U2.5)≈**0.569**

### League / form

- **LPL Split 3 Group Ascend** early: **BLG** started **4–0** series / **8–4** maps (Liquipedia snapshots) · form **8/10** · last-5 **~4W**  
- **WE** mid/lower Ascend band · form **6/10** · last-5 **~3W** · weaker Split 2 RS but **playoff run**  
- Rosters (research tags): BLG Bin/Xun/Knight/Viper/ON core; WE Cube/Monki/Karis/About/Yaoyao  

### H2H

| Date | Event | Score |
|------|-------|-------|
| 13 Jun 2026 | LPL Split 2 PO LB Final | **BLG 3–2** WE |
| 30 May 2026 | LPL Split 2 PO UB QF | **WE 3–1** BLG |
| 29 Apr 2026 | Split 2 RS | **BLG 2–0** WE |
| 09 Apr 2026 | Split 2 RS | **BLG 2–0** WE |
| 31 Mar 2026 | EWC CN Qual | **BLG 2–0** WE |

All-time sample Strafe: **BLG 21 – WE 10**. **WE can take series/maps in Bo5** (May 3–1); Bo3 still favours BLG quality.

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| Split 3 form | **BLG** | 4–0 Ascend start |
| H2H | **BLG** | 21–10; last 3–2 |
| WE upset capacity | WE maps | May PO 3–1 |
| BLG −1.5 @2.00 | against | Need ≥51% sweep; model ~42–46% |
| WE +1.5 @1.67 | **avoid short dog** | Need ≥61%; fair ~55% |
| BLG ML @1.27 | reject | Need ≥80%; honest ~72–76% |

**Map model (p_map BLG ≈ 0.65):** P(2–0)≈0.42 · series≈0.72 · O2.5≈0.46 → no MAP edge past explore bar.

**reject all · stake 0**

### Notes token (rejected)

```text
p_model=0.44; EV=-0.120; grade=C; cat=MAP_HC; reject=true; reason=BLG_sweep_under_0.51_WE_+1.5_short_dog_ML_too_short; explore=zero; sources=https://www.strafe.com/match/team-we-vs-bilibili-gaming-round-1-lpl-split-3-2026-241ec5/|https://liquipedia.net/leagueoflegends/LPL/2026/Split_3|https://lol.fandom.com/wiki/LPL/2026_Season/Split_3|https://polymarket.com/esports/league-of-legends/lpl/lol-we-blg-2026-07-31
```

---

## Candidate 3 — Brion vs DRX | LCK Rounds 3–4 Rise Group ⭐

| Field | Value |
|-------|--------|
| match | Brion - DRX |
| KO | **2026-07-31 12:00** Europe/Oslo (10:00 UTC) |
| competition | LCK - Riot LoL · **Rounds 3–4 Rise Group** · **Bo3** |
| idfoevent | `8494432.1` |
| live | false |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Brion | **1.57** |
| Vinner | **DRX** | **2.15** |
| Kart handikap 2-veis −1.5 | Brion −1.5 | 2.65 |
| Kart handikap 2-veis −1.5 | DRX +1.5 | **1.40** |
| Totalt antall kart 2.5 | Over 2.5 | 1.95 |
| Totalt antall kart 2.5 | Under 2.5 | 1.70 |
| Korrekt resultat (Kart) | 2-0 | 2.60 |
| Korrekt resultat (Kart) | 2-1 | 3.25 |
| Korrekt resultat (Kart) | 1-2 | 4.10 |
| Korrekt resultat (Kart) | 0-2 | 3.95 |

### De-vig / market fair (NT)

**ML:** 1/1.57 + 1/2.15 ≈ 1.102 → fair Brion **~0.578** · DRX **~0.422**  
**MAP_HC:** 1/2.65 + 1/1.40 ≈ 1.091 → fair −1.5 **~0.346** · +1.5 **~0.654**  
**Totals:** 1/1.95 + 1/1.70 ≈ 1.101 → fair O **~0.466** · U **~0.534**  

**CS normalize (sum≈1.190):** 2-0 **0.323** · 2-1 0.259 · 1-2 0.205 · 0-2 0.213  
→ P(Brion −1.5)≈**0.323** · P(DRX +1.5)≈**0.677** · P(O2.5)≈**0.464**

### Open vs NT (critical)

| Source | Brion ML | DRX ML | Note |
|--------|----------|--------|------|
| **NT** | **1.57** | **2.15** | Brion clear fav |
| egamersworld snapshot | **1.99** | **1.71** | **DRX slight fav** |
| Strafe public vote | 33% | **67%** | public DRX |

→ **NT prices DRX longer than open-style / public** — soft dog ML candidate.

### League / form (Rise Group)

Cumulative R3–4 / season carry (Leaguepedia-style):

| Team | Series | Maps | Str |
|------|--------|------|-----|
| BNK FEARX | 7–12 | 16–25 | 1W |
| **HANJIN BRION** | **6–12 (33%)** | **16–24 (40%)** | **5L** |
| Nongshim | 6–13 | 15–28 | 1W |
| **Kiwoom DRX** | **5–14 (26%)** | **16–30 (35%)** | **3L** |
| DN SOOPers | 1–18 | 3–36 | 18L |

- **Brion** slightly better season W–L / map% but **5L series streak** into window  
- **DRX** worse record, **3L**, but owns matchup history  
- Strafe form: BRO **3/10** (last-5 **3W** per text) · DRX **4/10** (last-5 **2W**)  
- egamers last matches: both choppy KeSPA / early R3–4 (DRX 0–2 NS; BRO mixed Bo1 wins then SOOPers L)

### H2H

All-time Strafe/egamers: **BRO 7 – DRX 22**

| Date | Event | Score |
|------|-------|-------|
| 20 Jul 2026 | KeSPA Cup | **DRX 1–0** BRO |
| May 2026 | LCK R1–2 | **DRX 2–1** BRO |
| Apr 2026 | LCK R1–2 | **BRO 2–1** DRX |
| Feb 2026 | LCK Cup Play-In | **DRX 2–1** BRO |
| Jan 2026 | LCK Cup Group | **BRO 3–2** DRX |

**Recent 5 series: DRX 3 – BRO 2** (not pure stomp, but DRX lean + long-run dominance).

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| Season record | Brion slight | 6–12 vs 5–14 |
| Current streak | **DRX** relative | BRO **5L** standings tag |
| H2H | **DRX** | 22–7 all-time; 3–2 last five |
| Open books / public | **DRX** | ~1.71 fav vs NT 2.15 dog |
| NT juice | Brion | Soft **DRX ML** |
| DRX +1.5 @1.40 | thin | Need 0.729; model ~0.70–0.74 → base **&lt; bar** |
| O2.5 @1.95 | thin | Equal maps → ~0.50; need 0.523 |

**Map model (true ≈ coin-flip / mild DRX):**  
p_map_DRX = 0.50 → P(DRX series)=0.50 · P(DRX +1.5)=0.75 · P(O2.5)=0.50  
p_map_DRX = 0.52 → series≈0.54 · +1.5≈0.77 · O≈0.50  

Use **conservative** series p for place:

| Selection | p_model | EV @ NT | Decision |
|-----------|---------|---------|----------|
| **Vinner: DRX @2.15** | **0.50** (range 0.47–0.54) | **+0.075** | **PLACE** |
| DRX +1.5 @1.40 | 0.72 | +0.008 | reject (short dog; &lt;0.02) |
| optimistic +1.5 | 0.74 | +0.036 | not base |
| O2.5 @1.95 | 0.50 | −0.025 | reject |
| Brion ML @1.57 | 0.48 | −0.246 | reject |
| Brion −1.5 @2.65 | 0.28 | −0.258 | reject |

**Thesis:** NT treats Brion as ~58% side; open + H2H + BRO 5L support **~50% DRX** (or higher). EV clears explore bar cleanly on **series ML**, not on short map HC.

### PLACE — Vinner: DRX

| Field | Value |
|-------|--------|
| selection | **Vinner: DRX** |
| odds | **2.15** |
| cat | **LoLML** |
| p_model | **0.50** (cons 0.47 / opt 0.54) |
| EV | **+0.075** (cons +0.010 / opt +0.161) |
| grade | **B** |
| reject | **false** |
| stake_suggest | **10 NOK** (phase 1A min; research-seat does not log) |

**Implied:** 1/2.15 ≈ 46.5% · model 50% → ~3.5 pp edge after soft-line read.

### Notes token (placeable — mutator may append)

```text
p_model=0.50; EV=0.075; grade=B; cat=LoLML; reject=false; reason=soft_NT_DRX_ML_vs_open_fav_H2H_22-7_BRO_5L_streak; explore=thin; sources=https://www.strafe.com/match/hanjin-brion-vs-drx-round-1-lck-2026-8df569/|https://egamersworld.com/lol/history/brion-esports-vs-drx-w906oLpVQi|https://lol.fandom.com/wiki/LCK/2026_Season/Rounds_3-4|https://lol.fandom.com/wiki/LCK/2026_Season|https://www.sofascore.com/esports/match/hanjin-brion-kiwoom-drx/rFVcspcZc
```

**sources=**  
`https://www.strafe.com/match/hanjin-brion-vs-drx-round-1-lck-2026-8df569/|https://egamersworld.com/lol/history/brion-esports-vs-drx-w906oLpVQi|https://lol.fandom.com/wiki/LCK/2026_Season/Rounds_3-4|https://lol.fandom.com/wiki/LCK/2026_Season|https://www.sofascore.com/esports/match/hanjin-brion-kiwoom-drx/rFVcspcZc`

---

## Portfolio output (research-seat contract)

| # | match | selection | odds | stake | p_model | EV | grade | cat | decision |
|---|-------|-----------|------|-------|---------|-----|-------|-----|----------|
| 1 | Gen.g Esports - T1 | (all markets) | — | 0 | — | &lt;0.02 | — | MAP/ML | **REJECT** |
| 2 | Bilibili Gaming - Team WE | (all markets) | — | 0 | — | &lt;0.02 | — | MAP/ML | **REJECT** |
| 3a–e | Brion - DRX | MAP_HC / MAP_TOT / Brion ML | — | 0 | — | ≤0.008 | C | MAP/ML | **REJECT** |
| **3f** | **Brion - DRX** | **Vinner: DRX** | **2.15** | **10*** | **0.50** | **+7.5%** | **B** | **LoLML** | **PLACE** |

### Placeable seats (max 2)

| rank | match | selection | odds | p_model | EV | cat |
|------|-------|-----------|------|---------|-----|-----|
| 1 | Brion - DRX | Vinner: DRX | 2.15 | 0.50 | +0.075 | LoLML |

```text
PLACEABLE_COUNT=1
PLACE_LIST:
1) Brion - DRX | Vinner: DRX | 2.15 | p=0.50 | EV=+0.075 | cat=LoLML | KO=2026-07-31 12:00 | idfoevent=8494432.1
```

### MAP explore one-liner

**MAP n=0 remain unfilled** — best MAP candidates were DRX +1.5 @1.40 (EV base +0.008, short-dog filter) and O2.5 @1.95 (EV −0.025). Soft-line edge expressed via **LoLML DRX** instead of forcing MAP juice.

### Why not 2nd placeable

- GenG–T1 too efficient after de-vig; T1 ML base EV −0.020  
- BLG chalk / WE short +1.5 blocked  
- Correlated DRX +1.5 with DRX ML would double Rise exposure without independent edge past bar  

---

## Seat footer

| field | value |
|-------|--------|
| file | `outbox/research_seat_lol_0945_2026-07-31.md` |
| collection | `collection_20260731_092916` |
| role | research-seat read-only |
| ledger | **no mutations** |
| PLACEABLE_COUNT | **1** |
| explore MAP | fail (thin/zero EV) |
| explore seat | pass via LoLML soft line |
