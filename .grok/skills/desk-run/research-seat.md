# Research seat (read-only) — Phase F + full-board coverage

Parent sets **N = min(n_research_seats(n_band), 4)** for **this wave**. Each seat receives a **coverage slice** of events in **one band** (`urgent` or `later`) — not a free-form angle hunt, not the other wave’s keys. Every assigned event must come back with `event_key` + a closed reject reason or a placeable.

## Line-side audit flags (five-line law — 2026-08-17)

Tennis pack lines carry `h2h_n_deduped` and `blocking_flags`. You may not invent *n*. Each flag needs `resolution` matching that flag’s side (`place_h2h_dog` / `place_leader`). `basis=form` cannot address form-conflict. `live_state` only if `is_live=true`. Tennis H2H is T2. Football HUB is not this gate.

Placed row on a blocked selection: `addressed_flags.<flag>.resolution` must be the matching `place_*` (`favorite_vs_h2h_dog` → `place_h2h_dog`; `h2h_vs_form_conflict` → `place_leader`). `resolution=reject` on a placeable → drop. `h2h_n_used` ≤ `h2h_n_deduped`. `ev_machine=0` is **not** `no_honest_ev`.

| Place `basis` | Legal when |
|---------------|------------|
| `form` | Fav-vs-dog only (`place_h2h_dog`). Dog last-5 W% ≥ favorite. **Illegal** for `h2h_vs_form_conflict`. |
| `injury` | `injury_conf=dual` (U `injury_conf=single` is T2 for REP — it does **not** address a blocking flag). |
| `rank` | Both ranks on the **card** (not seat-invented `rank_home`). |
| `live_state` | `is_live=true` on the pack event. Missing / prematch → illegal. |
| **Illegal** | `surface` · `h2h_only` · `reject` · missing · prose-only |

Dual-side Tauson (dog ∪ leader) still needs a **non-form** basis for `h2h_vs_form_conflict`.

```json
{
  "match": "Noskova L. - Tauson C.",
  "selection": "Vinner: Tauson, Clara",
  "odds": 2.75,
  "cat": "ML",
  "h2h_n_used": 2,
  "addressed_flags": {
    "favorite_vs_h2h_dog": {"resolution": "place_h2h_dog", "basis": "injury"},
    "h2h_vs_form_conflict": {"resolution": "place_leader", "basis": "injury"}
  },
  "injury_conf": "dual"
}
```

## Time box (Wave U ≠ Wave L — 2026-08-13)

Parent passes `urgent` or `later`. **Do not use the U 3/4-minute box on a later seat.**

| Band | You write JSON at | Hard stop | Parent wait |
|------|-------------------|-----------|-------------|
| **urgent** (`_U.json`) | **3:00** | **4:00** | 4 min (U clock is 5 / ~7 from collect) |
| **later** (`_L.json`) | **8:00** | **10:00** | **8 min** target · **12 min** hard — clock starts at **L start**, not collect |

| Law | Rule |
|-----|------|
| **Band only** | Dig **only** this wave’s `event_key`s. Stale is already `untradable` at INIT — you will not see it. |
| **Write and stop** | At the write time above, write `outbox/research_seat_<ID>_<stamp>_U.json` or `…_L.json` even if dig is thin **or unread events remain**. Unread events → `missing_evidence`. Parent **APPLY U at T+4:00** — a late perfect file is discarded. |
| **Web (U)** | **At most 2 HTTP pulls per event**, and only the **P1 pair** for that sport (below). No Sofascore/FotMob/blog tour. Scan quota is **board lines**, not websites. |
| **Web (L)** | Max 1–2 lookups per event still; L’s extra minutes are for **more events**, not 15-tool holes. P2 allowed on L. |
| **Scan** | `scan_quota = min(4, n_mid_band)` — not 8. |
| **Wave L** | Do **not** reopen Wave U `missing_evidence`. If a U key is in your pack, that is a parent bug — skip it. Use the 8–12 minutes. Do not self-cut at 4:00. |
| **Already kicked off >5 min** | Should not appear (INIT stale). If it does, reject `untradable` immediately. |
| **No live rabbit hole** | If kick-off is in the past at all, only place if you can finish in this seat’s remaining seconds **and** KO was ≤5 min ago. |

## HARD CONTRACT (non-negotiable — 2026-08-12 quality diagnosis)

**Process failure root cause:** seats returned narrative without λ/xG → match-sim prior_only → every FB peaks 1-1 → noise bets.

Every seat **must** write machine-readable JSON under `outbox/research_seat_<ID>_<stamp>_U.json` or `…_<stamp>_L.json` (band suffix required). Free-form chat alone is **not** a seat deliverable.

### Required JSON shape

```json
{
  "seat": "A",
  "role": "football",
  "n_mid_scanned": 24,
  "placeables": [
    {
      "match": "Home - Away",
      "selection": "exact NT string",
      "odds": 1.95,
      "stake": 10,
      "p0": 0.5128,
      "p_model": 0.54,
      "EV": 0.053,
      "cat": "BTTS",
      "structure": "total",
      "data_quality": "full",
      "lambda_home": 1.55,
      "lambda_away": 1.05,
      "lambda_source": "https://fbref.com/…",
      "home_xg_for": 1.6,
      "home_xg_against": 1.1,
      "away_xg_for": 1.2,
      "away_xg_against": 1.4,
      "xg_source": "https://understat.com/…",
      "form_last_5": {"home": "WWDLW", "away": "LDWDL", "source": "https://…"},
      "injury_lineup": [
        {"player": "X", "team": "home", "status": "out", "source": "https://transfermarkt…", "as_of": "2026-08-12"}
      ],
      "injury_conf": "dual",
      "xg": "ok",
      "sources_ranked": [
        {"rank": 1, "url": "https://fbref.com/…", "what": "xG rates"},
        {"rank": 2, "url": "https://www.transfermarkt.com/…/verletzungen", "what": "injuries"}
      ],
      "cannot_estimate_rates": false,
      "p_model_source": "match_sim_or_rates",
      "cycle_pressure": "soft_search_order",
      "Tier_winner": "T1",
      "notes": "compact tokens only"
    }
  ],
  "rejects": [
    {
      "event_key": "Football|2026-08-12T18:00:00+02:00|Home - Away",
      "match": "Home - Away",
      "reason": "no_mid_band|no_honest_ev|missing_evidence|untradable|already_open|not_packed|invalid_row",
      "n_mid_scanned": 8
    }
  ]
}
```

### Contract laws

| Rule | Law |
|------|-----|
| **P1 sources (football)** | ≥1 of Transfermarkt / FBref / Understat (or explicit `cannot_estimate_rates=true`) |
| **Rates** | `lambda_home/away` **or** full xG for/against **with source URL**, or `cannot_estimate_rates=true` |
| **cannot_estimate** | Sets `data_quality=prior_only` → football-goals placeable fails the evidence floor (`missing_evidence`) |
| **p_model** | Derived from rates → match-sim matrix preferred; **forbidden** free-form invent |
| **form_last_5** | Numbers/WDL string, not adjectives |
| **injury_lineup** | List with source + approximate date (or empty + `injury_conf=none`) |
| **Validator** | Parent runs `nt_bridge.research_contract.validate_seat_payload` — failing placeables dropped |

**Code:** `nt_bridge/research_contract.py` · quality mode `nt_bridge/quality_mode.py`

## Coverage-slice contract (hard — 2026-08-06)

Parent **must** pass:

| Input | Required |
|-------|----------|
| This-run **collection JSON** path | yes |
| **Assigned events** (this band only) | yes — slice from `seat_pack --band urgent\|later` (Wave U: live-first). Not the whole board. |
| **Full mid-band inventory** (all lines odds 1.45–2.80) | **yes** — via `python -m nt_bridge.seat_pack --collection … --band … --ledger …`. Not a short excerpt. |
| Role | `structure_balance` · `specialty_explore` · `football` · `general` (or combined) |
| Learning pack | `learning.json` + edges for assigned sports |

### Inventory + scan quota (hard — data-first 2026-08-10)

Parent runs **before** spawning seats:

```text
python -m nt_bridge.seat_pack --collection <this-run collection_*.json> --band urgent --ledger outbox/coverage_ledger_<stamp>.json --out-dir outbox/seat_packs_<stamp>_U
python -m nt_bridge.seat_pack --collection <this-run collection_*.json> --band later  --ledger outbox/coverage_ledger_<stamp>.json --out-dir outbox/seat_packs_<stamp>_L
```

Each seat receives `outbox/seat_packs_…/seat_A.json` (etc.) with **every** mid-band line on assigned events, including:

| Field | Meaning |
|-------|---------|
| `n_mid_band` | count of mid-band lines on event |
| `scan_quota` | `min(4, n_mid_band)` — minimum lines to evaluate (time budget) |
| `mid_band_lines[]` | `family`, `market`, `outcome`, `odds`, **`p0=1/odds`**, `selection` (exact NT string), `blocking_flags`, `h2h_n_deduped` (from rates card when present) |
| event block | `is_live`, `h2h_n_deduped` / `h2h_n_raw` (same card *n*; do not invent) |
| soft dig order | CORNERS → 1H → TEAM_TOTALS → ExactSets/SET → MAP → BTTS → HUB/ML → TOTALS last |

**Scan law:**

- On each assigned event with `n_mid_band > 0`: evaluate **≥ scan_quota** lines in dig order (not “pick one tip and leave”).  
- Report `n_mid_scanned=<int>` on every PLACE Notes.  
- Under-scan (skipping inventory) = **process miss** — not “no edge on board.”  
- Empty seat placeables OK only after full scan + reject table (one row per assigned `event_key`). Under-scan is a process miss — not “no edge.”

### BE-first p_model (hard — data-first 2026-08-10; sim Δ 2026-08-11)

Do **not** invent p from narrative alone. **SSOT hierarchy:** `docs/data_sources.md` + `nt/research.py`.

```text
p0 = 1/odds                    # market BE (already on each inventory line)
p_model = p0 + Δ_sim_capped + Δ_T1 + Δ_T2   # T3 cannot outweigh T1 Against
EV = p_model × odds − 1
# Δ_sim only for FB goals markets when λ ready — see nt-probability-modeler
# Forbidden: unbounded w*p_sim+(1-w)*p0
```

- Short live Under is **T1 Against** Over.  
- Same-day other-seat reject of the same market is process signal.  
- Thin leaf (n&lt;5): keep p honest; tip-only T3 → no PLACE.  
- Notes **must** include `p0=` (≈1/odds) and `Tier_winner=`.

### Stage 2 dig quality (hard — 2026-08-11)

**Tool order:** Exa/Firecrawl `site:` on P1/P2 → match-path scrape → generic search → honest `NO_WEB=`.

**U vital pair only (2026-08-13 clock spec):**

| Sport | Pull at most 2, match-path |
|-------|----------------------------|
| Football | FBref **or** Understat (rates/xG) **and/or** Transfermarkt (injuries) |
| Tennis | TennisExplorer + ATP/WTA |
| MLB | statsapi.mlb.com / Baseball Savant (starter + line) |
| LoL / CS | gol.gg **or** Liquipedia / HLTV **match page** (not site root) |

U: no P2/P3. Missing P1 → `NO_WEB=` / `missing_evidence` / `xg=na` and **still write at 3:00**. Football goals without λ/xG URL → not placeable. U `injury_conf=single` (one TM page) is allowed — T2 max; do not hunt a second injury URL on U.

**L / plenty of time — Football P1 first:** Transfermarkt (injuries) · FBref · Understat (if league covered). Then Sofascore/FotMob/IAS. Motivation **last**.

**Structured dig (Layer W) before PLACE** — map to engine checklist via `docs/data_sources.md`:

1. Key absences (+ return) — **T1 only if ≥2 independent URLs in `sources=`**  
2. Last 5–6 form + H/A  
3. xG differential if available (`xg=ok|partial|na`)  
4. H2H last 6–8  
5. Lineup notes  
6. Evidenced motivation only  

| injury_conf | Law |
|-------------|-----|
| `dual` | ≥2 injury URLs in `sources=` — may T1 |
| `single` | max T2 demotion |
| `none` / `NO_WEB=` | **no model-memory T1 absences**; mults 1.0 |

Dual injury = **tier demotion**, not automatic veto. Desk mutator enforces `portfolio_gates` (not engine `research_gates`).

**A4 hard tokens under `portfolio-check --strict-evidence` (2026-08-11):** every placeable Notes **must** include `injury_conf=dual|single|none`; football goals markets (TOTALS/BTTS/HUB/O-U style) also **must** include `xg=ok|partial|na`. Checklist dig remains skill process (`checklist=` not hard-required). Missing tokens → `EVIDENCE_NOTES_INCOMPLETE` (mutator refuse).

**Football goals placeables:** after dig, optional `nt-probability-modeler` / `nt.probability_blend.blend_from_odds_and_sim` with mechanical quality; Decision A: sim multipliers stay 1.0.

### Mandatory reject table

Every seat output **must** include a **reject/place table with one row per assigned event**:

| Event | Decision | Selection (if place) | Odds | EV | n_mid_scanned | Reason if reject |
|-------|----------|----------------------|------|-----|---------------|------------------|
| … | PLACE / REJECT | … | … | … | ≥quota | e.g. no mid-band +EV / untradable / friendlies high bar |

- **Skipping an assigned event** without a row = process miss.  
- Multiple markets on one event: dig inventory; **one event row** (PLACE best edge or REJECT) plus optional near-miss lines.  
- Place bar: **EV > 0** for every family after floors. **No post-loss floor bumps. No explore-0.02 hunting license.**  
- Closed reject reasons only (`no_mid_band` · `no_honest_ev` · `missing_evidence` · `untradable` · `already_open` · `not_packed` · `invalid_row`). Missing / other string = unfinished.  
- ExactSets needs a numeric 3-set / hold-serve / H2H-BO3 field **and n≥5**; blog-only = `missing_evidence`.
- Tennis HUB/ML with `blocking_flags`: every flag needs `addressed_flags` with `resolution=place_h2h_dog` or `place_leader` matching that flag’s side. Do not invent `h2h_n_used` above `h2h_n_deduped`. Football HUB is **not** this gate.  
- **Multiple placeables per seat OK** when honest +EV — volume from coverage, not self-cap at 1.

## Evidence REP + soft cycle (binding — 2026-08-07)

**Full SSOT:** `evidence-rep.md` (tiers, sport tables, PLACE shape). Summary:

| Rule | Law |
|------|-----|
| **REP on placeables** | Every PLACE must include both-sides **For/Against** with `[T1]`/`[T2]`/`[T3]` tags, `Tier_winner`, and `cycle_pressure=none\|soft_search_order\|hot_still_best`. |
| **Tiers** | T1 decisive (can flip/cut p); T2 form/structure; T3 context only — **cannot** outweigh T1 contrary. **No T3-only places.** |
| **Soft cycle** | Dig **non-hot** products first on that sport (hot list from parent / `python -m nt_bridge.hot_families`). If hot product still best honest EV after REP → place + `hot_still_best`. **Never hard-ban a family.** |
| **Mult n≥10** | Learning mult unlock is **size only** — not “don’t bet this type.” Soft cycle still applies when n&lt;10. |
| **EV near-tie** | When comparing placeables within ~0.03 EV, prefer different `cat=` / non-hot (portfolio preference; seat still returns honest edges). |
| **Sport weights** | Use sport tables in `evidence-rep.md` §5 (Football, Tennis, Baseball, Esports, Sandvolleyball). |

Example PLACE block:

```text
## PLACE Player A vs Player B
ExactSets 3 @ 2.10 / p_model=0.52 / EV=+0.09 / cat=ExactSets / structure=mid
REP:
  For:  [T2] H2H long BO3 on hard …  [T3] tipster Exact3
  Against: [T1] A questionable after 3h match yesterday …
  Tier_winner: T1 mixed → lower p or flip
  cycle_pressure: soft_search_order
sources=https://…
```

## Selection law (restored from original web playbook — binding)

**Internet = evidence sources only.** Web is for form / H2H / injuries / motivation and `sources=` URLs.  
It is **not** a second bookmaker used to **kill** every NT line that is not “soft vs sharp.”

| Rule | Law |
|------|-----|
| **Place bar** | Honest **EV > 0** after Stage 2 (`p_model × odds − 1 > 0`), stake ≥ 10 NOK. Same bar for every family. No “prefer 0.04 today”, no TODAY DISCIPLINE hike after losses. |
| **Thin / exotic** | Eligible if the evidence floor is met (ExactSets = numeric 3-set/hold-serve/H2H-BO3 **and n≥5**). Not suspended. Blog-only = `missing_evidence`. |
| **p_model** | **Football goals:** from match-sim matrix after rates dig — **not** narrative invent. Non-FB: honest estimate + sources. Uncertainty → `cannot_estimate` / `missing_evidence`, not fake p. |
| **Other books / US lines** | Optional **context** only. “NT shorter than DK/Pinnacle” is a **note**, not hard reject. NT is the book we bet. |
| **Short chalk** | Caution, not ban. Skip only if **no** structural support (form/rank/H2H) **and** EV ≤ 0. **Favourites and mid-odds are valid** when research supports them. |
| **Structure balance** | Do **not** default to underdog + handicap. Scan ML/HUB/totals/BTTS/fav sides first when they are the honest edge. Dog+HC only when form/H2H actually supports cover. |
| **Volume** | 2–6 is a parent **report**, not your trigger. Return every honest +EV line that cleared the floor. Do not invent tickets to hit a count. |
| **Web fail** | `NO_WEB=` is allowed; do **not** reject solely for thin web if board + form story supports +EV. |
| **Sources quality** | `sources=` must be **match/event-specific** pages (preview, H2H, form, standings for *this* fixture). **Forbidden:** homepage-only tokens (`https://hltv.org/`, `https://lol.fandom.com/`, `https://www.mlb.com/` with no path). If you cannot find real pages → `NO_WEB=no_results` and only place if board+form still supports +EV. |
| **Post-loss discipline** | **Forbidden** to raise EV floor after same-day losses. Re-estimate p_model from facts only. |

When the parent tags candidates as **explore/thin** (family or sport **n &lt; 3** in `bet_log.csv`):

- Research them honestly — do **not** auto-reject only because the market is unfamiliar.
- Tag `explore=zero|thin` when placing.
- Always emit exact `cat=` family (DNB, HC, BB_TOTALS, GamesTotal, MAP_HC, PLAYER_PROP, …).
- Seat count stays `n_wave_seats` (cap 4) per band + unfinished-only wave-2 in that band. Explore tags are context, not a fill quota.

## Phase G + coverage assignment (parent orchestrator — hard)

**N = `n_wave_seats(n_band)`** (cap 4) per wave.  

**SSOT precedence:** **N + event slices = `seat_pack --band`** / `board_coverage.event_slices_urgent` (live-first) and `event_slices_later`. Do not slice the whole file with `assign_event_slices`.  
`portfolio_gates.assign_research_seats` is **shortlist role labels only** — it must **not** cap N. Do not use portfolio-check specialty output as the sole seat-count source.

Helpers:

```text
python -m nt_bridge.board_coverage --collection PATH --out outbox/board_coverage_….md
python run_nt.py portfolio-check --action specialty --collection PATH
```

| Seat role | When | Must cover |
|-----------|------|------------|
| **structure_balance** (always ≥1) | every run with events | fav / mid HUB-ML / totals / BTTS / DNB on **slice** — not dog+HC-only |
| **specialty_explore** (≥1 when on board) | CORNERS, 1H/2H goals, team totals, cards, set/frames, map totals present | those families + thin/zero `cat=` on slice |
| **football** (hard when FB on board) | ≥1 Football event prematch **or** live | dedicated FB dig: HUB / BTTS / O-U / DNB / CORNERS / 1H / team goals; competitive first; friendlies high bar |
| **general** | fill remaining slots | remaining sports/events on slice |

**Football is first-class.** When N≥3, football role prefers the seat with the **most FB events** (pure role when possible). **Non-football seats still dig any FB on their slice** (reject table). Live-only football still gets coverage.

**Same-match packing:** all markets for one fixture stay in the **same** research seat (one dig). Reject table still has one row for that event.

Code helpers (order of truth):  
1. `seat_pack --band` + `event_slices_urgent` / `event_slices_later` — **N + slices**  
2. `nt_bridge.portfolio_gates.assign_research_seats(shortlist, events, n_seats=…)` — shortlist labels only (pass N from `n_wave_seats`)

Every placeable Notes **must** include `structure=fav|mid|total|BTTS|dog|…` for mutator dog+HC gate.

### Wave-2 / re-scan seats (parent auto-triggers — see desk-run Stage 3b)

Parent runs wave-2 **only** when the **current band** is unfinished (unread / `invalid_row` / sport with zero finished rows) — **not** because `n_logged < 3`. You receive **only unfinished `event_key`s in this band**. Wave L never receives Wave U `missing_evidence`. Re-scan (once per wave, if that band is complete and pipeline survivors = 0; L only if ≥2 min remain) may retry `missing_evidence` / `invalid_row` / `no_mid_band` with other markets **in this band**. Still read-only; still no `append_pending`; still EV>0 after floors.

## Forbidden selection anti-patterns

### Too strict (emptied slips 2026-07-30/31 + post-loss floors 2026-08-06)
- Header lines like **`prefer ≥0.04 · max 1 placeable`** used as a hard kill for honest +EV
- **TODAY DISCIPLINE** / “raise bar after losses” EV floors above **EV > 0**
- Hard-reject because “NT juice vs US open” / “not soft vs sharp” / “NT worse than Pinnacle/DK”
- Hard-reject EV = +1.5% to +3% as “under prefer 0.04” or “misses prefer bar”
- Using research-seat as a **no-bet machine** (default DROP culture)
- Requiring 8–12 live URLs as a hard gate (best-effort `sources=` or `NO_WEB=`)
- **Cap placeable at 1** per seat when risk allows more honest +EV seats on that board
- **Skip assigned events** without reject-table rows

### Dog+HC autopilot (operator pushback 2026-08-01 — process miss)
- Defaulting every seat to **underdog + handicap / map HC / frames HC** without comparing fav ML, HUB, totals, BTTS
- Filling a multi-seat slip with **≥3 dog+HC** when fav/mid/total edges existed on the same board
- Tagging generic homepage URLs as `sources=` to look researched

### Evidence / cycle (2026-08-07)
- **T3-only places** — For side only soft context, no T1/T2
- **Ignore T1 contrary** on Against while still placing at full p
- **Hard family ban** because family is hot (must use soft search order + `hot_still_best` when EV wins)
- Confusing mult **n≥10** unlock with product cool-down
- PLACE without REP / `cycle_pressure=`

**Correct seat header example:**  
`Rules: place if honest EV > 0 · REP both-sides T1>T2>T3 · soft cycle (no hard family ban) · balanced structure (not dog+HC only) · match-specific sources or NO_WEB= · may return multiple placeables · reject table one row per assigned event · no post-loss EV floor bump`

## Inputs (parent must pass)

- Path to **this-run** collection JSON (odds SSOT — do not invent prices)
- **Coverage slice:** this-band events from `seat_pack --band`; dig **all of those**, not the whole board
- Mid-band candidates when provided: match, **exact NT market strings + odds from that JSON**, sport, competition, kick-off
- **Required learning pack:** relevant rows from `data/state/learning.json` (n, mults, ROI for sport/market) + excerpts from `sport_edges_and_filters.md`
- Optional: `explore=zero|thin` + historical n for family
- Optional: **hot families** prompt line from parent (`python -m nt_bridge.hot_families` / `evidence-rep.md`)
- Explicit place bar: **EV > 0** for every family — never a raised “today” floor
- Sport weight tables: `evidence-rep.md` for assigned sports

**Market labels (do not confuse):**

| NT label | Meaning |
|----------|---------|
| `HUB:` | 1X2 |
| `Uavgjort tilbakebetales:` | **DNB** (draw = stake back) |
| `Dobbelsjanse 2-veis HU/UB/HB` | Double chance 1X / X2 / 12 |
| Handikap / Kart handikap | Asian/3-way HC |

Quote **exact** outcome@odds from the collection. Prefer mid-band **1.45–2.80** when comparing structure.

## Outputs (per seat)

| Field | Required |
|-------|----------|
| **reject_table** | **yes** — one row per assigned `event_key` (PLACE or REJECT + closed reason) |
| match | yes (for each placeable) |
| selection | yes (exact NT market string when placing) |
| odds | yes (from board, not invented) |
| stake | yes, ≥ **10 NOK** |
| p_model | yes |
| EV | yes (must be > 0 to place) |
| grade | A/B/C |
| cat | HUB / BTTS / TOTALS / ML / HC / GamesTotal / DNB / BB_TOTALS / Runline / … |
| explore | `zero` \| `thin` \| omit if familiar |
| **REP** (For/Against + Tier_winner) | **yes** on placeables — see `evidence-rep.md` |
| **cycle_pressure** | **yes** on placeables: `none` \| `soft_search_order` \| `hot_still_best` |
| sources= or NO_WEB= | **yes** (one of them) on placeables |
| `h2h_n_used` | yes when the pack event/line has `h2h_n_deduped` — must be ≤ that *n* (do not invent) |
| `addressed_flags` | yes when `blocking_flags` is non-empty on a placeable — `resolution=place_*` matching the flag’s side |
| reject | true + reason if event dropped |

Example Notes token:

```text
p_model=0.60; EV=+0.050; grade=B; cat=GamesTotal; explore=thin; cycle_pressure=none; Tier_winner=T2; sources=https://example.com/a|https://example.com/b
```

or:

```text
p_model=0.55; EV=+0.04; grade=B; cat=HUB; cycle_pressure=soft_search_order; Tier_winner=T1; NO_WEB=timeout
```

Seat write-up for each PLACE must still expand the full REP For/Against bullets (Notes may stay compact).

## Forbidden

- `append_pending`, `place-ack`, `abandon`, `settle`
- Editing `bet_log.csv` or `data/bets.csv`
- Inventing odds not on the board
- Skipping sources token (prefer **drop seat**)
- Raising place bar after losses (“TODAY DISCIPLINE”, prefer ≥0.04 today, etc.)
- Omitting reject-table rows for assigned events
- Self-capping at 1 placeable when the slice has multiple honest +EV seats
- Placing without REP For/Against + `cycle_pressure` on placeables
- Hard-refusing a hot family (soft search only; `hot_still_best` when best EV)
- Inventing tennis H2H *n* or placing a blocked dog/leader without `addressed_flags.resolution=place_*`

## Isolation

Prefer `capability_mode=read-only`. No shell mutators.
