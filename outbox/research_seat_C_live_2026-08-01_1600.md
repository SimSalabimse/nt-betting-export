# Research seat C — LIVE football only | 2026-08-01 ~16:00 Oslo

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Board:** `data/odds/collections/collection_20260801_153417.json`  
**Collected:** 2026-08-01T13:34:17Z · window prematch 16:00–19:00 + live FBL enrich  
**Mandate:** LIVE football **only if clear +EV**; else **reject live chaos**. EV = p×odds−1 > 0 · **match-specific** · **NO dog+HC autopilot** · prefer prematch if live is juice · **max 1 placeable live OR 0**  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / bankroll / ledger edits  

**Live web note:** Flashscore/Sofascore match pages largely JS-rendered (score widget not in HTML fetch). Live **score/minute inferred from NT market structure** (nth-goal markets, correct-score ladder, 1H HUB) + prematch seat A notes. URLs recorded as evidence attempts.

---

## Placeable count this seat: **0 / 1**

| Decision | Match | Exact NT selection | Odds | p_model | EV | cat | why |
|----------|-------|-------------------|------|---------|-----|-----|-----|
| **DROP** | Manchester United - Atletico Madrid | Atletico Madrid | **1.77** | 0.54 | **−0.044** | HUB | Post-goal leader juice; prematch already fair/short |
| **DROP** | Manchester United - Atletico Madrid | Under 2.5 | 2.20 | 0.42 | −0.076 | TOTAL | 1 already + friendly openness |
| **DROP** | Manchester United - Atletico Madrid | Ja *(BTTS)* | 1.27 | 0.72 | −0.086 | BTTS | Short juice; BE 0.787 |
| **DROP** | Häcken - Kalmar | Häcken | 2.10 | 0.44 | −0.076 | HUB | Live 1–1-class mid; no form edge over fair |
| **DROP** | Häcken - Kalmar | Kalmar | 3.55 | 0.28 | −0.006 | HUB | Thin/neg; not forced dog |
| **DROP** | GKS Piast Gliwice - Wisla Krakow | GKS Piast Gliwice | 1.45 | 0.62 | −0.101 | HUB | Short leader juice after multi-goal state |
| **DROP** | Varbergs BoIS - Falkenberg | Varbergs BoIS | 1.42 | 0.65 | −0.077 | HUB | Sub-1.6 short; 1–0 script juice |
| **DROP** | Sandvikens IF - GIF Sundsvall | Sandvikens IF | 1.03 | — | — | HUB | Locked short; no seat |
| **DROP** | MKS Arka Gdynia - ZKS Stal Rzeszow | MKS Arka Gdynia | 1.60 | 0.55 | −0.120 | HUB | Early 0–0 live; no form edge |
| **DROP** | Pogon Siedlce - Termalica | Termalica | 1.90 | 0.48 | −0.088 | HUB | Early Polish 1.liga; chaos |
| **DROP** | Spjelkavik / Madla / Ørn Horten | mid HUB 1.85–2.05 | mid | — | — | HUB | Norsk Tipping-ligaen live mids — form thin, high variance |
| **DROP** | dog+HC any live | e.g. MU +1 @1.90 | mid | — | — | HC | **autopilot veto** |

**Combined new risk if placed: 0 NOK**  
**Prefer prematch:** yes — live mids are fair/short; Eliteserien/OBOS/Real–Fio still on prematch board (out of this live seat).

---

## Live board scan (football, collection_20260801_153417)

| Match | Comp | KO (Oslo) | Board-inferred state | HUB (home/X/away) | Mid 1.6–2.2? |
|-------|------|-----------|----------------------|-------------------|--------------|
| MU - Atletico Madrid | Privatkamp | 15:00 | **1–0 Atleti** (2nd-goal mkt; 1H Atleti 1.18) | 3.95 / 3.30 / **1.77** | **Atleti 1.77** |
| Häcken - Kalmar | Allsvenskan | 15:00 | **~1–1** (3rd goal; CS 1-1/1-2/2-1) | **2.10** / 3.00 / 3.55 | **Häcken 2.10** |
| Piast - Wisla Krakow | Ekstraklasa | 14:45 | **3 goals** (4th-goal mkt; CS 2-1+) | **1.45** / 3.85 / 7.25 | no (short) |
| Varberg - Falkenberg | Superettan | 15:00 | **1–0 Varberg** (2nd goal; 1H Var 1.12) | **1.42** / 3.70 / 6.75 | no (short) |
| Sandviken - Sundsvall | Superettan | 15:00 | multi-goal home blowout | **1.03** / 8.75 / 26 | no |
| Kristianstad DFF - AIK DFF | Damallsvenskan | 15:00 | home lock | **1.08** / 7.00 / 17 | no |
| BP - Djurgården DFF | Damallsvenskan | 14:00 | home short | **1.20** / 3.90 / 22 | no |
| Arka Gdynia - Stal Rzeszow | 1. Liga PL | 15:30 | **0–0 early** (1st goal) | **1.60** / 3.65 / 4.55 | Arka 1.60 edge |
| Pogon Siedlce - Termalica | 1. Liga PL | 15:30 | 0–0 early | 3.35 / 3.45 / **1.90** | Termalica 1.90 |
| Byaasen - Spjelkavik | NT-ligaen | 15:00 | 1 goal state | 2.60 / 4.05 / **2.05** | Spjelk 2.05 |
| Våg - Madla | NT-ligaen | 15:00 | 0–0 | 3.05 / 3.75 / **1.90** | Madla 1.90 |
| Ørn Horten - Rælingen | NT-ligaen | 15:00 | 0–0 | **1.85** / 3.80 / 3.20 | Ørn 1.85 |
| TPS - Mariehamn | Veikkausliiga | 14:00 | home lock | **1.01** / … | no |
| Chinese Super League (2) | CSL | 13:35/14:00 | late / decided-ish | shorts | no |

---

## Candidate detail

### 1) Manchester United vs Atletico Madrid — **DROP all**

| Field | Value |
|-------|--------|
| match | Manchester United - Atletico Madrid |
| KO | 2026-08-01 **15:00** Europe/Oslo |
| competition | Internasjonal - Privatkamp |
| idfoevent | `8581993.1` |
| live (board) | **true** |

**Board-inferred live state (~collect 15:34 Oslo):**  
- Market **«Lag til å score 2. mål»** → **exactly 1 goal scored**  
- **1. omgang HUB:** MU **28.0** / X **4.7** / Atleti **1.18** → Atleti lead, still 1H-priced  
- HUB full: MU **3.95** / X **3.30** / **Atleti 1.77**  
- Prematch (seat A, same day): Atleti was **2.65**, model fair ~0.34–0.36, **DROP** (EV −0.046)

**Script:** Club friendly. Prematch had **no clear ML edge**. Live move 2.65 → **1.77** is standard **leader compression after away goal**, not soft price. BTTS **Ja @1.27** (BE **78.7%**) and O1.5 **@1.07** show market prices MU response + more goals heavily → large **draw / reverse** mass if Red Devils equalise.

#### 1a. Atletico Madrid @ 1.77

```
match: Manchester United - Atletico Madrid
selection: Atletico Madrid
odds: 1.77
stake: 0
p_model: 0.54
EV: -0.044
grade: C
cat: HUB
structure: live-fav
sources: https://www.flashscore.com/match/football/atl-madrid-jaarqpLQ/manchester-united-ppjDR086/|https://www.livescore.com/en/football/
reject: true
reason: 1-0 leader juice; BE 0.565; honest friendly hold ~0.50-0.58; prematch already no edge
why: Live chaos + short post-goal; prefer no seat
```

| Odds | BE p | p_model (base) | EV |
|------|------|----------------|-----|
| 1.77 | 0.565 | **0.54** (range 0.50–0.58) | 0.54×1.77−1 = **−0.044** |

Optimistic p=0.58 → EV **+0.027** still below clear live high-bar; not placeable. **DROP.**

#### 1b. Totals / BTTS — **DROP**

| Selection | Odds | BE | p_model | EV | reject |
|-----------|------|-----|---------|-----|--------|
| Under 2.5 | 2.20 | 0.455 | 0.42 | −0.076 | true — 1 goal already; friendly openness |
| Over 2.5 | 1.50 | 0.667 | 0.58 | −0.130 | true — short vs residual time variance |
| BTTS Ja | 1.27 | 0.787 | 0.72 | −0.086 | true — juice |
| MU +1 (HC 1:0) | 1.90 | 0.526 | — | — | true — **dog+HC autopilot veto** |

---

### 2) Häcken vs Kalmar — **DROP** (Swedish mid HUB 2.10)

| Field | Value |
|-------|--------|
| match | Häcken - Kalmar |
| KO | 2026-08-01 **15:00** |
| competition | Sverige - Allsvenskan |
| idfoevent | `8484954.1` |

**Board-inferred state:**  
- **«3. Mål»** live → **2 goals** already  
- Correct score ladder includes **1-1, 1-2, 2-1, 3-1…** → strongest fit **1–1**  
- HUB: Häcken **2.10** / X **3.00** / Kalmar **3.55** (true mid band)  
- O2.5 **@1.09** nearly dead (need only one more goal)  
- 1H HUB X **@1.42** → still balanced half script  

#### 2a. Häcken @ 2.10

```
match: Häcken - Kalmar
selection: Häcken
odds: 2.10
stake: 0
p_model: 0.44
EV: -0.076
grade: C
cat: HUB
structure: live-mid
sources: https://www.flashscore.com/football/sweden/allsvenskan/
reject: true
reason: From ~1-1 live, home win fair ~0.42-0.48; BE 0.476; no match-specific form edge over market
why: Mid price is fair, not soft; live chaos bar not cleared
```

| Odds | BE p | p_model | EV |
|------|------|---------|-----|
| 2.10 | 0.476 | **0.44** | **−0.076** |

Kalmar @3.55 at p=0.28 → EV ≈ **−0.006** (noise, not edge). **No dog+HC forced.** **DROP entire ticket.**

---

### 3) Polish live — **DROP**

#### 3a. Piast Gliwice - Wisla Krakow (Ekstraklasa)

- HUB Piast **1.45** (below mid band) after **4th-goal** market → multi-goal home lead script  
- BE 0.690; honest p from multi-goal lead ~0.60–0.68 still **EV ≤ 0** once draw/collapse mass priced  
- **DROP** (leader juice, not 1.6–2.2 mid with form)

```
match: GKS Piast Gliwice - Wisla Krakow
selection: GKS Piast Gliwice
odds: 1.45
stake: 0
p_model: 0.62
EV: -0.101
grade: C
cat: HUB
sources: https://www.sofascore.com/football/match/piast-gliwice-wisla-krakow/lmbstid|https://www.flashscore.com/match/football/piast-gliwice-ve2oT9ck/wisla-rob20Q2Q/
reject: true
reason: Short fav after 3 goals; no +EV
why: Live juice not mid edge
```

#### 3b. Arka Gdynia @1.60 / Termalica @1.90 (1. Liga, ~15:30 KO)

- **1. Mål** markets → **0–0 early** (~few minutes at collect)  
- Early live 0–0 without verified XI/form edge = **chaos**  
- Arka 1.60 BE 0.625 → need clear home edge not on board research  
- Termalica 1.90 away early = dog-ish mid without thesis  
- **DROP** both

---

### 4) Other Swedish shorts — **DROP**

| Match | Selection | Odds | Reason |
|-------|-----------|------|--------|
| Varberg - Falkenberg | Varbergs BoIS | 1.42 | 1–0 leader short; EV≈−0.08 at p=0.65 |
| Sandviken - Sundsvall | Sandvikens IF | 1.03 | locked; no seat |
| Damallsvenskan locks | home shorts | 1.08–1.20 | no mid edge |

---

### 5) Norwegian NT-ligaen mids (Spjelkavik 2.05 / Madla 1.90 / Ørn 1.85) — **DROP**

Mandate priority: **Polish/Swedish mids with form**. Lower-tier Norwegian live mids lack reliable match-specific form sources in this pass; early/1-goal states = high variance. Live high-bar → **no seat**.

---

## Why placeable = 0 (summary)

1. **MU–Atleti Atleti@1.77** is the headline live number and is **post-goal juice**, not soft — prematch already fair/short at 2.65.  
2. **Only clean Swedish mid** (Häcken @2.10) is **efficient ~1–1 pricing** without form/script edge → EV negative.  
3. **Polish Ekstraklasa** Piast is **sub-1.6 short** after multi-goal; 1. Liga mids are **early 0–0 chaos**.  
4. **No dog+HC autopilot** (MU +1 / Kalmar HC / etc. vetoed).  
5. **Prefer prematch:** Fredrikstad–Sandefjord, Start–Viking, Bryne–SIF, Real–Fiorentina still `is_live: false` on this collection — better research lanes for other seats.  
6. Live bar: **clear +EV only**. Nothing clears → **0 placeable**.

---

## EV / stake block (calculator)

All researched live lines:

| Bet | Odds | Est. Prob | EV | Stake | Category | Rationale |
|-----|------|-----------|-----|-------|----------|-----------|
| Atleti ML | 1.77 | 0.54 | **−0.044** | 0 | HUB | leader juice |
| Häcken ML | 2.10 | 0.44 | **−0.076** | 0 | HUB | fair mid |
| Piast ML | 1.45 | 0.62 | **−0.101** | 0 | HUB | short |
| Arka ML | 1.60 | 0.55 | **−0.120** | 0 | HUB | early chaos |
| Termalica ML | 1.90 | 0.48 | **−0.088** | 0 | HUB | early chaos |
| BTTS Ja MU | 1.27 | 0.72 | **−0.086** | 0 | BTTS | juice |

**EV/Stake calculations complete. Ready for portfolio construction or user confirmation.**  
**This seat portfolio: empty (0 placeable).**

---

## Seat handoff

| Field | Value |
|-------|--------|
| placeable_count | **0** |
| placeable rows | *(none)* |
| max_live | 1 |
| ledger mutations | **none** |
| next | other seats / prematch Stage 2; re-scan live only if new board with clear stale mid |

**Reject live chaos — no clear +EV on this board.**
