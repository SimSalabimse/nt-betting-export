# Research seat — zero-history explore (PLAYER_PROP / WIN_TO_NIL / MAP_CS / tennis CS)

**Role:** research-seat (read-only) · **Ledger:** no append_pending / place-ack / abandon / settle  
**Board:** `collection_20260730_180755.json` · dump `current_odds_2026-07-30_1807.txt`  
**Families:** player scorer · win-to-nil · LoL map correct score · tennis set CS (0-2 / 2-0)  
**Desk rule:** high variance · only place if **EV clear** and **narrative strong** · prefer **DROP** over thin juice  
**Max placeable this seat: 1**  

**Placeable seats this file: 0**

---

## Summary table

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|--------|--------------|
| 1a | Brann vs Universitatea Cluj | Scorer mål: Sævar Magnusson | 2.20 | 0 | 0.14 | −0.692 | — | PLAYER_PROP | **true** | Confirmed **bench**; 0 G / ~35' in 2026 Eliteserien |
| 1b | Brann vs Universitatea Cluj | Scorer mål: Noah Holm | 2.45 | 0 | 0.40 | −0.020 | C | PLAYER_PROP | **true** | Best attacker price/fit but break-even ~0.41; only thin/flat EV |
| 1c | Brann vs Universitatea Cluj | Scorer mål: Niklas Castro | 2.55 | 0 | 0.36 | −0.082 | C | PLAYER_PROP | **true** | First-leg scorer + start; still short of clear prop edge |
| 2 | Brann vs Universitatea Cluj | Brann vinner og holder nullen: Ja | 2.40 | 0 | 0.28 | −0.328 | C | WIN_TO_NIL | **true** | First leg 2–2; Brann BTTS ≈9/10; CS+win ~26–30% vs 41.7% implied |
| 3 | Kaufland Hangry Knights vs VfB eSports | Korrekt resultat (Kart) (Best av 3): 2-0 | 1.47 | 0 | 0.55 | −0.191 | C | MAP_CS | **true** | Fav real but H2H 1–1; form gap not 71%+ 2-0; short CS juice |
| 4 | de Minaur, Alex vs Hewitt, Cruz | Korrekt resultat (best av 3): 2-0 | 1.30 | 0 | 0.66 | −0.142 | C | CS (sets) | **true** | Mismatch real but **not mid-odds**; 3-set grind R1; Hewitt set threat |

**Portfolio action:** **PASS entire explore seat.** No ticket to mutator.

EV formula used throughout: \(EV = p_{model} \times odds - 1\). Place bar ≈ **EV ≥ +0.05** with strong narrative; high-variance families need **both**.

---

## Context (shared Brann fixture)

| Field | Value |
|-------|--------|
| Event | Brann – Universitatea Cluj |
| Comp | UEFA Conference League 2Q return |
| KO | 2026-07-30 **19:00** Europe/Oslo |
| NT HUB | Brann **1.35** / U **4.7** / Cluj **6.9** |
| First leg | **U Cluj 2–2 Brann** (Castro 40', Myhre 53'; Lukić 85', Pinho 87') |
| Aggregate | Level; winner advances (extra time/pens possible after 90') |

**Confirmed / listed Brann XI (4-3-3, Sportsgambler team news):** Dyngeland; De Roeve, Knudsen, Pedersen, Soltvedt; Wassberg, Lungi Sørensen, Myhre; **Mathisen, Noah Holm, Castro**.  
**Bench attackers of note:** Ingason, Finne, **Sævar Magnusson**, Eriksen, Haaland.

---

## 1. PLAYER_PROP — Scorer mål (anytime)

### 1a. Sævar Magnusson @ 2.20 — **REJECT (hard)**

```
match: Brann vs Universitatea Cluj
selection: Scorer mål: Sævar Magnusson
odds: 2.20
stake: 0
p_model: 0.14
EV: -0.692
grade: —
cat: PLAYER_PROP
sources: https://www.sportsgambler.com/betting-tips/football/brann-vs-universitatea-cluj-prediction-lineups-odds-2026-07-30/|https://www.fotmob.com/players/683355/saevar-atli-magnusson|https://www.espn.com/soccer/player/_/id/326637/saevar-atli-magnusson|https://en.wikipedia.org/wiki/S%C3%A6var_Atli_Magn%C3%BAsson|https://www.uefa.com/uefaconferenceleague/match/2048783--brann-vs-u-cluj/
reject: true
reason: Bench + near-zero 2026 involvement; market prices him as lead scorer without minutes
why: NT shortest anytime price is on a player not expected to start
```

**Facts**

- Sportsgambler **confirmed lineup** lists Magnusson among **substitutes**, not the starting front three (Holm–Castro–Mathisen).
- 2026 Eliteserien: **0 goals, ~0–1 start / sparse minutes** (FotMob ~35'; ESPN 0 starts / 1 sub appearance in snapshot).
- 2025 haul at Brann was real; **2026 role collapse** kills anytime at short price.

**p_model:** Sub-only path → late impact + finish ≈ **0.10–0.18** (use **0.14**).  
**EV** = \(0.14 \times 2.20 - 1 = -0.692\).  
**Implied** \(1/2.20 \approx 45.5\%\) is fantasy for a non-starter.

**DROP.** Do not explore this name further unless live news flips him into XI.

---

### 1b. Noah Holm @ 2.45 — **REJECT (thin)**

```
match: Brann vs Universitatea Cluj
selection: Scorer mål: Noah Holm
odds: 2.45
stake: 0
p_model: 0.40
EV: -0.020
grade: C
cat: PLAYER_PROP
sources: https://www.sportsgambler.com/betting-tips/football/brann-vs-universitatea-cluj-prediction-lineups-odds-2026-07-30/|https://www.fotmob.com/players/1186576/noah-holm|https://www.espn.com/soccer/player/_/id/277007/noah-holm|https://www.sportytrader.com/en/betting-tips/sk-brann-universitatea-cluj-361915/|https://www.sportsmole.co.uk/football/europa-conference-league/sk-brann-vs-universitatea-cluj_game_252444.html
reject: true
reason: Starting 9 + open game; fair price not fat EV; zero-history prop needs clear edge
why: Best fit on board; still ~flat EV after honest p
```

**Facts**

- **Starting** CF in listed XI; Sportsgambler last-10 attack leaders include Holm (**3 G** in their 10-game slice); broader Eliteserien **~5 G** (FotMob/ESPN).
- Match environment: Sportytrader **O2.5** lean; first leg **4 goals**; Brann last-10 **BTTS 9/10**, O2.5 heavy; Sportsmole model **BTTS ~54.5%**, Brann win ~51%.
- Team goal share for CF in a 1.8–2.2 xG home European night often lands anytime in **high-30s / low-40s** once minutes/rotation risk applied.

**Math**

| Scenario | p | EV @ 2.45 |
|----------|---|-----------|
| Conservative | 0.36 | −0.118 |
| **Base** | **0.40** | **−0.020** |
| Optimistic | 0.44 | +0.078 |
| Break-even | 0.408 | 0 |
| EV +0.05 bar | ≥0.429 | +0.05 |

**Narrative:** Open game helps, but Cluj can park and set pieces; European intensity + three-pronged attack dilutes single-player goals. **No clear misprice** vs fair ~0.38–0.42. Desk rule on high-variance props: **DROP thin**.

---

### 1c. Niklas Castro @ 2.55 — **REJECT**

```
match: Brann vs Universitatea Cluj
selection: Scorer mål: Niklas Castro
odds: 2.55
stake: 0
p_model: 0.36
EV: -0.082
grade: C
cat: PLAYER_PROP
sources: https://www.sportsgambler.com/betting-tips/football/brann-vs-universitatea-cluj-prediction-lineups-odds-2026-07-30/|https://www.sportsmole.co.uk/football/europa-conference-league/sk-brann-vs-universitatea-cluj_game_252444.html|https://www.uefa.com/uefaconferenceleague/match/2048783--brann-vs-u-cluj/
reject: true
reason: First-leg goal + start is narrative not edge; EV still negative at honest p
why: Wide/hybrid role; scorer market still priced near fair
```

**Facts:** Scored 40' first leg; listed starter RW/AM; last-10 multi-goal threat but lower pure CF shot volume than Holm.

**p_model 0.34–0.38** (use **0.36**). EV = \(0.36 \times 2.55 - 1 = -0.082\).  
Optimistic 0.41 → +0.045 still **under** clear-edge bar for first-time prop family.

**Also scanned (no deep place case):** Finne 2.55 / Ingason 3.10 — both **bench** in confirmed XI → worse than Holm path.

---

## 2. WIN_TO_NIL — Brann vinner og holder nullen: Ja @ 2.40 — **REJECT**

```
match: Brann vs Universitatea Cluj
selection: Brann vinner og holder nullen: Ja
odds: 2.40
stake: 0
p_model: 0.28
EV: -0.328
grade: C
cat: WIN_TO_NIL
sources: https://www.sportytrader.com/en/betting-tips/sk-brann-universitatea-cluj-361915/|https://www.sportsgambler.com/betting-tips/football/brann-vs-universitatea-cluj-prediction-lineups-odds-2026-07-30/|https://www.sportsmole.co.uk/football/europa-conference-league/sk-brann-vs-universitatea-cluj_game_252444.html|https://oddspedia.com/us/soccer/brann-universitatea-cluj-2003582/picks|https://www.uefa.com/uefaconferenceleague/match/2048783--brann-vs-u-cluj/
reject: true
reason: Clean sheet + win requires dual outcome; first-leg 2-2 and BTTS form destroy CS leg
why: Market ~42% implied; honest WTN ~26–30%
```

**Facts**

- **First leg 2–2** away — Cluj already scored twice vs this Brann side.
- Sportsgambler: Brann last 10 **BTTS Yes in 9/10** (also 9/10 home); O2.5 in **10/10** last 10.
- Sportytrader: Brann **last 11 all O2.5**; tip **Over 2.5**; model **Brann win only ~45%** (not the 74% short HUB implies).
- Sportsmole score model: Brann win **51.3%**; Cluj **U0.5 goals ~39.6%**; top WTN lines **1-0 (9.7%), 2-0 (8.3%), 3-0 (5.0%)** ≈ **~23%+** for main clean-sheet wins before tail.
- Sportsgambler main tip **Cluj AH +1.25** and CS lean **1-1** — explicit anti-clean-sheet / anti-blowout narrative.
- NT **Cluj U0.5 goals 2.15** (~46.5% raw) and **BTTS Ja 1.70** already price meaningful Cluj score risk; WTN must *also* win 90'.

**Math**

| Component | Estimate |
|-----------|----------|
| Brann 90' win (honest, agg-level game) | 0.48–0.55 |
| Cluj clean sheet (Brann defense) | 0.30–0.38 |
| Joint (not independent; use score matrix) | **0.26–0.30** |
| **p_model** | **0.28** |
| Implied @ 2.40 | 0.417 |
| **EV** | \(0.28 \times 2.40 - 1 = \mathbf{-0.328}\) |
| EV +0.05 needs p | ≥ 0.438 |

**DROP.** Zero-history WIN_TO_NIL with **strong anti-CS narrative**. Opposite of “clear EV.”

---

## 3. MAP_CS — Kaufland Hangry Knights 2-0 @ 1.47 — **REJECT**

```
match: Kaufland Hangry Knights vs VfB eSports
selection: Korrekt resultat (Kart) (Best av 3): 2-0
odds: 1.47
stake: 0
p_model: 0.55
EV: -0.191
grade: C
cat: MAP_CS
sources: https://www.strafe.com/match/vfb-esports-vs-kaufland-hangry-knights-group-b-prime-league-1st-division-summer-2026-11f445/|https://www.sofascore.com/esports/match/vfb-esports-kaufland-hangry-knights/CqHdsBlPi|https://lol.fandom.com/wiki/VfB_eSports/Tournament_Results
reject: true
reason: Need p≥0.714 for +5% EV; form/H2H do not support ~70%+ 2-0
why: Fav yes; 2-0 CS short; H2H split; VfB can steal a map in Bo3
```

**Board (NT)**

| Market | Selection | Odds |
|--------|-----------|------|
| Vinner | Kaufland Hangry Knights | **1.10** |
| Kart HC -1.5 | KHK -1.5 | **1.52** |
| Totalt kart 2.5 | Under 2.5 | **1.40** |
| **Korrekt resultat (Kart) Bo3** | **2-0** | **1.47** |
| | 2-1 | 3.10 |
| | 1-2 | 10.5 |
| | 0-2 | 12.0 |

KO: 2026-07-30 **19:00** · Prime League 1st Division Summer · Group B · **Bo3**.

**Form / H2H (Strafe)**

| Side | Strafe rank | Form score | Last 5 W | Notes |
|------|-------------|------------|----------|-------|
| **KHK** | #74 | **5/10** | **3/5** | Stronger org / mid-table PRM |
| **VfB** | #168 | **2/10** | **1/5** | Newly promoted / weaker, still Bo3 variance |

- H2H all-time listed: **1–1** (Spring 2026 VfB **1–0** KHK; Summer R1 Jul 16 KHK **1–0** VfB — Bo1 RS).
- Community vote ~**81%** KHK series win — aligns with short ML, **not** with 68% pure 2-0.

**Math**

- Implied 2-0: \(1/1.47 \approx 68.0\%\).
- Break-even EV+0.05: \(p > 1.05/1.47 \approx 0.714\).
- Model path: series win **0.72–0.78** × P(2-0 \| win) **0.58–0.68** (regional Bo3 underdogs take maps often) → **p_2-0 ≈ 0.48–0.55**.
- **Base p_model = 0.55** → EV = \(0.55 \times 1.47 - 1 = -0.191\).
- Optimistic p=0.65 → EV still **−0.045**.

Desk gate was explicit: **only if form dominates**. Form gap is real; **not domination to 71%+ map-sweep**. Short CS + prior VfB H2H win = **DROP**. (Learning context: avoid short LoL chalk without deep form edge.)

---

## 4. Tennis CS — de Minaur 2-0 @ 1.30 — **REJECT**

```
match: de Minaur, Alex vs Hewitt, Cruz
selection: Korrekt resultat (best av 3): 2-0
odds: 1.30
stake: 0
p_model: 0.66
EV: -0.142
grade: C
cat: CS (sets)
sources: https://www.thestatszone.com/alex-de-minaur-vs-cruz-hewitt-preview-prediction-2026-washington-open-mubadala-dc-open-round-of-16-212522|https://www.nine.com.au/sport/tennis/news-cruz-hewitt-maiden-atp-tour-victory-washington-dc-results-20260729-p60jh1.html|https://scores24.live/en/tennis/m-30-07-2026-de-minaur-alex-hewitt-cruz-prediction|https://www.oddschecker.com/tennis/atp-washington/alex-de-minaur-v-cruz-hewitt/winner|https://en.tennistemple.com/match/de-minaur-hewitt-washington-2026/9475240/
reject: true
reason: Seat rule = heavy mismatch + mid odds; 1.30 is short chalk CS, not mid
why: Rank gap huge but R1 was 3 sets; Hewitt set price ~3.05 signals real steal risk
```

**Board (NT)**

| Market | Odds |
|--------|------|
| de Minaur ML | **1.06** |
| **CS 2-0** | **1.30** |
| CS 2-1 | 4.3 |
| Hewitt to win a set: Ja | **3.05** |
| Set HC de Minaur -1.5 | 1.30 |

**Facts**

- ATP Washington R16 · defending champion de Minaur (#6-ish) vs qualifier/teen **Cruz Hewitt** (rank ~600s live, climbing after first Tour wins).
- de Minaur R1: **Tsitsipas in 3 sets** (6-4 3-6 6-3) — not a cruise script.
- Hewitt on a fairytale run (maiden ATP wins); books still price de Minaur ~1.06–1.10 but **set-win for Hewitt ~3.0** ≈ one-in-three chance he takes a set if de Minaur wins almost always.

**Math**

- Implied 2-0 \(1/1.30 \approx 76.9\%\); EV+0.05 needs \(p \ge 0.808\).
- Path: de Minaur match win **0.88–0.92** × P(2-0\|win) **0.68–0.75** (fatigue / teen free-hitting / hard-court variance) → **p_2-0 ≈ 0.62–0.70**.
- **Base 0.66** → EV = \(0.66 \times 1.30 - 1 = -0.142\).

**Gate fail:** instruction was **0-2 / 2-0 only if heavy mismatch + mid odds**. Mismatch yes; **1.30 is not mid**. No other board tennis CS cleared that dual filter (e.g. Kalinskaya 0-2 @ 1.85 is mid-ish but **not** a heavy free-roll — Tjen set-win ~1.80).

**DROP.**

---

## EV / stake calculator summary

| Bet | Odds | Est. p | EV | Stake | Category | Decision |
|-----|------|--------|-----|-------|----------|----------|
| Magnusson anytime | 2.20 | 0.14 | −69.2% | 0 | PLAYER_PROP | DROP |
| Holm anytime | 2.45 | 0.40 | −2.0% | 0 | PLAYER_PROP | DROP |
| Castro anytime | 2.55 | 0.36 | −8.2% | 0 | PLAYER_PROP | DROP |
| Brann win to nil Ja | 2.40 | 0.28 | −32.8% | 0 | WIN_TO_NIL | DROP |
| KHK map 2-0 | 1.47 | 0.55 | −19.1% | 0 | MAP_CS | DROP |
| de Minaur sets 2-0 | 1.30 | 0.66 | −14.2% | 0 | CS | DROP |

**EV/Stake calculations complete. Ready for portfolio construction or user confirmation.**  
→ **No placeable from this explore seat** (0 / max 1). Mutator should not log any row from this file.

---

## Learning / desk notes (non-mutating)

1. **Scorer markets on NT can list non-starters as shortest prices** — always cross-check XI before PLAYER_PROP explore.
2. **Win-to-nil after high-scoring first legs** is structurally hostile; treat as two correlated legs, not “fav + a bit.”
3. **LoL 2-0 at ~1.45–1.55** with ML ~1.10 is usually **priced as soft sweep**; require true series win ≥80% *and* map dominance, not just rank gap.
4. **Tennis 2-0 &lt;1.40** fails the “mid odds + mismatch” explore filter by construction — skip unless desk redefines band.

**Actions NOT taken:** no ledger mutations, no PLACE_THESE write, no bet_log edit.
