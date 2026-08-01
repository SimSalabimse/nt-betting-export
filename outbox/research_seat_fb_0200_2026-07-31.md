# Research seat — Sudamericana ~02:30 Oslo (DNB / HC / BTTS / HUB explore) — 2026-07-31

**Role:** research-seat (read-only)  
**Desk learning goal:** thin **DNB** (n=1) + thin **HC**; cats in scope **DNB | HC | BTTS | HUB**  
**Board:** `inbox/odds/current_odds_2026-07-31_0145.txt` | KO **2026-07-31 02:30** Oslo both  
**Phase:** 1A | stake band 10–12 | explore EV bar **≥0.02** if sources solid | normal place ~**0.04+**  
**Discipline:** Honest `p_model`; prefer DROP on thin/invented edge. **Max 1 placeable.**  
**Hard note:** Avoid short **DNB Boca @ 1.37** unless clear edge (requires ~p_win ≥0.54 with p_draw~0.28).  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger mutations.

**DNB EV note:** `Uavgjort tilbakebetales` refunds on draw.  
Capital EV = `p_win × odds + p_draw × 1 − 1` (not naive HUB-style `p_win × odds − 1`).  
`p_model` in DNB rows = **90′ team-win probability**; draw mass stated separately.

---

## Competition context (both ties)

| Match | Comp | Leg | 1L | Agg into 2L | Advance rules (no away goals) |
|-------|------|-----|----|-------------|-------------------------------|
| Caracas FC vs Independiente Santa Fe | CONMEBOL Sudamericana KO playoffs | **2L** | Santa Fe **2–0** Caracas (Rodallega 30', Fagúndez 84', Bogotá) | **SF lead 2–0** | Draw 90′ → SF advance. Caracas need **win by 2** → ET (2–2 agg) or **win by 3+** for 90′ overturn |
| CD O´Higgins vs Boca Juniors | CONMEBOL Sudamericana KO playoffs | **2L** | Boca **1–0** O'Higgins (Merentiel 44', Bombonera) | **Boca lead 1–0** | Draw 90′ → Boca advance. O'Higgins **must win** 90′ (any margin → ET if 1–0 night win = 1–1 agg) |

Sources: ESPN 1L reports, beIN Sudamericana previews, Sportytrader previews, Sports Mole.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Caracas vs Santa Fe | Uavgjort tilbakebetales: Independiente Santa Fe | 1.55 | 0 | 0.40 | **−0.080** | C | DNB | **true** | Short cushion DNB; needs ~0.465 win p @ p_D=0.30 |
| 2 | Caracas vs Santa Fe | Uavgjort tilbakebetales: Caracas FC | 2.15 | 0 | 0.30 | **−0.055** | C | DNB | **true** | Home chaser long DNB; honest win p ~0.28–0.32 not enough |
| 3 | Caracas vs Santa Fe | Independiente Santa Fe (HUB) | 2.20 | 0 | 0.40 | **−0.120** | C | HUB | **true** | Away protect; ST ~43% still −EV at 2.20 |
| 4 | Caracas vs Santa Fe | Begge lag scorer: Ja | 1.95 | 0 | 0.52 | **+0.014** | C | BTTS | **true** | Open script real but under explore 0.02 after bunker discount |
| 5 | Caracas vs Santa Fe | Totalt … 2.5: Under 2.5 | 1.52 | 0 | 0.58 | **−0.118** | C | TOTALS | **true** | Out of primary cat priority; short U no edge |
| 6 | Caracas vs Santa Fe | Handikap 3-veis 1:0: Caracas FC 1:0 | 1.57 | 0 | 0.60 | **−0.058** | C | HC | **true** | 1X-equivalent; market/true ~0.58–0.60 short at 1.57 |
| 7 | O'Higgins vs Boca | Uavgjort tilbakebetales: Boca Juniors | 1.37 | 0 | 0.46 | **−0.090** | C | DNB | **true** | **Short DNB — no clear edge** (user avoid); break-even ~0.54 win |
| 8 | O'Higgins vs Boca | Uavgjort tilbakebetales: CD O´Higgins | 2.65 | 0 | 0.27 | **−0.005** | C | DNB | **true** | Best long-DNB shape; stress p_win 0.27 ≈ fair only, not place |
| 9 | O'Higgins vs Boca | Boca Juniors (HUB) | 1.90 | 0 | 0.46 | **−0.126** | C | HUB | **true** | Quality + 1–0 lead priced in; away form not enough for +EV |
| 10 | O'Higgins vs Boca | Handikap 3-veis 1:0: CD O´Higgins 1:0 | 1.77 | 0 | 0.56 | **−0.009** | C | HC | **true** | X2-set; de-vig market ~0.53; need p_X2≥0.58 for explore |
| 11 | O'Higgins vs Boca | Begge lag scorer: Nei | 1.65 | 0 | 0.58 | **−0.043** | C | BTTS | **true** | Lean No / U2.5 narrative but NT No short of fair |
| 12 | O'Higgins vs Boca | Begge lag scorer: Ja | 1.95 | 0 | 0.42 | **−0.181** | C | BTTS | **true** | Opposite of protect-lead low-event script |

**Placeable from this seat: 0**

No selection clears explore **0.02** with a stress-resistant honest `p_model`. Closest (then failed):  
- Caracas BTTS Ja (~+0.014)  
- O'Higgins DNB long (~0.00 to +0.02 only if p_win≥0.28 with p_D=0.28; base **0.27** fails)  
- O'Higgins HC +1 / 1:0 (~−0.01)

Combined new risk if placeable logged: **0 NOK**.

---

## Match 1 — Caracas FC vs Independiente Santa Fe

### Board (NT 0145)

| Market | Prices |
|--------|--------|
| HUB | Caracas **3.05** / Uavgjort **3.05** / Santa Fe **2.20** |
| DNB | Caracas **2.15** / Santa Fe **1.55** |
| BTTS | Ja **1.95** / Nei **1.67** |
| O/U 2.5 | O **2.20** / U **1.52** |
| HC 3w 0:1 | SF **1.32** / Uavg **4.50** / Car **7.40** |
| HC 3w 1:0 | Car **1.57** / Uavg **3.75** / SF **4.50** |
| KO | 2026-07-31 **02:30** | Comp: CONMEBOL Sudamericana |

### Facts / form / motivation

- **2L, SF lead 2–0.** Caracas must open; SF can manage/counter. Draw on night = SF through.
- **1L scorers:** Hugo Rodallega, Franco Fagúndez; SF CS in Bogotá.
- **Caracas form:** Winless streak / poor recent (1L loss + group leaks e.g. Botafogo 1–3 home). Home better historically than away but Sudamericana home was mixed; last multi-goal margin win noted as March domestic (Trujillanos).
- **Santa Fe form:** 1L control + domestic blip Águilas Doradas 1–2 away after 1L. Away record not elite (winless in several of last 5 away all comps) but **rarely lose by 2+**; advanced every Sudamericana two-leg lead since 2016 (one noted collapse vs Cerro 2016). Never won a Sudamericana match on Venezuelan soil historically (0–0 Caracas 2010 only prior visit) — softens HUB/away ML confidence.
- **Injuries (soft):** SF Quintero ACL out, Murillo meniscus questionable (Sports Mole). Caracas Reinoso available after stomach issues. No full verified XI lock.
- **Models / tips:** Sportytrader tip **Draw**; algo ~ Car **28%** / D **29%** / SF **43%**; BTTS algo high (~65% — treat inflated). Sports Mole **1–1** (SF advance 3–1). Scores24 lean BTTS Yes / O1.5. Street HUB ~ Car 3.1–3.3 / D 3.2–3.4 / SF 2.2–2.4 ≈ NT.

**Honest 90′ mass (cushion + home desperation + SF Venezuela soft):**  
p_Caracas **0.30** (0.27–0.33) · p_Draw **0.30** (0.28–0.32) · p_Santa Fe **0.40** (0.38–0.43)

---

### 1. DNB Santa Fe @ 1.55 — **REJECT**

```
match: Caracas FC vs Independiente Santa Fe
selection: Uavgjort tilbakebetales: Independiente Santa Fe
odds: 1.55
stake: 0
p_model: 0.40
p_draw_assumed: 0.30
EV: -0.080
grade: C
cat: DNB
sources: https://www.espn.com/soccer/team-stats/_/gameId/401874165|https://www.beinsports.com/en-us/soccer/conmebol-sudamericana/articles/live-caracas-ven-vs-santa-fe-col-in-the-copa-sudamericana-on-bein-sports-2026-07-30|https://www.sportytrader.com/en/betting-tips/caracas-fc-santa-fe-362075/|https://www.sportsmole.co.uk/football/caracas/copa-sudamericana-predictions/preview/caracas-vs-santa-fe-prediction-team-news-lineups_602004.html
reject: true
reason: Short DNB needs ~46.5% win p with p_D=0.30; honest 0.40 → −EV
why: Cushion real but price already embeds it; Venezuela away soft keeps win mass modest
```

EV = 0.40 × 1.55 + 0.30 − 1 = **−0.080**.  
Break-even EV≥0.02 @ p_D=0.30: p_win ≥ **0.465**. Optimistic 0.43 still −0.03. **DROP** (do not take short DNB for sample).

---

### 2. DNB Caracas @ 2.15 — **REJECT**

```
match: Caracas FC vs Independiente Santa Fe
selection: Uavgjort tilbakebetales: Caracas FC
odds: 2.15
stake: 0
p_model: 0.30
p_draw_assumed: 0.30
EV: -0.055
grade: C
cat: DNB
sources: https://www.sportytrader.com/en/betting-tips/caracas-fc-santa-fe-362075/|https://www.sportsmole.co.uk/football/caracas/copa-sudamericana-predictions/preview/caracas-vs-santa-fe-prediction-team-news-lineups_602004.html|https://www.espn.com/soccer/team-stats/_/gameId/401874165
reject: true
reason: Long home DNB needs p_win ~0.335+; honest 0.30 fails
why: Must-win home helps ML, not enough vs quality + 0–2 trauma; mirror of rejected Tromsø chase DNB pattern
```

EV = 0.30 × 2.15 + 0.30 − 1 = **−0.055**.  
Stress + (0.33, 0.30): EV ≈ +0.01 still under 0.02. **DROP.**

---

### 3. HUB Santa Fe @ 2.20 — **REJECT**

```
match: Caracas FC vs Independiente Santa Fe
selection: Independiente Santa Fe
odds: 2.20
stake: 0
p_model: 0.40
EV: -0.120
grade: C
cat: HUB
sources: https://www.sportytrader.com/en/betting-tips/caracas-fc-santa-fe-362075/|https://www.sportsmole.co.uk/football/caracas/copa-sudamericana-predictions/preview/caracas-vs-santa-fe-prediction-team-news-lineups_602004.html
reject: true
reason: p~0.40 vs implied ~0.455; protect script ≠ away ML certainty
why: Draw mass high; tipsters lean 1–1 not SF win
```

EV = 0.40 × 2.20 − 1 = **−0.120**. Need p≥0.473 for +0.04. **DROP.**

---

### 4. BTTS Ja @ 1.95 — **REJECT** (closest on this match)

```
match: Caracas FC vs Independiente Santa Fe
selection: Begge lag scorer: Ja
odds: 1.95
stake: 0
p_model: 0.52
EV: +0.014
grade: C
cat: BTTS
sources: https://www.sportytrader.com/en/betting-tips/caracas-fc-santa-fe-362075/|https://www.sportsmole.co.uk/football/caracas/copa-sudamericana-predictions/preview/caracas-vs-santa-fe-prediction-team-news-lineups_602004.html|https://scores24.live/en/soccer/m-27-07-2026-caracas-independiente-santa-fe-prediction|https://www.beinsports.com/en-us/soccer/conmebol-sudamericana/articles/live-caracas-ven-vs-santa-fe-col-in-the-copa-sudamericana-on-bein-sports-2026-07-30
reject: true
reason: EV +0.014 under explore 0.02 after honest bunker discount
why: Must-attack + SF counters support Yes; 2–0 cushion + historical SF Venezuela 0 goals against
```

**Build:** P(Caracas scores) ≈ **0.68** (home chase; CS for SF not free). P(SF scores) ≈ **0.50** (counters when Car push; discount for park-bus vs 1L freeroll). Naive indep 0.34; open-game correlation +0.15–0.18 → **0.50–0.54**. Mid **0.52**.  
EV = 0.52 × 1.95 − 1 = **+0.014**. Optimistic 0.55 → +0.07 but not base (1L 0 BTTS + cushion). **DROP** at explore bar.

---

### 5–6. U2.5 / HC Caracas 1:0 — **REJECT**

U2.5 @ 1.52 with p=0.58 → EV **−0.118** (ST U2.5 ~55%; short NT).  
HC 3w Caracas 1:0 @ 1.57 = win-set ≈ **1X**. p_1X ≈ 0.60 → EV **−0.058**. **DROP.**

---

## Match 2 — CD O´Higgins vs Boca Juniors

### Board (NT 0145)

| Market | Prices |
|--------|--------|
| HUB | O'Higgins **3.90** / Uavgjort **3.05** / Boca **1.90** |
| DNB | O'Higgins **2.65** / Boca **1.37** |
| BTTS | Ja **1.95** / Nei **1.65** |
| O/U 2.5 | O **2.20** / U **1.52** |
| HC 3w 0:1 | Boca **1.22** / Uavg **5.10** / OHI **10.0** |
| HC 3w 1:0 | OHI **1.77** / Uavg **3.55** / Boca **3.65** |
| KO | 2026-07-31 **02:30** | Comp: CONMEBOL Sudamericana | Venue El Teniente, Rancagua |

### Facts / form / motivation

- **2L, Boca lead 1–0.** O'Higgins **must win** night or out (draw advances Boca). Boca can low-block + counter (Merentiel threat).
- **Boca:** Libertadores group exit → Sudamericana path; regained confidence 1–0 1L then **3–0 loss away at Deportivo Riestra** (27 Jul) — away fragility flag. Continental away losses (e.g. Barcelona SC, Cruzeiro contexts) noted in previews. Quality still clear over Chilean mid-table.
- **O'Higgins:** Lost 1L 0–1; then **2–0 home league loss to Deportes Concepción**. Home CONMEBOL better (unbeaten last 3 Sudamericana home per Sportytrader: Boston River, Millonarios W; São Paulo 0–0). Must-win energy real but attack failed at Bombonera.
- **Models / tips:** Sportytrader tip **O'Higgins win** (contrarian; algo still Boca ~48% / OHI ~36% / D **~16%** — draw mass too low for KO, replace with ~0.28). Sports Mole **1–2 Boca**. SportsGambler **Boca ML**. tips.gg **X2 + U2.5 + BTTS No**. Scores24 U2.5 / Boca TT U1.5.
- **De-vig board (HUB 3.90 / 3.05 / 1.90, overround ~1.11):** OHI **~0.23** · D **~0.30** · Boca **~0.47**.

**Honest 90′ mass (quality + 1–0 cushion vs Boca away wobble + home must-win):**  
p_O'Higgins **0.27** (0.24–0.30) · p_Draw **0.28** (0.26–0.30) · p_Boca **0.45** (0.42–0.48)

---

### 7. DNB Boca @ 1.37 — **REJECT** (user hard caution)

```
match: CD O´Higgins vs Boca Juniors
selection: Uavgjort tilbakebetales: Boca Juniors
odds: 1.37
stake: 0
p_model: 0.46
p_draw_assumed: 0.28
EV: -0.090
grade: C
cat: DNB
sources: https://www.espn.com/soccer/match/_/gameId/401874154/ohiggins-boca-juniors|https://www.sportytrader.com/en/betting-tips/o-higgins-boca-juniors-362082/|https://www.sportsmole.co.uk/football/ohiggins/preview/ohiggins-vs-boca-juniors-prediction-team-news-lineups_602009.html|https://www.sportsgambler.com/betting-tips/football/o-higgins-vs-boca-juniors-prediction-lineups-odds-2026-07-30/
reject: true
reason: Short DNB no clear edge; break-even ~0.54 win p; honest ~0.45–0.46
why: Explicit desk avoid; Riestra 3–0 + continental away form kills short-side confidence
```

EV = 0.46 × 1.37 + 0.28 − 1 = **−0.090**.  
Even p_win=0.52, p_D=0.26 → EV ≈ −0.02. Need elite ~0.55+. **DROP.**

---

### 8. DNB O'Higgins @ 2.65 — **REJECT** (best long DNB shape; fair only)

```
match: CD O´Higgins vs Boca Juniors
selection: Uavgjort tilbakebetales: CD O´Higgins
odds: 2.65
stake: 0
p_model: 0.27
p_draw_assumed: 0.28
EV: -0.005
grade: C
cat: DNB
sources: https://www.sportytrader.com/en/betting-tips/o-higgins-boca-juniors-362082/|https://www.sportsmole.co.uk/football/ohiggins/preview/ohiggins-vs-boca-juniors-prediction-team-news-lineups_602009.html|https://www.beinsports.com/en-us/soccer/conmebol-sudamericana/articles/boca-juniors-take-first-leg-advantage-over-o-higgins-in-copa-sudamericana-playoffs-2026-07-24|https://tips.gg/article/ohiggins-vs-boca-juniors-31-07-2026/
reject: true
reason: Long DNB only fair at honest 0.27; need ≥0.279 for +0.02 explore
why: Learning-priority DNB side but do not invent p_win above market+Boca quality
```

EV = 0.27 × 2.65 + 0.28 − 1 = **−0.0045 ≈ 0**.  
For EV≥0.02 @ p_D=0.28: p_win ≥ **0.279**. For ≥0.04: p_win ≥ **0.287**.  
Optimistic ST-ish 0.30 → EV **+0.075**, but Sports Mole / SG / market (~0.23) disagree — cannot base place on tipster home bias alone. **DROP** (discipline > forced DNB n=2 sample).

---

### 9. HUB Boca @ 1.90 — **REJECT**

```
match: CD O´Higgins vs Boca Juniors
selection: Boca Juniors
odds: 1.90
stake: 0
p_model: 0.46
EV: -0.126
grade: C
cat: HUB
sources: https://www.sportsgambler.com/betting-tips/football/o-higgins-vs-boca-juniors-prediction-lineups-odds-2026-07-30/|https://www.sportytrader.com/en/betting-tips/o-higgins-boca-juniors-362082/
reject: true
reason: Implied ~0.53; honest 0.45–0.48 still −EV
why: Away form + must-win home underdog variance; chalk without soft
```

EV = 0.46 × 1.90 − 1 = **−0.126**. Need p≥0.547 for +0.04. **DROP.**

---

### 10. HC O'Higgins 1:0 @ 1.77 — **REJECT**

```
match: CD O´Higgins vs Boca Juniors
selection: Handikap 3-veis 1:0: CD O´Higgins 1:0
odds: 1.77
stake: 0
p_model: 0.56
EV: -0.009
grade: C
cat: HC
sources: https://www.sportytrader.com/en/betting-tips/o-higgins-boca-juniors-362082/|https://tips.gg/article/ohiggins-vs-boca-juniors-31-07-2026/|https://www.sportsmole.co.uk/football/ohiggins/preview/ohiggins-vs-boca-juniors-prediction-team-news-lineups_602009.html
reject: true
reason: 3-way +1 ≈ X2; p~0.56 fair-to-short vs de-vig ~0.53
why: HC thin sample wanted but price not soft enough after Boca quality
```

**Settle note:** O'Higgins 1:0 **wins** on OHI win **or** draw; **loses** on any Boca 90′ win (1–0 Boca → 3-way HC draw line, not OHI win — full loss on this selection). Same win set as double-chance **1X**.  
p_model = p_O + p_D = 0.27 + 0.28 = **0.55** → use **0.56** mid if slight home bump.  
EV = 0.56 × 1.77 − 1 = **−0.009**. Need p≥0.576 for explore 0.02. **DROP.**

---

### 11–12. BTTS Nei / Ja — **REJECT**

BTTS Nei @ 1.65, p=0.58 → EV **−0.043** (lean No narrative from tips/1L, but NT price short).  
BTTS Ja @ 1.95, p=0.42 → EV **−0.181**. **DROP.**

---

## EV / stake table (calculator)

| Bet | Odds | Est. p (settle) | EV | Stake | Cat | Rationale |
|-----|------|-----------------|-----|-------|-----|-----------|
| DNB Santa Fe | 1.55 | 0.40 win + 0.30 push | **−0.080** | 0 | DNB | Short cushion |
| DNB Caracas | 2.15 | 0.30 + 0.30 push | **−0.055** | 0 | DNB | Chase long |
| HUB Santa Fe | 2.20 | 0.40 | **−0.120** | 0 | HUB | −EV |
| BTTS Ja Caracas | 1.95 | 0.52 | **+0.014** | 0 | BTTS | Under 0.02 bar |
| HC Caracas 1:0 | 1.57 | 0.60 | **−0.058** | 0 | HC | Short 1X |
| DNB Boca | 1.37 | 0.46 + 0.28 push | **−0.090** | 0 | DNB | Avoid short |
| DNB O'Higgins | 2.65 | 0.27 + 0.28 push | **−0.005** | 0 | DNB | Fair only |
| HUB Boca | 1.90 | 0.46 | **−0.126** | 0 | HUB | −EV |
| HC OHI 1:0 | 1.77 | 0.56 | **−0.009** | 0 | HC | Near fair |
| BTTS Nei OHI–Boca | 1.65 | 0.58 | **−0.043** | 0 | BTTS | Short No |

EV/stake calculations complete. Ready for portfolio construction (orchestrator). **No ledger writes from this seat.**

---

## Portfolio note for orchestrator

- **PLACE count from this seat: 0**  
- Do **not** force short **DNB Boca 1.37** (clear −EV).  
- Do **not** force long **DNB O'Higgins 2.65** without accepting invented p_win ≥0.28–0.30 against market ~0.23 + Sports Mole/SG Boca lean.  
- Caracas **BTTS Ja 1.95** is the least-bad alternate if desk later wants a BTTS sample; still **under** explore 0.02 on honest 0.52.  
- Correlation if anything were placed: same KO hour Sudamericana 2Ls — mild clustering only.  
- **explore_status for this seat:** candidates scanned in DNB|HC|BTTS|HUB; **no placeable** meeting ≥0.02 stress-resistant bar.

**Return code: 0**
