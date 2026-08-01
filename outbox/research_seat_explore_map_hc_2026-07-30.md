# Research seat — MAP_HC explore (n=0) | 2026-07-30

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** LoL NACL map handicap only (`Kart handikap 2-veis ±1.5`) · desk learning n(**MAP_HC**)=0 · explore bar **EV ≥ 0.02**  
**Odds SSOT:** `data/odds/collections/collection_20260730_213715.json` (+ inbox dump `current_odds_2026-07-30_2137.txt`)  
**Rules:** EV = p_model × odds − 1 · max **1** placeable · prefer MAP over short ML juice · exact NT selection strings  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log edits  

**Placeable count this seat: 0 / 1**

**explore_status:** fail — no MAP_HC selection clears honest EV ≥ 0.02 after form/H2H/league + market de-vig  
**reason:** both series price map-handicap near fair (or slightly against dog on NT vs open books); Summer form / H2H do not support reprice past break-even + explore bar

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1a | Conviction vs Dorado Gaming | Dorado Gaming +1.5 | 1.92 | 0 | 0.50 | −0.040 | C | MAP_HC | **true** | Fair ~47–50% no-sweep; need ≥0.531 for EV0.02; H2H 2–0 CNV + Spring champs outweigh Cupid upset |
| 1b | Conviction vs Dorado Gaming | Conviction −1.5 | 1.72 | 0 | 0.50 | −0.140 | C | MAP_HC | **true** | Need ≥0.593 for EV0.02; CNV Summer 0–2 Cupid kills −1.5 confidence |
| 2a | Winthrop University vs NRG eSports | Winthrop University +1.5 | 2.05 | 0 | 0.45 | −0.078 | C | MAP_HC | **true** | Need ≥0.498; WU Summer 0–2 Ole Miss + NRG 2–0 CCG; Spring Bo5 H2H not enough for Bo3 RS |
| 2b | Winthrop University vs NRG eSports | NRG eSports −1.5 | 1.62 | 0 | 0.55 | −0.109 | C | MAP_HC | **true** | Need ≥0.630; modal 2–0 but not 63% after Spring 2–3 playoff loss to WU |
| 2c | Winthrop University vs NRG eSports | Vinner: NRG eSports *(context only)* | 1.14 | 0 | 0.80 | −0.088 | D | LoLML | **true** | Familiar-style short fav juice; desk prefer MAP; −EV even at 80% |

---

## Market structure (Bo3 MAP ±1.5)

| Side | Wins MAP_HC if… | Loses if… |
|------|-----------------|-----------|
| **Fav −1.5** | Fav wins series **2–0** | Fav 2–1 **or** dog wins series |
| **Dog +1.5** | Dog wins series **or** loses **1–2** | Fav sweeps **2–0** |

Break-evens (explore EV ≥ 0.02 → p ≥ 1.02 / odds):

| Selection | Odds | BE for EV=0 | BE for EV=0.02 |
|-----------|------|-------------|----------------|
| Dorado +1.5 | 1.92 | 0.521 | **0.531** |
| Conviction −1.5 | 1.72 | 0.581 | **0.593** |
| Winthrop +1.5 | 2.05 | 0.488 | **0.498** |
| NRG −1.5 | 1.62 | 0.617 | **0.630** |

---

## Candidate 1 — Conviction vs Dorado Gaming | NACL Summer Week 3

| Field | Value |
|-------|--------|
| match | Conviction - Dorado Gaming |
| KO | **2026-07-31 02:00** Europe/Oslo (00:00 UTC) |
| competition | NACL - Riot LoL · Regular season **Bo3** |
| idfoevent | `8525236.1` |
| live | false |

### NT board (collection_20260730_213715)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Conviction | **1.17** |
| Vinner | Dorado Gaming | 4.10 |
| **Kart handikap 2-veis −1.5** | **Conviction −1.5** | **1.72** |
| **Kart handikap 2-veis −1.5** | **Dorado Gaming +1.5** | **1.92** |
| Totalt antall kart 2.5 | Over 2.5 | 2.35 |
| Totalt antall kart 2.5 | Under 2.5 | 1.50 |
| Korrekt resultat (Kart) (Best av 3) | 2-0 | 1.65 |
| Korrekt resultat (Kart) (Best av 3) | 2-1 | 2.95 |
| Korrekt resultat (Kart) (Best av 3) | 1-2 | 7.60 |
| Korrekt resultat (Kart) (Best av 3) | 0-2 | 8.60 |
| 1. Kart - vinner | Conviction / Dorado | 1.27 / 3.00 |
| 2. Kart - vinner | Conviction / Dorado | 1.30 / 2.85 |

### De-vig / market fair (desk check)

**MAP_HC overround:** 1/1.72 + 1/1.92 ≈ 0.581 + 0.521 = **1.102**  
- Fair **P(CNV −1.5)** ≈ 0.581/1.102 ≈ **0.527**  
- Fair **P(DOG +1.5)** ≈ 0.521/1.102 ≈ **0.473**

**Correct score raw → normalize (sum≈1.193):**

| Score | Raw 1/odds | Norm p |
|-------|------------|--------|
| CNV 2-0 | 0.606 | **0.508** |
| CNV 2-1 | 0.339 | 0.284 |
| DOG 2-1 | 0.132 | 0.111 |
| DOG 2-0 | 0.116 | 0.097 |

→ CS-implied **P(DOG +1.5)** = 1 − P(CNV 2-0) ≈ **0.492** (aligns with HC de-vig).

**Open book (Pinnacle snapshot research-time):** CNV ML ~1.175 / DOG ~4.70 · MAP HC **CNV −1.5 ~1.724 / DOG +1.5 ~2.130**.  
→ **NT Dorado +1.5 @1.92 is *worse* than open ~2.13** — no soft-line edge on the dog map HC.

### League / form

- **NACL Summer 2026** · online RS · Bo3 · Week 3 window  
- **Conviction:** Spring 2026 **champions** (3–0 CCG in GF). Summer opener: **0–2 vs Cupid Esports** (16 Jul) — genuine form blot on residual Spring juice.  
- **Dorado:** Summer **2–1 Maryville** (17 Jul). Spring slate weak vs top (0–2 CNV, 0–2 CCG, 0–2 Winthrop, 1–2 Supernova).  
- LOLTV aggregate WR tags: **CNV ~61.8%** vs **DOG ~36.0%** (multi-split sample).  
- Rosters (LOLTV/rft): CNV Sniper / Tomio / Insanity / Cody Sun–Tactical / Zyko–Bounty · DOG Dec0y / Lojaz / aadurrr / Hub / Redemption.

### H2H

| Date | Event | Score |
|------|-------|-------|
| 2026-05-14 | NACL Spring RS | **Conviction 2–0 Dorado** (maps ~24:45, 31:27; MVP Tactical) |
| 2025-08-01 | NACL Split 2 RS | **Conviction 1–0 Dorado** (Bo1-style entry on LOLTV) |

**Series H2H lean hard CNV; last Bo3 was a clean sweep.**

### Edge assessment (MAP_HC)

| Factor | Favours | Note |
|--------|---------|------|
| Talent / Spring pedigree | CNV | Champions; stronger aggregate WR |
| Summer last result | DOG slightly | CNV 0–2 Cupid; DOG 2–1 MU |
| H2H | **CNV** | 2–0 last Bo3; never lost series to DOG on record |
| Market fair DOG +1.5 | ~47–50% | Need **≥53.1%** for explore EV |
| Open vs NT | against DOG +1.5 on NT | Pinnacle ~2.13 vs NT 1.92 |
| Desk esports HC caution | reduce | Prior Dota/HUB −0.5 variance note; demand extra form/H2H |

**p_model (DOG +1.5):** base **0.50** (range 0.45–0.55).  
Cupid loss can justify a mild lift vs pure Spring residual, but not enough to clear 0.531 given H2H + open-book DOG +1.5 longer elsewhere.

| Selection | p_model | EV @ NT |
|-----------|---------|---------|
| Dorado +1.5 @1.92 | 0.50 | **0.50×1.92−1 = −0.040** |
| Dorado +1.5 optimistic | 0.55 | +0.056 (not base; would need Cupid to imply structural CNV collapse vs mid-table — unsupported) |
| Conviction −1.5 @1.72 | 0.50 | **−0.140** |

**reject both · stake 0**

### Notes token (do not place)

```text
p_model=0.50; EV=-0.040; grade=C; cat=MAP_HC; reject=true; reason=fair_no_sweep_~0.47-0.50_need_0.531_H2H_2-0_CNV_NT_worse_than_open_DOG+1.5; explore=zero; sources=https://loltv.gg/match/2026-07-31-conviction-vs-dorado-gaming|https://rft.gg/match/69185-conviction-vs-dorado-gaming-2026-07-31|https://www.pinnacle.com/en/esports/league-of-legends-nacl/conviction-vs-dorado/1632938163/|https://www.sofascore.com/esports/match/dorado-gaming-conviction/DcIisEYRi|https://liquipedia.net/leagueoflegends/North_American_Challengers_League/2026/Summer
```

---

## Candidate 2 — Winthrop University vs NRG eSports | NACL Summer Week 3

| Field | Value |
|-------|--------|
| match | Winthrop University - NRG eSports |
| KO | **2026-07-30 23:00** Europe/Oslo (21:00 UTC) |
| competition | NACL - Riot LoL · Regular season **Bo3** |
| idfoevent | `8525235.1` |
| live | false |

### NT board (collection_20260730_213715)

| Market | Outcome | Odds |
|--------|---------|------|
| Vinner | Winthrop University | 4.50 |
| Vinner | **NRG eSports** | **1.14** |
| **Kart handikap 2-veis 1.5** | **Winthrop University +1.5** | **2.05** |
| **Kart handikap 2-veis 1.5** | **NRG eSports −1.5** | **1.62** |
| Totalt antall kart 2.5 | Over 2.5 | 2.45 |
| Totalt antall kart 2.5 | Under 2.5 | **1.45** |
| Korrekt resultat (Kart) (Best av 3) | 2-0 (WU) | 9.80 |
| Korrekt resultat (Kart) (Best av 3) | 2-1 (WU) | 8.40 |
| Korrekt resultat (Kart) (Best av 3) | 1-2 (NRG) | 3.00 |
| Korrekt resultat (Kart) (Best av 3) | **0-2 (NRG)** | **1.57** |
| 1. Kart - vinner | WU / NRG | 3.20 / 1.25 |
| 2. Kart - vinner | WU / NRG | 3.05 / 1.27 |

### De-vig / market fair

**MAP_HC overround:** 1/2.05 + 1/1.62 ≈ 0.488 + 0.617 = **1.105**  
- Fair **P(WU +1.5)** ≈ **0.441**  
- Fair **P(NRG −1.5)** ≈ **0.559**

**Correct score normalize (sum≈1.191):**

| Score | Norm p |
|-------|--------|
| WU 2-0 | 0.086 |
| WU 2-1 | 0.100 |
| NRG 2-1 | 0.280 |
| **NRG 2-0** | **0.535** |

→ CS-implied **P(WU +1.5)** ≈ **0.465** · **P(NRG −1.5)** ≈ **0.535**

**ML de-vig:** NRG 1.14 / WU 4.50 → fair ~**0.80 / 0.20**.  
**U2.5 @1.45** prices high 2–0 rate (consistent with NRG −1.5 modal).

### League / form

- Same NACL Summer RS Bo3.  
- **NRG Summer:** **2–0 CCG Esports** (22 Jul) — strong result vs Spring co-finalist org. LOLTV WR tag **~66.7%**. Roster: Zamudo / Kisno / PhyMini / Sushee / **Spica**.  
- **Winthrop Summer:** **0–2 University of Mississippi** (18 Jul). LOLTV WR tag **~20.8%**.  
- Spring context (not Summer form): NRG was top-tier RS (Leaguepedia snapshot ~8–1 series); WU mid-table but **playoff climb** (3–2 Maryville, 3–2 Supernova, **3–2 NRG**, then 2–3 CCG).

### H2H

| Date | Event | Score |
|------|-------|-------|
| 2026-05-28/29 | NACL Spring **Playoffs** Bo5 | **Winthrop 3–2 NRG** |
| 2026-04-08 | NACL Spring **RS** Bo3 | **NRG 2–0 Winthrop** |

**Split H2H:** RS script = NRG sweep; playoff script = WU reverse series. Desk weights **Summer form + Bo3 RS** over old Bo5 playoff volatility.

### Edge assessment (MAP_HC) — prefer MAP over ML 1.14

| Factor | Favours | Note |
|--------|---------|------|
| Summer form | **NRG** | 2–0 CCG vs WU 0–2 Ole Miss |
| Level / WR | **NRG** | ~67% vs ~21% tags |
| RS H2H | **NRG** | 2–0 Spring |
| Playoff H2H | WU | 3–2 Bo5 — map-steal capacity real but dated |
| Market fair WU +1.5 | ~0.44–0.47 | Need **≥0.498** for EV0.02 |
| NRG −1.5 fair | ~0.54–0.56 | Need **≥0.630** for EV0.02 |
| Short ML 1.14 | avoid | Familiar juice; EV negative at honest ~0.80 |

**p_model:**

| Selection | p_model | EV |
|-----------|---------|-----|
| Winthrop +1.5 @2.05 | **0.45** (range 0.40–0.50) | **0.45×2.05−1 = −0.078** |
| WU +1.5 optimistic (overweight Spring Bo5) | 0.50 | +0.025 (bare explore; **not** base after Summer 0–2) |
| NRG −1.5 @1.62 | **0.55** (range 0.50–0.60) | **0.55×1.62−1 = −0.109** |
| NRG ML @1.14 | 0.80 | **−0.088** |

Neither MAP side clears explore bar on **base** p. Optimistic WU +1.5 only works if we ignore Summer form + NRG 2–0 CCG — desk rejects that process.

**reject all · stake 0**

### Notes token (do not place)

```text
p_model=0.45; EV=-0.078; grade=C; cat=MAP_HC; reject=true; reason=WU+1.5_fair_~0.44-0.47_need_0.498_Summer_0-2_vs_NRG_2-0_CCG_Spring_Bo5_not_enough; explore=zero; sources=https://loltv.gg/match/2026-07-30-nrg-vs-winthrop-university|https://www.sofascore.com/esports/match/winthrop-university-nrg-esports/rzWcsAqod|https://tips.gg/matches/league-of-legends/22-07-2026/nrg-vs-ccg-esports/10-00/|https://www.sheepesports.com/en/all/matches/North%20American%20Challengers%20League%2F2026%20Season%2FSummer%20Season_Week%202_1|https://lol.fandom.com/wiki/Winthrop_University/Tournament_Results
```

---

## Calculator table (all MAP_HC candidates)

| Bet | Odds | Est. Prob | EV | Recommended Stake (NOK) | Rationale | Category |
|-----|------|-----------|-----|-------------------------|-----------|----------|
| Dorado +1.5 | 1.92 | 0.50 | **−0.040** | **0** | Fair no-sweep; NT worse than open | MAP_HC |
| Conviction −1.5 | 1.72 | 0.50 | **−0.140** | **0** | Cupid 0–2 kills −1.5 | MAP_HC |
| Winthrop +1.5 | 2.05 | 0.45 | **−0.078** | **0** | Summer form gap | MAP_HC |
| NRG −1.5 | 1.62 | 0.55 | **−0.109** | **0** | Need 63%; only ~55% fair | MAP_HC |
| NRG ML (context) | 1.14 | 0.80 | **−0.088** | **0** | Short juice; prefer MAP, still −EV | LoLML |

EV / stake calculations complete. Ready for portfolio construction or user confirmation.

---

## Decision

| Item | Value |
|------|--------|
| **Placeable seats** | **0** |
| **Best near-miss** | Dorado +1.5 @1.92 — only clears EV0.02 if p≥0.531 (optimistic after Cupid alone); base 0.50 · **and** NT line worse than Pinnacle ~2.13 |
| **Second near-miss** | Winthrop +1.5 @2.05 — theoretical +0.025 only at p=0.50; Summer form rejects that p |
| **Desk learning tags** | `explore=zero` · `cat=MAP_HC` · `n=0` · no sample build this seat |
| **Ledger** | unchanged (research-seat read-only) |

### sources= (pipe bundle for desk merge)

`https://loltv.gg/match/2026-07-31-conviction-vs-dorado-gaming|https://loltv.gg/match/2026-07-30-nrg-vs-winthrop-university|https://rft.gg/match/69185-conviction-vs-dorado-gaming-2026-07-31|https://www.pinnacle.com/en/esports/league-of-legends-nacl/conviction-vs-dorado/1632938163/|https://tips.gg/matches/league-of-legends/22-07-2026/nrg-vs-ccg-esports/10-00/|https://www.sofascore.com/esports/match/dorado-gaming-conviction/DcIisEYRi|https://www.sofascore.com/esports/match/winthrop-university-nrg-esports/rzWcsAqod|https://liquipedia.net/leagueoflegends/North_American_Challengers_League/2026/Summer`
