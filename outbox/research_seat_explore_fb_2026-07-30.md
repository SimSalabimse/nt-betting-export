# Research seat — Football EXPLORE (DNB / HC / TEAM_PROP) — 2026-07-30

**Role:** research-seat (read-only) — under-sampled market types  
**Desk learning goal:** first **DNB** (0 historical) + more **football HC** (only 1 historical)  
**Board:** `collection_20260730_180755.json` | KO window ~19:00 Oslo  
**Phase:** 1A | stake fixed **10** | explore EV bar **≥0.02** if sources solid (normal place ~0.04+)  
**Discipline:** Honest `p_model`; prefer DROP on thin/invented edge. **Max 1–2 placeable** from this seat.  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / ledger / bet_log edits.

**DNB EV note:** `Uavgjort tilbakebetales` refunds stake on draw.  
Capital EV = `p_win × odds + p_draw × 1 − 1` (not the naive HUB-style `p_win × odds − 1`).  
`p_model` below = **90′ team-win probability**; draw mass stated separately.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Hradec Kralove vs Tromsø | Uavgjort tilbakebetales: Tromsø | 1.48 | 0 | 0.33 | **−0.242** | C | DNB | **true** | Chase away after 0–1 1L; needs ~0.50 win p for +EV @ 1.48 |
| 2 | Hradec Kralove vs Tromsø | Uavgjort tilbakebetales: Hradec Kralove | 2.30 | **10** | 0.38 | **+0.144** | C | DNB | **false** | Home + 1–0 agg + form; best first-ever DNB sample |
| 3 | VMFD Zalgiris Vilnius vs Dinamo Tbilisi | Handikap 3-veis 0:1: Dinamo Tbilisi +1 | 1.85 | **10** | 0.58 | **+0.073** | C | HC | **false** | 3–0 1L cushion → X2-equivalent script; clears explore bar |
| 4 | Brann vs Universitatea Cluj | Brann scorer i begge omganger: Ja | 1.87 | 0 | 0.44 | **−0.177** | C | TEAM_PROP | **true** | Both-halves rate ~30–40%; no clear edge vs 53.5% implied |

**Placeable from this seat (2) — learning priority DNB + HC:**  
1. **Hradec Kralove vs Tromsø** — `Uavgjort tilbakebetales: Hradec Kralove` @ **2.30** stake **10**  
2. **VMFD Zalgiris Vilnius vs Dinamo Tbilisi** — `Handikap 3-veis 0:1: Dinamo Tbilisi +1` @ **1.85** stake **10**  

Combined new risk if both placed: **20 NOK**. Both grade **C** (explore / first-family).  
**Not placeable:** Tromsø DNB (negative EV), Brann both-halves (no edge).

---

## Candidate detail

### 1. Hradec Kralove vs Tromsø — DNB Tromsø @ 1.48 — **REJECT**

```
match: Hradec Kralove vs Tromsø
selection: Uavgjort tilbakebetales: Tromsø
odds: 1.48
stake: 0
p_model: 0.33
p_draw_assumed: 0.27
EV: -0.242
grade: C
cat: DNB
sources: https://www.sportytrader.com/en/betting-tips/hradec-kralove-tromso-il-361874/|https://www.uefa.com/uefaeuropaleague/match/2048751--hradec-kralove-vs-tromso/|https://www.uefa.com/uefaeuropaleague/match/2048743--tromso-vs-hradec-kralove/
reject: true
reason: Short DNB on away chaser; honest win p ~0.30–0.34 vs price that needs ~0.50
why: First leg Tromsø 0-1 Hradec (van Buren 85'); Hradec home streak + lead; ST model Tromsø win ~27%
```

**Board (collection_20260730_180755):** HUB H 3.10 / D 3.60 / T 2.00 | DNB H 2.30 / T **1.48** | KO 19:00 +02.

**Facts:** UEFA EL Q2 2L at Malsovicka Arena. 1L Romssa Arena 0–1. Hradec: 6 competitive home wins streak; weekend 2–1 Pardubice. Tromsø: missed pen 1L; Eliteserien form OK away (e.g. 4–1 HamKam) but failed to score at home in 1L.

**Model sources:** Sportytrader 1X2 ≈ H **49.1%** / D **24.0%** / T **26.9%**; tip U2.5 (cagey 1L profile). Market still ~coin-flip on Tromsø ML (~2.12–2.19 books / NT 2.00) — looks like public/Eliteserien juice, not true edge.

**Honest 90′ mass:** p_T **0.33**, p_D **0.27**, p_H **0.40**.  
EV_DNB_T = 0.33 × 1.48 + 0.27 − 1 = **−0.242**.  
Break-even for EV≥0.02 @ 1.48 with p_D=0.27: p_T ≥ **0.507** — not supportable away after 0–1. **DROP** (do not force first DNB on the short side).

---

### 2. Hradec Kralove vs Tromsø — DNB Hradec @ 2.30 — **PLACE (first DNB)**

```
match: Hradec Kralove vs Tromsø
selection: Uavgjort tilbakebetales: Hradec Kralove
odds: 2.30
stake: 10
p_model: 0.38
p_draw_assumed: 0.27
EV: +0.144
grade: C
cat: DNB
sources: https://www.sportytrader.com/en/betting-tips/hradec-kralove-tromso-il-361874/|https://www.uefa.com/uefaeuropaleague/match/2048751--hradec-kralove-vs-tromso/|https://www.uefa.com/uefaeuropaleague/match/2048743--tromso-vs-hradec-kralove/|https://www.uefa.com/uefaeuropaleague/history/h2h/59878/53001/
reject: false
reason: Alt DNB only when better edge — clear; home + agg lead + form vs soft Tromsø ML market
why: Desk 0 DNB history; honest capital EV well above explore 0.02 and normal 0.04
```

**Why better than Tromsø DNB:** Same match, opposite side. Market overweights Tromsø; true mass tilts home protect/lead. Sportytrader raw H win ~49% is **upper bound** — we haircut for away quality + KO variance.

**Honest 90′ mass:** p_H **0.38** (range 0.35–0.42), p_D **0.27**, p_T **0.35**.  
EV = 0.38 × 2.30 + 0.27 − 1 = **+0.144**.  
Conservative stress (p_H=0.35, p_D=0.27): EV = **+0.075** still > 0.04.  
Ultra-stress (p_H=0.32, p_D=0.28): EV ≈ **+0.016** (borderline explore only) — not base case.

**Stake:** **10** (min; grade C first-family; do not size up).  
**Caveats:** Tromsø can still win 90′ on quality; late 1L goal variance; if Tromsø scores early, Hradec game-state flips. Grade C only.

**Aligns with sport_edges:** UECL/UEL qualifier preference for **DNB over raw ML** on marginal/agg-context spots; O2.5 deprioritized in cagey KO (ST also U2.5).

---

### 3. VMFD Zalgiris Vilnius vs Dinamo Tbilisi — HC Dinamo +1 @ 1.85 — **PLACE (HC sample)**

```
match: VMFD Zalgiris Vilnius vs Dinamo Tbilisi
selection: Handikap 3-veis 0:1: Dinamo Tbilisi +1
odds: 1.85
stake: 10
p_model: 0.58
EV: +0.073
grade: C
cat: HC
sources: https://www.sportytrader.com/en/betting-tips/vmfd-zalgiris-dinamo-tbilisi-361944/|https://ghanasoccernet.com/latest-predictions/zalgiris-vs-dinamo-tbilisi-prediction-preview-h2h-and-team-news-30-07-26|https://www.forebet.com/en/football/matches/dinamo-tbilisi-zalgiris-2477593|https://kalshi.com/markets/kxuecladvance/conference-league-advance/kxuecladvance-26jul30zaltbi
reject: false
reason: 3-0 1L → manage tie; 3-way +1 wins on draw or Dinamo win (= X2); p~0.58 clears bar
why: Desk HC football under-sampled; script + multi-source X2 lean
```

**Board (verified collection):** HUB Z **1.85** / D **3.70** / Din **3.25** | Handikap 3-veis 0:1: Z −1 @ 3.20 / Uavgjort −1 @ 3.75 / **Dinamo Tbilisi +1 @ 1.85** | KO 19:00 +02.

**3-way +1 settle (important):** Dinamo +1 **wins** on Dinamo win **or** draw; **loses** on any Zalgiris 90′ win (1–0 goes to HC “Uavgjort −1”, 2+ to Zalgiris −1). Same win set as **X2** (no Asian push).

**Facts:** UECL Q2 2L. **1L Dinamo Tbilisi 3–0 Zalgiris** (three goals inside ~30′). Zalgiris must score ≥3 without reply for 90′ overturn (or 3–0 + ET path). Dinamo recent cup blip (0–1 Guria) irrelevant to 3–0 cushion. Zalgiris high-scoring domestic but conceded in last 5.

**Models / tips:** Sportytrader tip **Draw or Dinamo**; algorithm 1X2 Z 52.9% / D 11.8% / Din 35.3% (draw mass too low for park-bus 2L — treat algorithm as over-home). GhanaSoccernet: Dinamo win or draw, CS 1–1. Kalshi advance market heavily Dinamo (~88% advance) — aggregate not 90′, but confirms cushion narrative.

**Honest 90′ mass (cushion script):** p_Z_win **0.40**, p_draw **0.28**, p_Din **0.32** →  
**p_model (Dinamo +1)** = p_D + p_Din = **0.58** (range 0.55–0.62).  
EV = 0.58 × 1.85 − 1 = **+0.073**.  
Conservative 0.55: EV **+0.0175** (still ≥ explore 0.02 only at 0.55+; base 0.58 is the call).  
Vs board-normalized X2 ≈ 0.52 @ fair ~1.94: NT 1.85 is slight market-short, but **true** mass above market because of 3–0 script.

**Stake:** **10**.  
**Caveats:** Open game if Zalgiris score early; 3-way has no push on 1–0 home (full loss). Grade C.

---

### 4. Brann vs Universitatea Cluj — Brann both halves Yes @ 1.87 — **REJECT**

```
match: Brann vs Universitatea Cluj
selection: Brann scorer i begge omganger: Ja
odds: 1.87
stake: 0
p_model: 0.44
EV: -0.177
grade: C
cat: TEAM_PROP
sources: https://www.sportsgambler.com/betting-tips/football/brann-vs-universitatea-cluj-prediction-lineups-odds-2026-07-30/|https://www.sportytrader.com/en/betting-tips/sk-brann-universitatea-cluj-361915/|https://footystats.org/europe/sk-brann-vs-fc-universitatea-cluj-h2h-stats|https://oddspedia.com/us/soccer/brann-universitatea-cluj-2003582
reject: true
reason: Implied 53.5% vs both-halves base rates ~30–40%; no clear edge
why: Optional only if clear edge — not present; high-var TEAM_PROP
```

**Board:** HUB Brann 1.35 / D 4.70 / Cluj 6.90 | **Brann scorer i begge omganger: Ja 1.87 / Nei 1.77** | KO 19:00 +02.  
**Facts:** 1L **2–2** (agg level). Brann home favorite but recent 2–3 Valerenga home loss; Cluj competitive in 1L. SportsGambler main lean **Cluj AH +1.25** (tight game), not home blowout both-halves script.

**Rates:** Footystats sample Brann scored both halves **~30%**; Oddspedia ~**38–40%**. Home favorite + must-win-ish 2L lifts toward **0.42–0.48**, still short of 1/1.87.  
EV @ 0.44: 0.44 × 1.87 − 1 = **−0.177**. **DROP.**

---

## EV / stake table (calculator)

| Bet | Odds | Est. p (settle-win) | EV | Stake | Category | Rationale |
|-----|------|---------------------|-----|-------|----------|-----------|
| DNB Tromsø | 1.48 | 0.33 win + 0.27 push | **−0.242** | 0 | DNB | Away chase; short price |
| DNB Hradec | 2.30 | 0.38 win + 0.27 push | **+0.144** | **10** | DNB | **PLACE** — first DNB |
| Dinamo +1 (3w) | 1.85 | 0.58 | **+0.073** | **10** | HC | **PLACE** — HC sample |
| Brann both halves Ja | 1.87 | 0.44 | **−0.177** | 0 | TEAM_PROP | No edge |

EV/stake calculations complete. Ready for portfolio construction (orchestrator). **No ledger writes from this seat.**

---

## Portfolio note for orchestrator

- Prefer these **two** if desk wants under-sampled family exposure; both grade C.  
- If only **one** slot: take **Hradec DNB** (0 DNB history + higher EV).  
- If HC priority over DNB: take **Dinamo +1**.  
- Do **not** force Tromsø DNB for “first DNB” optics — EV is clearly negative.  
- Correlation: two different matches, both 19:00 European qualifiers — mild same-hour clustering only; OK for 2×10.
