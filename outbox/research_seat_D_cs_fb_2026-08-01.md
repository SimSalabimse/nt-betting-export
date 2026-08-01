# Research seat D — CS + Norway midday FB | 2026-08-01

**Role:** research-seat (read-only) · **Ledger:** DO NOT mutate  
**Board:** `data/odds/collections/collection_20260801_034633.json`  
**Mandate:** EV>0 · match-specific sources · **no dog+HC autopilot** · max **2** placeables · prefer fav ML / map under when edge · FaZe +1.5 only if supported  
**Actions NOT taken:** no append_pending / place-ack / abandon / settle / bet_log / bankroll edits  

**Placeable count this seat: 1 / 2**

| Decision | Match | Exact NT selection | Odds | p_model | EV | cat | structure |
|----------|-------|-------------------|------|---------|-----|-----|----------|
| **PLACE** | Frigg - Ullern | **Over 3.5** | **1.47** | **0.72** | **+0.058** | TOTAL | total |
| DROP | Team Spirit - Faze Clan | Team Spirit | 1.17 | 0.84 | −0.017 | CS_ML | fav |
| DROP | Team Spirit - Faze Clan | Under 2.5 | 1.55 | 0.63 | −0.024 | MAP_TOTALS | total |
| DROP | Team Spirit - Faze Clan | Team Spirit -1.5 | 1.72 | 0.57 | −0.020 | MAP_HC | fav |
| DROP | Team Spirit - Faze Clan | Faze Clan +1.5 | 1.90 | 0.43 | −0.183 | MAP_HC | dog |
| DROP | Frigg - Ullern | Frigg | 1.58 | 0.56 | −0.115 | HUB | fav |
| DROP | Frigg - Ullern | Ja *(Begge lag scorer)* | 1.25 | 0.80 | **0.000** | BTTS | total |
| DROP | Pors Fotball - Brattvåg | Brattvåg | 1.80 | 0.50 | −0.100 | HUB | fav |

**Why not 2 placeables:** CS board prices de-vig near fair after QF form; desk **esports map-HC caution** blocks forcing Spirit −1.5; Frigg BTTS @1.25 is form-true but juice-dead (EV≈0) and highly correlated with O3.5. Brattvåg away ML fails form check. No dog+HC forced.

---

## Summary table (all researched)

| # | Match | Selection (exact NT) | Odds | stake | p_model | EV | grade | cat | structure | reject | one-line why |
|---|-------|----------------------|------|-------|---------|-----|-------|-----|-----------|--------|--------------|
| 1 | Frigg - Ullern | **Over 3.5** | **1.47** | **10** | **0.72** | **+0.058** | B | TOTAL | total | **false** | 3.div open game; both sides O3.5-heavy form; clears bar |
| 2 | Team Spirit - Faze Clan | Team Spirit | 1.17 | 0 | 0.84 | −0.017 | B | CS_ML | fav | **true** | Fair ~0.79; need ≥0.872 for EV0.02 — juice too short |
| 3 | Team Spirit - Faze Clan | Under 2.5 | 1.55 | 0 | 0.63 | −0.024 | B | MAP_TOTALS | total | **true** | Fair ~0.59; honest U ~0.62–0.64 < BE 0.658 |
| 4 | Team Spirit - Faze Clan | Team Spirit -1.5 | 1.72 | 0 | 0.57 | −0.020 | C | MAP_HC | fav | **true** | Fair ~0.52; HC caution; FaZe just 2–1 MongolZ with fight |
| 5 | Team Spirit - Faze Clan | Faze Clan +1.5 | 1.90 | 0 | 0.43 | −0.183 | C | MAP_HC | dog | **true** | Not supported vs #1 VRS / #3 HLTV Spirit; dog+HC veto |
| 6 | Team Spirit - Faze Clan | Over 20.5 *(1. Kart runder)* | 1.67 | 0 | 0.55 | −0.082 | C | MAP_TOTALS | total | **true** | Map unknown; round total high var |
| 7 | Frigg - Ullern | Frigg | 1.58 | 0 | 0.56 | −0.115 | B | HUB | fav | **true** | Model ~56% vs need ≥0.646 for EV0.02 |
| 8 | Frigg - Ullern | Ja *(BTTS)* | 1.25 | 0 | 0.80 | 0.000 | C | BTTS | total | **true** | Form true (~80–84%) but price needs ~0.816 for EV0.02 |
| 9 | Pors Fotball - Brattvåg | Brattvåg | 1.80 | 0 | 0.50 | −0.100 | C | HUB | fav | **true** | Table 3rd vs 9th but recent L/D/L + away; fair ~0.50 |
| 10 | Askøy / Vard / Os | various favs | 1.30–1.62 | 0 | — | — | D | HUB | fav | **true** | Thin research window; short juice; skip over Frigg total |

---

## 1) Team Spirit vs Faze Clan — CS (BLAST Bounty S2 Finals SF)

### Event / stage

| Field | Value |
|-------|--------|
| match | Team Spirit - Faze Clan |
| KO | **2026-08-01 12:30** Europe/Oslo |
| competition | **BLAST Bounty 2026 Season 2 Finals** · **Semi-final** · single-elim |
| format | **Bo3 LAN** (Malta) · winner → GF (Bo5 Sun) |
| NT tournament | Blast Premier Series - BLAST |
| idfoevent | `8580361.1` |
| live | false |
| HLTV event | [8247](https://www.hltv.org/events/8247/blast-bounty-2026-season-2-finals) |
| HLTV match | [2396020](https://www.hltv.org/matches/2396020/faze-vs-spirit-blast-bounty-2026-season-2-finals) |

### Rosters / ranks

| Side | HLTV ~ | VRS note | Lineup (Finals) |
|------|--------|----------|-----------------|
| **Spirit** | **#3** | **#1 VRS** at event field | sh1ro · magixx · tN1R · zont1x · **donk** · coach hally |
| **FaZe** | **#13–15** | mid-tier | frozen · Twistzz · Neityu · jcobbb · **JBOEN** · coach enkay J |

Spirit = only top-10 team to make these Finals (Falcons/Vitality/FURIA out online).

### Path in

| Team | QF result | Notes |
|------|-----------|-------|
| **Spirit** | **2–0 Liquid** (Dust2 13–7, Anubis 13–5) | donk **1.76** rating / 107 ADR series; clean stomp |
| **FaZe** | **2–1 The MongolZ** (Nuke **16–12 OT**, Mirage 7–13, Ancient 13–8) | Came back from **3–12** on Nuke (13 rounds straight); JBOEN series top; **3 maps + OT day before SF** |

### NT board (collection_20260801_034633)

| Market | Outcome (exact NT) | Odds |
|--------|-------------------|------|
| Vinner | **Team Spirit** | **1.17** |
| Vinner | **Faze Clan** | **4.4** |
| Kart handikap 2-veis -1.5 | **Team Spirit -1.5** | **1.72** |
| Kart handikap 2-veis -1.5 | **Faze Clan +1.5** | **1.90** |
| Totalt antall kart 2.5 | **Over 2.5** | **2.2** |
| Totalt antall kart 2.5 | **Under 2.5** | **1.55** |
| Korrekt resultat (Kart) Bo3 | 2-0 / 2-1 / 1-2 / 0-2 | 1.72 / 2.9 / 7.2 / 10.5 |
| 1. Kart - vinner | Team Spirit / Faze Clan | 1.30 / 3.05 |
| 1. Kart - totalt antall runder | Over 20.5 / Under 20.5 | **1.67** / 1.95 |

### De-vig / break-evens

**ML overround:** 1/1.17 + 1/4.4 = 0.8547 + 0.2273 = **1.082**  
→ fair **P(Spirit)** ≈ **0.790** · **P(FaZe)** ≈ **0.210**

**MAP_HC:** 1/1.72 + 1/1.90 = 0.5814 + 0.5263 = **1.108**  
→ fair **P(Spirit −1.5)** ≈ **0.525** · **P(FaZe +1.5)** ≈ **0.475**

**MAP_TOTALS:** 1/2.2 + 1/1.55 = 0.4545 + 0.6452 = **1.100**  
→ fair **P(O2.5)** ≈ **0.413** · **P(U2.5)** ≈ **0.587**

**Correct score raw → norm (sum ≈ 1.160):**

| Score | Raw | Norm |
|-------|-----|------|
| Spirit 2-0 | 0.581 | **0.501** |
| Spirit 2-1 | 0.345 | **0.297** |
| FaZe 1-2 | 0.139 | **0.120** |
| FaZe 0-2 | 0.095 | **0.082** |

→ CS-implied Spirit series ≈ **0.80** · Spirit −1.5 ≈ **0.50** · U2.5 ≈ **0.58** (aligns).

| Selection | Odds | BE EV=0 | BE EV=0.02 | BE EV=0.04 |
|-----------|------|---------|------------|------------|
| Team Spirit | 1.17 | 0.855 | **0.872** | 0.889 |
| Under 2.5 | 1.55 | 0.645 | **0.658** | 0.671 |
| Team Spirit -1.5 | 1.72 | 0.581 | **0.593** | 0.605 |
| Faze Clan +1.5 | 1.90 | 0.526 | **0.537** | 0.547 |
| Over 20.5 map1 rds | 1.67 | 0.599 | **0.611** | 0.623 |

### Model (honest)

| Selection | p_model | EV | Call |
|-----------|---------|-----|------|
| Team Spirit ML | **0.84** (range 0.80–0.87) | 0.84×1.17−1 = **−0.017** | DROP |
| Under 2.5 | **0.63** (0.60–0.66) | **−0.024** | DROP |
| Team Spirit -1.5 | **0.57** (0.53–0.61) | **−0.020** | DROP |
| Faze Clan +1.5 | **0.43** | **−0.183** | DROP |
| Map1 O20.5 | **0.55** | **−0.082** | DROP |

**Why no CS place:**
1. **ML:** form + rank gap real, but @1.17 needs ~87% — market already ~79% fair; no soft edge on NT.  
2. **U2.5 / −1.5:** correlated sweep bets; market ~52–59%; FaZe’s **2–1 + 3–12 comeback** vs MongolZ shows they can steal maps; desk **MAP_HC caution** (sport_edges) blocks thin HC. Fatigue (OT day) is real but already in price.  
3. **FaZe +1.5:** not supported vs only T1 side with donk in form — **explicit dog+HC veto**.

```
match: Team Spirit - Faze Clan
selection: Team Spirit
odds: 1.17
stake: 0
p_model: 0.84
EV: -0.017
grade: B
cat: CS_ML
structure: fav
sources: https://www.hltv.org/events/8247/blast-bounty-2026-season-2-finals|https://www.hltv.org/news/45205/spirit-advance-to-blast-bounty-semis-over-liquid|https://www.hltv.org/news/45212/faze-grab-semi-final-berth-over-the-mongolz|https://www.hltv.org/matches/2396020/faze-vs-spirit-blast-bounty-2026-season-2-finals|https://www.hltv.org/news/45190/blast-bounty-2026-season-2-finals-team-list-completed-with-just-one-top-10-team
reject: true
reason: Heavy fav priced correctly; need p≥0.872 for EV0.02
```

```
match: Team Spirit - Faze Clan
selection: Under 2.5
odds: 1.55
stake: 0
p_model: 0.63
EV: -0.024
grade: B
cat: MAP_TOTALS
structure: total
sources: https://www.hltv.org/events/8247/blast-bounty-2026-season-2-finals|https://www.hltv.org/news/45205/spirit-advance-to-blast-bounty-semis-over-liquid|https://www.hltv.org/news/45212/faze-grab-semi-final-berth-over-the-mongolz
reject: true
reason: Prefer map under when edge — no edge; fair ~0.59, model 0.63 < BE 0.658
```

```
match: Team Spirit - Faze Clan
selection: Faze Clan +1.5
odds: 1.90
stake: 0
p_model: 0.43
EV: -0.183
grade: C
cat: MAP_HC
structure: dog
sources: https://www.hltv.org/news/45212/faze-grab-semi-final-berth-over-the-mongolz|https://www.hltv.org/events/8247/blast-bounty-2026-season-2-finals
reject: true
reason: Dog map HC vs #1-field Spirit unsupported; mandate veto
```

---

## 2) Frigg vs Ullern — Norge Norsk Tipping-ligaen avd. 1 (3. div)

### Event

| Field | Value |
|-------|--------|
| match | Frigg - Ullern |
| KO | **2026-08-01 12:30** +02 |
| tournament | Norge - Norsk Tipping-ligaen, avd. 1 |
| idfoevent | `8570501.1` |
| table (≈) | Frigg **6th–7th** 13gp **21 pts** (+7) · Ullern **11th** 13gp **10 pts** (−12) |

### NT board (key)

| Market | Outcome | Odds |
|--------|---------|------|
| HUB | **Frigg** | **1.58** |
| HUB | Uavgjort | 4.9 |
| HUB | Ullern | 3.55 |
| Handikap 3-veis 0:1 | Frigg -1 / Uavgjort -1 / Ullern +1 | 2.2 / 4.2 / 2.2 |
| Totalt antall mål O/U **3.5** | **Over 3.5** / Under 3.5 | **1.47** / 2.25 |
| Totalt antall mål O/U 4.5 | Over / Under | 2.05 / 1.58 |
| Begge lag scorer | **Ja** / Nei | **1.25** / 3.15 |

**HUB de-vig:** 1/1.58+1/4.9+1/3.55 ≈ **1.119** → fair Frigg ≈ **0.566** · D ≈ **0.182** · Ullern ≈ **0.252**

### Form (match-specific)

**Frigg (recent):** Ready **3–3** · Bærum **1–1** · Lokomotiv Oslo **1–3** (W) · Heming **4–1** · Gamle Oslo **1–3** → high-event, BTTS almost always; O3.5 in **4/5**.  
**Ullern (recent):** Heming **1–3** L · Asker **3–2** L · KFUM 2 **2–3** L · Gamle Oslo **2–3** W · Konnerud **2–1** W → **5/5 O3.5**, leaky defence (21–33 season).  
**H2H 2026:** Ullern **1–2** Frigg (16 May). Historical: Frigg dominate series (e.g. 0–8, 2–0, 1–0).  
**Model (Wincomparator):** Frigg win **55.6%** / D **17.7%** / Ullern **26.7%** · O2.5 **~80%** · BTTS Yes **~84%**. Books HUB ~1.50–1.60.

### Placeable detail

```
match: Frigg - Ullern
selection: Over 3.5
odds: 1.47
stake: 10
p_model: 0.72
EV: +0.058
grade: B
cat: TOTAL
structure: total
sources: https://www.wincomparator.com/predictions/frigg-oslo-ullern-8244200/|https://www.soccerpunter.com/h2h/Ullern-vs-Frigg/24401/12002/|https://www.aiscore.com/head-to-head/soccer-frigg-vs-ullern-fc|https://dailysports.net/stat/football/frigg-vs-ullern/|https://www.sofascore.com/football/match/frigg-ullern/gosgr
reject: false
reason: Both sides goal-heavy 3.div profile; O3.5 form 4/5+5/5; honest p 0.72 vs implied 0.680
why: Best researched +EV total on midday Norway board; prefer total over short fav ML
```

**EV math:** \(0.72 \times 1.47 - 1 = +0.0584\)  
Conservative \(p=0.68\): EV ≈ **0** · Optimistic \(p=0.75\): EV ≈ **+0.10**  
Break-even for EV≥0.02 @1.47: \(p \ge 0.694\). Base clears.

**Stake:** **10 NOK** min (grade B lower-div total; do not size up).  
**Caveats:** 3.div data noise; one cagey 1–0 H2H exists historically; correlated with BTTS (do not also stack BTTS same ticket portfolio blindly).

### Rejected Frigg alts

```
match: Frigg - Ullern
selection: Frigg
odds: 1.58
stake: 0
p_model: 0.56
EV: -0.115
grade: B
cat: HUB
structure: fav
sources: https://www.wincomparator.com/predictions/frigg-oslo-ullern-8244200/|https://www.soccerpunter.com/h2h/Ullern-vs-Frigg/24401/12002/
reject: true
reason: Fav ML short; model ~56% matches de-vig; need ≥0.646
```

```
match: Frigg - Ullern
selection: Ja
odds: 1.25
stake: 0
p_model: 0.80
EV: 0.000
grade: C
cat: BTTS
structure: total
sources: https://www.wincomparator.com/predictions/frigg-oslo-ullern-8244200/
reject: true
reason: Form supports ~80–84% but @1.25 EV≈0 after haircut; O3.5 better price vehicle for same script
```

---

## 3) Pors Fotball vs Brattvåg — 2. divisjon avd. 1

### Snapshot

| Field | Value |
|-------|--------|
| KO | **2026-08-01 13:00** +02 |
| idfoevent | `8574973.1` |
| table | Brattvåg **3rd** 13gp **8-1-4 25 pts +11** · Pors **~9th** 13gp **5-3-5 18 pts −2** |
| NT HUB | Pors **3.4** / X **3.7** / **Brattvåg 1.80** |
| de-vig Brattvåg | ≈ **0.496** |

**Form conflict:** Brattvåg quality season (1.9 GF / 1.1 GA) but **recent L D L W L** including **3–5 home** to Mjøndalen. Pors form **W L W D W**, home in Porsgrunn. H2H Apr 2026 Brattvåg home win; 2025 split.

**nb-bet:** pred 1–2 Brattvåg; open books ~Pors 3.39 / X 3.40 / Brattvåg **1.95** — NT **1.80 is shorter** than soft books → no free away edge.

```
match: Pors Fotball - Brattvåg
selection: Brattvåg
odds: 1.80
stake: 0
p_model: 0.50
EV: -0.100
grade: C
cat: HUB
structure: fav
sources: https://www.sofascore.com/football/tournament/norway/2nd-division-group-1/11085|https://nb-bet.com/en/Events/1541060-pors-brattvag-prognoz-na-match|https://footystats.org/clubs/brattvag-il-7724|https://www.aiscore.com/tournament-norwegian-2-divisjon/0ndkz6i1nugq3z1
reject: true
reason: Away short-price fav with form dip; fair ~0.50; need ≥0.567 for EV0.02
```

O2.5 @1.52 / BTTS Ja @1.52 also near fair after form noise — **no second FB seat**.

---

## 4) Other Norway midday (Askøy / Vard / Os) — skim reject

| Match | Fav price | Why skip |
|-------|-----------|----------|
| Askøy - Fyllingsdalen | Askøy **1.30** | Extreme juice; need p≥0.785; lower-div fav trap |
| Gneist - Vard Haugesund | Vard **1.62** | Away; less researched than Frigg; no clear total board edge prioritized |
| Os lines | Os **~1.55** | Same tier noise; Frigg O3.5 has cleaner multi-source goal profile |

---

## Portfolio (this seat)

| # | Match | Exact NT string | Market context | Odds | stake | p_model | EV | cat | structure |
|---|-------|-----------------|----------------|------|-------|---------|-----|-----|----------|
| 1 | Frigg - Ullern | **Over 3.5** | Totalt antall mål - Over/Under 3.5 | **1.47** | **10** | **0.72** | **+0.058** | TOTAL | total |

**New risk if placed:** 10 NOK · **1 sport (Football)** · **1 structure (total)**  
**CS contribution:** 0 placeables (honest no edge)  
**sources=** Wincomparator · SoccerPunter · AiScore · DailySports · Sofascore · HLTV event/news QF writeups · nb-bet / Sofascore 2.div table  

**EV / stake calculations complete. Ready for portfolio construction or user confirmation.**

---

## Checklist

- [x] Board odds verified from `collection_20260801_034633.json`
- [x] Live web research Spirit–FaZe BLAST Bounty SF + Norway form
- [x] Exact NT selection strings
- [x] p_model · EV · cat · structure · sources=
- [x] Max 2 placeables (used **1**)
- [x] No dog+HC autopilot (FaZe +1.5 rejected)
- [x] Prefer fav ML / map under **when edge** — neither CS line cleared; FB total did
- [x] No ledger mutations
