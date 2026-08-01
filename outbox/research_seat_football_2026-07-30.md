# Research seat — Football UEFA quals — 2026-07-30

**Role:** research-seat (read-only)  
**Phase:** 1A | min stake 10 NOK | stakes band 10–12  
**Bank:** Equity ~529 NOK | daily remaining risk 42 NOK  
**Rule:** EV = p_model × odds − 1; place bar ~EV > 0.04–0.05  
**Discipline:** Prefer DROP over thin/invented edge. Max 2–3 placeable seats from this set.  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log.csv edits.

---

## Summary table

| # | Match | Selection (exact) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|-------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Hradec Kralove vs Tromsø | Tromsø | 2.00 | 0 | 0.34 | −0.320 | C | HUB | **true** | Away chase after 0–1 home loss; models ~27–35% vs 50% implied |
| 2 | HB Torshavn vs Motherwell | Motherwell | 1.52 | 0 | 0.62 | −0.058 | C | HUB | **true** | Quality gap real but short price + 2–0 cushion invites professional draw risk |
| 3 | Derry City vs HNK Rijeka | HNK Rijeka | 1.67 | 10 | 0.63 | +0.052 | C | HUB | **false** | Form/quality gap (Rijeka hot, Derry cold) clears bar at honest p |
| 4 | FC Midtjylland vs Besiktas | FC Midtjylland | 1.92 | 0 | 0.50 | −0.040 | C | HUB | **true** | Fair-to-short; Besiktas lead 1–0; models ~46% |
| 5a | Gent vs LNZ Cherkasy | Gent | 1.55 | 0 | 0.54 | −0.163 | C | HUB | **true** | Drift + scoring drought; ML not worth 64.5% implied |
| 5b | Gent vs LNZ Cherkasy | Totalt antall mål O/U 2.5: Under 2.5 | 1.62 | 10 | 0.65 | +0.053 | C | TOTALS | **false** | 0–0 first leg + dual attack drought; match-level under case |
| 6 | PAOK vs Dinamo Kyiv | PAOK | 1.82 | 0 | 0.50 | −0.090 | C | HUB | **true** | 3–2 agg lead → draw OK for PAOK; open first leg; models ~46% |

**Placeable seats from this set (2):**  
1. Derry City vs HNK Rijeka — **HNK Rijeka** @ 1.67 stake **10**  
2. Gent vs LNZ Cherkasy — **Totalt antall mål O/U 2.5: Under 2.5** @ 1.62 stake **10**  

Combined new risk if both placed: **20 NOK** (within 42 daily remaining). Both **grade C** (clear but not fat edge).

---

## Candidate detail

### 1. Hradec Kralove vs Tromsø — HUB Tromsø @ 2.00

```
match: Hradec Kralove vs Tromsø
selection: Tromsø
odds: 2.00
stake: 0
p_model: 0.34
EV: -0.320
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/hradec-kralove-tromso-il-361874/|https://www.skysports.com/football/tromso-vs-hradec-kralove/558249|https://www.uefa.com/uefaeuropaleague/match/2048751--hradec-kralove-vs-tromso/
reject: true
reason: No edge; p_model well below 1/2.00; home underdog leads 1-0 agg and is solid at home
why: Tromsø lost 0-1 at home (missed pen); Hradec 6-game home competitive win streak; Sportytrader Tromsø win ~27%; NT prices them as coin-flip
```

**Facts:** First leg Tromsø 0–1 Hradec (van Buren 85'). Return in Czechia. Books ~ Tromsø 2.12–2.19 / Hradec 3.1–3.35.

**p_model rationale:** Chasing aggregate as away side after failing to score at home. Hradec defended well and are strong at home. True 90' Tromsø win ≈ 0.32–0.38; mid **0.34**.  
EV = 0.34 × 2.00 − 1 = **−0.32**. **DROP.**

---

### 2. HB Torshavn vs Motherwell — HUB Motherwell @ 1.52

```
match: HB Torshavn vs Motherwell
selection: Motherwell
odds: 1.52
stake: 0
p_model: 0.62
EV: -0.058
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/hb-torshavn-motherwell-361951/|https://africa.espn.com/football/match/_/gameId/401877934/motherwell-hb-torshavn|https://www.uefa.com/uefaconferenceleague/match/2048792--h-boltfelag-vs-motherwell/|https://www.bbc.com/sport/football/live/cqx7rxpdr28t
reject: true
reason: Quality gap priced in; 1.52 needs ~0.69 p for EV>0.05; cushion raises draw risk on 90' ML
why: Motherwell lead 2-0; clear level gap vs Faroes but short NT price + away Faroes conditions
```

**Facts:** First leg Motherwell 2–0 HB. Second leg Tórsvøllur. Motherwell first competitive of season was solid; preseason poor (Genk, Aarhus). HB score at home vs weak domestic sides.

**p_model rationale:** Motherwell should often win 90', but 2–0 cushion allows low-block game management / draw. Honest win p **0.60–0.64** (use **0.62**).  
EV = 0.62 × 1.52 − 1 = **−0.058**. **DROP** (thin-to-negative).

---

### 3. Derry City vs HNK Rijeka — HUB HNK Rijeka @ 1.67 — **PLACE**

```
match: Derry City vs HNK Rijeka
selection: HNK Rijeka
odds: 1.67
stake: 10
p_model: 0.63
EV: +0.052
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/derry-city-hnk-rijeka-361988/|https://tips.gg/article/derry-city-vs-rijeka-30-07-2026/|https://www.freetips.com/football/derry-city-vs-rijeka-betting-tips-20260728-0048/|https://www.skysports.com/football/derry-city-vs-rijeka/558326|https://www.uefa.com/uefaconferenceleague/match/2048768--derry-vs-rijeka/
reject: false
reason: Form + quality gap supports ~0.63; EV clears ~0.05 bar; grade C only (away + Derry must attack)
why: Rijeka 1-0 up and on a win streak; Derry L4/5 and exited EL vs CSKA; best HUB edge in set
```

**Facts:** First leg Rijeka 1–0 Derry. Derry form poor (losses to CSKA Sofia both ways, Waterford, etc.). Rijeka 6-match win streak incl. friendlies + first leg. Books Rijeka ~1.68–1.74.

**p_model rationale:** Croatian top-tier side vs Irish side in freefall; aggregate lead; away risk and Derry home desperation cut from naive 0.68 → **0.63**.  
EV = 0.63 × 1.67 − 1 = **+0.052**.  
Stake **10** (min; band 10–12; do not oversize grade C).

**Caveats:** Crowd/home push; if Derry score early, variance high. Not A/B.

---

### 4. FC Midtjylland vs Besiktas — HUB FC Midtjylland @ 1.92

```
match: FC Midtjylland vs Besiktas
selection: FC Midtjylland
odds: 1.92
stake: 0
p_model: 0.50
EV: -0.040
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/fc-midtjylland-besiktas-jk-361851/|https://www.dailysabah.com/sports/football/besiktas-edge-midtjylland-to-seize-1st-leg-europa-league-lead|https://www.uefa.com/uefaeuropaleague/match/2048753--midtjylland-vs-besiktas/
reject: true
reason: Near-fair / slight -EV; first-leg red context already in price; Besiktas can sit on 1-0
why: Midtjylland home + full XI is real but models ~46% and books ~2.00; no desk edge
```

**Facts:** First leg Besiktas 1–0 (Kökçü); Midtjylland red ~16' (Etim). Midtjylland strong home preseason; Besiktas weak preseason away record. Superliga start: Midtjylland won at Sønderjyske 3–2.

**p_model rationale:** Must-attack home side vs quality Turkish club protecting lead → not a strong ML. **0.50** (range 0.47–0.53).  
EV = 0.50 × 1.92 − 1 = **−0.04**. **DROP.**

---

### 5. Gent vs LNZ Cherkasy — HUB Gent @ 1.55 **DROP** | U2.5 @ 1.62 **PLACE**

#### 5a. HUB Gent @ 1.55

```
match: Gent vs LNZ Cherkasy
selection: Gent
odds: 1.55
stake: 0
p_model: 0.54
EV: -0.163
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/gent-lnz-lebedyn-362025/|https://www.espn.com/soccer/match/_/gameId/401879335/lnz-cherkasy-kaa-gent|https://www.forebet.com/en/football/matches/gent-lnz-cherkasy-2477631
reject: true
reason: Odds drifted (open ~1.39 → ~1.60+); competitive scoring drought; no ML edge
why: 0-0 first leg; Gent failed to score 3 of last 4 competitive; LNZ Ukrainian runners-up grind
```

EV = 0.54 × 1.55 − 1 = **−0.163**. **DROP.**

#### 5b. Totals Under 2.5 @ 1.62 — **PLACE**

```
match: Gent vs LNZ Cherkasy
selection: Totalt antall mål O/U 2.5: Under 2.5
odds: 1.62
stake: 10
p_model: 0.65
EV: +0.053
grade: C
cat: TOTALS
sources: https://www.sportytrader.com/en/betting-tips/gent-lnz-lebedyn-362025/|https://www.espn.com/soccer/match/_/gameId/401879335/lnz-cherkasy-kaa-gent|https://www.skysports.com/football/aa-gent-vs-lnz-cherkasy/558309|https://www.forebet.com/en/football/matches/gent-lnz-cherkasy-2477631
reject: false
reason: Match-level 0-0 + dual low-output attacks; p_model clears EV bar; still grade C (totals caution)
why: First leg goalless; Gent low home scoring competitive; LNZ failed to score often recently; U2.5 narrative strongest TOTALS seat
```

**Facts:** First leg 0–0 (17 shots, only 7 on target). Gent: multiple sources cite failed to score 3/4 competitive; low home competitive output. LNZ: first Europe; scoring drought in friendlies/competitive run. Sportytrader U2.5 model ~78% (treat as upper bound). Books U2.5 often longer than 1.62 → NT not the softest number, but desk prices vs p_model only.

**p_model rationale:**  
- Match-level: 0–0 first leg, both sides prioritised not losing.  
- Form: unders cluster for both.  
- Discount tipster 78% toward market realism → **0.65** (range 0.60–0.70).  
EV = 0.65 × 1.62 − 1 = **+0.053**.  

Stake **10**. Grade **C** (edge-note totals caution; second-leg open-up risk if Gent must force it — mitigated by home favourite still grinding).

**Do NOT also place Gent ML** (same match correlation / ML −EV).

---

### 6. PAOK vs Dinamo Kyiv — HUB PAOK @ 1.82

```
match: PAOK vs Dinamo Kyiv
selection: PAOK
odds: 1.82
stake: 0
p_model: 0.50
EV: -0.090
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/paok-fc-dynamo-kyiv-361948/|https://www.uefa.com/uefaeuropaleague/ (PAOK–Dynamo Q2 context via Sportytrader/UEFA listings)
reject: true
reason: 3-2 agg lead makes draw progress for PAOK; first leg 5 goals; models ~46% < 55% implied
why: Toumba home helps but Dinamo must score; open game profile; ML not a value seat
```

**Facts:** First leg Dynamo Kyiv 2–3 PAOK (Brazhko + late Dynamo; PAOK three scorers). PAOK lead 3–2. Sportytrader PAOK win ~45.6%; books ~1.83–1.88.

**p_model rationale:** PAOK can play for draw/control; Dinamo quality + need for goals → high variance, not a clean 55% favourite. **0.50**.  
EV = 0.50 × 1.82 − 1 = **−0.09**. **DROP.**

---

## EV / stake calculator (placeables only)

| Bet | Odds | Est. Prob | EV | Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------|-----------|----------|
| HNK Rijeka | 1.67 | 0.63 | +5.2% | 10 | Form + quality + 1–0 lead; C-grade only | HUB |
| Under 2.5 (Gent–LNZ) | 1.62 | 0.65 | +5.3% | 10 | 0–0 H2H leg1 + dual drought; match-level under | TOTALS |

Portfolio: 2 bets, 2 categories (HUB + TOTALS), 1 sport (football) — if desk needs multi-sport diversification, do not exceed these football seats; add from other research seats.  
Blended EV ≈ 0.052–0.053 stake-weighted.  
Total stake 20 NOK < remaining daily risk 42.

**EV/Stake calculations complete. Ready for portfolio construction or user confirmation.**

---

## Reject wall (do not place)

1. **Tromsø @ 2.00** — chase narrative overpriced  
2. **Motherwell @ 1.52** −EV / needs unrealistic p  
3. **FC Midtjylland @ 1.92** — fair, no edge  
4. **Gent @ 1.55** — heavy −EV after drift + scoring issues  
5. **PAOK @ 1.82** — cushion + open profile → −EV  

---

## Research quality notes

- All six candidates had live web coverage (UEFA/ESPN/Sky + previews). No pure NO_WEB.
- Sportytrader model probs treated as **one input**, not ground truth (several 1X2 models looked overfitted/noisy, e.g. Motherwell 42% at 1.60).
- Totals seat only taken where **match-level** first-leg score + dual form supported Under (edge-note caution respected for naked O/U).
- No A/B grades in this set — UEFA Q2 favorites rarely offer fat NT edge at short numbers.
- Prefer DROP default held: only **2** seats cleared ~0.05 EV with defensible p_model.

---

*Written: research-seat 2026-07-30 | outbox only | no bet_log mutation*
