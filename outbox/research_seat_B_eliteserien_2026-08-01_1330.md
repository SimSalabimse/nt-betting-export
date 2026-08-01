# Research seat B — Norway Eliteserien (+ OBOS check) — 2026-08-01 13:30

**Role:** research-seat (read-only)  
**Board:** `data/odds/collections/collection_20260801_132240.json` (collected 2026-08-01T11:22:40Z)  
**Phase:** research only | min stake 10 NOK | EV = p_model × odds − 1  
**Discipline:** EV>0 place bar; prefer HUB/BTTS/totals; **NO dog+HC autopilot**; max **2** placeables  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log.csv / bankroll edits

---

## Summary table

| # | Match | KO | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|-----|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1a | Fredrikstad - Sandefjord | 16:00 | Fredrikstad | 2.30 | 0 | 0.41 | −0.057 | C | HUB | **true** | Dual drought; home H2H edge not enough vs 43.5% implied |
| 1b | Fredrikstad - Sandefjord | 16:00 | Uavgjort tilbakebetales: Fredrikstad | 1.62 | 0 | 0.42w/0.28d | −0.040 | C | DNB | **true** | DNB math fails at honest win+draw split |
| 1c | Fredrikstad - Sandefjord | 16:00 | Totalt antall mål - Over/Under 2.5: Under 2.5 | 2.00 | 10 | 0.54 | **+0.080** | C | TOTALS | **false** | Two worst attacks + H2H unders; λ≈2.3–2.5 |
| 1d | Fredrikstad - Sandefjord | 16:00 | Begge lag scorer: Nei | 2.20 | 0 | 0.47 | +0.034 | C | BTTS | **true** | Thin; correlated with U2.5 — prefer single total seat |
| 2a | Bryne - Strømsgodset | 17:00 | Strømsgodset | 1.95 | 0 | 0.48 | −0.064 | C | HUB | **true** | OBOS 4th vs 10th; form real but price ~fair/−EV |
| 2b | Bryne - Strømsgodset | 17:00 | Begge lag scorer: Ja | 1.38 | 0 | 0.70 | −0.034 | C | BTTS | **true** | Godset BTTS streak priced in at 1.38 |
| 2c | Bryne - Strømsgodset | 17:00 | Totalt antall mål - Over/Under 2.5: Over 2.5 | 1.38 | 0 | 0.70 | −0.034 | C | TOTALS | **true** | No edge over short over; U3.5 also near-fair |
| 3a | Start - Viking | 18:00 | Viking | 1.50 | 0 | 0.62 | −0.070 | C | HUB | **true** | **Short-chalk caution**; models ~51–64% vs 66.7% implied |
| 3b | Start - Viking | 18:00 | Uavgjort tilbakebetales: Viking | 1.18 | 0 | 0.62w/0.21d | −0.058 | C | DNB | **true** | Short DNB; no desk edge after juice |
| 3c | Start - Viking | 18:00 | Begge lag scorer: Ja | 1.62 | 10 | 0.65 | **+0.053** | C | BTTS | **false** | Viking 0 CS in 6; reverse 6–3; Start just scored |
| 3d | Start - Viking | 18:00 | Totalt antall mål - Over/Under 2.5: Over 2.5 | 1.47 | 0 | 0.64 | −0.059 | C | TOTALS | **true** | Expected total ~3 but O2.5 already short |
| 3e | Start - Viking | 18:00 | Handikap 3-veis 1:0: Viking -1 | 2.15 | 0 | 0.44 | −0.054 | C | HC | **true** | No dog/AH autopilot; cover-by-2 not +EV |

**Placeable seats from this set (2):**  
1. **Fredrikstad - Sandefjord** — `Totalt antall mål - Over/Under 2.5: Under 2.5` @ **2.00** stake **10**  
2. **Start - Viking** — `Begge lag scorer: Ja` @ **1.62** stake **10**  

Combined new risk if both placed: **20 NOK**. Both **grade C**. Diversification: TOTALS + BTTS (same sport, different markets/matches).

**League note:** Bryne–Strømsgodset is **Norge - OBOS-ligaen** on the board (not Eliteserien). Researched as Norway tier-2; no placeable edge found.

---

## Candidate detail

### 1. Fredrikstad - Sandefjord (Eliteserien, 16:00) — U2.5 **PLACE**

**Board HUB:** Fredrikstad 2.30 | Uavgjort 3.30 | Sandefjord 3.00  
**DNB (Uavgjort tilbakebetales):** Fredrikstad 1.62 | Sandefjord 2.05  
**Totals:** O2.5 1.75 / **U2.5 2.00** | BTTS Ja 1.58 / Nei 2.20

#### 1c. Totals Under 2.5 @ 2.00 — **PLACE**

```
match: Fredrikstad - Sandefjord
selection: Totalt antall mål - Over/Under 2.5: Under 2.5
odds: 2.00
stake: 10
p_model: 0.54
EV: +0.080
grade: C
cat: TOTALS
structure: TOTALS_U2.5
sources: https://www.sportsmole.co.uk/football/fredrikstad/preview/fredrikstad-vs-sandefjord-prediction-team-news-lineups_602167.html|https://www.mightytips.com/football-predictions/fredrikstad-vs-sandefjord-prediction-01-08-2026/|https://www.fotmob.com/matches/fredrikstad-vs-sandefjord/2eazfo|https://www.windrawwin.com/us/picks/norway-eliteserien/fredrikstad-v-sandefjord/856269/
reject: false
reason: Dual bottom-tier attacks + H2H under lean clear ~0.54 at even money
why: FFK blanked last 3 (0-7 GD); SF 13 GF / 14; 4/5 recent H2H ≤2 goals
```

**Facts (match-specific):**  
- Table: Sandefjord 11th **15 pts** (4-3-7, 13–20); Fredrikstad 12th **14 pts** (4-2-8, 15–27).  
- FFK form: **L L L** without a goal post-break (0–2 Lillestrøm, 0–1 Bodø/Glimt, 0–4 Rosenborg). Season GF among league-worst.  
- SF form: **only side winless last 6** (D2 L4); last: **0–3 home vs Bodø/Glimt**; four straight away L, agg **4–10**.  
- H2H: reverse **1–1** (25 May); prior league meetings often low (0–0, 1–0, 0–1); **4 of last 5 H2H ≤2.5**.  
- Injuries: FFK without Kvile (season), Sørløkk, Holm doubtful; SF without Loftesnes-Bjune.  
- Counter: SF have leaked heavily (13 conceded in last 6) and season O2.5 rates are elevated for both clubs historically — relegation six-pointer can open if first goal lands early.

**p_model rationale:** Combined expected goals ~**2.3–2.5** (two of the three lowest-scoring sides; FFK drought; SF away attack flat). Poisson-ish P(total ≤2 | λ≈2.4) ≈ **0.52–0.56**. Use mid **0.54** (not 0.58 — SF concession rate + desperation cuts the under).  
EV = 0.54 × 2.00 − 1 = **+0.080**.  
Stake **10** (min; grade C).

**Caveats:** If FFK’s attack finally clicks vs a soft SF back line, 2–1/3–1 scripts kill under. Not A/B.

#### 1a. HUB Fredrikstad @ 2.30 — DROP

```
match: Fredrikstad - Sandefjord
selection: Fredrikstad
odds: 2.30
stake: 0
p_model: 0.41
EV: -0.057
grade: C
cat: HUB
structure: HUB_HOME
sources: https://www.sportsmole.co.uk/football/fredrikstad/preview/fredrikstad-vs-sandefjord-prediction-team-news-lineups_602167.html|https://www.fotmob.com/matches/fredrikstad-vs-sandefjord/2eazfo
reject: true
reason: Home + H2H (unbeaten last 5 vs SF) real but 0 goals in 3 + last in xG → win p ~0.40–0.43
why: Implied 43.5%; Sports Mole 2-1 tip is narrative not price edge
```

EV = 0.41 × 2.30 − 1 = **−0.057**. **DROP.**

#### 1b. DNB Fredrikstad @ 1.62 — DROP

```
match: Fredrikstad - Sandefjord
selection: Uavgjort tilbakebetales: Fredrikstad
odds: 1.62
stake: 0
p_model: 0.42 (win) / 0.28 (draw)
EV: -0.040
grade: C
cat: DNB
structure: DNB_HOME
sources: https://www.sportsmole.co.uk/football/fredrikstad/preview/fredrikstad-vs-sandefjord-prediction-team-news-lineups_602167.html|https://www.mightytips.com/football-predictions/fredrikstad-vs-sandefjord-prediction-01-08-2026/
reject: true
reason: EV_DNB = p_w×1.62 + p_d×1 − 1 ≈ 0.42×1.62 + 0.28 − 1 = −0.04
why: Draw-heavy relegation scrap does not rescue short DNB
```

**DROP.**

#### 1d. BTTS Nei @ 2.20 — DROP (thin / correlated)

```
match: Fredrikstad - Sandefjord
selection: Begge lag scorer: Nei
odds: 2.20
stake: 0
p_model: 0.47
EV: +0.034
grade: C
cat: BTTS
structure: BTTS_NO
sources: https://www.mightytips.com/football-predictions/fredrikstad-vs-sandefjord-prediction-01-08-2026/|https://www.windrawwin.com/us/picks/norway-eliteserien/fredrikstad-v-sandefjord/856269/
reject: true
reason: +EV thin under bar; same-match goal correlation with placed U2.5
why: FFK blank risk high; SF still score ~1/6 games — Nei not clean enough for 2nd seat
```

---

### 2. Bryne - Strømsgodset (OBOS-ligaen, 17:00) — **ALL DROP**

**Board HUB:** Bryne 3.30 | Uavgjort 3.80 | Strømsgodset 1.95  
**DNB:** Bryne 2.40 | Strømsgodset 1.45  
**Totals:** O2.5 1.38 / U2.5 2.65 | O3.5 1.97 / U3.5 1.70 | BTTS Ja 1.38 / Nei 2.65

**Facts:**  
- Board tournament tag: **Norge - OBOS-ligaen** (1. divisjon), not Eliteserien.  
- Table context: Godset ~**4th / 29 pts** (8-5-2, ~42 GF); Bryne ~**10th / 20 pts** (6-2-7).  
- Godset: high-scoring (~2.8 GF/game), strong recent unbeaten stretch in division; BTTS-heavy.  
- Bryne: more low-event home profile (U3.5 lean in recent run); mid-table home dog.

#### 2a. HUB Strømsgodset @ 1.95 — DROP

```
match: Bryne - Strømsgodset
selection: Strømsgodset
odds: 1.95
stake: 0
p_model: 0.48
EV: -0.064
grade: C
cat: HUB
structure: HUB_AWAY
sources: https://scores24.live/en/soccer/m-02-08-2026-bryne-stromsgodset-prediction|https://www.forebet.com/en/football/matches/bryne-fk-stromsgodset-if-2449520|https://footywow.com/fixtures/1495895-bryne-vs-stromsgodset/
reject: true
reason: Quality/form gap priced; honest away win ~0.46–0.50 vs 51.3% implied
why: No dog HC; no forced Godset ML when EV negative
```

EV = 0.48 × 1.95 − 1 = **−0.064**. **DROP.**

#### 2b–2c. BTTS Ja / O2.5 @ 1.38 — DROP

Both need **≥0.725** for +EV. Godset attack + BTTS trends support ~0.68–0.72 → **fair to −EV**. U3.5 @ 1.70 needs ≥0.59; Bryne U3.5 streak vs Godset firepower → **~0.55–0.58**, no clear edge.

**No placeable from Bryne–Godset.**

---

### 3. Start - Viking (Eliteserien, 18:00) — BTTS Ja **PLACE**; chalk ML **DROP**

**Board HUB:** Start 5.20 | Uavgjort 4.80 | Viking 1.50  
**DNB:** Start 3.90 | Viking 1.18  
**Totals:** O2.5 1.47 / U2.5 2.55 | BTTS **Ja 1.62** / Nei 2.10  
**3-way HC:** Viking −1 @ 2.15 | Start +1 @ 2.55  
**Team:** Viking O1.5 mål @ 1.40

#### 3c. Begge lag scorer Ja @ 1.62 — **PLACE**

```
match: Start - Viking
selection: Begge lag scorer: Ja
odds: 1.62
stake: 10
p_model: 0.65
EV: +0.053
grade: C
cat: BTTS
structure: BTTS_YES
sources: https://www.sportsmole.co.uk/football/viking-fk/preview/start-vs-viking-fk-prediction-team-news-lineups_602084.html|https://www.sportytrader.com/en/betting-tips/start-viking-fk-362461/|https://www.foresportia.com/en/prediction/eliteserien/ik-start-viking-fk-2026-08-01/|https://scores24.live/en/soccer/m-01-08-2026-start-viking-prediction|https://www.windrawwin.com/us/picks/norway-eliteserien/ik-start-v-viking-fk/856272/
reject: false
reason: Viking 0 clean sheets in 6 + Start attack alive + reverse 6-3 supports ~0.65 BTTS
why: Prefer BTTS over short Viking ML; matches structure preference
```

**Facts (match-specific):**  
- Table: Viking **2nd, 34 pts** (11-1-2, 34–14, +20); Start **16th/bottom, 10 pts** (2-4-9, 16–34, −18).  
- Viking form: **W W L W W D** — recent **1–1 at Aalesund**; **no clean sheet in six**; title chase (1 pt behind Bodø with game in hand context).  
- Start form: **L W L L L W** — last: **2–1** late winner vs Kristiansund (must-win bottom scrap).  
- Reverse: **Viking 6–3 Start** (16 May) — both scored freely.  
- WhoScored/H2H lean: high goal H2H; Viking often score 3+ vs Start historically.  
- xG-style models: Start ~0.9 / Viking ~2.1, total ~3.0; BTTS model range **~56–73%** (use conservative band).  
- Sports Mole score call: **1–2** (implies BTTS). Sportytrader: **Viking win + BTTS**.

**p_model rationale:** P(Viking score) high (~0.85–0.90). P(Start score) elevated by home desperation + Viking CS drought (~0.58–0.65). Joint BTTS with positive correlation in open away-fav games → **0.63–0.67**. Use **0.65**.  
EV = 0.65 × 1.62 − 1 = **+0.053**.  
Stake **10** (min; grade C).

**Caveats:** Professional Viking game management + Start blank risk if they park bus after early Viking goal. Grade C only.

#### 3a. HUB Viking @ 1.50 — DROP (short chalk)

```
match: Start - Viking
selection: Viking
odds: 1.50
stake: 0
p_model: 0.62
EV: -0.070
grade: C
cat: HUB
structure: HUB_AWAY_CHALK
sources: https://www.sportsmole.co.uk/football/viking-fk/preview/start-vs-viking-fk-prediction-team-news-lineups_602084.html|https://statsultra.com/forecasts/norway-eliteserien/|https://www.foresportia.com/en/prediction/eliteserien/ik-start-viking-fk-2026-08-01/|https://www.sportytrader.com/en/betting-tips/start-viking-fk-362461/
reject: true
reason: Short chalk; external models ~51–64% win vs 66.7% implied; post-break wobble (loss Sarpsborg, draw Aalesund)
why: Quality gap real but not enough juice at 1.50
```

EV = 0.62 × 1.50 − 1 = **−0.070**. **DROP.**

#### 3b. DNB Viking @ 1.18 — DROP

```
match: Start - Viking
selection: Uavgjort tilbakebetales: Viking
odds: 1.18
stake: 0
p_model: 0.62 (win) / 0.21 (draw)
EV: -0.058
grade: C
cat: DNB
structure: DNB_AWAY_CHALK
sources: https://www.foresportia.com/en/prediction/eliteserien/ik-start-viking-fk-2026-08-01/|https://statsultra.com/forecasts/norway-eliteserien/
reject: true
reason: EV_DNB = 0.62×1.18 + 0.21 − 1 ≈ −0.06; short chalk refund market
why: No stake on 1.18 chalk
```

#### 3d. O2.5 @ 1.47 — DROP

```
match: Start - Viking
selection: Totalt antall mål - Over/Under 2.5: Over 2.5
odds: 1.47
stake: 0
p_model: 0.64
EV: -0.059
grade: C
cat: TOTALS
structure: TOTALS_O2.5
sources: https://www.foresportia.com/en/prediction/eliteserien/ik-start-viking-fk-2026-08-01/|https://www.sportsgambler.com/betting-tips/football/ik-start-vs-viking-prediction-lineups-odds-2026-08-01/
reject: true
reason: Expected total ~3.0 supports O2.5 ~0.60–0.66; price needs ≥0.68 for +EV
why: Prefer BTTS at better relative price than short O2.5
```

#### 3e. Viking −1 (3-veis) @ 2.15 — DROP

```
match: Start - Viking
selection: Handikap 3-veis 1:0: Viking -1
odds: 2.15
stake: 0
p_model: 0.44
EV: -0.054
grade: C
cat: HC
structure: HC_AWAY_-1
sources: https://www.mightytips.com/football-predictions/start-vs-viking-prediction-01-08-2026/|https://www.sportsmole.co.uk/football/viking-fk/preview/start-vs-viking-fk-prediction-team-news-lineups_602084.html
reject: true
reason: Cover-by-2 ~0.42–0.46; reverse 6-3 not a template for every away day; no HC autopilot
why: Discipline rule — researched HC, no edge
```

**Team total Viking O1.5 @ 1.40:** Poisson check with away λ≈2.0–2.2 → P(≥2)≈0.59–0.65 → **−EV** at 1.40. Not listed as placeable.

---

## Portfolio recommendation (research only)

| Seat | Match | Exact NT selection | Odds | p_model | EV | stake | cat | structure |
|------|-------|-------------------|------|---------|-----|-------|-----|-----------|
| 1 | Fredrikstad - Sandefjord | Totalt antall mål - Over/Under 2.5: Under 2.5 | 2.00 | 0.54 | +0.080 | 10 | TOTALS | TOTALS_U2.5 |
| 2 | Start - Viking | Begge lag scorer: Ja | 1.62 | 0.65 | +0.053 | 10 | BTTS | BTTS_YES |

**Notes strings (for future log if desk accepts):**  
1. `p_model=0.54; EV=+0.080; structure=TOTALS_U2.5; sources=https://www.sportsmole.co.uk/football/fredrikstad/preview/fredrikstad-vs-sandefjord-prediction-team-news-lineups_602167.html|https://www.mightytips.com/football-predictions/fredrikstad-vs-sandefjord-prediction-01-08-2026/|https://www.fotmob.com/matches/fredrikstad-vs-sandefjord/2eazfo|https://www.windrawwin.com/us/picks/norway-eliteserien/fredrikstad-v-sandefjord/856269/`  
2. `p_model=0.65; EV=+0.053; structure=BTTS_YES; sources=https://www.sportsmole.co.uk/football/viking-fk/preview/start-vs-viking-fk-prediction-team-news-lineups_602084.html|https://www.sportytrader.com/en/betting-tips/start-viking-fk-362461/|https://www.foresportia.com/en/prediction/eliteserien/ik-start-viking-fk-2026-08-01/|https://scores24.live/en/soccer/m-01-08-2026-start-viking-prediction|https://www.windrawwin.com/us/picks/norway-eliteserien/ik-start-v-viking-fk/856272/`

**Explicit drops:** all Bryne–Godset markets; Viking ML/DNB/HC; FFK ML/DNB; FFK BTTS Nei (thin/correlated).

---

## Calculator table (analyzed bets)

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| FFK-SF Under 2.5 | 2.00 | 0.54 | +0.080 | 10 | Dual attack drought + H2H under | TOTALS |
| Start-Viking BTTS Ja | 1.62 | 0.65 | +0.053 | 10 | No CS streak + open reverse script | BTTS |
| FFK HUB | 2.30 | 0.41 | −0.057 | 0 | Drought kills home ML | HUB |
| Viking HUB | 1.50 | 0.62 | −0.070 | 0 | Short chalk | HUB |
| Godset HUB | 1.95 | 0.48 | −0.064 | 0 | Fair/−EV away fav | HUB |

EV/ Stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Research-seat status

- **Stage:** Stage 2 deep research complete for 3 candidates  
- **Web:** live sources attached (no NO_WEB)  
- **Placeables:** 2 / max 2  
- **Ledger:** **no mutations** (read-only seat)  
- **File:** `outbox/research_seat_B_eliteserien_2026-08-01_1330.md`
