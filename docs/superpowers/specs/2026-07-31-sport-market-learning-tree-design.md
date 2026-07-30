# Sport × market learning tree (design)

**Date:** 2026-07-31  
**Status:** Approved for spec review (Approach 2 — nested JSON tree)  
**Repos:** nt-betting-export (learning SSOT + desk skills) · LuminaNT (Learnings UI)

## Problem

Learning multipliers today use three dimensions:

1. **Sport** — `football`, `tennis`, … (correct)
2. **Market** — global keys such as `Match result`, `Match result (HUB)`, `Totals Over 2.5` (**incorrect mash**)
3. **Odds band** — global `1.5–1.8`, … (keep)

Global market buckets pool tennis ML, football HUB, baseball ML, etc. under one label and one mult. A strong sport and a weak sport cancel or inflate each other. Lumina’s Learnings tab mirrors that mash. Desk-run stake scaling and skills cannot prefer “football HUB works, tennis ML does not.”

## Goals

- Every **sport** has its own section of **market-type** buckets; each leaf has its own `n`, ROI, `stake_mult`, `ev_boost`, status.
- **Thin leaf policy (B):** a sport×market leaf stays **stake×1.0 / EV+0** until **n ≥ min_sample (10)** on that exact leaf. No fallback from sport-level mult into the market dimension, and no hierarchical parent market.
- **Odds bands stay global** (choice 1).
- **Lumina Learnings:** sport-primary UI only — **no** global markets mult table (choice A).
- **Desk-run / mutator / skills** resolve mults from the nested tree + global bands.
- Rebuild from classic ledger; do not re-import old global market mults into leaves.

## Non-goals (v1)

- Sport × band composite buckets
- Hierarchical mult fallback (sport → family → leaf)
- Auto-block / hard-reject of sports solely from learning mults
- Changing `min_sample` default from 10
- Soft portfolio ranking by unlocked mult (optional later)

## Decisions (locked)

| Topic | Decision |
|-------|----------|
| Structure | **Approach 2:** nested tree under each sport |
| Thin sample | **Neutral (B):** leaf ×1.0 until n≥10 on that leaf |
| Odds bands | **Global** only |
| Lumina markets UI | **Sport sections only** — drop global market mult table |
| Stake combine | Geometric mean of sport × sport_market × band (unchanged formula), each missing/thin = 1.0 |
| Market label taxonomy | Keep/extend `learning_outcome_key` (side-aware: Over/Under, BTTS Yes/No, HUB vs match result, DNB, games totals, BB totals, …) |

---

## §1 Data model

### File

`data/state/learning.json` — built by `scripts/sync_to_luminant.py` / `python run_nt.py refresh` from classic SSOT (`nt-betting-tracker/bet_log.csv` → projected bets).

### Schema version 2

```json
{
  "version": 2,
  "enabled": true,
  "updated_at": "ISO-8601",
  "config_snapshot": {
    "min_sample": 10,
    "stake_mult_min": 0.85,
    "stake_mult_max": 1.15,
    "ev_boost_min": 0.0,
    "ev_boost_max": 0.03,
    "note": "sport tree + global bands; leaf thin => mult 1.0"
  },
  "sports": {
    "football": {
      "n": 17,
      "roi": 0.2,
      "stake_mult": 1.1,
      "ev_boost": 0.02,
      "status": "stable",
      "blocked": false,
      "pl": 0,
      "winrate": 0,
      "markets": {
        "Match result (HUB)": {
          "n": 8,
          "roi": 0.6,
          "stake_mult": 1.0,
          "ev_boost": 0.0,
          "status": "thin",
          "blocked": false
        },
        "Totals Over 2.5": { "n": 2, "stake_mult": 1.0, "ev_boost": 0.0, "status": "thin" }
      }
    },
    "tennis": {
      "n": 6,
      "stake_mult": 1.0,
      "status": "thin",
      "markets": {
        "Match result": { "n": 3, "stake_mult": 1.0, "status": "thin" },
        "Game totals Over 21.5": { "n": 2, "stake_mult": 1.0, "status": "thin" }
      }
    }
  },
  "bands": {
    "1.5-1.8": { "n": 8, "stake_mult": 1.0, "status": "thin" },
    "1.8-2.2": { "n": 12, "stake_mult": 1.1, "status": "stable" }
  },
  "multiplier_moves": [],
  "summary": {},
  "lessons": [],
  "recent_settlements": [],
  "proposals_inline": []
}
```

**Removed / forbidden for engine use:** top-level `"markets": { "Match result": … }` global mash. Implementations must not read global market mults for stake.

### Keying

| Key | Rule |
|-----|------|
| Sport | Canonical lowercase: `football`, `tennis`, `baseball`, `esports`, `snooker`, `basketball`, `unknown`, … |
| Market (inside sport) | `learning_outcome_key(selection [, market_type])` from `nt_bridge.learning_markets` |
| Band | Existing odds-band function (global) |

### Unlock

- `enrich_bucket` / `mults_from_roi` applied **per node** (sport aggregate, each market leaf, each band).
- Node with `n < min_sample` → `stake_mult=1.0`, `ev_boost=0.0`, `status` typically `thin`.
- Sport unlock does **not** change market leaf mults; leaf unlock does **not** change sport mult.

### Stake apply

```text
resolve_mults(sport, selection, odds) →
  sport_mult  = sports[sport].stake_mult or 1.0
  market_key  = learning_outcome_key(selection)
  market_mult = sports[sport].markets[market_key].stake_mult or 1.0
  band_key    = odds_band(odds)
  band_mult   = bands[band_key].stake_mult or 1.0
  stake_nok   = suggest_stake_nok(unit, sport_mult, market_mult, band_mult, phase_min, phase_max)
```

Geometric mean of the three mults × unit, clamp phase band (default 10–12 NOK) — existing `suggest_stake_nok`.

---

## §2 Engine, sync, migration

### Build pipeline

1. Load settled (and open if needed for display) rows from projected `data/bets.csv` / classic log sync.
2. Ensure each row has `sport`, `market_type` (= outcome key), `odds_band`.
3. `build_learning_state(rows)`:
   - Group by sport → sport-level stats + `enrich_bucket`.
   - Within each sport, group by `market_type` / outcome key → leaf stats + `enrich_bucket`.
   - Group all rows by band → global band stats + `enrich_bucket`.
   - Build `multiplier_moves` with `dim` in `{sport, sport_market, band}` and keys `football`, `football|Match result (HUB)`, `1.8-2.2`.
4. Write `learning.json` version 2; append `learning_history.jsonl` snapshot with nested sports (or path-flattened export for charts).

### API

Add (or extend) in `nt_bridge.learning_mults`:

- `resolve_mults(learning_state, sport, selection, odds) -> dict`
- Helpers to walk tree; no dependency on top-level markets map.

Desk-run **mutator** must call `resolve_mults` only (no ad-hoc market map).

### Sport assignment

On sync, if sport missing/invalid:

1. Prefer existing projected sport if in allowlist.
2. Else classify from selection + match (HUB/mål → football; innings → baseball; games/sett → tennis; kart/maps → esports; frames → snooker; basketball keywords → basketball).
3. Else `unknown`.

### Migration

1. Bump `version` to 2.
2. **Full rebuild** on next refresh — do **not** map old global market mults into leaves.
3. Legacy history points with flat `markets` remain on disk; UI may ignore or label “legacy”.
4. Optional one-line proposal note: global market mults retired; tree rebuilt from ledger.

### Tests (nt-betting-export)

- Same outcome key, two sports → two leaves; mults independent.
- Thin leaf stays 1.0 when sport mult unlocked.
- Band remains global.
- `resolve_mults` + stake clamp.
- Fixture rebuild produces nested shape; no required top-level markets for stake.

### Compatibility

Grep and update any consumer of `learning["markets"]` in export repo. CLI learn/status print sport-grouped markets.

---

## §3 LuminaNT + skills

### Lumina Learnings UI

**Remove:** global Markets multiplier table as a primary mult source.

**Layout:**

```text
Learnings
├── Summary
├── Multiplier timeline (sport and/or sport/market path series)
├── By sport (primary)
│   └── Expandable sport header: sport-level mult, n, ROI, status
│         └── Nested market table for sports[s].markets only
├── Odds bands (global, secondary)
├── Control signals / proposals / lessons (unchanged)
```

**UX**

- Help line: market multipliers are per sport; leaf ×1.0 until n≥10 for that sport + market type.
- Drill-to-ledger: filter by sport + market_type (outcome key).
- Types: `LearningBucket` may nest `markets?: Record<string, LearningBucket>`; top-level `markets` optional/deprecated.
- Empty sport markets: empty state copy.

### Skills (nt-betting-export)

| Artifact | Change |
|----------|--------|
| desk-run mutator | `resolve_mults`; Notes tags sport/market/band mults |
| desk-run exploration gap table | Counts by sport×market (and sport), not global market only |
| research-seat / portfolio | No global market mult assumptions |
| post-settlement-learning-reviewer | Report patterns by sport×market |
| nt-learning-reviewer | Same |
| AGENTS.md | Document sport tree + global bands |

### Engine selection policy (v1)

- Mults affect **stake sizing** via mutator, not automatic reject lists.
- Soft ranking by unlocked mult is **out of scope** for v1.

### Delivery order

1. nt-betting-export: nested build + resolve_mults + tests + refresh rebuild  
2. LuminaNT: types + Learnings tree + drill  
3. Skills / AGENTS text  
4. Smoke: multi-sport settle history → refresh → UI shows separate sport market tables  

---

## Risks and mitigations

| Risk | Mitigation |
|------|------------|
| Many thin leaves forever | Expected early; neutral policy is intentional; sport-level mult still sizes when sport n≥10 |
| Wrong sport tag | Harden classifier; `unknown` bucket visible |
| Lumina breaks on version 2 | Support nested shape; graceful empty if old client |
| Chart series explosion | Cap timeline to unlocked moves + top-n by \|PL\| |

## Success criteria

1. No global market mult used for stake after cutover.  
2. Football HUB and tennis Match result are different leaves with independent n/mult.  
3. Thin leaf never inherits another sport’s market mult.  
4. Lumina Learnings shows expandable per-sport market tables only (plus global bands).  
5. Desk-run Notes show mults from `resolve_mults` after refresh.  
6. Unit tests cover mash-prevention and thin neutrality.

## Implementation note

Implementation plan to follow via writing-plans after user approves this written spec. No code in this document’s approval step.
