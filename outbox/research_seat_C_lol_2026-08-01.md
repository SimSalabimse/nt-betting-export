# Research seat C — LoL (LPL Split 3 + LCK R3–4) — 2026-08-01

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Odds SSOT:** `data/odds/collections/collection_20260801_034633.json`  
**Board day:** 2026-08-01 · collected_at `2026-08-01T01:46:33Z`  
**Rules:** EV = p_model × odds − 1 · max **2** placeable · **EV > 0** required · **NO dog+HC autopilot** — evaluate fav ML and map totals honestly alongside +1.5 dogs · prefer **map totals / fair ML** over short +1.5 dogs · exact NT selection strings  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger / bankroll edits  

**Placeable count this seat: 2 / 2**

**Structure tags used:** `MAP_TOT` · `LoLML`  
**Desk learning applied:** post-Weibo short LoL fav caution; n(MAP) explore bias toward honest totals/HC only when form + series script support; block short +1.5 dogs (~1.40–1.55) without clear soft line.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake* | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|--------|---------|-----|-------|-----|----------|--------|--------------|
| 1a | Anyones Legend - ThunderTalk Gaming | Anyones Legend | 1.15 | 0 | 0.84 | −0.034 | D | LoLML | ML_SHORT | **true** | Short chalk; need ≥0.887 for EV0.02 |
| 1b | Anyones Legend - ThunderTalk Gaming | Anyones Legend -1.5 | 1.67 | 0 | 0.54 | −0.098 | C | MAP_HC | FAV_HC | **true** | Fair sweep ~0.52–0.56; TT force-maps script |
| 1c | Anyones Legend - ThunderTalk Gaming | ThunderTalk Gaming +1.5 | 2.00 | 0 | 0.46 | −0.080 | C | MAP_HC | DOG_HC | **true** | Evaluated honestly; base p_cover <0.51 at p_map~0.74 |
| 1d | Anyones Legend - ThunderTalk Gaming | Under 2.5 | 1.47 | 0 | 0.58 | −0.147 | C | MAP_TOT | U_SHORT | **true** | Need ≥0.694; model ~0.55–0.60 |
| 1e | Anyones Legend - ThunderTalk Gaming | Over 2.5 | 2.40 | 0 | 0.42 | +0.008 | C | MAP_TOT | O_LONG | **true** | Thin; only clears if p_map AL ≤0.68 |
| 2a | Nongshim Redforce - FEARX | **Nongshim Redforce** | **1.87** | **10** | **0.55** | **+0.029** | **B-** | **LoLML** | **FAIR_ML** | **false** | **Form 4/5 + recent H2H vs slight market FEARX lean** |
| 2b | Nongshim Redforce - FEARX | FEARX | 1.75 | 0 | 0.45 | −0.213 | C | LoLML | ML | **true** | Need ≥0.583; form not FEARX side |
| 2c | Nongshim Redforce - FEARX | FEARX -1.5 | 3.00 | 0 | 0.28 | −0.160 | C | MAP_HC | FAV_HC | **true** | Pickem; sweep rate too low |
| 2d | Nongshim Redforce - FEARX | Nongshim Redforce +1.5 | 1.30 | 0 | 0.75 | −0.025 | C | MAP_HC | DOG_HC_SHORT | **true** | Short +1.5 cover; need ≥0.785 |
| 2e | Nongshim Redforce - FEARX | Over 2.5 | 1.92 | 0 | 0.50 | −0.040 | C | MAP_TOT | O | **true** | Close map model → ~0.50; need ≥0.531 |
| 2f | Nongshim Redforce - FEARX | Under 2.5 | 1.72 | 0 | 0.50 | −0.140 | C | MAP_TOT | U | **true** | No domination script |
| 3a | LGD Gaming - TOP Esports | TOP Esports | 1.22 | 0 | 0.76 | −0.073 | D | LoLML | ML_SHORT | **true** | Short fav; need ≥0.836 |
| 3b | LGD Gaming - TOP Esports | TOP Esports -1.5 | 1.82 | 0 | 0.50 | −0.090 | C | MAP_HC | FAV_HC | **true** | Even HC; TOP maps 4–3 Split 3 not stomp; need ≥0.560 |
| 3c | LGD Gaming - TOP Esports | LGD Gaming +1.5 | 1.82 | 0 | 0.50 | −0.090 | C | MAP_HC | DOG_HC | **true** | No auto +1.5; H2H TES 3–0 LGD May; LGD 3L but price is fair not soft |
| 3d | LGD Gaming - TOP Esports | Under 2.5 | 1.52 | 0 | 0.56 | −0.149 | C | MAP_TOT | U_SHORT | **true** | Need ≥0.671 |
| 3e | LGD Gaming - TOP Esports | Over 2.5 | 2.25 | 0 | 0.44 | −0.010 | C | MAP_TOT | O | **true** | Near fair; no edge |
| 4a | Gen.g Esports - Dplus | Gen.g Esports | 1.47 | 0 | 0.60 | −0.118 | C | LoLML | ML | **true** | Open ~1.28 soft NT look; H2H EWC DK 2–1 GenG + recent T1 0–2 kills 70% model |
| 4b | Gen.g Esports - Dplus | Dplus | 2.40 | 0 | 0.40 | −0.040 | C | LoLML | ML | **true** | Mild dog lean vs open; base fails EV0.02 |
| 4c | Gen.g Esports - Dplus | Gen.g Esports -1.5 | 2.40 | 0 | 0.34 | −0.184 | C | MAP_HC | FAV_HC | **true** | Competitive series script |
| 4d | Gen.g Esports - Dplus | Dplus +1.5 | 1.47 | 0 | 0.66 | −0.030 | C | MAP_HC | DOG_HC_SHORT | **true** | Short +1.5 dog blocked; need ≥0.694 |
| 4e | Gen.g Esports - Dplus | Over 2.5 | 2.00 | 0 | 0.50 | +0.000 | C | MAP_TOT | O | **true** | Equal-ish maps → ~0.50; need ≥0.510 |
| 4f | Gen.g Esports - Dplus | Under 2.5 | 1.67 | 0 | 0.50 | −0.165 | C | MAP_TOT | U | **true** | Need ≥0.611 |
| **5a** | **Bilibili Gaming - JD Gaming** | **Over 2.5** | **2.15** | **10** | **0.56** | **+0.204** | **B** | **MAP_TOT** | **O_SOFT** | **false** | **BLG Split 3: 4/5 series to map 3 (10–4 maps); JDG also 2–1/1–2; market fair O~0.42** |
| 5b | Bilibili Gaming - JD Gaming | Under 2.5 | 1.57 | 0 | 0.44 | −0.309 | C | MAP_TOT | U_SHORT | **true** | Against BLG non-sweep script |
| 5c | Bilibili Gaming - JD Gaming | Bilibili Gaming -1.5 | 1.95 | 0 | 0.38 | −0.259 | C | MAP_HC | FAV_HC | **true** | BLG not sweeping; need ≥0.523 |
| 5d | Bilibili Gaming - JD Gaming | JD Gaming +1.5 | 1.70 | 0 | 0.62 | +0.054 | B- | MAP_HC | DOG_HC | **true** | Honest +EV but **prefer MAP_TOT** same thesis; short-ish dog juice |
| 5e | Bilibili Gaming - JD Gaming | Bilibili Gaming | 1.27 | 0 | 0.72 | −0.086 | D | LoLML | ML_SHORT | **true** | Short LoL fav; need ≥0.803 |
| 5f | Bilibili Gaming - JD Gaming | JD Gaming | 3.20 | 0 | 0.28 | −0.104 | C | LoLML | ML | **true** | No series dog edge at price |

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
| AL ML | 1.15 | 0.870 | **0.887** |
| AL −1.5 | 1.67 | 0.599 | **0.611** |
| TT +1.5 | 2.00 | 0.500 | **0.510** |
| AL–TT U2.5 | 1.47 | 0.680 | **0.694** |
| AL–TT O2.5 | 2.40 | 0.417 | **0.425** |
| **NSR ML** | **1.87** | **0.535** | **0.545** |
| FEARX ML | 1.75 | 0.571 | **0.583** |
| NSR–FEARX O2.5 | 1.92 | 0.521 | **0.531** |
| TOP ML | 1.22 | 0.820 | **0.836** |
| TOP −1.5 / LGD +1.5 | 1.82 | 0.549 | **0.560** |
| GenG ML | 1.47 | 0.680 | **0.694** |
| Dplus +1.5 | 1.47 | 0.680 | **0.694** |
| GenG–DK O2.5 | 2.00 | 0.500 | **0.510** |
| BLG ML | 1.27 | 0.787 | **0.803** |
| BLG −1.5 | 1.95 | 0.513 | **0.523** |
| JDG +1.5 | 1.70 | 0.588 | **0.600** |
| **BLG–JDG O2.5** | **2.15** | **0.465** | **0.474** |
| BLG–JDG U2.5 | 1.57 | 0.637 | **0.650** |

---

## Placeable A — Bilibili Gaming vs JD Gaming | **Over 2.5**

| Field | Value |
|-------|--------|
| match | Bilibili Gaming - JD Gaming |
| selection | **Over 2.5** |
| market (NT) | Totalt antall kart 2.5 |
| odds | **2.15** |
| KO | **2026-08-01 13:00** Europe/Oslo (11:00 UTC) |
| competition | LPL - TJ Sports · **Split 3 Group Ascend** · **Bo3** |
| idfoevent | `8525243.1` |
| live | false |
| cat | MAP_TOT |
| structure | O_SOFT |
| stake | **10** NOK (suggest) |
| p_model | **0.56** (base; range 0.52–0.62) |
| EV | **+0.204** base · opt 0.62 → **+0.333** · cons 0.52 → **+0.118** |
| grade | **B** |
| **reject** | **false** |

### NT board (collection_20260801_034633)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Bilibili Gaming | 1.27 |
| Vinner | JD Gaming | 3.20 |
| Kart handikap 2-veis −1.5 | Bilibili Gaming −1.5 | 1.95 |
| Kart handikap 2-veis −1.5 | JD Gaming +1.5 | 1.70 |
| Totalt antall kart 2.5 | **Over 2.5** | **2.15** |
| Totalt antall kart 2.5 | Under 2.5 | 1.57 |
| Korrekt resultat (Kart) | 2-0 | 1.90 |
| Korrekt resultat (Kart) | 2-1 | 2.95 |
| Korrekt resultat (Kart) | 1-2 | 5.80 |
| Korrekt resultat (Kart) | 0-2 | 6.40 |

### De-vig / market fair

**ML overround:** 1/1.27 + 1/3.20 ≈ 0.787 + 0.312 = **1.099**  
→ fair P(BLG) ≈ **0.716** · P(JDG) ≈ **0.284**

**MAP_HC:** 1/1.95 + 1/1.70 ≈ 0.513 + 0.588 = **1.101**  
→ fair P(BLG −1.5) ≈ **0.466** · P(JDG +1.5) ≈ **0.534**

**Totals:** 1/2.15 + 1/1.57 ≈ 0.465 + 0.637 = **1.102**  
→ fair P(O2.5) ≈ **0.422** · P(U2.5) ≈ **0.578**

**CS normalize (sum ≈ 1.193):**

| Score | Norm p |
|-------|--------|
| BLG 2-0 | **0.441** |
| BLG 2-1 | 0.284 |
| JDG 2-1 | 0.144 |
| JDG 2-0 | 0.131 |

→ CS-implied P(O2.5) ≈ **0.428** · P(BLG −1.5) ≈ **0.441**

**Market prices a sweep-heavy script. Split 3 form does not.**

### League / form (match-level)

**LPL Split 3 Group Ascend (Leaguepedia snapshot ~31 Jul):**

| Team | Series | Maps | Str |
|------|--------|------|-----|
| **BLG** | **5–0** | **10–4** | 5W |
| JDG | 1–2 | 4–5 | 1W |

**Maps 10–4 in 5 series ⇒ four series went 2–1 and one 2–0** (exactly 8+2 wins / 4 losses). BLG is **winning without sweeping**.

**BLG recent (Split 3 + context):**

| Date | Opp | Result | Maps |
|------|-----|--------|------|
| 31 Jul | Team WE | **W** | 2–0 (prior seat / live board) |
| ~29–31 | LGD / peer | **W** | multi-map |
| 26 Jul | Anyone's Legend | **W** | **2–1** |
| 24–25 | ThunderTalk | **W** | **2–1** (TT forced map) |
| 23 Jul | EDG path | **W** | often 2–1 this split |

Strafe form BLG **8/10**; community ~**71% BLG** series (close to de-vig).

**JDG recent:**

| Date | Opp | Result |
|------|-----|--------|
| 30 Jul | ThunderTalk | **W 2–1** |
| 24 Jul | Team WE | **L 1–2** |
| 23 Jul | Anyone's Legend | **L 1–2** |
| EWC mid-Jul | Gen.G | **L 0–2** |

Strafe form JDG **4/10**; last-5 series often **full Bo3**. FreeTips: meta lag (bot mages / scaling) but **early-game signs vs TT**.

### H2H (2026 sample)

| Date | Event | Score |
|------|-------|-------|
| 6 Jun 2026 | Split 2 PO | **BLG 3–1** JDG |
| 8 May 2026 | Split 2 | **BLG 2–0** JDG |
| 13 Apr 2026 | EWC CN | **JDG 2–1** BLG |
| 5 Apr 2026 | Split 2 | **BLG 3–0** / multi |
| Split 1 GF | **BLG 3–1** / UB **BLG 3–2** |

Recent season lean **BLG series**, but **many multi-map** series (3–1, 3–2, 2–1). Not a free 2–0 machine vs JDG identity.

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| Series strength | BLG | 5–0 vs 1–2 |
| **Map length script** | **O2.5** | BLG 4/5 series to 3 maps |
| Market totals | U / low O | fair O ~0.42 |
| JDG form | O slight | own series often 2–1 |
| BLG −1.5 | against | need ~52% sweep; sample ~20% |
| JDG +1.5 @1.70 | mild +EV | same anti-sweep thesis; **prefer O @2.15** (better price / not dog HC) |
| Short BLG ML | reject | desk LoL fav process_miss |

**p_model O2.5 base 0.56:**  
- BLG Split 3 O-rate sample 0.80 haircut for small-n + JDG can collapse  
- Series quality still high enough that pure 2–0 rate ~0.35–0.40 either way  
- \(0.56 \times 2.15 - 1 = +0.204\)

**Why not JDG +1.5:** same thesis, base p≈0.62 → EV≈+0.054 at 1.70, but seat rule prefers **map totals over dog+HC** when both clear EV; avoid stacking correlated seats.

### Notes token (placeable)

```text
p_model=0.56; EV=+0.204; grade=B; cat=MAP_TOT; structure=O_SOFT; reject=false; reason=BLG_split3_4of5_to_map3_market_fair_O_0.42; sources=https://lol.fandom.com/wiki/LPL/2026_Season/Split_3|https://www.strafe.com/match/jd-gaming-vs-bilibili-gaming-round-1-lpl-split-3-2026-96004e/|https://www.freetips.com/esports/jd-gaming-vs-bilibili-gaming-tips-20260731-0017/|https://polymarket.com/esports/league-of-legends/lpl
```

**sources=**  
`https://lol.fandom.com/wiki/LPL/2026_Season/Split_3|https://www.strafe.com/match/jd-gaming-vs-bilibili-gaming-round-1-lpl-split-3-2026-96004e/|https://www.freetips.com/esports/jd-gaming-vs-bilibili-gaming-tips-20260731-0017/|https://lolesports.com/en-GB/tournament/114162735077666074/overview`

---

## Placeable B — Nongshim Redforce vs FEARX | **Vinner: Nongshim Redforce**

| Field | Value |
|-------|--------|
| match | Nongshim Redforce - FEARX |
| selection | **Nongshim Redforce** |
| market (NT) | Vinner |
| odds | **1.87** |
| KO | **2026-08-01 10:00** Europe/Oslo (08:00 UTC) |
| competition | LCK - Riot LoL · **Rounds 3–4 / Rise-side Bo3** (board: LCK - Riot LoL) |
| idfoevent | `8494440.1` |
| live | false |
| cat | LoLML |
| structure | FAIR_ML |
| stake | **10** NOK (suggest) |
| p_model | **0.55** (base; range 0.50–0.58) |
| EV | **+0.029** base · opt 0.58 → **+0.085** · cons 0.50 → **−0.065** |
| grade | **B-** |
| **reject** | **false** |

### NT board

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | **Nongshim Redforce** | **1.87** |
| Vinner | FEARX | 1.75 |
| Kart handikap 2-veis 1.5 | Nongshim Redforce +1.5 | 1.30 |
| Kart handikap 2-veis 1.5 | FEARX −1.5 | 3.00 |
| Totalt antall kart 2.5 | Over 2.5 | 1.92 |
| Totalt antall kart 2.5 | Under 2.5 | 1.72 |
| Korrekt resultat (Kart) | 2-0 | 3.30 |
| Korrekt resultat (Kart) | 2-1 | 3.65 |
| Korrekt resultat (Kart) | 1-2 | 3.50 |
| Korrekt resultat (Kart) | 0-2 | 3.05 |

### De-vig / market fair

**ML overround:** 1/1.87 + 1/1.75 ≈ 0.535 + 0.571 = **1.106**  
→ fair P(NSR) ≈ **0.484** · P(FEARX) ≈ **0.516**

**CS normalize (sum ≈ 1.23):** slight lean **FEARX 0–2** (0-2 @3.05 shorter than 2-0 @3.30).

**Community (Strafe):** FEARX ~**65%** votes — **harder FEARX than NT de-vig**.  
**Form disagrees with community/rank gap.**

### League / form

**Strafe match page (01 Aug Bo3):**

| | NSR | FEARX (BNK) |
|--|-----|-------------|
| Rank | #62 | #41 |
| Form score | **6/10** | **4/10** |
| Last-5 wins | **4/5** | **3/5** |
| Last series H2H | **NSR 1–0** (KeSPA 20 Jul) | |

Recent H2H 2026 (series):

| Date | Event | Score |
|------|-------|-------|
| 20 Jul | KeSPA Cup | **NSR 1–0** FEARX |
| 19 May | EWC KR | **NSR 2–1** FEARX |
| 16 May | LCK R1–2 | **FEARX 2–0** NSR |
| 15 Apr | LCK R1–2 | **NSR 2–0** FEARX |
| 15 Jan | LCK Cup | **FEARX 2–0** NSR |

**All-time sample ~7–8 NSR** — true pickem / slight FEARX historical lean, **not a FEARX free roll**.

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| NT de-vig | FEARX slight | 48.4 / 51.6 |
| Community / rank | FEARX | #41 vs #62 · 65% votes |
| **Recent form** | **NSR** | 4/5 vs 3/5 · form 6 vs 4 |
| **Recent H2H** | **NSR** | KeSPA W + EWC 2–1 |
| Map totals | none | O/U near 50/50 |
| FEARX −1.5 @3.0 | no | pickem sweeps rare |
| NSR +1.5 @1.30 | blocked | short +1.5 dog/cover juice |

**Thesis:** fair/soft **NSR ML** vs market + public FEARX lean while **form + last two H2H** support NSR ≥ coin-flip. Base **p=0.55** clears EV0 and ~EV0.02 bar.

\(0.55 \times 1.87 - 1 = +0.0285\)

**Not a map-total seat:** O2.5 @1.92 needs ≥0.531; independent map model at p≈0.52 → P(O)≈0.50.

### Notes token (placeable)

```text
p_model=0.55; EV=+0.029; grade=B-; cat=LoLML; structure=FAIR_ML; reject=false; reason=form_4of5_and_H2H_vs_public_FEARX_lean; sources=https://www.strafe.com/match/nongshim-red-force-vs-bnk-fearx-round-1-lck-2026-d73055/|https://www.strafe.com/match/bnk-fearx-vs-nongshim-red-force-round-1-lck-2026-acb77e/
```

**sources=**  
`https://www.strafe.com/match/nongshim-red-force-vs-bnk-fearx-round-1-lck-2026-d73055/|https://www.strafe.com/match/bnk-fearx-vs-nongshim-red-force-round-1-lck-2026-acb77e/`

---

## Rejected deep dives (condensed)

### 1) Anyones Legend vs ThunderTalk Gaming — id `8525241.1` · KO 09:00 Oslo

| Market | Odds |
|--------|------|
| AL / TT | 1.15 / 4.30 |
| AL −1.5 / TT +1.5 | 1.67 / 2.00 |
| O2.5 / U2.5 | 2.40 / 1.47 |
| CS 2-0 / 2-1 / 1-2 / 0-2 | 1.60 / 3.00 / 8.20 / 9.40 |

**Standings:** AL **4–1** (9–3 maps, 2W) · TT **1–3** (5–6, 1L) — Leaguepedia Split 3.  
**Form:** AL last-5 **4W** (2–0 EDG, 2–0 TES, 1–2 BLG, 2–0 LGD, 2–1 JDG) · TT **forced maps** vs BLG, TES, JDG (three 1–2s) + 2–0 EDG.  
**H2H:** historical AL lean (Strafe 7–3; last 2025 2–0s) · first 2026 meeting.  
**De-vig ML:** fair AL ≈ **0.85**. Map-consistent p_map≈0.74–0.76 → P(AL 2–0)≈0.55–0.58.

| Selection | p_model | EV |
|-----------|---------|-----|
| AL ML @1.15 | 0.84 | **−0.034** |
| AL −1.5 @1.67 | 0.54 | **−0.098** |
| TT +1.5 @2.00 | 0.46 | **−0.080** |
| U2.5 @1.47 | 0.58 | **−0.147** |
| O2.5 @2.40 | 0.42 | **+0.008** |

FreeTips public lean TT +1.5 @2.00 — **evaluated, not auto-taken**: needs p_map AL ≤~0.70 for EV≥0.02; AL just **2–0 TES** while TT lost 1–2 TES → keep AL map edge.  
**reject all · sources=** `https://www.strafe.com/match/anyone-s-legend-vs-thundertalk-gaming-round-1-lpl-split-3-2026-d5c34f/|https://lol.fandom.com/wiki/LPL/2026_Season/Split_3|https://www.freetips.com/esports/anyones-legend-vs-thundertalk-gaming-tips-20260731-0016/`

---

### 3) LGD Gaming vs TOP Esports — id `8525242.1` · KO 11:00 Oslo

| Market | Odds |
|--------|------|
| LGD / TOP | 3.65 / 1.22 |
| LGD +1.5 / TOP −1.5 | **1.82 / 1.82** |
| O / U 2.5 | 2.25 / 1.52 |
| CS 0–2 (TOP sweep) | 1.75 |

**Standings:** TOP **2–1** (4–3) · LGD **1–3** (3–6, **3L**).  
**H2H:** TES **12–3** LGD · last **TES 3–0** (29 May Split 2 PO).  
**Form:** LGD 1/5 · TOP 2/5 (recent **0–2 AL**).  
**De-vig ML:** fair TOP ≈ **0.75**. HC even-money → market ~50% TOP sweep; CS norm P(TOP 2–0)≈**0.48**.

| Selection | p_model | EV |
|-----------|---------|-----|
| TOP ML @1.22 | 0.76 | **−0.073** |
| TOP −1.5 @1.82 | 0.50 | **−0.090** |
| LGD +1.5 @1.82 | 0.50 | **−0.090** |
| U2.5 @1.52 | 0.56 | **−0.149** |
| O2.5 @2.25 | 0.44 | **−0.010** |

**No dog+HC autopilot** on LGD +1.5: H2H stomp history real, but **TOP maps only 57% this split** and **lost 0–2 to AL** — even 1.82 is not soft enough for EV>0 at honest p_cover~0.48–0.52.  
**reject all · sources=** `https://www.strafe.com/match/lgd-gaming-vs-top-esports-round-1-lpl-split-3-2026-b554ef/|https://lol.fandom.com/wiki/LPL/2026_Season/Split_3|https://www.gosugamers.net/lol/tournaments/62995-lol-pro-league-lpl-2026-split-3/matches/657581-lgd-gaming-vs-top-esports`

---

### 4) Gen.g Esports vs Dplus — id `8494441.1` · KO 12:00 Oslo

| Market | Odds |
|--------|------|
| GenG / Dplus | 1.47 / 2.40 |
| GenG −1.5 / Dplus +1.5 | 2.40 / 1.47 |
| O / U 2.5 | 2.00 / 1.67 |

**Context:** LCK Rounds 3–4 Legend Group Bo3.  
**Open-style (egamers):** GenG ~**1.28** / DK ~**3.28** — NT GenG **longer** (soft look) but **not free money**.  
**Form:** GenG **0–2 T1** (31 Jul seat board path) · mixed KeSPA/EWC. Dplus **2–1 HLE** recently; EWC path strong then mixed LCK Bo1s.  
**H2H 2026:** **EWC PO Dplus 2–1 GenG** · LCK R1–2 split (GenG 2–1, DK 2–0) · all-time GenG heavy but **2026 live**.

| Selection | p_model | EV |
|-----------|---------|-----|
| GenG ML @1.47 | 0.60 | **−0.118** |
| Dplus ML @2.40 | 0.40 | **−0.040** |
| GenG −1.5 @2.40 | 0.34 | **−0.184** |
| Dplus +1.5 @1.47 | 0.66 | **−0.030** |
| O2.5 @2.00 | 0.50 | **0.000** |
| U2.5 @1.67 | 0.50 | **−0.165** |

Honest series p_GenG **~0.58–0.62** (not open’s ~0.72) after T1 loss + EWC reverse. **Short Dplus +1.5 blocked.** O2.5 fails EV0.02 by a hair.  
**reject all · sources=** `https://egamersworld.com/lol/history/geng-vs-damwon-gaming-cJki3kkE7|https://www.sofascore.com/esports/match/dplus-kia-geng/IFVcsBiJd|https://tips.gg/matches/league-of-legends/01-08-2026/gen-g-vs-dplus-kia/11-00/`

---

## Portfolio note (for mutator — not executed)

| # | Selection | Odds | p_model | EV | cat | structure | stake |
|---|-----------|------|---------|-----|-----|----------|-------|
| 1 | **Over 2.5** (BLG–JDG) | 2.15 | 0.56 | **+0.204** | MAP_TOT | O_SOFT | 10 |
| 2 | **Nongshim Redforce** (vs FEARX) | 1.87 | 0.55 | **+0.029** | LoLML | FAIR_ML | 10 |

- Diversification: **MAP_TOT + LoLML** · LPL + LCK · not correlated  
- Max 2 / seat cap hit  
- No short +1.5 dog seats  
- Blended EV (equal stake) ≈ **+0.116**  
- Min stake 10 NOK respected  

**EV/stake calculations complete. Ready for portfolio construction or user confirmation.**  
**Research-seat only — no ledger mutations.**
