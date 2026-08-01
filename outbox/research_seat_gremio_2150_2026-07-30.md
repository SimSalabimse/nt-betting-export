# Research seat — Gremio FB Porto Alegrense RS vs Club Bolivar — 2026-07-30 2150

**Role:** research-seat (read-only)  
**Match:** Gremio FB Porto Alegrense RS vs Club Bolivar  
**KO:** 2026-07-31 00:00 Oslo | Arena do Grêmio, Porto Alegre  
**Board:** `collection_20260730_212526` / `inbox/odds/current_odds_2026-07-30_2125.txt`  
**Competition (verified):** **CONMEBOL Copa Sudamericana** — Knockout Round Playoffs, **2nd leg** (not Libertadores)  
**Phase:** 1A | min stake 10 NOK | stakes band 10–12  
**Rule:** EV = p_model × odds − 1; place bar ~EV ≥ 0.04; explore ≥ 0.02 if solid  
**Discipline:** Prefer BTTS / TOTALS / HC over short HUB chalk. Max **1–2** placeable. Prefer DROP on thin edge.  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger mutations.

---

## Competition / leg / motivation (live web)

| Fact | Detail | Sources |
|------|--------|---------|
| Comp | Copa Sudamericana knockout playoffs (two legs) | ESPN, Sofascore, SportsGambler |
| 1L | **Bolívar 3–2 Grêmio** (23 Jul, Estadio Hernando Siles, La Paz, altitude) | ESPN matchcenter |
| 1L scorers | BOL: Cauteruccio 2', Robson Matheus 18', Asprilla 58' · GRE: Villasanti 16', Mateus Tetê 23' | ESPN |
| Aggregate | **Bolívar lead 3–2** into 2L | ESPN / FOX |
| 2L venue | Arena do Grêmio — sea-level home; altitude edge removed for Bolívar | Sofascore |
| Advance rules | No away goals. **Draw 90′ → Bolívar advance**. Grêmio win by 1 → **3–3 / 4–4 etc. → ET**. Win by 2+ → Grêmio through in 90′ | CONMEBOL standard + agg |
| Motivation | Grêmio **must win** (draw = out). Bolívar can sit, counter, accept ET if losing by 1 | Script |

**Form (recent):**

- **Grêmio:** 1–1 Fluminense (home, Serie A 26/07); 2–3 Bolívar 1L; 1–2 Mirassol; 1–3 Corinthians. Home Serie A stronger than away; recent results leaky. Luis Castro back at home (missed La Paz trip — pneumothorax / travel absence reported post-1L).
- **Bolívar:** 2–1 Real Potosí; 3–2 Grêmio; 4–0 Guabirá. Strong domestic form; Libertadores group had tougher away nights (e.g. Fluminense 2–1). Away from 3600 m they are less freerolling but already proved they can score vs this opponent.

**Injuries / XI:** No single authoritative full injury sheet from free web within research window. SportsGambler lists attacking names (Carlos Vinícius, Braithwaite, Cabral, Amuzu for GRE; Cauteruccio, Asprilla, Romero, Pato Rodríguez for BOL) in prop markets — treat as **availability-uncertain**, not confirmed XI. Do not invent absences.

**Book comparison (indicative):**

| Market | NT board | External |
|--------|----------|----------|
| Grêmio ML | **1.25** | ~1.29 (SG) / DK −350≈1.29 |
| O2.5 | **1.60** | ~1.58 (SG) / DK −165≈1.61 |
| BTTS Ja / Nei | **2.00 / 1.60** | ~2.00 / 1.73 (SG); DK +100 / −135≈1.74 No |
| AH Grêmio −1.5 | (3-way 0:1 Gremio @1.80 ≈ win by 2+) | AH −1.5 ~1.82 (SG) |

NT **Gremio 1.25 is short vs street ~1.29–1.35** → no HUB edge. BTTS No is **shorter on NT (1.60)** than SG ~1.73 (NT harder on Nei). BTTS Ja **2.00** ≈ street.

---

## Summary table

| # | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Gremio FB Porto Alegrense RS | 1.25 | 0 | 0.76 | **−0.050** | C | HUB | **true** | Short chalk; need ~0.832 for +0.04 EV; form not elite |
| 2 | Totalt antall mål - over/under 2.5: Over 2.5 | 1.60 | 0 | 0.62 | **−0.008** | C | TOTALS | **true** | 1L open + must-win help but KO totals caution; fair-to-short |
| 3 | Totalt antall mål - over/under 2.5: Under 2.5 | 2.05 | 0 | 0.38 | **−0.221** | C | TOTALS | **true** | Opposite of must-attack script; −EV |
| 4 | **Begge lag scorer: Ja** | **2.00** | **10** | **0.53** | **+0.060** | C | BTTS | **false** | 1L both scored; GRE must open; BOL attack proven; clears ~0.04 |
| 5 | Begge lag scorer: Nei | 1.60 | 0 | 0.47 | **−0.248** | C | BTTS | **true** | Mirror of #4; NT No is short vs books |
| 6 | Gremio FB Porto Alegrense RS Totalt 1.5: Over 1.5 | 1.37 | 0 | 0.74 | **+0.014** | C | TEAM_TOTAL | **true** | Direction OK but only explore-thin; short number |
| 7 | Gremio FB Porto Alegrense RS Totalt 2.5: Over 2.5 | 2.15 | 0 | 0.40 | **−0.140** | C | TEAM_TOTAL | **true** | Need 3+ GRE goals; margin habit weak |
| 8 | Handikap 3-veis 0:1: Gremio FB Porto Alegrense RS 0:1 | 1.80 | 0 | 0.50 | **−0.100** | C | HC | **true** | Win-by-2+; SG notes GRE often fail −1.5; mid price no edge |

**Placeable from this seat (1):**  
1. **Gremio FB Porto Alegrense RS vs Club Bolivar** — `Begge lag scorer: Ja` @ **2.00** stake **10**

**Optional explore (not place at 0.04 bar):** none clear enough after honest discount (O2.5 ~fair; GRE TT O1.5 EV ~+0.01 only).

Combined new risk if placeable logged: **10 NOK**. Grade **C**.

---

## Candidate detail

### 1. HUB Gremio @ 1.25 — **REJECT**

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Gremio FB Porto Alegrense RS
odds: 1.25
stake: 0
p_model: 0.76
EV: -0.050
grade: C
cat: HUB
sources: https://www.espn.com/soccer/match/_/gameId/401874144/gremio-bolivar|https://www.espn.com/soccer/odds/_/gameId/401874159|https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.sofascore.com/football/match/bolivar-gremio/BtcsjQc
reject: true
reason: Short chalk needs elite p; honest 0.74–0.78 still -EV or thin; desk rejects non-elite 1.25
why: Home + must-win vs Bolivian side real, but form leaky and street ~1.29 already; no structural soft
```

**Implied:** 1/1.25 = **0.800**.  
**p_model rationale:** Sea-level quality gap + elimination pressure favor Grêmio 90′ win often (~0.74–0.78). Bolívar can nick a draw/shock with set pieces and counters (1L already 2 goals conceded by GRE). Mid **0.76**.  
EV = 0.76 × 1.25 − 1 = **−0.050**. Break-even for EV≥0.04: p ≥ **0.832** — not supportable. **DROP.**

---

### 2. Totals O2.5 @ 1.60 — **REJECT** (near-fair)

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Totalt antall mål - over/under 2.5: Over 2.5
odds: 1.60
stake: 0
p_model: 0.62
EV: -0.008
grade: C
cat: TOTALS
sources: https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.espn.com/soccer/match/_/gameId/401874144/gremio-bolivar|https://www.espn.com/soccer/odds/_/gameId/401874159
reject: true
reason: 1L 5 goals + must-attack support over, but p~0.62 only fair at 1.60; KO totals caution
why: Bolívar may bunker; GRE home O2.5 rate not elite in sample; no +0.04 seat
```

**Implied:** 0.625.  
**For:** 1L 3–2 open; GRE must create; both recent BTTS-heavy; market O2.5 preferred side.  
**Against:** Desk edges deprioritize KO overs without multi-source xG/intent lock; SG notes GRE home total ~2.2 GPG last 10 home (not pure track-meet); Bolívar can low-block to protect 3–2.  
**p_model:** **0.62** (range 0.58–0.66).  
EV = 0.62 × 1.60 − 1 = **−0.008**. Optimistic 0.66 → +0.056 but not base. **DROP** at place bar (not even solid explore after KO caution).

---

### 3. Totals U2.5 @ 2.05 — **REJECT**

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Totalt antall mål - over/under 2.5: Under 2.5
odds: 2.05
stake: 0
p_model: 0.38
EV: -0.221
grade: C
cat: TOTALS
sources: https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.espn.com/soccer/match/_/gameId/401874144/gremio-bolivar
reject: true
reason: Must-win home + open 1L make under the harder narrative
why: Mirror of O2.5; -EV
```

EV = 0.38 × 2.05 − 1 = **−0.221**. **DROP.**

---

### 4. Begge lag scorer: Ja @ 2.00 — **PLACE**

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Begge lag scorer: Ja
odds: 2.00
stake: 10
p_model: 0.53
EV: +0.060
grade: C
cat: BTTS
sources: https://www.espn.com/soccer/match/_/gameId/401874144/gremio-bolivar|https://www.espn.com/soccer/odds/_/gameId/401874159|https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.beinsports.com/en-us/soccer/conmebol-sudamericana/articles-video/video-bol%C3%ADvar-3-2-gremio-2026-07-24|https://www.sofascore.com/football/match/bolivar-gremio/BtcsjQc
reject: false
reason: 1L both scored; GRE open script; BOL attackers real; p 0.53 clears 0.04 bar at 2.00
why: Best non-HUB seat; diversification BTTS; NT Yes ≈ street (No is the juiced side on NT)
```

**Board:** Begge lag scorer Ja **2.00** / Nei **1.60**.  
Also: Club Bolivar Totalt 0.5 Over **1.82** / Under **1.75** → market ≈ coin-flip Bolívar scores; GRE to score is short (clean sheet for BOL @ 5.7).

**Facts for Yes:**

1. **1L both scored** (3–2) — same pairing, already mutual threat.
2. **Grêmio must win** → sustained pressure, high shot volume expected; late desperation if level/behind on night.
3. **Grêmio recent games both scored often** (Flu 1–1, Bolívar 3–2, Mirassol 2–1, Corinthians 1–3).
4. **Bolívar have scorers** who already beat this defense (Cauteruccio, Matheus, Asprilla); transition goals when GRE push fullbacks.
5. NT **Bolívar O0.5 @ 1.82** is not a heavy underdog price for an away goal.

**Against Yes:**

1. Bolívar may **park bus** with 3–2 lead; altitude scoring boost gone.
2. SG bet-builder leans **BTTS No** (entertainment tipster — discount).
3. Correlation risk with GRE win-to-nil 1–0 script (common must-win grind).

**p_model build:**

- P(GRE scores) ≈ **0.88** (home must-win; CS for BOL @ 5.7)
- P(BOL scores) ≈ **0.52** (board O0.5 1.82 raw ~55%; discount for bunker → 0.50–0.54)
- Naive independent BTTS ≈ 0.88 × 0.52 ≈ **0.46**
- Positive correlation (open game / counters when GRE attack) → add ~0.05–0.08 → **0.51–0.54**

Use mid **0.53** (conservative vs tipster extremes; not 0.58+).  
EV = 0.53 × 2.00 − 1 = **+0.060**.  
Range: 0.50 → EV 0.00 | 0.55 → EV +0.10. Base clears **0.04** place bar.

**Stake:** **10** (min / band; grade C only).  
**Do not also place** O2.5 or HUB (same-match correlation / −EV HUB).

---

### 5. Begge lag scorer: Nei @ 1.60 — **REJECT**

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Begge lag scorer: Nei
odds: 1.60
stake: 0
p_model: 0.47
EV: -0.248
grade: C
cat: BTTS
sources: https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.espn.com/soccer/odds/_/gameId/401874159
reject: true
reason: Mirror of place seat; NT No short vs street ~1.73
why: Would need p_No ≥0.65 for +0.04; honest ~0.47
```

EV = 0.47 × 1.60 − 1 = **−0.248**. **DROP.**

---

### 6. Gremio team total O1.5 @ 1.37 — **REJECT** (thin +)

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Gremio FB Porto Alegrense RS Totalt 1.5: Over 1.5
odds: 1.37
stake: 0
p_model: 0.74
EV: +0.014
grade: C
cat: TEAM_TOTAL
sources: https://www.espn.com/soccer/odds/_/gameId/401874159|https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/
reject: true
reason: Directionally correct must-win 2+ GRE goals often, but EV only ~+0.01 under place bar
why: Prefer BTTS Yes at better price; do not stack same match
```

Implied 0.730. p_model **0.74** (range 0.70–0.78).  
EV = 0.74 × 1.37 − 1 = **+0.014** &lt; explore comfort without fat edge. **DROP** (BTTS is cleaner +EV).

---

### 7. Gremio team total O2.5 @ 2.15 — **REJECT**

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Gremio FB Porto Alegrense RS Totalt 2.5: Over 2.5
odds: 2.15
stake: 0
p_model: 0.40
EV: -0.140
grade: C
cat: TEAM_TOTAL
sources: https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/
reject: true
reason: GRE rarely covers multi-goal thrash; SG -1.5 fail streak narrative
why: 3+ GRE goals p ~0.38–0.42; -EV
```

EV = 0.40 × 2.15 − 1 = **−0.140**. **DROP.**

---

### 8. Handikap 3-veis 0:1 Gremio @ 1.80 — **REJECT**

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Handikap 3-veis 0:1: Gremio FB Porto Alegrense RS 0:1
odds: 1.80
stake: 0
p_model: 0.50
EV: -0.100
grade: C
cat: HC
sources: https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.espn.com/soccer/odds/_/gameId/401874159
reject: true
reason: Win-by-2+; GRE fail -1.5 often per SG; 1-0/2-1 scripts common for must-win
why: User-flagged mid HC — checked, no edge at honest p
```

**Interpretation:** 0:1 three-way → **Grêmio −1** → selection wins only if Grêmio win by **2+**. (Uavgjort 0:1 = win by exactly 1 @ 3.70; Bolivar 0:1 = Grêmio fail to win by ≥1 i.e. X2 @ 3.45.)

SG: Bolívar +1.5 covered long streak; Grêmio −1.5 failed 6 straight / 18 of 20. AH −1.5 ~1.82 street ≈ NT 1.80.

**p_model** win-by-2+ **0.50** (range 0.46–0.54) — not above implied 0.556.  
EV = 0.50 × 1.80 − 1 = **−0.100**. **DROP.**  
(Note: Uavgjort 0:1 @ 3.70 win-by-1 is a high-variance side market; not modeled as placeable without sharper CS data.)

---

## EV / stake calculations (calculator)

| Bet | Odds | Est. p | EV | Stake | Cat | Action |
|-----|------|--------|-----|-------|-----|--------|
| HUB Gremio | 1.25 | 0.76 | −0.050 | 0 | HUB | DROP |
| O2.5 | 1.60 | 0.62 | −0.008 | 0 | TOTALS | DROP |
| U2.5 | 2.05 | 0.38 | −0.221 | 0 | TOTALS | DROP |
| **BTTS Ja** | **2.00** | **0.53** | **+0.060** | **10** | **BTTS** | **PLACE** |
| BTTS Nei | 1.60 | 0.47 | −0.248 | 0 | BTTS | DROP |
| GRE TT O1.5 | 1.37 | 0.74 | +0.014 | 0 | TEAM_TOTAL | DROP |
| GRE TT O2.5 | 2.15 | 0.40 | −0.140 | 0 | TEAM_TOTAL | DROP |
| HC 0:1 Gremio | 1.80 | 0.50 | −0.100 | 0 | HC | DROP |

EV/Stake calculations complete. Ready for portfolio construction by mutator (this seat does not log).

---

## Portfolio note for mutator

```
match: Gremio FB Porto Alegrense RS vs Club Bolivar
selection: Begge lag scorer: Ja
odds: 2.00
stake: 10
p_model: 0.53
EV: +0.060
grade: C
cat: BTTS
kickoff: 2026-07-31 00:00
sources: https://www.espn.com/soccer/match/_/gameId/401874144/gremio-bolivar|https://www.espn.com/soccer/odds/_/gameId/401874159|https://www.sportsgambler.com/betting-tips/football/gremio-vs-bolivar-prediction-lineups-odds-2026-07-30/|https://www.beinsports.com/en-us/soccer/conmebol-sudamericana/articles-video/video-bol%C3%ADvar-3-2-gremio-2026-07-24|https://www.sofascore.com/football/match/bolivar-gremio/BtcsjQc
reject: false
```

**Correlation warning:** Do not pair with HUB Gremio, O2.5, or GRE TT overs in same ticket/portfolio block without correlation budget.

**Risk flags:** Grade C only; Bolívar bunker script can kill BTTS; incomplete confirmed XI/injury sheet; first-leg open profile may not fully transfer to sea level.

---

## Research integrity

- Live web **attempted and used** (ESPN 1L + odds, SportsGambler preview/odds/form, Sofascore context, beIN 1L recap).  
- Competition verified as **Sudamericana playoff 2L**, not Libertadores.  
- Honest p_models; **1 placeable**, **0 forced second seat**.  
- No ledger mutations by this seat.
