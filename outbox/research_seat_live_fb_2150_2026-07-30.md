# Research seat — LIVE European football — 2026-07-30 ~21:50 desk window

**Role:** research-seat (read-only)  
**Scope:** late-board LIVE UEFA quals candidates only  
**Phase:** live high-bar | min stake 10 NOK | max **1** placeable  
**Discipline:** Prefer **DROP if unclear**. Score/minute mandatory. No invented edge.  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / ledger / bet_log.csv edits.

**Live verify (web, multi-source):** BBC Sport, LiveScore, Sofascore, Flashscore — 2026-07-30.

---

## Live state NOW

| Match | Comp | State | Minute | Score | Agg | Key events |
|-------|------|-------|--------|-------|-----|------------|
| Anderlecht vs Hammarby | UEL Q2 2L | **LIVE** | **HT** | **0–1** | **1–2** | Abraham 2' goal; Abraham YC 27'; Anderlecht 0 SOT 1H |
| Ferencvaros vs Twente | UEL Q2 2L | **LIVE** | **HT** | **1–0** | **3–1** | Raemaekers pen 22'; **Rommens RED ~33–36' (FTC 10 men)** |
| Braga vs Zeleznicar Pancevo | UECL Q2 2L | **LIVE** | **~27'** | **0–0** | **1–0** | Early 0–0; yellows only so far |

First legs: Hammarby 1–1 Anderlecht | Twente 1–2 Ferencvaros | Braga lead 1–0 agg (1L).

---

## Summary table

| # | Match | Selection (board) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|-------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1a | Anderlecht vs Hammarby | HUB: Hammarby | ~1.52 | 0 | 0.52 | **−0.210** | C | HUB | **true** | 0–1 HT helps but 1.52 needs ~0.69; home chase + draw mass |
| 1b | Anderlecht vs Hammarby | Totalt O/U 2.5: Under 2.5 | ~1.62 | 0 | 0.58 | **−0.060** | C | TOTALS | **true** | 1 goal + 45' left + desperate home attack → thin/neg |
| 1c | Anderlecht vs Hammarby | Begge lag scorer: Ja | ~1.52 | 0 | 0.55 | **−0.164** | C | BTTS | **true** | Narrative OK but 0 SOT Anderlecht + short price |
| 2a | Ferencvaros vs Twente | HUB 1X2 (~2.45/2.75/2.85 band) | mid | 0 | — | — | C | HUB | **true** | 10-men lead + agg cushion = chaos; no clean mid-odds edge |
| 2b | Ferencvaros vs Twente | U/O 2.5 | n/s live | 0 | — | — | C | TOTALS | **true** | Red skews total either way; board price not confirmed live |
| 3a | Braga vs Zeleznicar | HUB: Braga (short) | short | 0 | — | — | C | HUB | **true** | Juice + still 0–0 early; no live edge |
| 3b | Braga vs Zeleznicar | Totalt O/U 2.5: Under 2.5 | ~1.60 | 0 | 0.55 | **−0.120** | C | TOTALS | **true** | Only ~27' played; too much time left vs 1.60 |
| 4 | Cards-like (any) | mid-odds 1.45–2.20 | — | 0 | — | — | C | CARDS | **true** | No board mid-odds cards line with clean narrative |

**Placeable seats from this set: 0**  
**Combined new risk if placed: 0 NOK**

---

## Candidate detail

### 1. Anderlecht vs Hammarby — score-aware only — **ALL DROP**

**Live (HT):** Anderlecht **0–1** Hammarby (P. Abraham **2'**). Agg **1–2** Hammarby. Abraham YC 27'.  
**1H stats (Flashscore):** Poss ~56–44 Anderlecht; shots 4–6; **SOT 0–2**. Home failed to register on target first half.  
**Live 1X2 snapshot (Flashscore HT):** Anderlecht ~**2.45** / X ~**3.30** / Hammarby ~**2.85** — market already prices home comeback risk; board HUB Hammarby **~1.52 is short vs live fair**.

#### 1a. HUB Hammarby @ ~1.52

```
match: Anderlecht vs Hammarby
selection: HUB: Hammarby
odds: 1.52
stake: 0
p_model: 0.52
EV: -0.210
grade: C
cat: HUB
sources: https://www.bbc.com/sport/football/live/cly5q37e4dxt|https://www.livescore.com/en/football/europa-league/europa-league-qualification/anderlecht-vs-hammarby-if/1792156/|https://www.sofascore.com/football/match/rsc-anderlecht-hammarby-if/iKsaib|https://www.flashscore.com/match/football/anderlecht-vslqAKNo/hammarby-SQsg3nME/
reject: true
reason: Score helps Hammarby but 1.52 implies 65.8%; honest 90' away-win from 0-1 HT ~0.48-0.55; Anderlecht must attack
why: LIVE HT 0-1 agg 1-2; board price stale/short vs live 2.85-class ML
```

**Script:** Away lead + away goal already on board (agg). Anderlecht **must** score to force ET or win; 2H home pressure real. Hammarby can manage but draw (1–1 night → agg 2–2) is a large live outcome mass.  
**p_model (Hammarby 90' win):** **0.52** (range 0.48–0.55).  
EV = 0.52 × 1.52 − 1 = **−0.210**. Break-even for EV≥0.05 needs p≥**0.691**. **DROP.**

#### 1b. Under 2.5 @ ~1.62

```
match: Anderlecht vs Hammarby
selection: Totalt antall mål O/U 2.5: Under 2.5
odds: 1.62
stake: 0
p_model: 0.58
EV: -0.060
grade: C
cat: TOTALS
sources: https://www.bbc.com/sport/football/live/cly5q37e4dxt|https://www.flashscore.com/match/football/anderlecht-vslqAKNo/hammarby-SQsg3nME/
reject: true
reason: 1 goal already; 45' left with home desperate; honest under p ~0.55-0.60 vs 61.7% implied
why: Low 1H quality supports under but script opens in 2H — not live high-bar
```

**Script:** Finish under if ≤1 more goal (0–1, 1–1, 0–2, 2–0). Anderlecht 0 SOT is under-friendly; tie-deciding home push is over-friendly. First leg was open (1–1).  
**p_model:** **0.58**. EV = 0.58 × 1.62 − 1 = **−0.060**. **DROP** (thin-to-negative; do not force).

#### 1c. BTTS Yes @ ~1.52

```
match: Anderlecht vs Hammarby
selection: Begge lag scorer: Ja
odds: 1.52
stake: 0
p_model: 0.55
EV: -0.164
grade: C
cat: BTTS
sources: https://www.bbc.com/sport/football/live/cly5q37e4dxt|https://www.sofascore.com/football/match/rsc-anderlecht-hammarby-if/iKsaib
reject: true
reason: Hammarby already scored; Anderlecht scoring p not high enough for 65.8% implied after 0 SOT 1H
why: Score-aware BTTS needs home goal; price still short
```

**p_model (Anderlecht score ≥1 in 2H):** **0.55**. EV = 0.55 × 1.52 − 1 = **−0.164**. **DROP.**

---

### 2. Ferencvaros vs Twente — competitive HUB / totals — **DROP**

**Live (HT):** Ferencvaros **1–0** Twente (Raemaekers **pen 22'**). **Philippe Rommens RED ~33–36'** → FTC **10 men**. Agg **3–1**.  
**First leg:** Twente 1–2 Ferencvaros (Joseph 14'/80', Adelgaard 38').

```
match: Ferencvaros vs Twente
selection: HUB / U-O 2.5 (board competitive ~2.45/2.75/2.85)
odds: mid-band (unconfirmed live NT)
stake: 0
p_model: n/a clean
EV: n/a
grade: C
cat: HUB|TOTALS
sources: https://www.livescore.com/en/football/europa-league/europa-league-qualification/ferencvaros-vs-fc-twente/1792170/|https://www.sofascore.com/football/match/fc-twente-ferencvaros-tc/ANsfjb|https://www.bbc.com/sport/football/live/cly5q37e4dxt
reject: true
reason: Red-card + large agg cushion = high variance; no confirmed live mid-odds with EV>0.05
why: FTC lead 1-0 but 10 men; Twente need night 1-2 min for ET (agg 3-3) — chaos not edge
```

**Aggregate math (no away-goals era):**  
- Night 1–0 / 1–1 → FTC through on agg  
- Night 1–2 → agg 3–3 → ET  
- Night 1–3+ → Twente through  

Twente **must** score **twice** in 45' vs 10 men to even force ET — non-trivial — but 10-man home side can collapse or park the bus.  
**HUB mid-band (~2.45–2.85):** without a frozen NT selection + live price, cannot claim edge. Any lean (Twente ML / FTC DNB-style / under) is narrative, not priced +EV.  
**Totals:** 1 goal + red → under narrative exists, but open-game risk if Twente pile on; board U/O live not verified.  
**High-bar rule → DROP entire ticket.** Prefer no seat over chaos seat.

---

### 3. Braga vs Zeleznicar Pancevo — Braga short / U2.5 if low — **DROP**

**Live (~27'):** Braga **0–0** Zeleznicar. Agg **1–0** Braga. Early yellows (Sekularac 13', Jovanovic 14'); no goals.

```
match: Braga vs Zeleznicar
selection: Totalt antall mål O/U 2.5: Under 2.5
odds: 1.60
stake: 0
p_model: 0.55
EV: -0.120
grade: C
cat: TOTALS
sources: https://www.livescore.com/en/football/conference-league/conference-league-qualification/sc-braga-vs-zeleznicar-pancevo/1792275/|https://www.sofascore.com/football/match/fk-zeleznicar-pancevo-sporting-braga/ZjbsdUmc
reject: true
reason: Only ~27' elapsed at 0-0; U2.5 @1.60 needs ~0.66; Braga home can still open floodgates
why: Board condition "if still 0-0/low" partially met but TOO EARLY for live high bar
```

**HUB Braga short:** professional home favourite with 1–0 agg can manage game — short ML rarely clears EV bar live. **DROP HUB.**

**U2.5 @ ~1.60:** still ~63' effective time remaining. Honest residual under from 0–0 at 27' typically **~0.52–0.58** vs 62.5% implied.  
EV ≈ 0.55 × 1.60 − 1 = **−0.120**. **DROP.**  
*(If still 0–0 after ~70' and U2.5 lengthens toward 1.40–1.50 band, re-check — not this seat.)*

---

### 4. Cards-like mid-odds 1.45–2.20 — **DROP / no board line**

- **Anderlecht–Hammarby:** 1 YC (Abraham). Ref D. Nikolic listed high avg cards (~4.23 Sofascore) — **narrative only**; no NT cards price in late board shortlist to attach.  
- **Ferencvaros–Twente:** already a **red** — live cards overs often dead/skewed; unders may be short junk.  
- **Braga–Zeleznicar:** two early yellows; no priced mid-odds line confirmed.

**No clean mid-odds cards seat with score narrative + price.** **DROP.**

---

## Decision

| Metric | Value |
|--------|-------|
| **placeable** | **0** |
| Best near-miss | Anderlecht–Hammarby U2.5 @1.62 (EV ~−0.06; not bar) |
| Do-not-touch | Ferencvaros HUB post-red; Braga short ML; stale HUB Hammarby 1.52 |
| Re-check triggers | Hammarby if 90' win lengthens ≥2.10 with still 0–1 after 70'; Braga U2.5 if 0–0 @70'+ and odds ≥1.45 with clear low-chance script |

**Sources (live web):**  
- https://www.bbc.com/sport/football/live/cly5q37e4dxt  
- https://www.livescore.com/en/football/europa-league/europa-league-qualification/anderlecht-vs-hammarby-if/1792156/  
- https://www.livescore.com/en/football/europa-league/europa-league-qualification/ferencvaros-vs-fc-twente/1792170/  
- https://www.livescore.com/en/football/conference-league/conference-league-qualification/sc-braga-vs-zeleznicar-pancevo/1792275/  
- https://www.sofascore.com/football/match/rsc-anderlecht-hammarby-if/iKsaib  
- https://www.sofascore.com/football/match/fc-twente-ferencvaros-tc/ANsfjb  
- https://www.flashscore.com/match/football/anderlecht-vslqAKNo/hammarby-SQsg3nME/  

**Ledger:** no mutations. Research-only seat complete.
