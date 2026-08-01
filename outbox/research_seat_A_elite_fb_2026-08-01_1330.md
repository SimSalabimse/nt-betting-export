# Research seat A — Elite club friendlies FB | 2026-08-01 13:30–18:00 Oslo

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Board:** `data/odds/collections/collection_20260801_132240.json`  
**Window:** 2026-08-01 **13:30–18:00** Europe/Oslo · prematch club friendlies (big clubs)  
**Mandate:** EV = p×odds−1 > 0 place · **match-specific sources only** · **NO dog+HC autopilot** · prefer HUB/ML/totals/BTTS when edge · **max 2 placeables**  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / bankroll edits  

**Placeable count this seat: 1 / 2**

| Decision | Match | Exact NT selection | Odds | p_model | EV | cat | structure |
|----------|-------|-------------------|------|---------|-----|-----|----------|
| **PLACE** | Manchester City - Inter | **Inter** | **2.75** | **0.39** | **+0.073** | HUB | dog |
| DROP | Manchester City - Inter | Manchester City | 2.10 | 0.34 | −0.286 | HUB | fav |
| DROP | Manchester City - Inter | Over 2.5 | 1.35 | 0.70 | −0.055 | TOTAL | total |
| DROP | Manchester City - Inter | Ja *(BTTS)* | 1.35 | 0.55 | −0.258 | BTTS | total |
| DROP | Manchester City - Inter | Inter +1 | 1.65 | 0.58 | −0.043 | HC | dog |
| DROP | Manchester United - Atletico Madrid | Atletico Madrid | 2.65 | 0.36 | −0.046 | HUB | dog |
| DROP | Manchester United - Atletico Madrid | Manchester United | 2.25 | 0.40 | −0.100 | HUB | fav |
| DROP | Manchester United - Atletico Madrid | Ja *(BTTS)* | 1.48 | 0.64 | −0.053 | BTTS | total |
| DROP | Manchester United - Atletico Madrid | Over 2.5 | 1.52 | 0.62 | −0.058 | TOTAL | total |
| DROP | Real Madrid - Fiorentina | Real Madrid | 1.95 | 0.50 | −0.025 | HUB | fav |
| DROP | Real Madrid - Fiorentina | Over 2.5 | 1.40 | 0.58 | −0.188 | TOTAL | total |
| DROP | Real Madrid - Fiorentina | Ja *(BTTS)* | 1.40 | 0.58 | −0.188 | BTTS | total |
| DROP | Chelsea - Tottenham Hotspur | live any | — | — | — | LIVE | — |

**Why not 2 placeables:** Only City–Inter XI asymmetry clears an honest +EV bar after de-vig. MU–Atleti 1X2/BTTS/totals are fair-to-short (tips disagree on ML; BTTS/O2.5 need ~66–68% vs fair ~58–62%). Real totals @1.40 need ~71% vs models ~55–60%; Real ML ~fair/slight short vs Sports Mole 48%. Chelsea–Spurs already live (KO 11:45, board draw-heavy) — chaotic, out of prematch window. **No dog+HC forced** (Inter +1 / Atleti +1 / Fio +1 vetoed).

---

## Summary table (all researched)

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|-----------|--------|--------------|
| 1 | Manchester City - Inter | **Inter** | **2.75** | **10** | **0.39** | **+0.073** | B | HUB | dog | **false** | City youth/Maresca opener vs Inter senior core; market still City-fav |
| 2 | Manchester City - Inter | Manchester City | 2.10 | 0 | 0.34 | −0.286 | B | HUB | fav | **true** | Brand juice; Haaland/Dias/Rodri/WC cohort out |
| 3 | Manchester City - Inter | Over 2.5 | 1.35 | 0 | 0.70 | −0.055 | C | TOTAL | total | **true** | Algo ~71% < BE 0.741; competitive H2H low |
| 4 | Manchester City - Inter | Ja | 1.35 | 0 | 0.55 | −0.258 | C | BTTS | total | **true** | Fair BTTS ~52–55%; juice dead |
| 5 | Manchester City - Inter | Inter +1 | 1.65 | 0 | 0.58 | −0.043 | C | HC | dog | **true** | dog+HC veto; ML better thesis expression |
| 6 | Manchester United - Atletico Madrid | Atletico Madrid | 2.65 | 0 | 0.36 | −0.046 | C | HUB | dog | **true** | Fair ~0.34; ST leans MU 52% — no clear edge |
| 7 | Manchester United - Atletico Madrid | Ja | 1.48 | 0 | 0.64 | −0.053 | C | BTTS | total | **true** | Fair ~0.62; NT shorter than open books ~1.53 |
| 8 | Manchester United - Atletico Madrid | Over 2.5 | 1.52 | 0 | 0.62 | −0.058 | C | TOTAL | total | **true** | De-vig fair O ~0.59; need 0.658 |
| 9 | Real Madrid - Fiorentina | Real Madrid | 1.95 | 0 | 0.50 | −0.025 | B | HUB | fav | **true** | SM 48% / fair ~46% / BE 0.513 — no soft edge |
| 10 | Real Madrid - Fiorentina | Over 2.5 / Ja | 1.40 | 0 | 0.58 | −0.188 | C | TOTAL/BTTS | total | **true** | Need 0.714; models 55–60% |
| 11 | Chelsea - Tottenham Hotspur | live markets | live | 0 | — | — | D | LIVE | — | **true** | Live, chaotic; KO outside window |

---

## 1) Manchester City vs Inter — **PLACE Inter**

### Event

| Field | Value |
|-------|--------|
| match | Manchester City - Inter |
| KO | **2026-08-01 13:30** Europe/Oslo |
| venue | Kai Tak Sports Park, Hong Kong |
| competition | Internasjonal - Privatkamp (club friendly) |
| idfoevent | `8581991.1` |
| live (board) | false |

### Squad / script (match-specific)

| Side | Status | Notes |
|------|--------|-------|
| **City** | **Heavy absences** | Maresca **first match** post-Guardiola. Out/not travelled: **Haaland, Guéhi, Doku, Cherki, Anderson, Marmoush, Dias, Nunes**; **Rodri** back surgery; **Grealish** foot; **Stones sold to Inter**. Tour = youth + few seniors (**Donnarumma, Lewis, Gvardiol/Reis/Khusanov, Reijnders, Foden, Savinho, Monga, Mubamba**). |
| **Inter** | **Further along** | Chivu; already **16–0 SV Aasen** + **2–1 Karlsruhe** (Diouf late brace). Missing **Lautaro** (WC leave) + Stones not featuring vs old club. Core available: **Barella, Zielinski, Dimarco, Bisseck, Akanji (per MT XI), Diouf, Esposito**. |

Independent previews (SI, Yahoo/Football Faithful, MightyTips) converge: Inter better prepared; City B/youth XI; SI scoreline **City 1–2 Inter**.

### NT board (collection_20260801_132240)

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| HUB | Manchester City | 2.10 |
| HUB | Uavgjort | 3.60 |
| HUB | **Inter** | **2.75** |
| Handikap 3-veis 0:1 | Manchester City -1 | 3.80 |
| Handikap 3-veis 0:1 | Uavgjort -1 | 4.00 |
| Handikap 3-veis 0:1 | Inter +1 | 1.65 |
| Totalt antall mål O/U 2.5 | Over 2.5 | 1.35 |
| Totalt antall mål O/U 2.5 | Under 2.5 | 2.65 |
| Totalt antall mål O/U 3.5 | Over 3.5 / Under 3.5 | 1.92 / 1.67 |
| Begge lag scorer | Ja / Nei | 1.35 / 2.95 |

### De-vig / break-evens

**HUB overround:** 1/2.1 + 1/3.6 + 1/2.75 = 0.4762 + 0.2778 + 0.3636 = **1.1176**  
→ fair **City ≈ 0.426** · **Draw ≈ 0.249** · **Inter ≈ 0.325**

**O/U 2.5:** 1/1.35 + 1/2.65 = 0.7407 + 0.3774 = **1.118** → fair **O ≈ 0.662** · **U ≈ 0.338**  
(Note: raw O implied 0.741 before de-vig — heavy juice on Over.)

**BTTS:** 1/1.35 + 1/2.95 = 0.7407 + 0.3390 = **1.080** → fair **Ja ≈ 0.686** (raw 0.741)

| Selection | Odds | BE EV=0 | BE EV=0.02 | BE EV=0.04 |
|-----------|------|---------|------------|------------|
| Inter | 2.75 | 0.364 | **0.371** | 0.378 |
| Manchester City | 2.10 | 0.476 | 0.486 | 0.495 |
| Over 2.5 | 1.35 | 0.741 | 0.756 | 0.770 |
| Ja (BTTS) | 1.35 | 0.741 | 0.756 | 0.770 |
| Inter +1 | 1.65 | 0.606 | 0.618 | 0.630 |

Open-market drift (Sportytrader): City opened **~1.50** → pre-match **~2.27**; Inter **~5.5 → ~2.9** — money/info already moving **away from City brand fav**.

### Model (honest)

| Selection | p_model (base) | range | EV base | Call |
|-----------|----------------|-------|---------|------|
| **Inter** | **0.39** | 0.35–0.43 | **+0.073** | **PLACE** |
| City | 0.34 | 0.30–0.38 | −0.286 | DROP |
| Draw | 0.27 | 0.24–0.30 | −0.028 | DROP |
| Over 2.5 | 0.70 | 0.65–0.74 | −0.055 | DROP |
| BTTS Ja | 0.55 | 0.50–0.60 | −0.258 | DROP |
| Inter +1 | 0.58 | 0.54–0.62 | −0.043 | DROP (dog+HC) |

**Why Inter +EV:**  
1. **XI quality gap this day**, not name value — City academy-heavy vs Inter first-team midfield spine.  
2. **Prep gap** — Inter two friendlies (one high-scoring warm-up + competitive 2–1); City first under Maresca.  
3. **Price lag** — NT still City slight fav @2.10; fair market only ~32.5% Inter; model **+6–7 pp** on Inter from match news.  
4. Competitive H2H (0–0, 1–0 City) is **senior-XI history** — not this squad.  
5. Express via **ML not HC** — Inter +1 fails EV and hits dog+HC ban.

```
match: Manchester City - Inter
selection: Inter
odds: 2.75
stake: 10
p_model: 0.39
EV: +0.073
grade: B
cat: HUB
structure: dog
sources: https://ca.sports.yahoo.com/news/manchester-city-vs-inter-milan-062500131.html|https://www.si.com/soccer/man-city-vs-inter-milan-friendly-preview-predictions-lineups-8-1-26|https://www.mightytips.com/football-predictions/manchester-city-vs-inter-prediction-01-08-2026/|https://www.sportytrader.com/en/betting-tips/manchester-city-inter-milan-362446/
reject: false
reason: Youth/Maresca City XI vs Inter senior core; p 0.39 > BE 0.364; EV +7.3%
```

```
match: Manchester City - Inter
selection: Over 2.5
odds: 1.35
stake: 0
p_model: 0.70
EV: -0.055
grade: C
cat: TOTAL
structure: total
sources: https://www.sportytrader.com/en/betting-tips/manchester-city-inter-milan-362446/|https://www.si.com/soccer/man-city-vs-inter-milan-friendly-preview-predictions-lineups-8-1-26
reject: true
reason: ST O2.5 ~71% < BE 74%; competitive H2H low-scoring risk
```

```
match: Manchester City - Inter
selection: Ja
odds: 1.35
stake: 0
p_model: 0.55
EV: -0.258
grade: C
cat: BTTS
structure: total
sources: https://www.sportytrader.com/en/betting-tips/manchester-city-inter-milan-362446/
reject: true
reason: ST BTTS ~52%; need 74% at 1.35
```

```
match: Manchester City - Inter
selection: Inter +1
odds: 1.65
stake: 0
p_model: 0.58
EV: -0.043
grade: C
cat: HC
structure: dog
sources: https://www.si.com/soccer/man-city-vs-inter-milan-friendly-preview-predictions-lineups-8-1-26
reject: true
reason: dog+HC autopilot ban; EV≤0; use Inter ML instead
```

---

## 2) Manchester United vs Atletico Madrid — all DROP

### Event

| Field | Value |
|-------|--------|
| match | Manchester United - Atletico Madrid |
| KO | **2026-08-01 15:00** Europe/Oslo |
| venue | Strawberry Arena, Stockholm (Snapdragon Cup) |
| competition | Internasjonal - Privatkamp |
| idfoevent | `8581992.1` |
| live | false |

### Form / news (match-specific)

| Side | Preseason | Notes |
|------|-----------|-------|
| **MU** | L 0–1 Wrexham · W 5–0 Rosenborg | Carrick; academy spotlight (e.g. JJ Gabriel); senior defence incomplete; WC absences (e.g. Martínez, Rashford per Sportskeeda). More friendlies lined (PSG, Leeds, Milan). |
| **Atleti** | W 4–1 Getafe (Lookman brace) | Early preseason; next face City/Marseille. WC absences (Álvarez, Baena cited). |

Tips split: Sportytrader **BTTS** (algo MU win **52%** / O2.5 **64%** / BTTS **63%**); Sportskeeda **Atleti 1–2** + BTTS + O2.5.

### NT board

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| HUB | Manchester United | 2.25 |
| HUB | Uavgjort | 3.35 |
| HUB | Atletico Madrid | 2.65 |
| Handikap 3-veis 0:1 | MU -1 / Uavgjort -1 / Atleti +1 | 4.30 / 4.10 / 1.55 |
| O/U 1.5 | Over / Under | 1.15 / 4.00 |
| O/U 2.5 | Over / Under | 1.52 / 2.15 |
| O/U 3.5 | Over / Under | 2.30 / 1.45 |
| Begge lag scorer | Ja / Nei | 1.48 / 2.45 |

### De-vig / BE

**HUB:** 1/2.25 + 1/3.35 + 1/2.65 = **1.120** → fair **MU 0.397 · D 0.266 · Atleti 0.337**  
**O/U 2.5:** fair **O ≈ 0.586 · U ≈ 0.414**  
**BTTS:** fair **Ja ≈ 0.623**

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| Atletico Madrid | 2.65 | 0.377 | 0.385 |
| Manchester United | 2.25 | 0.444 | 0.453 |
| Over 2.5 | 1.52 | 0.658 | 0.671 |
| Ja (BTTS) | 1.48 | 0.676 | 0.689 |

### Model

| Selection | p_model | EV | Call |
|-----------|---------|-----|------|
| Atleti | 0.36 | −0.046 | DROP |
| MU | 0.40 | −0.100 | DROP |
| O2.5 | 0.62 | −0.058 | DROP |
| BTTS Ja | 0.64 | −0.053 | DROP |
| Atleti +1 | — | — | DROP (dog+HC) |

**Reject rationale:** No consensus ML edge (ST MU-lean vs SK Atleti-lean). Totals/BTTS stories (open preseason, incomplete MU defence) are real but **price already embeds them** — NT BTTS 1.48 is *shorter* than Sportytrader’s 1.53 reference; O2.5 fair ~59% vs BE 66%. Friendly variance high — need clearer misprice.

```
match: Manchester United - Atletico Madrid
selection: Ja
odds: 1.48
stake: 0
p_model: 0.64
EV: -0.053
grade: C
cat: BTTS
structure: total
sources: https://www.sportytrader.com/en/betting-tips/manchester-united-atletico-madrid-362247/|https://www.sportskeeda.com/football/manchester-united-vs-atletico-madrid-prediction-betting-tips-august-1st-2026|https://www.manutd.com/en/matches/mens-team/manchester-united-v-atletico-de-madrid-friendly-20260801|https://www.bbc.com/sport/football/live/c62xn53ndy1t
reject: true
reason: Form supports goals but p~0.64 < BE 0.676; NT juice vs open books
```

```
match: Manchester United - Atletico Madrid
selection: Atletico Madrid
odds: 2.65
stake: 0
p_model: 0.36
EV: -0.046
grade: C
cat: HUB
structure: dog
sources: https://www.sportskeeda.com/football/manchester-united-vs-atletico-madrid-prediction-betting-tips-august-1st-2026|https://www.sportytrader.com/en/betting-tips/manchester-united-atletico-madrid-362247/
reject: true
reason: Fair ~0.34; ST 37% Atleti — no solid edge over brand-balanced market
```

---

## 3) Real Madrid vs Fiorentina — all DROP

### Event

| Field | Value |
|-------|--------|
| match | Real Madrid - Fiorentina |
| KO | **2026-08-01 18:00** Europe/Oslo |
| venue | Sportpark / Wörthersee area, Klagenfurt (Austria) |
| competition | Internasjonal - Privatkamp |
| idfoevent | `8581994.1` |
| live | false |

### Form / news

| Side | Preseason | Notes |
|------|-----------|-------|
| **Real** | W 4–1 Leganés (also Alcorcón cited SI) | Mourinho; 21-man roster. WC cohort mostly off. Available: **Valverde, Güler, Camavinga, Alexander-Arnold, Lunin, Dumfries, Espí**. Out/nursing: Militão, Courtois, Asencio; Rodrygo longer-term. |
| **Fiorentina** | W Watford 1–0 · L QPR 2–3 · W Gubbio 1–0 · W reserves 8–1 | Grosso new coach; mid-table / relegation-scrape prior season. De Gea / Kean / Dragusin type names available per SI. |

SI prediction **Real 2–1**. Sportytrader tip **BTTS** (algo Real **54%**, O2.5 **56%**, BTTS **55%**). Sports Mole: Real **48%** / D **23%** / Fio **29%**; BTTS **60%**; O2.5 **59%**.

### NT board

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| HUB | Real Madrid | 1.95 |
| HUB | Uavgjort | 3.45 |
| HUB | Fiorentina | 3.15 |
| Handikap 3-veis 0:1 | Real -1 / Uavgjort -1 / Fio +1 | 3.35 / 3.90 / 1.77 |
| O/U 2.5 | Over / Under | 1.40 / 2.45 |
| O/U 3.5 | Over / Under | 2.00 / 1.62 |
| Begge lag scorer | Ja / Nei | 1.40 / 2.75 |

### De-vig / BE

**HUB:** 1/1.95 + 1/3.45 + 1/3.15 = **1.120** → fair **Real 0.458 · D 0.259 · Fio 0.283**  
**O/U 2.5:** fair **O ≈ 0.636** (raw O 0.714)  
**BTTS:** fair **Ja ≈ 0.663** (raw 0.714)

| Selection | Odds | BE EV=0 | BE EV=0.02 |
|-----------|------|---------|------------|
| Real Madrid | 1.95 | 0.513 | 0.523 |
| Over 2.5 | 1.40 | 0.714 | 0.729 |
| Ja (BTTS) | 1.40 | 0.714 | 0.729 |

### Model

| Selection | p_model | EV | Call |
|-----------|---------|-----|------|
| Real Madrid | 0.50 | −0.025 | DROP |
| Over 2.5 | 0.58 | −0.188 | DROP |
| BTTS Ja | 0.58 | −0.188 | DROP |
| Fio +1 | — | — | DROP (dog+HC) |

**Reject rationale:** Quality edge is real but **priced**. Blended win p ~0.48–0.52 vs BE **0.513** — no soft ML. Totals/BTTS @ **1.40** are pure juice traps vs SM/ST 55–60%.

```
match: Real Madrid - Fiorentina
selection: Real Madrid
odds: 1.95
stake: 0
p_model: 0.50
EV: -0.025
grade: B
cat: HUB
structure: fav
sources: https://www.si.com/soccer/real-madrid-vs-fiorentina-preview-predictions-lineups-8-1-26|https://www.sportytrader.com/en/betting-tips/real-madrid-fiorentina-362290/|https://www.sportsmole.co.uk/football/friendlies-1/real-madrid-vs-fiorentina_game_252802.html|https://www.espn.com/soccer/match/_/gameId/401888842/fiorentina-real-madrid
reject: true
reason: SM 48% / fair 46%; need ≥0.513 for EV0 — no edge
```

```
match: Real Madrid - Fiorentina
selection: Ja
odds: 1.40
stake: 0
p_model: 0.58
EV: -0.188
grade: C
cat: BTTS
structure: total
sources: https://www.sportytrader.com/en/betting-tips/real-madrid-fiorentina-362290/|https://www.sportsmole.co.uk/football/friendlies-1/real-madrid-vs-fiorentina_game_252802.html
reject: true
reason: Models 55–60% BTTS vs BE 71.4%
```

---

## 4) Optional Chelsea - Tottenham Hotspur — **SKIP (live / chaotic)**

| Field | Value |
|-------|--------|
| match | Chelsea - Tottenham Hotspur |
| KO | **2026-08-01 11:45** Oslo (**before** window start) |
| board | **is_live: true** |
| HUB sample | Chelsea 2.55 / **Uavgjort 1.52** / Tottenham **14.5** |
| O/U 2.5 | Over 2.05 / Under 1.62 |

Draw heavily backed live + Tottenham extreme price ⇒ score state already advanced / late. **Not +EV-clean**; mandate: only if still +EV and not chaotic. **No place.**

---

## Portfolio (this seat only — not logged)

| # | Match | Exact NT selection | Odds | stake | p_model | EV | cat | structure |
|---|-------|-------------------|------|-------|---------|-----|-----|----------|
| 1 | Manchester City - Inter | **Inter** | **2.75** | **10** | **0.39** | **+0.073** | HUB | dog |

**New risk if desk places:** 10 NOK · 1 category (HUB) · friendly variance elevated (grade B).  
**Second seat slot unused** — no second honest +EV without inventing p or dog+HC.

### Suggested append_pending (desk only — **not executed**)

```
append_pending 2026-08-01 "Manchester City - Inter" "Inter" 2.75 10 "p_model=0.39; EV=+0.073; structure=dog; cat=HUB; sources=https://ca.sports.yahoo.com/news/manchester-city-vs-inter-milan-062500131.html|https://www.si.com/soccer/man-city-vs-inter-milan-friendly-preview-predictions-lineups-8-1-26|https://www.mightytips.com/football-predictions/manchester-city-vs-inter-prediction-01-08-2026/|https://www.sportytrader.com/en/betting-tips/manchester-city-inter-milan-362446/"
```

---

## EV / stake calculations

| Bet | Odds | Est. Prob | EV | Rec. stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|------------------|-----------|----------|
| **Inter** | **2.75** | **0.39** | **+0.073** | **10** | City youth first XI vs Inter core; price lag | HUB |
| City ML | 2.10 | 0.34 | −0.286 | 0 | Brand misprice against | HUB |
| City–Inter O2.5 | 1.35 | 0.70 | −0.055 | 0 | Juice | TOTAL |
| City–Inter BTTS | 1.35 | 0.55 | −0.258 | 0 | Juice | BTTS |
| MU BTTS | 1.48 | 0.64 | −0.053 | 0 | Fair~0.62 | BTTS |
| MU O2.5 | 1.52 | 0.62 | −0.058 | 0 | Fair~0.59 | TOTAL |
| Atleti ML | 2.65 | 0.36 | −0.046 | 0 | Split tips | HUB |
| Real ML | 1.95 | 0.50 | −0.025 | 0 | ~fair | HUB |
| Real O2.5/BTTS | 1.40 | 0.58 | −0.188 | 0 | Juice trap | TOTAL/BTTS |

**EV/Stake calculations complete. Ready for portfolio construction or user confirmation.**

---

## Sources index (match URLs only)

**City–Inter:**  
- https://ca.sports.yahoo.com/news/manchester-city-vs-inter-milan-062500131.html  
- https://www.si.com/soccer/man-city-vs-inter-milan-friendly-preview-predictions-lineups-8-1-26  
- https://www.mightytips.com/football-predictions/manchester-city-vs-inter-prediction-01-08-2026/  
- https://www.sportytrader.com/en/betting-tips/manchester-city-inter-milan-362446/  

**MU–Atleti:**  
- https://www.sportytrader.com/en/betting-tips/manchester-united-atletico-madrid-362247/  
- https://www.sportskeeda.com/football/manchester-united-vs-atletico-madrid-prediction-betting-tips-august-1st-2026  
- https://www.manutd.com/en/matches/mens-team/manchester-united-v-atletico-de-madrid-friendly-20260801  
- https://www.bbc.com/sport/football/live/c62xn53ndy1t  
- https://www.espn.com/soccer/match/_/gameId/401869198/atletico-madrid-manchester-united  

**Real–Fiorentina:**  
- https://www.si.com/soccer/real-madrid-vs-fiorentina-preview-predictions-lineups-8-1-26  
- https://www.sportytrader.com/en/betting-tips/real-madrid-fiorentina-362290/  
- https://www.sportsmole.co.uk/football/friendlies-1/real-madrid-vs-fiorentina_game_252802.html  
- https://www.espn.com/soccer/match/_/gameId/401888842/fiorentina-real-madrid  

**Board:** `D:\Work\Code\GitHub\nt-betting-export\data\odds\collections\collection_20260801_132240.json`
