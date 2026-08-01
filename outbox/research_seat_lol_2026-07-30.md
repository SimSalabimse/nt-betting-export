# Research seat — LoL (LFL) — 2026-07-30

**Role:** research-seat (read-only) · no ledger mutations  
**Sport:** League of Legends · **League:** LFL Summer 2026 (Ligue Française de LoL / Riot LoL)  
**Format note:** NT + LOLTV = **Bo1** regular season (Strafe page incorrectly labels Bo3 in places — ignore for pricing)  
**Desk rule applied:** prefer **reject** if only thin odds juice without form edge · max **1** placeable seat  
**Learning context:** Weibo Gaming ML @1.50 Loss (`learn=process_miss`) — avoid short LoL favs without clear form/H2H edge + deep sources  

**Placeable seats this file: 0**

---

## Candidate A (primary) — REJECT

| Field | Value |
|-------|--------|
| match | Joblife vs Skillcamp |
| selection | Vinner: Joblife |
| odds | **1.42** (Skillcamp 2.50) |
| KO | 2026-07-30 **20:00** Europe/Oslo (18:00 UTC) |
| competition | LFL - Riot LoL |
| cat | ML / LoLML |
| stake | n/a |
| p_model | **0.58** (base; range 0.54–0.64) |
| EV | **−0.176** base (−17.6%); optimistic p=0.64 → EV=−0.091 |
| grade | — |
| **reject** | **true** |

### Implied / EV math

- Market implied Joblife: \(1/1.42 \approx 70.4\%\)
- Break-even for +5% EV at 1.42: \(p > 1.05/1.42 \approx 0.739\)
- Base model **58%** (H2H drag + peer Summer form): \(0.58 \times 1.42 - 1 = -0.176\)
- Even “generous” **64%** (rank gap only): still **−9% EV**

### League / series

- LFL Summer 2026 Week 2 · online regular season · **Bo1**
- Patch context: recent LFL games logged on 16.14 (KCB–Galions etc.)

### Recent form (Summer 2026, key results)

**Joblife (approx. top-half, last match L):**

| Date | Opp | Result |
|------|-----|--------|
| 29 Jul | Karmine Corp Blue | **L 0–1** |
| 28 Jul | Vitality.Bee | **W 1–0** |
| 23 Jul | Ici Japon Corp eSport | **W 1–0** |
| 22 Jul | Solary | **W** (Solary 0–1 Joblife) |
| 21 Jul | Galions | **W** (Galions 0–1 Joblife) |

Strafe last-10 form score **4/10**; last-5 wins: **3/5**. Just lost to KCB night before this kick-off.

**Skillcamp (mid-table, competitive):**

| Date | Opp | Result |
|------|-----|--------|
| 29 Jul | Galions | **L 0–1** |
| 28 Jul | TLN Pirates | **W 1–0** |
| 23 Jul | Esprit Shōnen | **W 1–0** |
| 22 Jul | ZYB Esport | **W 1–0** |

Strafe last-10 **4/10**; last-5 wins: **3/5** — **same recent hit rate as Joblife**.

Liquipedia/LOLTV early Summer snapshots had both sides around **3–1** at various crawls; neither is a free-roll favourite.

### H2H (critical for Bo1)

| Source | H2H |
|--------|-----|
| LOLTV | **Joblife 0–2 Skillcamp** (Spring 2026 RS SC 1–0; Invitational SC 1–0) |
| Strafe | **Joblife 0–3 Skillcamp** (same Spring + Invitational entries; SC undefeated vs JL) |

Last meeting: **2026-05-01** Skillcamp 1–0 Joblife (LFL Spring).

**Matchup edge does not support Joblife as a ~70% side.** Historical series is a pure Skillcamp script.

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| Market juice | Joblife | Short chalk @1.42 |
| Summer recent W/L | ~even | Both ~3/5 last |
| Global rank (Strafe) | Joblife | #30 vs #103 |
| **H2H** | **Skillcamp** | **0–2 / 0–3** |
| Bo1 variance | — | High; one draft/teamfight flips |
| Desk learning | reject | Weibo short LoL fav process_miss |

**Thesis fails:** price needs ~74% for modest desk EV; true win probability after H2H + peer form is mid-high 50s. Rank gap alone is not enough juice compensation.

### Notes token (if ever re-opened — do not place)

```text
p_model=0.58; EV=-0.176; grade=C; cat=LoLML; reject=true; reason=thin_juice_no_form_edge_H2H_0-3; sources=https://loltv.gg/match/2026-07-30-joblife-vs-skillcamp|https://www.strafe.com/match/joblife-vs-skillcamp-esport-round-1-lfl-summer-2026-bc5d5c/|https://www.sofascore.com/esports/match/skillcamp-esport-joblife/Unndsdrbe|https://liquipedia.net/leagueoflegends/LFL/2026/Summer
```

**sources=**  
`https://loltv.gg/match/2026-07-30-joblife-vs-skillcamp|https://www.strafe.com/match/joblife-vs-skillcamp-esport-round-1-lfl-summer-2026-bc5d5c/|https://www.sofascore.com/esports/match/skillcamp-esport-joblife/Unndsdrbe|https://escorenews.com/en/lol/lfl-2026-summer/group-stage/karmine-corp-blue-vs-joblife-658169|https://lol.fandom.com/wiki/LFL/2026_Season`

---

## Candidate B (optional) — REJECT

| Field | Value |
|-------|--------|
| match | Karmine Corp Blue vs Ici Japon Corp eSport |
| selection | Vinner: Karmine Corp Blue |
| odds | **1.37** (IJC 2.65) |
| KO | 2026-07-30 **18:00** Europe/Oslo (16:00 UTC) |
| competition | LFL - Riot LoL |
| cat | ML / LoLML |
| stake | n/a |
| p_model | **0.72** (base; range 0.68–0.78) |
| EV | **−0.014** base (−1.4%); optimistic p=0.78 → EV=+0.069 |
| grade | — |
| **reject** | **true** |

### Implied / EV math

- Market implied KCB: \(1/1.37 \approx 73.0\%\)
- Break-even +5% EV: \(p > 1.05/1.37 \approx 0.766\)
- Base **72%** (form + H2H, Bo1 haircut): \(0.72 \times 1.37 - 1 \approx -0.014\)
- Need **≥77%** for desk-style +5% EV — aggressive for single map

### League / status at research time

- Same LFL Summer 2026 Week 2 · **Bo1**
- LOLTV match page showed **LIVE 0–0** during research (map loading / in progress) → **not a clean prematch place** even if EV were fine

### Recent form

**Karmine Corp Blue (strong Summer run, 2W streak into this match):**

| Date | Opp | Result |
|------|-----|--------|
| 29 Jul | Joblife | **W 1–0** |
| 28 Jul | Galions | **W 1–0** (dom: ~33–12, +9.3k gold, GD@15 +4.8k) |
| 23 Jul | TLN Pirates | **L 0–1** |
| 22 Jul | Esprit Shōnen | **W 1–0** |
| 21 Jul | ZYB Esport | **W 1–0** |

**Ici Japon Corp eSport (bottom-half Summer):**

| Date | Opp | Result |
|------|-----|--------|
| 29 Jul | Vitality.Bee | **W 1–0** |
| 28 Jul | Solary | **L 0–1** |
| 23 Jul | Joblife | **L 0–1** (Joblife +12k gold, 14–4) |
| 22 Jul | Galions | **L 0–1** |
| 21 Jul | TLN Pirates | result mixed in scrapes; overall weak week-1/2 |

gol.gg early Summer snapshot: IJC ~**1W–2L / 33%** before later results. Strafe preview: IJC weaker form band vs KCB.

### H2H

- LOLTV: **KCB 5–2 IJC** all-time sample  
- Spring 2026 playoffs: **KCB 2–0 IJC** (06 May 2026)  
- Spring 2026 RS: IJC 1–0 KCB (17 Apr) — upset exists; not a free roll  
- Summer 2025 RS: KCB took series

### Edge assessment

| Factor | Favours | Note |
|--------|---------|------|
| Summer form | **KCB** | Clear quality gap vs IJC |
| H2H | **KCB** | 5–2, recent PO 2–0 |
| Market juice | — | **1.37 too short** for +EV at honest p |
| Timing | reject | **Live / started** on LOLTV during seat |
| Desk learning | reject | Short LoL ML caution post-Weibo |

**Form edge is real; price is not.** This is the textbook “good team, bad number” reject. Prefer skip over thin chalk on Bo1.

### Notes token (rejected)

```text
p_model=0.72; EV=-0.014; grade=C; cat=LoLML; reject=true; reason=thin_juice_live_or_started_bo1; sources=https://loltv.gg/match/2026-07-30-karmine-corp-blue-vs-ici-japon-corp-esport|https://www.strafe.com/match/karmine-corp-blue-vs-ici-japon-corp-esport-round-1-lfl-summer-2026-8fa3d7/|https://loltv.gg/match/2026-07-28-karmine-corp-blue-vs-galions|https://www.sofascore.com/esports/match/ici-japon-corp-esport-karmine-corp-blue/DqZcsALbe
```

**sources=**  
`https://loltv.gg/match/2026-07-30-karmine-corp-blue-vs-ici-japon-corp-esport|https://loltv.gg/match/2026-07-28-karmine-corp-blue-vs-galions|https://loltv.gg/match/2026-07-29-karmine-corp-blue-vs-joblife|https://www.strafe.com/match/karmine-corp-blue-vs-ici-japon-corp-esport-round-1-lfl-summer-2026-8fa3d7/|https://gol.gg/teams/team-stats/2922/split-ALL/tournament-LFL%202026%20Summer%20Split/`

---

## Portfolio output (research-seat contract)

| # | match | selection | odds | stake | p_model | EV | grade | cat | decision |
|---|-------|-----------|------|-------|---------|-----|-------|-----|----------|
| A | Joblife vs Skillcamp | Vinner: Joblife | 1.42 | — | 0.58 | −17.6% | — | LoLML | **REJECT** |
| B | Karmine Corp Blue vs Ici Japon Corp eSport | Vinner: Karmine Corp Blue | 1.37 | — | 0.72 | −1.4% | — | LoLML | **REJECT** |

### Placeable seats (max 1)

**None.**

```text
PLACEABLE_COUNT=0
```

### Why no seat (one-liner for portfolio)

Both lines are **short LFL Bo1 MLs**. Joblife is **mispriced vs H2H (0–2/0–3)** with only peer form; KCB has the form/H2H edge but **no +EV at 1.37** and was **live/started** at research time. Aligns with desk reject bias on thin esports juice without clear misprice.

### EV table (betting-value-calculator)

| Bet | Odds | Est. Prob | EV | Recommended Stake | Rationale | Category |
|-----|------|-----------|-----|-------------------|-----------|----------|
| Joblife ML | 1.42 | 0.58 | −17.6% | **SKIP** | H2H disaster + thin chalk | LoLML |
| KCB ML | 1.37 | 0.72 | −1.4% | **SKIP** | Form edge priced in; live/Bo1 | LoLML |

EV/Stake calculations complete. Ready for portfolio construction (empty LoL contribution).

---

## Research hygiene

- Live web: **yes** (`sources=` on both candidates; not `NO_WEB=`)
- Ledger: **no** append_pending / place-ack / abandon / settle
- Odds: board dump `inbox/odds/current_odds_2026-07-30_1754.txt` + structured artifacts (not invented)
