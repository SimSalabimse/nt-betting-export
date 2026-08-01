# Research seat — Tennis GAMES/SETS (explore) | 2026-07-30

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Scope:** prematch GamesTotal / SetProp / set HC only (desk historically ~2 GamesTotal; almost no set markets)  
**Odds SSOT:** `inbox/odds/current_odds_2026-07-30_1807.txt` + `data/odds/collections/collection_20260730_180755.json`  
**Rules:** EV = p_model × odds − 1 · explore bar ≥0.02 OK if solid sources · prefer ≥0.04 · max **1** placeable tennis explore seat · exact NT selection strings  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log edits  

**Placeable count this seat: 1 / 1**

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| **1** | **Prozorova, Tatiana vs Stearns, Peyton** | **Totalt antall games 21.5: Over 21.5** | **1.85** | **10** | **0.58** | **+0.073** | **C** | **GamesTotal** | **false** | **US total ~22.5; both R1 3-set grinds; 3-set ~38% auto-hit Over 21.5** |
| 2 | Tjen, Janice vs Kalinskaya, Anna | Totalt antall games 20.5: Over 20.5 | 1.82 | 0 | 0.56 | +0.019 | C | GamesTotal | **true** | Structural Over lean but Kal return crush → short SS risk; EV below prefer-bar |
| 3 | Tjen, Janice vs Kalinskaya, Anna | Totalt antall games 20.5: Under 20.5 | 1.80 | 0 | 0.44 | −0.208 | D | GamesTotal | **true** | Under only via short SS; 3-set ~35% kills Under path |
| 4 | Tjen, Janice vs Kalinskaya, Anna | Tjen, Janice vinner minimum et sett: Ja | 1.80 | 0 | 0.52 | −0.064 | C | SetProp | **true** | Fair coin after vig; no edge vs market |
| 5 | Atmane, Terence vs Tabilo, Alejandro | Totalt antall games 23.5: Over 23.5 | 1.90 | 0 | 0.52 | −0.012 | C | GamesTotal | **true** | Even ML / high 3-set but NT line 23.5 under-favoured; no clean +EV |
| 6 | Atmane, Terence vs Tabilo, Alejandro | 2. Sett - vinner: Tabilo, Alejandro | 1.87 | 0 | 0.48 | −0.102 | C | SetProp | **true** | Coin-flip set in even match; negative EV |
| 7 | Prozorova / Stearns (optional set HC) | Set handikap 2-veis 1.5: Prozorova, Tatiana +1.5 | 1.52 | 0 | 0.62 | −0.058 | C | SetProp | **true** | Same as “Prozorova takes a set”; short price, −EV |

---

## PLACEABLE SEAT (1)

### Seat A — Prozorova, Tatiana vs Stearns, Peyton | GamesTotal Over 21.5

```
match: Prozorova, Tatiana vs Stearns, Peyton
selection: Totalt antall games 21.5: Over 21.5
odds: 1.85
stake: 10
p_model: 0.58
EV: +0.073
grade: C
cat: GamesTotal
kickoff: 2026-07-30 20:20
competition: WTA Memphis, USA Women Singles - WTA
surface: Outdoor hard
idfoevent: 8569741.1
live: false
sources: https://matchstat.com/tennis/h2h-odds-bets/Peyton%20Stearns/Tatiana%20Prozorova/|https://www.dimers.com/tennis/news/tatiana-prozorova-vs-peyton-stearns-tennis-prediction-wta-memphis-2026-ac|https://www.sportytrader.com/en/betting-tips/tatiana-barkova-peyton-stearns-362274/|https://www.sofascore.com/tennis/match/tatiana-prozorova-peyton-stearns/VwecsLybd|https://www.statsinsider.com.au/news/tatiana-prozorova-vs-peyton-stearns-prediction-wta-memphis-2026
reject: false
why: Explore GamesTotal; open books price total ~22.5 with under juice while NT lines 21.5 Over @1.85; both R1 three-setters; fair 3-set ~38% always clears 21.5
```

**EV check:** `0.58 × 1.85 − 1 = +0.073` (+7.3%)

#### Context (live web)

| Item | Detail |
|------|--------|
| **Event** | WTA Memphis Classic R2 · outdoor hard · KO 20:20 CEST |
| **Ranks** | Stearns ~#58 · Prozorova ~#181 (Q path) |
| **H2H** | 0–0 |
| **R1 scores** | Stearns d. Stoiana **6-7(5) 6-0 6-4** (29 games, ~2h41) · Prozorova d. Sierra **6-1 5-7 6-2** (27 games, ~2h17) + Q 3-setter |
| **Form** | Prozorova YTD strong WR / hard lean / better deciding-set mark; Stearns main-tour resume, tougher opp avg (~#116 vs ~#190) |
| **ML market** | Stearns fav NT 1.52 / Prozorova 2.25 · Dimers/StatsInsider ~**58–63%** Stearns · open books Stearns ~1.50–1.65 |
| **NT games line** | Totalt antall games **21.5** · Over **1.85** · Under **1.80** |
| **External total** | Dimers US: **o22.5 (−105) / u22.5 (−140)** → mean ≈ mid-22s with slight under juice at **higher** line |

#### Structure → p_model

1. **3-set rate (NT):** Eksakt antall sett 2@1.47 / 3@2.35 → fair **P(3-set) ≈ 0.38–0.39**. Any 3-set is **≥22 games** → automatic **Over 21.5**.
2. **SS path:** Over needs ≥22 games in two sets (e.g. 7-5 6-4, 6-4 7-5, dual TBs). Straight 6-4 6-4 (=20) or shorter is the main Under path.
3. **Match profile:** Neither player is a free-hold bomber; R1 both leaked a set and went long. Level gap real but **not** “Stearns 6-2 6-2” territory given Prozorova hard form + deciding-set edge.
4. **Line vs books:** Open market clustering near **22.5** is the core edge vs NT **21.5**. Matchstat quotes **~73.5% Over 20** (lower bar) — consistent with a distribution centered above 21.
5. **Honest range:** P(Over 21.5) **0.55–0.62**. Use mid **0.58** (not 0.62) to keep explore honesty given thin desk sample on GamesTotal.

| Scenario | Approx p | Over 21.5? |
|----------|----------|------------|
| 3-set | 0.38 | Always |
| SS ≥22 g | 0.20 | Yes |
| SS ≤21 g | 0.42 | No |
| **Sum Over** | **0.58** | |

**Implied @1.85** ≈ 54.1% · **edge** ≈ +3.9 pp · **EV +7.3%** · clears prefer-bar ≥0.04.

#### Risks

- Stearns straight-sets Prozorova in under-22 games (level gap / home US hard).
- Fatigue after dual long R1s → one-sided collapse either way (still often ≥21 but not guaranteed).
- Desk GamesTotal sample tiny (prior: Fernandez/Eala O21.5 Loss; Michelsen/Mannarino O21.5 Win) → **grade C explore**, stake floor **10 only**.

#### Stake

**10 NOK** (min / explore). Do not size up until more GamesTotal n.

---

## REJECTED candidates (detail)

### 2–4. Tjen, Janice vs Kalinskaya, Anna — WTA Washington hard · KO 19:00

**Verified NT (collection + dump):**

| Market | Selection | Odds |
|--------|-----------|------|
| Vinner | Kalinskaya, Anna | 1.32 |
| Vinner | Tjen, Janice | 2.90 |
| Totalt antall games 20.5 | Over 20.5 | **1.82** |
| Totalt antall games 20.5 | Under 20.5 | **1.80** |
| Tjen, Janice vinner minimum et sett | **Ja** | **1.80** |
| Tjen, Janice vinner minimum et sett | Nei | 1.85 |
| Set handikap 2-veis 1.5 | Kalinskaya −1.5 | 1.85 |

**Facts:** H2H 0–0 · Kal #20 vs Tjen #37 · R1 both SS short (Tjen 6-4 6-2 / Kal 6-4 6-1) · Kal hard WR career strong · Dimers ~**70–71%** Kal · Matchstat projection **Kal 6-4 6-3** · Tjen strong hold/FS profile keeps sets competitive.

**Games 20.5:** Scoreline market fair-ish **P(3-set) ~0.35** (always Over) + competitive SS often lands 19–22. Mean games slightly over line → mild Over lean, but Kal’s R1 return crush (opp hold **25%**) supports short SS (17–20).  
- **p_Over 0.56** · EV @1.82 = **+0.019** (meets ≥0.02 explore floor but **below prefer 0.04**; dominated by Seat A).  
- **p_Under 0.44** · EV @1.80 = **−0.208** · DROP.

**SetProp Tjen Ja @1.80:** Fair after vig ≈ coin (**~0.50–0.52**). Dimers Kal win ~70% with typical 2-0 share → Tjen takes a set ~**0.50–0.53**.  
EV @0.52×1.80−1 = **−0.064**. **DROP** (no edge).

---

### 5–6. Atmane, Terence vs Tabilo, Alejandro — ATP Washington hard · KO **22:30**

**Verified NT:**

| Market | Selection | Odds |
|--------|-----------|------|
| Vinner | Atmane, Terence | 1.75 |
| Vinner | Tabilo, Alejandro | 1.90 |
| Totalt antall games 23.5 | Over 23.5 | **1.90** |
| Totalt antall games 23.5 | Under 23.5 | **1.75** |
| 1. Sett - vinner | Atmane / Tabilo | 1.77 / 1.87 |
| 2. Sett - vinner | Atmane / Tabilo | 1.77 / **1.87** |
| Eksakt antall sett | 2 / 3 | 1.60 / 2.10 |

**Facts:** H2H 0–0 · both lefties · Atmane #56 d. (6) Tiafoe 4-6 6-3 6-4 · Tabilo #30 d. Griekspoor 7-6 4-6 6-4 · coin-flip ML (prior tennis seat: Atmane ML −EV) · Matchstat even / ~70% Over **20** only · scores24 Over **21.5** (too low vs NT 23.5).

**Games 23.5:** Fair P(3-set) from NT ≈ **0.43**. 3-set almost always Over 23.5, but competitive men’s SS often **20–23** (TB + hold) → Under path real. NT **Under juice** (1.75 vs 1.90) already prices slight Under lean.  
- Honest **p_Over ≈ 0.50–0.54** → mid **0.52** · EV @1.90 = **−0.012**. **DROP**.

**2. Sett Tabilo @1.87:** Conditional set winner in even match ≈ **0.47–0.50**. EV negative. **DROP**.

---

### 7. Optional set HC — Prozorova +1.5 sets @1.52

NT **Set handikap 2-veis 1.5: Prozorova, Tatiana +1.5 @1.52** ≡ Prozorova wins ≥1 set (same as set-prop Nei on Stearns −1.5 / Prozorova min-set Ja).  
Market fair ~**0.62–0.66** for “takes a set” given dog profile, but **1.52** needs **≥0.66** for +EV@0.04. Sportytrader likes Prozorova +1.5 set as value vs short Stearns ML — still **thin/negative at 1.52** after honest p **0.62** → EV **−0.058**. Prefer the **GamesTotal Over** which is the cleaner mis-line vs US 22.5.

---

## Portfolio construction (this explore seat)

| Decision | Match | Selection | Odds | p | EV | Stake |
|----------|-------|-----------|------|---|-----|-------|
| **PLACE** | Prozorova vs Stearns | **Totalt antall games 21.5: Over 21.5** | **1.85** | **0.58** | **+7.3%** | **10** |
| DROP | Tjen vs Kalinskaya | Games O/U 20.5 either side | 1.80–1.82 | — | ≤+1.9% / deep − | 0 |
| DROP | Tjen vs Kalinskaya | Tjen min sett Ja | 1.80 | 0.52 | −6.4% | 0 |
| DROP | Atmane vs Tabilo | Games 23.5 / set props | ~1.87–1.90 | — | ≤0 | 0 |

**Placeable tennis explore seats: 1**  
**Stake sum: 10 NOK**  
**Ledger actions: none** (research-only)

### Notes for desk
- Exact NT string for auto-log / PLACE_THESE: **`Totalt antall games 21.5: Over 21.5`** on **`Prozorova, Tatiana vs Stearns, Peyton`**.
- cat = **GamesTotal** (explore thin family; prior n≈2 on board).
- Do **not** double-up with Stearns ML (already rejected as −EV in main tennis seat).
- Kick-off **2026-07-30** (Memphis R2 20:20 CEST).
- If odds drift: re-check Over still ≥1.80 before place; if line moves to 22.5 on NT, re-model (edge shrinks).

---

### EV / Stake calculations complete

| Bet | Odds | Est. Prob | EV | Stake (NOK) | Category |
|-----|------|-----------|-----|-------------|----------|
| Totalt antall games 21.5: Over 21.5 | 1.85 | 0.58 | **+0.073** | **10** | GamesTotal |

Optimistic p=0.62 → EV +0.147 · Conservative p=0.55 → EV +0.0175 (still ≥0.02 floor; base 0.58 used).

**Ready for portfolio construction / desk merge. No ledger writes.**

---

*research-seat · tennis GAMES/SETS explore · 2026-07-30 · live web completed · no ledger mutations*
