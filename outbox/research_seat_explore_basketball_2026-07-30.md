# Research seat — Basketball WNBA (explore=zero) | 2026-07-30

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** first **basketball** sample (sport n=0 in bet_log) · prematch WNBA only  
**Odds SSOT:** `data/odds/collections/collection_20260730_213715.json` · dump `inbox/odds/current_odds_2026-07-30_2137.txt`  
**Window:** kickoff **2026-07-31 02:00** Oslo (Thu 2026-07-30 ~20:00 ET)  
**Rules:** EV = p_model × odds − 1 · explore bar ≥0.02 OK if solid sources · prefer ≥0.04 · max **1** placeable basketball seat  
**Tags:** explore=zero · cat ∈ {BasketballML, BasketballHC, BasketballTotal}  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log edits  

**Placeable count this seat: 0 / 1**

---

## Board verification (exact NT markets)

### A) Chicago Sky – Connecticut Sun · idfoevent `8489575.1` · WNBA · istradable

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert overtid/straffer) | Chicago Sky | 1.40 |
| Vinner (inkludert overtid/straffer) | Connecticut Sun | 2.45 |
| HUB | Chicago Sky | 1.47 |
| HUB | Uavgjort | 13.5 |
| HUB | Connecticut Sun | 2.65 |
| Handikap -5.5 (inkludert overtid) | Chicago Sky -5.5 | **1.85** |
| Handikap -5.5 (inkludert overtid) | Connecticut Sun +5.5 | **1.72** |
| 1. omgang - totalt antall over/under 89.5 | Over 89.5 | 1.77 |
| 1. omgang - totalt antall over/under 89.5 | Under 89.5 | 1.80 |
| Totalt 175.5 (inkludert overtid) | Over 175.5 | 1.80 |
| Totalt 175.5 (inkludert overtid) | Under 175.5 | 1.77 |

### B) Toronto Tempo – Minnesota Lynx · idfoevent `8487315.1` · WNBA · istradable

| Market (exact NT) | Outcome | Odds |
|-------------------|---------|------|
| Vinner (inkludert overtid/straffer) | Toronto Tempo | 4.7 |
| Vinner (inkludert overtid/straffer) | Minnesota Lynx | **1.10** |
| HUB | Toronto Tempo / Uavgjort / Minnesota Lynx | 5.2 / 20.0 / 1.13 |
| Handikap 12.5 (inkludert overtid) | Toronto Tempo +12.5 | 1.77 |
| Handikap 12.5 (inkludert overtid) | Minnesota Lynx -12.5 | 1.80 |
| 1. omgang - totalt antall over/under 95.5 | Over / Under 95.5 | 1.75 / 1.82 |
| Totalt 186.5 (inkludert overtid) | Over / Under 186.5 | 1.77 / 1.80 |

**Overround note:** NT basketball O/U ≈ **12–13%** hold (e.g. 1/1.80+1/1.77 ≈ 1.122). US books typically −110 (~5%). Need a **true** line/prob edge, not a mild narrative lean.

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1 | Chicago Sky vs Connecticut Sun | Totalt 175.5 (inkludert overtid): Under 175.5 | 1.77 | 0 | 0.55 | **−0.027** | C | BasketballTotal | **true** | Season mean ~172 + dual outs lean under, but Sky recent combined ~184 + NT juice needs ≥56.5% |
| 2 | Chicago Sky vs Connecticut Sun | Totalt 175.5 (inkludert overtid): Over 175.5 | 1.80 | 0 | 0.45 | **−0.190** | D | BasketballTotal | **true** | Sun worst offense; Griner+Edwards OUT suppress path |
| 3 | Chicago Sky vs Connecticut Sun | Handikap -5.5 (inkludert overtid): Chicago Sky -5.5 | 1.85 | 0 | 0.50 | **−0.075** | C | BasketballHC | **true** | NT ≈ US −5.5 (−118); Diggins/Stevens OUT offset Griner OUT |
| 4 | Chicago Sky vs Connecticut Sun | Handikap -5.5 (inkludert overtid): Connecticut Sun +5.5 | 1.72 | 0 | 0.50 | **−0.140** | D | BasketballHC | **true** | NT dog price **worse** than US (~1.85); no soft number |
| 5 | Chicago Sky vs Connecticut Sun | Vinner (inkludert overtid/straffer): Chicago Sky | 1.40 | 0 | 0.68 | **−0.048** | C | BasketballML | **true** | Fair ~65–70% with mutual injuries; short ML + vig |
| 6 | Chicago Sky vs Connecticut Sun | 1. omgang … 89.5: Under 89.5 | 1.80 | 0 | 0.53 | **−0.046** | C | BasketballTotal | **true** | Half of ~172–174 → mild U lean, not priced +EV |
| 7 | Toronto Tempo vs Minnesota Lynx | Vinner …: Minnesota Lynx | 1.10 | 0 | 0.86 | **−0.054** | D | BasketballML | **true** | Short juice; US ~−567 (≈1.18); need ≥90.9% for +EV |
| 8 | Toronto Tempo vs Minnesota Lynx | Handikap 12.5 …: Minnesota Lynx -12.5 | 1.80 | 0 | 0.48 | **−0.136** | C | BasketballHC | **true** | Last margin only 7; road B2B rematch; fair ~ coin |
| 9 | Toronto Tempo vs Minnesota Lynx | Handikap 12.5 …: Toronto Tempo +12.5 | 1.77 | 0 | 0.52 | **−0.080** | C | BasketballHC | **true** | Expected margin ~12–14 after home; no clear cover edge |
| 10 | Toronto Tempo vs Minnesota Lynx | Totalt 186.5 …: Over 186.5 | 1.77 | 0 | 0.52 | **−0.080** | C | BasketballTotal | **true** | Season blend ~178–182 vs books 185–187; last 193 is one-off |
| 11 | Toronto Tempo vs Minnesota Lynx | Totalt 186.5 …: Under 186.5 | 1.80 | 0 | 0.53 | **−0.046** | C | BasketballTotal | **true** | Recent form high (Tempo worst D); market fair mid-186s |

---

## PLACEABLE SEAT

**None.** explore basketball seat returns **placeable=0**.

### Why zero (mandate bar)

1. **NT hold is large** on every O/U and HC (~12% vs ~5% US). Break-even for Under 175.5 @ **1.77** is **p ≥ 0.565**; for prefer-bar 0.04 need **p ≥ 0.588**. Same problem on HC @ 1.72–1.85.
2. **No soft line vs open books.** Sky −5.5 @ 1.85 ≈ Covers −5.5 −118. Sun +5.5 @ 1.72 is **worse** than US. Totals 175.5 / 186.5 sit inside consensus (ESPN / Covers / openers), not half-point gifts.
3. **Injury signal is two-sided** on Sky–Sun (both missing starters) → directionally under-friendly but **not** a clean 58%+ under model after Sky’s recent high-scoring games.
4. **Lynx–Tempo** is a huge quality gap (net +10.8 vs −5.6) but **ML 1.10 is un-bettable juice**, HC −12.5 is a standard number after a 7-point win, total is market-fair.

First basketball sample correctly prefers **pass** over a forced C-grade explore that fails EV math.

---

## Deep research — Game A: Chicago Sky vs Connecticut Sun

### Context (live web)

| Item | Detail |
|------|--------|
| **Venue / KO** | Wintrust Arena, Chicago · 2026-07-30 ~20:00 ET · **02:00 Oslo 2026-07-31** |
| **Records** | Sky **9-18** (6th East, home 5-7) · Sun **7-21** (7th East, away 3-11) |
| **Net / pace (BBR)** | Sky: Net **−2.7**, Pace **81.4 (2nd)**, 87.5 PPG / 89.7 Opp · Sun: Net **−8.9 (15th)**, Pace **79.1 (9th)**, **80.1 PPG (last)** / 87.3 Opp |
| **Rest** | Sky last played **Jul 22** @ NYL (L 94-95) → **~8 days rest** · Sun **Jul 28** @ WAS (L 84-92) → **2 days** |
| **H2H 2026** | Jun 5 CHI **85-80** · Jun 22 CON **92-63** |
| **Recent form** | Sky L2 (narrow); Sun L3 (blowout @ IND 88-123 then L @ WAS) |
| **Injuries (ESPN 2026-07-30)** | **Sun OUT:** Brittney Griner (knee), Aaliyah Edwards (knee). **Sky OUT:** Skylar Diggins (knee, week-to-week), Azura Stevens (personal), Rickea Jackson (ACL season). **Carrington** listed Q / plans season debut |
| **US market** | Spread **CHI −3.5 to −5.5** (ESPN −4.5; Covers −5.5 −118) · Total **open ~171.5–174.5**, current ~**175–176.5** |
| **Public picks** | Bleacher Nation: Sky + Under · SportyTrader: **Under 171.5** · Docsports: Sky −3.5 |

### Season total projection

\[
\frac{\text{CHI PPG}+\text{CON Opp}}{2}+\frac{\text{CON PPG}+\text{CHI Opp}}{2}
= \frac{87.5+87.3}{2}+\frac{80.1+89.7}{2} \approx 172.3
\]

Injury-adjusted lean: remove Griner (14.1) + Edwards (9.4) from already-worst offense; Diggins (14.2) + Stevens (11.6) from Sky. Mutual scoring suppression → true mean plausibly **168–173**.

**Counterweight:** Sky last 4 combined scores ≈ **178–189** (still scoring without Diggins). Pace remains 2nd. Market already moved total **up** into mid-175s.

### Candidate EV math (not placeable)

| Selection | Odds | Imp | p_base | EV_base | p for EV≥0.02 | Verdict |
|-----------|------|-----|--------|---------|---------------|---------|
| Under 175.5 | 1.77 | 56.5% | **0.55** | **−0.027** | ≥0.565 | FAIL (honest) |
| Under 175.5 | 1.77 | 56.5% | 0.58 (opt) | +0.027 | — | only if force high p |
| Over 175.5 | 1.80 | 55.6% | 0.45 | −0.190 | ≥0.567 | FAIL |
| Sky −5.5 | 1.85 | 54.1% | 0.50 | −0.075 | ≥0.551 | FAIL |
| Sun +5.5 | 1.72 | 58.1% | 0.50 | −0.140 | ≥0.593 | FAIL |
| Sky ML | 1.40 | 71.4% | 0.68 | −0.048 | ≥0.729 | FAIL |
| 1H U 89.5 | 1.80 | 55.6% | 0.53 | −0.046 | ≥0.567 | FAIL |

**Optimistic Under 175.5 only path:** treat BBR 172 + dual star absences as dominant and ignore Sky’s recent 180+ combineds → p≈0.58 → EV≈+0.027 (meets floor, **misses prefer 0.04**). Rejected for first-sample honesty: conflict between season mean and recent form, heavy NT hold, market already at 175.5.

### Risks if someone still forced Under

- Sky home after long rest + pace #2 → possessions up  
- Carrington debut / Sun short-handed chaos → random scoring spikes  
- H2H 155 (Jun 5) vs 155 (wait 165) vs 155 — actually 165 and 155 totals both under; but Jun 22 was only **155** under while recent Sky games run over  

---

## Deep research — Game B: Toronto Tempo vs Minnesota Lynx

### Context (live web)

| Item | Detail |
|------|--------|
| **Venue / KO** | Scotiabank Arena, Toronto · same 02:00 Oslo window |
| **Records** | Lynx **23-6** (1st West, 12-2 away) · Tempo **10-17** (5th East, 6-10 home) |
| **Net / pace (BBR)** | Lynx: Net **+10.8 (1st)**, ORtg 114.8 / DRtg 104.0, 91.8 PPG / 83.2 Opp, Pace 79.9 · Tempo: Net **−5.6**, DRtg **116.3 (worst)**, 88.7 / 93.2, Pace 79.7 |
| **Form** | Lynx **8-game win streak**; Tempo **4 straight L**, 8 of last 9 L |
| **Rematch** | Tue Jul 28 MIN **100-93** TOR (total **193**, margin **7**) · May 21 MIN **100-72** |
| **Rest** | Both on **2-day** turn (home-and-home) |
| **Injuries** | Lynx: Emma Cechova (ACL season) only · Tempo: Brittney Sykes **OUT** (foot, not close); Nyara Sabally (ribs) Q; Isabelle Harrison (knee) Q |
| **US market** | MIN **−11.5 to −12.5** · Total **185.5–187.5** · ML ~−567 (≈1.18) / Yahoo win prob **~85%** |
| **Public** | Covers: **62%** Tempo ATS · **60%** Over · Docsports: MIN −11.5 |

### Candidate EV math (not placeable)

| Selection | Odds | Imp | p_base | EV_base | Verdict |
|-----------|------|-----|--------|---------|---------|
| Lynx ML | **1.10** | 90.9% | 0.86 | **−0.054** | **REJECT short juice** (mandate flag) |
| Lynx −12.5 | 1.80 | 55.6% | 0.48 | −0.136 | FAIL — last win by 7; road B2B |
| Tempo +12.5 | 1.77 | 56.5% | 0.52 | −0.080 | FAIL — net gap ~16 pts − home 2–3 ≈ 13–14 expected margin |
| Over 186.5 | 1.77 | 56.5% | 0.52 | −0.080 | FAIL — season blend ~178–182; 193 rematch is noisy |
| Under 186.5 | 1.80 | 55.6% | 0.53 | −0.046 | FAIL — Tempo worst D + Lynx offense; books mid-186s fair |
| 1H O 95.5 | 1.75 | 57.1% | 0.52 | −0.090 | FAIL |

**ML 1.10 kill detail:** need \(p \ge 1/1.10 = 0.909\) just for EV=0. Open US ~1.18 implies ~85% after vig. Even at p=0.88: \(0.88 \times 1.10 - 1 = -0.032\). **Never place short juice explore.**

**HC note:** expected margin ≈ Lynx net advantage 16.4 − Tempo home ~2.5 ≈ **13–14**. Line −12.5 is roughly fair; B2B + prior 7-pt game softens fav cover rate → slight dog lean on paper, **not** enough for +EV at 1.77 after hold.

---

## Exact NT selection strings (for future desk if lines move)

```
match: Chicago Sky - Connecticut Sun
selection: Totalt 175.5 (inkludert overtid): Under 175.5
odds: 1.77
cat: BasketballTotal

match: Chicago Sky - Connecticut Sun
selection: Handikap -5.5 (inkludert overtid): Chicago Sky -5.5
odds: 1.85
cat: BasketballHC

match: Chicago Sky - Connecticut Sun
selection: Vinner (inkludert overtid/straffer): Chicago Sky
odds: 1.40
cat: BasketballML

match: Toronto Tempo - Minnesota Lynx
selection: Vinner (inkludert overtid/straffer): Minnesota Lynx
odds: 1.10
cat: BasketballML

match: Toronto Tempo - Minnesota Lynx
selection: Handikap 12.5 (inkludert overtid): Toronto Tempo +12.5
odds: 1.77
cat: BasketballHC

match: Toronto Tempo - Minnesota Lynx
selection: Totalt 186.5 (inkludert overtid): Under 186.5
odds: 1.80
cat: BasketballTotal
```

---

## Sources (live web)

- https://www.basketball-reference.com/wnba/teams/CHI/2026.html  
- https://www.basketball-reference.com/wnba/teams/CON/2026.html  
- https://www.basketball-reference.com/wnba/teams/MIN/2026.html  
- https://www.basketball-reference.com/wnba/teams/TOR/2026.html  
- https://www.espn.com/wnba/injuries  
- https://www.espn.com/wnba/game/_/gameId/401857100/sun-sky  
- https://www.espn.com/wnba/game/_/gameId/401857099/lynx-tempo  
- https://www.wnba.com/game/min-vs-tor-1022600210  
- https://www.covers.com/sport/basketball/wnba/matchup/374053/odds  
- https://www.covers.com/sport/basketball/wnba/matchup/374052/picks  
- https://www.sportytrader.com/us/picks/connecticut-sun-chicago-sky-362137/  
- https://www.bleachernation.com/picks/2026/07/29/sky-vs-sun-prediction-picks-live-odds-moneyline-july-30/  
- https://www.docsports.com/free-picks/wnba/2026/connecticut-sun-vs-chicago-sky-prediction-7-30-2026-wnba-pick-tips-and-odds.html  
- https://www.docsports.com/free-picks/wnba/2026/minnesota-lynx-vs-toronto-tempo-prediction-7-30-2026-wnba-pick-tips-and-odds.html  
- https://sports.yahoo.com/articles/wnba-predictions-moneyline-picks-thursday-003000199.html  
- Collection SSOT: `data/odds/collections/collection_20260730_213715.json`

---

## EV / stake calculations

All 11 candidates computed with \(EV = p_{model} \times odds - 1\).  
**No stake ≥ 10 NOK** recommended.  
**Placeable = 0** · explore=zero basketball · first sample correctly empty rather than forced.

**EV/ Stake calculations complete. Ready for portfolio construction or user confirmation.**

---

## Desk handoff

| Field | Value |
|-------|--------|
| placeable | **0** |
| explore | zero (Basketball n=0 still) |
| best near-miss | Under 175.5 Sky–Sun @ 1.77 (opt EV +0.027 if p=0.58; base **−0.027** at p=0.55) |
| hard rejects | Lynx ML 1.10 (juice) · Sun +5.5 1.72 (worse than US) |
| ledger | **no mutations** |
| file | `outbox/research_seat_explore_basketball_2026-07-30.md` |
