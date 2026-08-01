# Research seat — Basketball WNBA (explore=zero) | 2026-07-31 02:00 window

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** basketball sport **n=0** · prematch WNBA only · desk risk allows **1 seat total tonight**  
**Odds SSOT:** `data/odds/collections/collection_20260731_014502.json` · dump `inbox/odds/current_odds_2026-07-31_0145.txt`  
**Window:** kickoff **2026-07-31 02:00** Oslo (Sky–Sun, Tempo–Lynx) + **04:00** Oslo (Aces–Liberty)  
**Rules:** EV = p_model × odds − 1 · explore bar ≥0.02 OK if solid sources · prefer ≥0.04 · max **1** placeable  
**Tags:** explore=zero · cat ∈ {BasketballHC, BasketballTotal, BasketballML}  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log edits  

**Placeable count this seat: 0 / 1**

---

## Board verification (exact NT markets)

### A) Chicago Sky – Connecticut Sun · idfoevent `8489575.1` · WNBA · istradable · KO 02:00 Oslo

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert overtid/straffer) | Chicago Sky | **1.37** |
| Vinner (inkludert overtid/straffer) | Connecticut Sun | 2.55 |
| HUB | Chicago Sky / Uavgjort / Connecticut Sun | 1.45 / 14.0 / 2.75 |
| Handikap -5.5 (inkludert overtid) | Chicago Sky -5.5 | **1.77** |
| Handikap -5.5 (inkludert overtid) | Connecticut Sun +5.5 | **1.80** |
| 1. omgang - totalt antall over/under 91.5 | Over / Under 91.5 | 1.80 / 1.77 |
| Totalt 176.5 (inkludert overtid) | Over 176.5 | 1.80 |
| Totalt 176.5 (inkludert overtid) | Under 176.5 | **1.77** |

### B) Toronto Tempo – Minnesota Lynx · idfoevent `8487315.1` · WNBA · istradable · KO 02:00 Oslo

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert overtid/straffer) | Toronto Tempo | 4.7 |
| Vinner (inkludert overtid/straffer) | Minnesota Lynx | **1.10** |
| HUB | Tempo / Uavgjort / Lynx | 5.2 / 20.0 / 1.13 |
| Handikap 12.5 (inkludert overtid) | Toronto Tempo +12.5 | 1.77 |
| Handikap 12.5 (inkludert overtid) | Minnesota Lynx -12.5 | 1.80 |
| 1. omgang - totalt antall over/under 96.5 | Over / Under 96.5 | 1.85 / 1.75 |
| Totalt 186.5 (inkludert overtid) | Over 186.5 | 1.80 |
| Totalt 186.5 (inkludert overtid) | Under 186.5 | 1.77 |

### C) Las Vegas Aces – New York Liberty · idfoevent `8489568.1` · WNBA · istradable · KO 04:00 Oslo

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert overtid/straffer) | Las Vegas Aces | **1.50** |
| Vinner (inkludert overtid/straffer) | New York Liberty | 2.25 |
| HUB | Aces / Uavgjort / Liberty | 1.57 / 12.5 / 2.40 |
| Handikap -3.5 (inkludert overtid) | Las Vegas Aces -3.5 | **1.75** |
| Handikap -3.5 (inkludert overtid) | New York Liberty +3.5 | **1.82** |
| 1. omgang - totalt antall over/under 88.5 | Over / Under 88.5 | 1.77 / 1.80 |
| Totalt 181.5 (inkludert overtid) | Over 181.5 | 1.77 |
| Totalt 181.5 (inkludert overtid) | Under 181.5 | **1.82** |

**Overround note:** NT basketball O/U & HC ≈ **12%** hold (e.g. 1/1.80+1/1.77 ≈ 1.122). US books typically −110 (~5%). Need a **true** line/prob edge, not a mild narrative lean. Break-even at **1.77 ≈ 56.5%**; prefer-bar EV≥0.04 needs **p ≥ 0.588**.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Chicago Sky vs Connecticut Sun | Totalt 176.5 (inkludert overtid): Under 176.5 | 1.77 | 0 | 0.55 | **−0.027** | C | BasketballTotal | **true** | Season blend ~172 + dual outs lean under; Sky recent ~180+ combined + Carrington debut kill honest 56.5%+ |
| 2 | Chicago Sky vs Connecticut Sun | Totalt 176.5 (inkludert overtid): Over 176.5 | 1.80 | 0 | 0.45 | **−0.190** | D | BasketballTotal | **true** | Sun worst offense (80.1 PPG); Griner+Edwards OUT suppress path |
| 3 | Chicago Sky vs Connecticut Sun | Handikap -5.5 (inkludert overtid): Chicago Sky -5.5 | 1.77 | 0 | 0.50 | **−0.115** | C | BasketballHC | **true** | NT ≈ US −5.5 but **worse juice** than −110; Diggins/Stevens OUT offset Griner OUT |
| 4 | Chicago Sky vs Connecticut Sun | Handikap -5.5 (inkludert overtid): Connecticut Sun +5.5 | 1.80 | 0 | 0.50 | **−0.100** | C | BasketballHC | **true** | NT dog price ≤ US −110; no soft number |
| 5 | Chicago Sky vs Connecticut Sun | Vinner (inkludert overtid/straffer): Chicago Sky | 1.37 | 0 | 0.72 | **−0.014** | C | BasketballML | **true** | ESPN ~72.3% ≈ fair; NT **1.37** shorter than DK −219 (~1.46) |
| 6 | Chicago Sky vs Connecticut Sun | 1. omgang … 91.5: Under 91.5 | 1.77 | 0 | 0.54 | **−0.044** | C | BasketballTotal | **true** | Line raised to 91.5; mild U lean only, not +EV after hold |
| 7 | Toronto Tempo vs Minnesota Lynx | Vinner …: Minnesota Lynx | 1.10 | 0 | 0.86 | **−0.054** | D | BasketballML | **true** | Short juice reject; need ≥90.9% for EV=0; US ~1.18 |
| 8 | Toronto Tempo vs Minnesota Lynx | Handikap 12.5 …: Minnesota Lynx -12.5 | 1.80 | 0 | 0.48 | **−0.136** | C | BasketballHC | **true** | Prior win by 7; road B2B rematch; fair ~ coin |
| 9 | Toronto Tempo vs Minnesota Lynx | Handikap 12.5 …: Toronto Tempo +12.5 | 1.77 | 0 | 0.52 | **−0.080** | C | BasketballHC | **true** | Expected margin ~12–14 after home; no clear cover edge |
| 10 | Toronto Tempo vs Minnesota Lynx | Totalt 186.5 …: Over 186.5 | 1.80 | 0 | 0.50 | **−0.100** | C | BasketballTotal | **true** | Season blend ~178–182; 193 rematch noise |
| 11 | Toronto Tempo vs Minnesota Lynx | Totalt 186.5 …: Under 186.5 | 1.77 | 0 | 0.52 | **−0.080** | C | BasketballTotal | **true** | Tempo worst D + Lynx O; market mid-186s fair; U juice worse vs prior dump |
| 12 | Las Vegas Aces vs New York Liberty | Vinner …: Las Vegas Aces | 1.50 | 0 | 0.60 | **−0.100** | D | BasketballML | **true** | ESPN 59.6%; BE 66.7%; NT shorter than DK −175 (~1.57) |
| 13 | Las Vegas Aces vs New York Liberty | Vinner …: New York Liberty | 2.25 | 0 | 0.40 | **−0.100** | D | BasketballML | **true** | ESPN 40.4%; no ML edge after vig |
| 14 | Las Vegas Aces vs New York Liberty | Handikap -3.5 …: Las Vegas Aces -3.5 | 1.75 | 0 | 0.53 | **−0.073** | C | BasketballHC | **true** | Easier number than US −4.5, but 1.75 kills half-point gift |
| 15 | Las Vegas Aces vs New York Liberty | Handikap -3.5 …: New York Liberty +3.5 | 1.82 | 0 | 0.47 | **−0.145** | D | BasketballHC | **true** | Harder than US +4.5; Sabally/Fiebich OUT already in price |
| 16 | Las Vegas Aces vs New York Liberty | Totalt 181.5 …: Under 181.5 | 1.82 | 0 | 0.52 | **−0.054** | C | BasketballTotal | **true** | Season blend ~177 but market open 176.5→182.5; Liberty W3 high-scoring without Sabally/Fiebich |
| 17 | Las Vegas Aces vs New York Liberty | Totalt 181.5 …: Over 181.5 | 1.77 | 0 | 0.48 | **−0.150** | D | BasketballTotal | **true** | NT leans O (shorter price); form supports but not enough vs 56.5% BE after hold |

---

## PLACEABLE SEAT

**None.** explore basketball seat returns **placeable=0**.

### Why zero (mandate bar)

1. **NT hold is large** on every O/U and HC (~12% vs ~5% US). Break-even Under 176.5 / Under 186.5 / HC @ **1.77** is **p ≥ 0.565**; prefer-bar 0.04 needs **p ≥ 0.588**.
2. **No soft line vs open books.** Sky −5.5 @ 1.77 ≈ US −5.5 −110 with **worse** price. Aces −3.5 is a half-point easier than US −4.5, but **1.75** vs ~1.91 erases the gift. Liberty +3.5 is **harder** than US +4.5.
3. **ML juice is unplayable short:** Sky 1.37 vs US ~1.46; Aces 1.50 vs ~1.57; Lynx **1.10** hard-reject (short-juice rule).
4. **Injury signals are two-sided or already priced.** Sky–Sun both missing starters → under-friendly narrative, not 58%+ after Sky pace #2 + recent 180+ combineds + Carrington debut. Aces–Liberty: Sabally + Fiebich OUT for NY, but Liberty just posted 113/99/95 and market total **ripped up** 176.5→182.5.
5. **Desk has only 1 seat tonight** — forcing a C-grade explore that fails honest EV wastes the only capital slot.

First basketball sample (n=0) correctly prefers **pass** over a forced +0.02–0.03 optimistic under.

---

## Deep research — Game A: Chicago Sky vs Connecticut Sun

### Context (live web)

| Item | Detail |
|------|--------|
| **Venue / KO** | Wintrust Arena, Chicago · 2026-07-30 ~20:00 ET · **02:00 Oslo 2026-07-31** |
| **Records** | Sky **9-18** (6th East, home 5-7) · Sun **7-21** (7th East, away 3-11) |
| **Net / pace (BBR)** | Sky: Net **−2.7**, Pace **81.4 (2nd)**, 87.5 PPG / 89.7 Opp · Sun: Net **−8.9 (15th)**, Pace **79.1**, **80.1 PPG (last)** / 87.3 Opp · ORtg 100.9 last |
| **Rest** | Sky last **Jul 22** @ NYL (L 94-95) → **~8 days** · Sun **Jul 28** @ WAS (L 84-92) → **2 days** |
| **H2H 2026** | Jun 5 CHI **85-80** · Jun 22 CON **92-63** (series 1-1) |
| **Recent form** | Sky L2 (narrow); Sun L3 (blowout @ IND 88-123 then L @ WAS) |
| **Injuries (ESPN 2026-07-30)** | **Sun OUT:** Griner (knee), Edwards (knee), Ashlon Jackson (coach). **Sky OUT:** Diggins (knee W2W), Stevens (personal), Jackson (ACL OFS), Westbeld (coach). **Carrington** plans **season debut** Thu |
| **US market (DK/ESPN)** | Spread **CHI −5.5 −110** · Total **176.5** (open ~172.5) · ML CHI **−219** (~1.46) / CON +177 · ESPN win% **CHI 72.3% / CON 27.7%** |
| **NT vs US** | Sky ML **1.37 worse** than ~1.46 · HC number matches −5.5 but NT juice worse than −110 |

### Season total projection

\[
\frac{\text{CHI PPG}+\text{CON Opp}}{2}+\frac{\text{CON PPG}+\text{CHI Opp}}{2}
= \frac{87.5+87.3}{2}+\frac{80.1+89.7}{2} \approx 172.3
\]

Injury-adjusted: remove Griner (14.1) + Edwards (9.4) from already-worst offense; Diggins (14.2) + Stevens (11.6) from Sky. Mutual scoring suppression → true mean plausibly **168–174**.

**Counterweight:** Sky last 5 scores 94/91/96/95/91 (still scoring without Diggins). Pace remains 2nd. Market already at **176.5**. Carrington debut is an upside scoring unknown.

### Candidate EV math (not placeable)

| Selection | Odds | Imp | p_base | EV_base | p for EV≥0.02 | Verdict |
|-----------|------|-----|--------|---------|---------------|---------|
| Under 176.5 | 1.77 | 56.5% | **0.55** | **−0.027** | ≥0.565 | FAIL (honest) |
| Under 176.5 | 1.77 | 56.5% | 0.58 (opt) | +0.027 | — | only if force high p; miss prefer 0.04 |
| Over 176.5 | 1.80 | 55.6% | 0.45 | −0.190 | ≥0.567 | FAIL |
| Sky −5.5 | 1.77 | 56.5% | 0.50 | −0.115 | ≥0.565 | FAIL |
| Sun +5.5 | 1.80 | 55.6% | 0.50 | −0.100 | ≥0.567 | FAIL |
| Sky ML | 1.37 | 73.0% | 0.72 | −0.014 | ≥0.745 | FAIL (near-zero, not +EV) |
| 1H U 91.5 | 1.77 | 56.5% | 0.54 | −0.044 | ≥0.565 | FAIL |

**Optimistic Under 176.5 only path:** treat BBR 172 + dual star absences as dominant → p≈0.58 → EV≈+0.027 (meets floor, **misses prefer 0.04**). Rejected: conflict season mean vs recent form, heavy NT hold, market already mid-176s, Carrington debut variance.

---

## Deep research — Game B: Toronto Tempo vs Minnesota Lynx

### Context (live web)

| Item | Detail |
|------|--------|
| **Venue / KO** | Scotiabank Arena, Toronto · same 02:00 Oslo window |
| **Records** | Lynx **23-6** (1st West, 12-2 away) · Tempo **10-17** (5th East, 6-10 home) |
| **Form** | Lynx **8-game win streak**; Tempo **4 straight L** |
| **Rematch** | Tue Jul 28 MIN **100-93** TOR (total **193**, margin **7**) · home-and-home B2B |
| **Injuries** | Lynx: Emma Cechova (ACL season) · Tempo: Sykes OUT (foot); others Q |
| **US market** | MIN **−11.5 to −12.5** · Total **185.5–187.5** · ML short |
| **NT** | Lynx ML **1.10** (reject) · HC 12.5 · Tot 186.5 O1.80 U1.77 |

### Candidate EV math (not placeable)

| Selection | Odds | Imp | p_base | EV_base | Verdict |
|-----------|------|-----|--------|---------|---------|
| Lynx ML | **1.10** | 90.9% | 0.86 | **−0.054** | **REJECT short juice** |
| Lynx −12.5 | 1.80 | 55.6% | 0.48 | −0.136 | FAIL — last win by 7; road B2B |
| Tempo +12.5 | 1.77 | 56.5% | 0.52 | −0.080 | FAIL — expected margin ~12–14 ≈ line |
| Over 186.5 | 1.80 | 55.6% | 0.50 | −0.100 | FAIL |
| Under 186.5 | 1.77 | 56.5% | 0.52 | −0.080 | FAIL — books mid-186s fair |

**ML 1.10 kill:** need \(p \ge 0.909\) for EV=0. Even p=0.88 → \(0.88×1.10−1=−0.032\). **Never place short juice explore.**

---

## Deep research — Game C: Las Vegas Aces vs New York Liberty

### Context (live web)

| Item | Detail |
|------|--------|
| **Venue / KO** | Michelob ULTRA Arena, Las Vegas · 2026-07-30 ~22:00 ET · **04:00 Oslo 2026-07-31** |
| **Records** | Aces **19-8** (2nd West, home 8-5) · Liberty **16-12** (3rd East, away 8-7) |
| **Net / pace (BBR)** | Aces: Net **+6.3**, Pace 79.4, 91.3 / 86.2, ORtg 114.4 · Liberty: Net **+3.0**, Pace **78.8 (slow)**, 89.4 / 87.0, ORtg 112.4 |
| **Form** | Liberty **W3** (113-109 @ LAS, 95-94 vs CHI, 99-98 OT @ DAL) · Aces W1 (98-83 vs POR) after 99-100 L @ WAS |
| **H2H 2026** | Jun 23 @ LVA: Liberty **87-76** (NY leads series 1-0) |
| **Injuries (ESPN)** | **Liberty OUT:** Satou Sabally (concussion), Leonie Fiebich (foot) · **Aces:** Parker-Tyus OUT (concussion), Bell OUT (leg), **NaLyssa Smith GTD**, Barker OFS |
| **US market (DK)** | LV **−4.5 −110** · Total **182.5** (open **176.5**) · ML LV **−175** (~1.57) / NY +144 · ESPN win% **LV 59.6% / NY 40.4%** |
| **NT vs US** | Aces ML 1.50 **worse** than 1.57 · HC **−3.5** (half-pt easier cover than US −4.5) @ **1.75** (much worse than −110) · Tot **181.5** (1 pt under US) U@**1.82** |

### Season total projection

\[
\frac{91.3+87.0}{2}+\frac{89.4+86.2}{2} \approx 177.0
\]

**Market moved total +6** (open 176.5 → 182.5). Drivers: Liberty high-scoring W3 without Sabally/Fiebich (pace/chaos up, D down); Aces still score 90+ with Wilson/Young/Gray. Honest injury+form mean **180–184**, not pure season 177.

### Expected margin

Net gap Aces − Liberty ≈ +3.3 + home ~3 → **~6 pts**. US −4.5 is slightly conservative vs pure nets; ESPN 59.6% win aligns with modest home favorite. Cover −3.5 is **not** a 58%+ proposition at 1.75.

### Candidate EV math (not placeable)

| Selection | Odds | Imp | p_base | EV_base | Verdict |
|-----------|------|-----|--------|---------|---------|
| Aces ML | 1.50 | 66.7% | 0.60 | **−0.100** | FAIL — short vs US + ESPN |
| Liberty ML | 2.25 | 44.4% | 0.40 | **−0.100** | FAIL |
| Aces −3.5 | 1.75 | 57.1% | 0.53 | **−0.073** | FAIL — half-pt gift eaten by juice |
| Liberty +3.5 | 1.82 | 54.9% | 0.47 | **−0.145** | FAIL — worse number than US +4.5 |
| Under 181.5 | 1.82 | 54.9% | **0.52** | **−0.054** | FAIL honest (opt p=0.58 → +0.056 if ignore form/move) |
| Over 181.5 | 1.77 | 56.5% | 0.48 | −0.150 | FAIL |

**Optimistic Under 181.5 path rejected:** only works if you ignore open→current total move and Liberty’s 113/99/95 without the missing wings. Market already relocated total into the low-180s.

---

## Exact NT selection strings (for future desk if lines move)

```
match: Chicago Sky - Connecticut Sun
selection: Totalt 176.5 (inkludert overtid): Under 176.5
odds: 1.77
cat: BasketballTotal

match: Chicago Sky - Connecticut Sun
selection: Handikap -5.5 (inkludert overtid): Chicago Sky -5.5
odds: 1.77
cat: BasketballHC

match: Chicago Sky - Connecticut Sun
selection: Vinner (inkludert overtid/straffer): Chicago Sky
odds: 1.37
cat: BasketballML

match: Toronto Tempo - Minnesota Lynx
selection: Vinner (inkludert overtid/straffer): Minnesota Lynx
odds: 1.10
cat: BasketballML

match: Toronto Tempo - Minnesota Lynx
selection: Handikap 12.5 (inkludert overtid): Toronto Tempo +12.5
odds: 1.77
cat: BasketballHC

match: Las Vegas Aces - New York Liberty
selection: Totalt 181.5 (inkludert overtid): Under 181.5
odds: 1.82
cat: BasketballTotal

match: Las Vegas Aces - New York Liberty
selection: Handikap -3.5 (inkludert overtid): Las Vegas Aces -3.5
odds: 1.75
cat: BasketballHC

match: Las Vegas Aces - New York Liberty
selection: Vinner (inkludert overtid/straffer): Las Vegas Aces
odds: 1.50
cat: BasketballML
```

---

## Sources (live web)

- https://www.basketball-reference.com/wnba/teams/CHI/2026.html  
- https://www.basketball-reference.com/wnba/teams/CON/2026.html  
- https://www.basketball-reference.com/wnba/teams/LVA/2026.html  
- https://www.basketball-reference.com/wnba/teams/NYL/2026.html  
- https://www.espn.com/wnba/injuries  
- https://www.espn.com/wnba/game/_/gameId/401857100/sun-sky  
- https://www.espn.com/wnba/game/_/gameId/401857099/lynx-tempo  
- https://www.espn.com/wnba/game/_/gameId/401857101  
- https://www.wnba.com/game/min-vs-tor-1022600210  
- https://sports.yahoo.com/articles/sun-rule-brittney-griner-again-210103518.html  
- https://athlonsports.com/wnba/connecticut-sun/final-injury-report-for-sun-sky-will-brittney-griner-aaliyah-edwards-play  
- Collection SSOT: `data/odds/collections/collection_20260731_014502.json`

---

## EV / stake calculations

All candidates: \(EV = p_{model} \times odds - 1\).

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| Sky–Sun U176.5 | 1.77 | 0.55 | −0.027 | **0** | hold + form conflict | BasketballTotal |
| Sky–Sun U176.5 (opt) | 1.77 | 0.58 | +0.027 | **0** | meets floor only if force p; miss prefer 0.04 | BasketballTotal |
| Sky ML | 1.37 | 0.72 | −0.014 | **0** | fairish but NT short vs US | BasketballML |
| Lynx ML | 1.10 | 0.86 | −0.054 | **0** | short juice | BasketballML |
| Aces −3.5 | 1.75 | 0.53 | −0.073 | **0** | half-pt not worth juice | BasketballHC |
| Aces–Liberty U181.5 | 1.82 | 0.52 | −0.054 | **0** | market already moved total up | BasketballTotal |
| Aces–Liberty U181.5 (opt) | 1.82 | 0.58 | +0.056 | **0** | reject optimistic vs form | BasketballTotal |

**No stake ≥ 10 NOK** recommended.  
**Placeable = 0** · explore=zero basketball · sample correctly empty rather than forced.

**EV/ Stake calculations complete. Ready for portfolio construction or user confirmation.**

---

## Desk handoff

| Field | Value |
|-------|--------|
| placeable | **0** |
| explore | zero (Basketball n=0 still) |
| best near-miss | Sky–Sun Under 176.5 @ 1.77 (opt EV +0.027 if p=0.58; base **−0.027** at p=0.55) · secondary near-miss Aces–Liberty U181.5 @ 1.82 (opt +0.056 / base −0.054) |
| hard rejects | Lynx ML 1.10 (juice) · all NT ML short of US · Aces −3.5 juice |
| ledger | **no mutations** |
| file | `outbox/research_seat_bball_0200_2026-07-31.md` |
| recommendation | **do not consume tonight’s single desk seat on basketball** |
