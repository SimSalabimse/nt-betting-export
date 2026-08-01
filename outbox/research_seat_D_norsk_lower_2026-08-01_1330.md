# Research seat D — Norsk lower leagues 14:00–16:00 (totals / BTTS / mid-fav HUB) — 2026-08-01

**Role:** research-seat (read-only)  
**Board:** `data/odds/collections/collection_20260801_132240.json` | odds dump `inbox/odds/current_odds_2026-08-01_1322.txt`  
**Window:** KO 14:00–15:00 Oslo | Day **2026-08-01**  
**Focus:** Norwegian 3.div (NT-ligaen) + 2.div avd.1 — prefer **Over totals** or solid mid-fav HUB; **reject thin-juice short chalk**  
**Discipline:** Honest `p_model`; EV>0 only; **no dog+HC autopilot**  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / ledger mutations

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Austevoll - Os | Totalt antall mål - Over/Under 3.5: Over 3.5 | 1.38 | 0* | 0.76 | **+0.049** | B | TOTALS | **false** | League-high goal env (Os ~5.5 GPG); λ~5.0–5.2 → O3.5 ~76% |
| 2 | Gneist - Vard Haugesund | Totalt antall mål - Over/Under 3.5: Over 3.5 | 1.50 | 0* | 0.68 | **+0.020** | B- | TOTALS | **false** | Gneist home AVG 5.43; FS model 4.65; sieve defence (3.15 CA) |
| 3 | Gneist - Vard Haugesund | Vard Haugesund | 1.52 | 0 | 0.58 | **−0.118** | C | HUB | **true** | Away soft (1.0 GF/6); short chalk no edge |
| 4 | Austevoll - Os | Os | 1.55 | 0 | 0.58 | **−0.101** | C | HUB | **true** | Leader but 3/6 away W; zero-draw ≠ 65% win |
| 5 | Askøy - Fyllingsdalen | Askøy | 1.30 | 0 | 0.74 | **−0.038** | C | HUB | **true** | Gap real; price needs ~0.79+ — thin short chalk |
| 6 | Mjøndalen - Notodden | Mjøndalen | 1.75 | 0 | 0.56 | **−0.020** | C | HUB | **true** | Form hot (5–3 Brattvåg) but Notodden 6th solid; fair-ish only |
| 7 | Byåsen - Spjelkavik | Byåsen | 1.82 | 0 | 0.48 | **−0.126** | C | HUB | **true** | 5th vs 8th, −2 GD host — not true mid-fav edge |
| 8 | Fram - Elverum | Elverum | 1.75 | 0 | 0.54 | **−0.055** | C | HUB | **true** | Away mid-fav; table gap real but juice fair |
| 9 | Våg - Madla | Madla | 1.75 | 0 | 0.52 | **−0.090** | C | HUB | **true** | Madla 2nd but away PPG 1.33 — no HUB edge |
| 10 | Gneist - Vard | Begge lag scorer: Ja | 1.27 | 0 | 0.72 | **−0.086** | C | BTTS | **true** | Script open but break-even ~79% |
| 11 | Austevoll - Os | Begge lag scorer: Ja | 1.20 | 0 | 0.78 | **−0.064** | C | BTTS | **true** | Ultra-short juice; O3.5 better vehicle |
| 12 | Byåsen - Spjelkavik | Totalt antall mål - Over/Under 3.5: Over 3.5 | 1.72 | 0 | 0.55 | **−0.054** | C | TOTALS | **true** | Combined ~4.1 GPG; not enough vs 1.72 |
| 13 | Mjøndalen - Notodden | Totalt antall mål - Over/Under 2.5: Over 2.5 | 1.52 | 0 | 0.55 | **−0.164** | C | TOTALS | **true** | Notodden tight (11 GA/13); 2.div lower λ |

\*Research-seat only — stake left 0 for mutator; if placed later min **10 NOK**.

**Placeable from this seat: 2** (both Over 3.5)

| Priority | Match | NT selection | Odds | p_model | EV |
|----------|-------|--------------|------|---------|-----|
| **1** | Austevoll - Os | Totalt antall mål - Over/Under 3.5: Over 3.5 | **1.38** | **0.76** | **+0.049** |
| **2** | Gneist - Vard Haugesund | Totalt antall mål - Over/Under 3.5: Over 3.5 | **1.50** | **0.68** | **+0.020** |

Combined new risk if both logged @10: **20 NOK**.

---

## Competition snapshot

| Match | Comp | KO | Table (pre-KO) | Goal profile |
|-------|------|-----|----------------|--------------|
| Gneist - Vard Haugesund | NT-ligaen avd. **3** | 14:00 | Vard **3rd** 7-4-2 31-23 **25p** · Gneist **12th** 3-1-9 26-41 **10p** | Gneist AVG **5.15** (home **5.43**); Vard overall **4.15** (away only **2.67**) |
| Austevoll - Os | NT-ligaen avd. **3** | 14:00 | Os **1st** 10-0-3 47-25 **30p** · Austevoll **9th** 4-5-4 28-31 **17p** | Os **5.54** GPG season; **0 draws**; away 2.3 SF / 2.8 SA |
| Askøy - Fyllingsdalen | NT-ligaen avd. **3** | 14:00 | Askøy **2nd** 8-4-1 24-14 **28p** · Fyll **14th** 1-3-9 15-37 **6p** | Askøy controlled; Fyll sieve but chalk @1.30 |
| Byåsen - Spjelkavik | NT-ligaen avd. **2** | 15:00 | Byåsen **5th** 6-2-5 29-31 **20p** · Spj **8th** 4-4-5 23-23 **16p** | Open but gap small |
| Mjøndalen - Notodden | **2.div** avd. **1** | 15:00 | Mjø **2nd** 8-2-3 27-18 **26p** · Not **6th** 6-3-4 20-11 **21p** | Mjø form hot; Notodden defensive |
| Våg - Madla | NT-ligaen avd. **4** | 15:00 | Madla **2nd** 7-4-2 32-18 **25p** · Våg **8th** 5-1-7 18-22 **16p** | Madla away only 1.33 PPG |
| Fram - Elverum | NT-ligaen avd. **6** | 15:00 | Elverum **4th** 8-1-4 34-22 **25p** · Fram **11th** 3-3-7 **12p** | Away mid-fav only |

Sources: FotMob standings, 3div.no, 2divisjon.no, FootyStats club pages, Wikipedia 2.div table (earlier), Transfermarkt.

---

## PLACEABLE 1 — Austevoll - Os | Over 3.5 @ 1.38

### Board (NT 1322)

| Market | Prices |
|--------|--------|
| HUB | Austevoll **3.75** / Uavgjort **4.80** / Os **1.55** |
| HC 3w 1:0 | Aust +1 **2.20** / Uavg **4.20** / Os −1 **2.20** |
| O/U 3.5 | **Over 3.5 1.38** / Under 3.5 **2.50** |
| O/U 4.5 | Over 4.5 **1.90** / Under **1.67** |
| Os team O/U 2.5 | Over **1.72** / Under **1.85** |
| BTTS | Ja **1.20** / Nei **3.50** |
| KO | 2026-08-01 **14:00** · idfoevent **8574957.1** · Comp: Norge - Norsk Tipping-ligaen, avd. 3 |

### Facts / form

- **Os #1:** 10W-0D-3L, **47–25**, +22, **30 pts**. Only pure no-draw team in group — win or lose binary.
- **Scoring monster:** 47 GF / 13 = **3.62 SF**; match AVG **5.54**. Away: 3W-0D-3L, **2.3 SF / 2.8 SA**.
- **Recent Os:** 4–0 Varegg, 5–3 Åsane II, 5–2 Brann II, 3–0 Askøy (loss), 4–2 Austevoll (H2H). Most games 4+ goals.
- **Austevoll #9:** 4-5-4, 28–31, midtable with **5 draws**. Recent: 1–1 Førde, 2–0 Fyllingsdalen, **3–0 win at Vard**, 2–2 Brann II. Not a pure bunker — **28 GF**.
- **H2H 29 May:** Os **4–2** Austevoll (6 goals).
- **3div.no tip:** Combo 1X Os + O1.5 (soft model; does not kill O3.5).

**λ model:** Os attack 3.6 + Austevoll attack ~2.2 with both defences soft → combined **~5.0–5.2**.  
Poisson P(≥4 | λ=5.1) ≈ **0.75–0.78**. Os sample O3.5 rate ~75%+ of listed results.

**Honest mass:** p_O3.5 **0.76** (0.72–0.80)

### Selection block

```
match: Austevoll - Os
selection: Totalt antall mål - Over/Under 3.5: Over 3.5
odds: 1.38
stake: 0
p_model: 0.76
EV: 0.049
grade: B
cat: TOTALS
structure: singles
sources: https://3div.no/lag/os/|https://3div.no/kamp/austevoll-os-2026-08-01/|https://www.fotmob.com/teams/4305/overview/gneist|https://www.fotmob.com/leagues/205/table/norsk-tipping-ligaen
reject: false
reason: Os 5.54 match GPG + Austevoll open 4.5 GPG + H2H 6 goals; break-even 72.5%, base 76%
why: Best structural Over on board; short price but frequency edge real; BTTS Ja too short to use
```

**EV** = 0.76 × 1.38 − 1 = **+0.0488 ≈ +0.049**  
Stress 0.72: EV ≈ −0.006 (fail). Stress 0.74: +0.021 (hold explore).  
**Need p ≥ 0.725** for EV>0; **p ≥ 0.739** for EV≥0.02.

**Note:** Price is short — size small if mutator logs; do **not** also take Os HUB (negative EV).

---

## PLACEABLE 2 — Gneist - Vard Haugesund | Over 3.5 @ 1.50

### Board (NT 1322)

| Market | Prices |
|--------|--------|
| HUB | Gneist **4.10** / Uavgjort **4.60** / Vard Haugesund **1.52** |
| HC 3w 1:0 | Gneist +1 **2.30** / Uavg **4.00** / Vard −1 **2.15** |
| O/U 3.5 | **Over 3.5 1.50** / Under 3.5 **2.20** |
| O/U 4.5 | Over 4.5 **2.15** / Under **1.52** |
| Vard team O/U 2.5 | Over **1.80** / Under **1.77** |
| BTTS | Ja **1.27** / Nei **3.00** |
| KO | 2026-08-01 **14:00** · idfoevent **8574958.1** · Comp: Norge - Norsk Tipping-ligaen, avd. 3 |

### Facts / form

- **Vard #3:** 7-4-2, 31–23, 25 pts. **Overall AVG 4.15**; **away soft:** 2W-3D-1L, only **6 GF in 6 away** (1.0 SF), away match AVG **2.67**, away O3.5 only **17%**.
- **Gneist #12:** 3-1-9, 26–41. **Sieve:** 3.15 CA, home AVG **5.43**, home O3.5 **57%**, overall O3.5 **62%**, BTTS **77%**. Home form 2-0-5.
- **Gneist recent:** 0–3 Brann 2, 2–6 Djerv, 0–2 Askøy, 1–0 Varegg, 4–6 Sogndal 2 — chaos when open.
- **H2H 25 Apr (Vard home):** **Vard 5–2 Gneist** (7 goals) per FootyStats goal log.
- **FootyStats fixture model:** AVG **4.65**, BTTS **73%**, O2.5 **77%** → Poisson P(O3.5|λ=4.65) ≈ **0.68**.
- **Tension:** Vard away low-event historically — but Gneist concedes every 29′; quality gap should lift Vard’s away GF vs this opponent. Prefer **totals** over short Vard HUB.

**Honest mass:** p_O3.5 **0.68** (0.62–0.72). Cap below Os game because of Vard away profile.

### Selection block

```
match: Gneist - Vard Haugesund
selection: Totalt antall mål - Over/Under 3.5: Over 3.5
odds: 1.50
stake: 0
p_model: 0.68
EV: 0.020
grade: B-
cat: TOTALS
structure: singles
sources: https://footystats.org/clubs/il-gneist-9218|https://footystats.org/clubs/sk-vard-haugesund-1481|https://www.fotmob.com/teams/4305/overview/gneist|https://www.aiscore.com/head-to-head/soccer-gneist-vs-vard-haugesund
reject: false
reason: Gneist home 5.43 GPG + FS λ 4.65 → O3.5 ~68%; better price than Os O3.5; Vard HUB rejected
why: Totals vehicle for sieve home vs top-3 attack; do not stack short Vard ML
```

**EV** = 0.68 × 1.50 − 1 = **+0.020**  
Stress 0.64: EV = −0.040 (fail). Stress 0.66: −0.010. Stress 0.70: +0.050.  
**Explore-bar / thin place** — only if portfolio wants second Over; **Os O3.5 is cleaner**.

---

## REJECTS (research detail)

### Vard HUB @ 1.52 — REJECT (short away chalk)

```
match: Gneist - Vard Haugesund
selection: Vard Haugesund
odds: 1.52
stake: 0
p_model: 0.58
EV: -0.118
grade: C
cat: HUB
sources: https://footystats.org/clubs/sk-vard-haugesund-1481|https://www.fotmob.com/teams/4305/overview/gneist
reject: true
reason: Away WR 33%, 1.0 GF away; break-even ~66%; honest ~58%
why: Table gap real but short price + away goal drought; use Over not ML
```

EV = 0.58 × 1.52 − 1 = **−0.118**. Need p≥0.69 for +0.05.

### Os HUB @ 1.55 — REJECT

```
match: Austevoll - Os
selection: Os
odds: 1.55
stake: 0
p_model: 0.58
EV: -0.101
grade: C
cat: HUB
sources: https://3div.no/lag/os/|https://3div.no/kamp/austevoll-os-2026-08-01/
reject: true
reason: 3 away losses already; Austevoll draw-prone (5); 0 draws ≠ win certainty
why: Leader tax already in 1.55; Over 3.5 captures the real edge
```

### Askøy @ 1.30 — REJECT (thin short chalk — user rule)

```
match: Askøy - Fyllingsdalen
selection: Askøy
odds: 1.30
stake: 0
p_model: 0.74
EV: -0.038
grade: C
cat: HUB
sources: https://footywow.com/fixtures/1496834-ask-y-vs-fyllingsdalen/|https://www.fotmob.com/matches/askoy-vs-fk-fyllingsdalen/lytdv8k
reject: true
reason: 2nd vs 14th gap huge but BE ~77%; honest 0.72–0.76 no clear +EV
why: Classic short-chalk trap; O3.5@1.52 also short (Askøy low GF 24 in 13)
```

### Mjøndalen @ 1.75 — REJECT (fair mid-fav, no clear edge)

```
match: Mjøndalen - Notodden
selection: Mjøndalen
odds: 1.75
stake: 0
p_model: 0.56
EV: -0.020
grade: C
cat: HUB
sources: https://2divisjon.no/kamp/mjondalen-notodden-2026-08-01/|https://www.miffotball.no/resultater|https://en.wikipedia.org/wiki/2026_Norwegian_Second_Division
reject: true
reason: Hot form (5–3 @Brattvåg, H2H 2–1) but Notodden 6th +11 GA elite; tip 1X not ML
why: Best mid-fav narrative on board but p~0.56 = market; no EV>0 conviction
```

**Context:** Mjø **2nd/26p**, Notodden **6th/21p** after 13. Mjø last: 5–3 Brattvåg, 1–0 Bjarg, 2–1 Notodden, 3–3 Kvik, 0–1 Pors. Notodden: 1–0 Sotra, 4–0 Sandviken, then loss to Mjø. Competitive mid-table clash priced correctly.

### Byåsen @ 1.82 / Elverum @ 1.75 / Madla @ 1.75 — REJECT

| Sel | Odds | p_model | EV | why |
|-----|------|---------|-----|-----|
| Byåsen | 1.82 | 0.48 | −0.126 | Host −2 GD, only +4 pts vs Spjelkavik |
| Elverum | 1.75 | 0.54 | −0.055 | Away vs Fram 11th; gap yes, price fair |
| Madla | 1.75 | 0.52 | −0.090 | Away form 2-2-2; Våg home not free |

Sources: Transfermarkt avd.2, FotMob Elverum, gbeawards/FootyStats Madla, soccerpunter Byåsen-Spjelkavik.

---

## EV / stake calculator (placeables)

| Bet | Odds | Est. p | EV abs | EV % | Min stake | Notes |
|-----|------|--------|--------|------|-----------|-------|
| Austevoll-Os Over 3.5 | 1.38 | 0.76 | **+0.049** | +4.9% | 10 NOK | Primary |
| Gneist-Vard Over 3.5 | 1.50 | 0.68 | **+0.020** | +2.0% | 10 NOK | Secondary / explore bar |
| Portfolio (equal 10+10) | — | — | **+0.0345** wtd | — | 20 NOK risk | Same market family (TOTALS) |

**Diversification flag:** both TOTALS Over — acceptable for this seat’s mandate (totals focus); desk mutator should not stack 3rd same-family if other seats fill HUB/DNB.

EV/Stake calculations complete. Ready for portfolio construction or mutator auto-log.

---

## Seat verdict

| Decision | Detail |
|----------|--------|
| **Place** | **(1)** Austevoll-Os **Over 3.5 @ 1.38** p=0.76 EV≈**+0.049** |
| **Place** | **(2)** Gneist-Vard **Over 3.5 @ 1.50** p=0.68 EV≈**+0.020** |
| **Reject all** | Short HUB chalks (Vard 1.52, Os 1.55, Askøy 1.30); mid-favs without edge (Mjø/Byåsen/Elverum/Madla); short BTTS |
| **Ledger** | **No mutations** (research-seat read-only) |

**Exact NT strings for mutator:**

1. `Totalt antall mål - Over/Under 3.5: Over 3.5` — event **Austevoll - Os** — **1.38**
2. `Totalt antall mål - Over/Under 3.5: Over 3.5` — event **Gneist - Vard Haugesund** — **1.50**
