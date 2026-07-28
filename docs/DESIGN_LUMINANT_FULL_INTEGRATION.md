# Design: LuminaNT Bridge Mode on nt-betting-export (Skills-First)

| Field | Value |
|-------|-------|
| **Title** | Integrate LuminaNT into nt-betting-export without changing recommendation brain |
| **Author** | (TBD) |
| **Date** | 2026-07-28 |
| **Status** | Draft (rev 4 — PR3+PR4 release train decided; evidence from rounds/*.md) |
| **Repos** | `nt-betting-export` (primary), optional thin patches in `LuminaNT` |
| **Related** | `docs/LUMINANT_BRIDGE.md`, `docs/LUMINANT_LIMITATIONS.md`, full engine `nt-betting-tracker` (reference only) |

---

## Overview

**LuminaNT** is a Tauri v2 + React desk that expects a tracker root with `config.yaml`, rich `data/bets.csv`, `data/state/*`, evidence/outbox/inbox, and a Python CLI entry (`run_nt.py` or `python -m nt`) for Ops and related buttons.

**nt-betting-export** is the production skills desk: Grok skills (`nt-betting-workflow`, `betting-value-calculator`, etc.) recommend bets; the classic 7-column `nt-betting-tracker/bet_log.csv` is SSOT; `scripts/sync_to_luminant.py` dual-writes Lumina layout. Ops CLI buttons fail today because there is no `nt/` package and no `run_nt.py`.

This design makes LuminaNT **usable end-to-end in bridge mode** when pointed at `nt-betting-export`: a **thin compatibility CLI shim**, dual-ledger place lifecycle, and SettleDesk-compatible settle — **without** switching recommendation to engine `nt recommend`. Skills remain the only brain for picks.

**Bridge mode is not engine parity.** See [Bridge fidelity matrix](#bridge-fidelity-matrix): some workspaces are full, some use bridge semantics, some are soft stubs, and advanced capital/control-signal actions soft-refuse with clear messages.

---

## Background & Motivation

### Current architecture (two systems)

```mermaid
flowchart TB
  subgraph skills["nt-betting-export (skills desk)"]
    Grok["Grok skills<br/>Stage 0→2 workflow"]
    Classic["nt-betting-tracker/bet_log.csv<br/>7-col SSOT"]
    SafeEdit["safe_bet_log_edit.py"]
    SettleRes["settle_from_results.py"]
    Sync["scripts/sync_to_luminant.py"]
    LumData["data/bets.csv + data/state/*"]
    OddsJSON["artifacts/odds_structured.json"]
    Grok --> SafeEdit --> Classic
    SettleRes --> SafeEdit
    SafeEdit --> Sync --> LumData
    OddsTxt["inbox/odds/*.txt"] --> OddsScript["inbox_odds_to_structured.py"] --> OddsJSON
  end

  subgraph luminant["LuminaNT desktop"]
    Loader["loader.rs → TrackerSnapshot"]
    UI["Dashboard · Bets · Odds · Learnings · Ops"]
    CLI["cli.rs: python run_nt.py …"]
    Loader --> UI
    CLI -.->|"FAILS: no package"| Broken["Ops place-ack / recommend / settle"]
  end

  LumData --> Loader
  OddsJSON --> Loader
  CLI -.-> Broken
```

### Pain points (observed)

| Symptom | Root cause | Evidence |
|---------|------------|----------|
| Ops Recommend / Place-ack / Abandon / Board / Ready fail | No `run_nt.py`, no `nt/` package; `cli.rs` falls back to `python -m nt` (Windows builtin shadow) | `LuminaNT/src-tauri/src/nt/cli.rs`; `docs/LUMINANT_LIMITATIONS.md` |
| Charts / EV / p_model thin until sync | Bridge must enrich notes + state | `scripts/sync_to_luminant.py` `RESEARCH_META`, `build_notes` |
| Learnings crash if `last_narrative` is a bare string | UI does `narrative.slice(0,4).map(...)` expecting `string[]`. **Current sync already writes `string[]`**; crash remains for stale/hand-edited state | `Learnings.tsx` ~770; type in `types/index.ts`; sync ~958–963 |
| Secure Variant A display-only | `secure_nok=0` hardcoded; no local skim math | `sync_to_luminant.py` capital write |
| SettleDesk broken end-to-end | Needs `settle --draft` **and** primary apply `settle --items-json inbox/_settle_items.json` | `SettleDesk.tsx` ~209–211, ~322–331; `settleJson.ts` |
| Open risk Pending-only in bridge | `figures_from_rows` only treats `pending` as open; ConfirmedPlaced would mis-count | `sync_to_luminant.py`; vs `utils.ts` `isOpenRisk` |
| place-ack would break Stage 0 settle today | Classic `load_pending` / `settle_bet` require Result=`Pending` only | `settle_from_results.py`; `safe_bet_log_edit.settle_bet` |

### What already works

- Tracker root validation: `config.yaml` + `data/` (`paths.rs` `looks_like_nt_repo`)
- Dashboard equity / liquid / pending from `data/state/bankroll.json`
- Bets explorer from `data/bets.csv` (17-col schema)
- Odds board when structured JSON exists
- Shortlist from `outbox/PLACE_THESE.md` (bridge table format)
- Learnings buckets with **min_sample=10**, mults locked at 1.0
- Auto-sync after classic mutators (`safe_bet_log_edit._sync_luminant`)
- Inbox junction: repo root `inbox/` → `nt-betting-tracker/inbox/`
- `last_narrative` already emitted as `string[]` by current sync (defensive UI still recommended)

### Product non-goal (hard)

**Do not change how bets are recommended.** Skills Stage 0–2 remain authoritative for pick generation, EV, and stake sizing. Engine `nt recommend` must **not** become the primary pick path.

Clarification: non-goal covers **recommendation math and Stage order**, not “never touch skill docs.” Extending Result vocabulary for place-ack **requires** skill/AGENTS operational updates so Stage 0 still settles open risk (see PR2).

---

## Goals & Non-Goals

### Goals

1. Point LuminaNT at `C:\Users\Sander\Documents\GitHub\nt-betting-export` and achieve the [Bridge fidelity matrix](#bridge-fidelity-matrix): core desk views load without crashes; ops that the matrix marks “works” actually work with dual-ledger consistency.
2. Every CLI argv Lumina is known to invoke returns a **defined, non-crashing** result: success with bridge semantics, or **soft-refuse** with a clear message (no Python traceback). See full [command matrix](#command-matrix-ops--bridge-behavior).
3. **Place-ack / Abandon** mutate open-risk state (`ConfirmedPlaced` / `Abandoned`) dual-ledger consistent — **and** settlement still works for both Pending and ConfirmedPlaced.
4. **SettleDesk end-to-end**: `settle --draft` + **`settle --items-json`** (primary UI apply) + classic `settle --results` / results.txt.
5. **Refresh / status / validate / learn** recompute bridge state (not full engine).
6. Preserve dual ledger: classic `bet_log.csv` SSOT → `data/bets.csv` projection.
7. Learning floor: `min_sample=10`; stake_mult/ev_boost stay 1.0/0 until floor; no proposals before floor.
8. Document bridge mode so operators know **Recommend is skills-driven guidance**, not engine pick generation.
9. **Evidence view populated from skills artifacts**: parse `nt-betting-tracker/rounds/*.md` (and bet notes) into richer `evidence/*.json` on sync/refresh (PR6) — not thin stubs only.

### Non-Goals

1. **No** primary switch to engine `python -m nt recommend` / research board pipeline.
2. **No** vendoring the full `nt/` package (80+ modules, fetchers, FEH packs) into export.
3. **No** changing Grok skill **recommendation math**, Stage order, or min-stake rules. Skill **operational docs** (Result vocabulary, open-risk settle) **do** change with place-ack.
4. **No** rewriting LuminaNT UI architecture — only optional small defensive patches (banner, confirm copy, last_narrative coerce, default paths).
5. **No** live totalgrense residual enforcement from Norsk Tipping APIs.
6. **No** full capital_v2 engine apply (freeze state machine, secure unlock transfers) beyond **display-faithful Variant A skim math** and soft-refuse on unfreeze when freeze is inactive.
7. **No** auto-fetch settlement suggestions from sport APIs (draft lists open bets with `needs_manual: true`).
8. **No** full engine FEH / deep-research pack pipeline — evidence richness comes from **existing** skills artifacts (`rounds/*.md`, bet notes), not new research generation.

---

## Bridge fidelity matrix

| Workspace / capability | Fidelity | Notes |
|------------------------|----------|--------|
| Dashboard equity / liquid / open risk | **Works fully** (bridge math) | After PR2 open-risk taxonomy |
| Bets explorer + filters + charts | **Works fully** | Needs settled+pending data; Refresh |
| Odds board | **Works fully** if structured JSON present | `inbox_odds_to_structured` / refresh mtime |
| Shortlist PLACE_THESE | **Works with bridge semantics** | Skills research notes → EV/grade; place-ack CTAs after PR3 |
| Learnings (buckets, floor, proposals empty) | **Works with bridge semantics** | Mults locked until n≥10; no engine learn mult moves |
| Evidence | **Works with bridge semantics** after PR6 | Parse `nt-betting-tracker/rounds/*.md` + bet notes into richer `evidence/{bet_id}.json` (match/selection/p_model/EV/sources/summary); not full FEH engine packs |
| Case File / decisions / reasoning chains | **Thin / optional** | Synthetic decisions from notes + evidence links in PR6; chains may stay empty |
| Calibration report | **Works with bridge semantics** after PR6 | From notes `p_model` + settled; no force-review engine effect unless soft-refuse |
| Capital strip / Variant A SECURE display | **Works with bridge semantics** after PR6 | Display skim math; classic bankroll.md has no SECURE line |
| Capital unfreeze / unlock-secure | **Soft refuse** | **exit 1** + `BRIDGE_UNSUPPORTED` (not exit 0 — avoids false “Unfreeze applied” toast) |
| Ops status / validate / refresh / learn | **Works with bridge semantics** | |
| Ops Board / Ready | **Soft stub** | D14 sticky / odds existence; not engine shortlist |
| Ops Recommend | **Soft guidance** | Never invents bets; skills remain brain |
| Ops Place-ack / Abandon | **Works fully** after PR2+PR3 | Dual ledger |
| Ops Settle (file path button) | **Works with bridge semantics** | Prefer `inbox/results.txt`; YAML soft-fallback |
| SettleDesk load draft + submit | **Works with bridge semantics** after PR4 | `--draft` + **`--items-json`**; no auto-fetch |
| control-signals emit (Calibration) | **Soft refuse** | **exit 1** + `BRIDGE_UNSUPPORTED` (not exit 0 — avoids false “temp_gate_raise emitted” toast); no silent append |
| Agent write tools | **Out of scope** | Agent remains read-oriented |

**Operator-facing summary:** Skills recommend → classic log → bridge sync → Lumina displays and place-ack/settle. Lumina Ops **Recommend** does not generate picks.

---

## Proposed Design

### Architecture decision: Thin CLI shim (preferred)

Implement a **bridge CLI** at export root that Lumina already knows how to invoke:

```
nt-betting-export/
  run_nt.py                 # Windows-safe entry (same contract as engine)
  nt_bridge/                # lightweight package name ≠ Windows builtin "nt"
    __init__.py
    __main__.py             # optional: python -m nt_bridge
    cli.py                  # argparse surface matching Ops argv
    commands/
      status.py
      validate.py
      refresh.py
      learn.py
      place_ack.py
      abandon.py
      settle.py
      recommend.py          # guidance / dry-run inventory only
      research.py           # board / ready soft stubs
      capital.py            # status + display skim + soft-refuse unfreeze
      calibrate.py          # rebuild from notes
      control_signals.py    # soft-refuse emit/list/revoke
    ledger.py               # dual-ledger helpers, bet_id map, OPEN_RESULTS
    state.py                # wrappers around sync_to_luminant.sync()
  tests/                    # pytest — see Test plan
```

**Canonical module name:** `nt_bridge/state.py` (not `state_rebuild.py`).

**Why not name the package `nt`?** On Windows, `python -m nt` resolves to the **stdlib/builtin** `nt` module. Lumina already prefers `run_nt.py` when present (`cli.rs` lines 11–18). Export ships `run_nt.py` → `nt_bridge.cli`.

```mermaid
sequenceDiagram
  participant UI as LuminaNT Ops / SettleDesk
  participant Tauri as cli.rs
  participant Run as run_nt.py
  participant Bridge as nt_bridge
  participant Classic as safe_bet_log_edit / settle_from_results
  participant Sync as sync_to_luminant.py
  participant Disk as data/* + bet_log.csv

  UI->>Tauri: run_nt_command(args)
  Tauri->>Run: python run_nt.py settle --items-json …
  Run->>Bridge: dispatch
  Bridge->>Classic: mutate classic SSOT
  Bridge->>Sync: rebuild luminant projection
  Sync->>Disk: bets.csv + state JSON
  Bridge-->>UI: stdout JSON / text + exit code
  UI->>Tauri: load_snapshot()
```

### Alternatives (summary)

See [Alternatives Considered](#alternatives-considered). Chosen path is **A: thin shim**.

### Shared open-result set (blocking for PR2)

Define once in `ledger.py` / classic helpers:

```python
OPEN_RESULTS = frozenset({"pending", "confirmedplaced"})
# Settled performance sample (excludes abandoned)
TERMINAL_RESULTS = frozenset({
    "win", "loss", "void", "refunded", "halfwin", "halfloss"
})
```

Used by: bankroll pending risk, `settle_from_results.load_pending`, `settle_bet` match, settle draft, learning exclusion (already excludes confirmedplaced/abandoned in sync).

### Command matrix (Ops → bridge behavior)

Lumina callers and required bridge handling:

| CLI argv | Caller | Bridge implementation |
|----------|--------|----------------------|
| `status` | Ops, Settings | Print bankroll/phase/risk (+ optional JSON) |
| `validate` | Ops | Classic 7-col + luminant integrity; dual-ledger counts; exit 1 on hard fail |
| `refresh` | Ops, DeskStrip, data-store | `sync()`; odds structured rebuild **only if raw mtime > structured mtime** (K12) |
| `learn` | Ops, Learnings | Rebuild learning; no mult unlock if n&lt;10 |
| `learn --accept/--reject <id>` | Learnings | Soft message if no proposals; no-op OK |
| `place-ack --ids a,b` | Ops, ShortlistBoard | Dual-ledger Pending→ConfirmedPlaced |
| `abandon --ids … --reason` | Ops, ShortlistBoard | →Abandoned, P/L 0 |
| `settle --results PATH` | Ops Settle card | Classic results path; YAML → fallback/refuse (K13) |
| **`settle --items-json PATH`** | **SettleDesk submit (primary)** | **Parse items; settle by bet_id; classic SSOT; JSON stdout** |
| `settle --draft` [`--no-fetch`] | SettleDesk load | JSON draft of open bets; accept `--no-fetch`; no auto-fetch v1 |
| `recommend --odds … [--dry-run] [--allow-low-coverage]` | Ops | Guidance only; accept flags; **never append** (K11) |
| `research board --odds … [--write-scaffolds]` | Ops | Soft: odds path OK; optional structured rebuild; accept `--write-scaffolds` as no-op or minimal coverage write; exit 0 |
| `research ready --odds …` | Ops | Soft gate on odds + risk room |
| `capital status` / `capital segments` | Capital UI | Dump bridge capital |
| `capital unfreeze --confirm --actor … --reason …` | Dashboard, CapitalPlanPanel | **Soft-refuse (K15)**: **exit 1**, first line `BRIDGE_UNSUPPORTED capital unfreeze`, reason e.g. freeze inactive in classic_bridge — **no crash, no no-op exit 0** |
| `calibrate rebuild` / `report` | Calibration | Rebuild/report from notes p_model |
| `control-signals emit …` | Calibration force-review | **Soft-refuse (K15)**: **exit 1**, first line `BRIDGE_UNSUPPORTED control-signals emit`, short reason — **not exit 0** (UI would toast “temp_gate_raise emitted”) |
| `control-signals list` / `revoke` | (if used) | list: exit 0 + empty JSON ok (read-only); revoke: soft-refuse **exit 1** `BRIDGE_UNSUPPORTED` if no real signals |
| Unknown command | — | exit 1, first line `BRIDGE_UNSUPPORTED <cmd>` (space form, K15) — **no traceback** |

**Exit code policy:**

| Code | When |
|------|------|
| `0` | Real success **or** intentional guidance that must not look like failure (**K11 live recommend** only among soft paths) |
| `1` | Validation / partial settle errors / **all no-op soft-refuse** (`BRIDGE_UNSUPPORTED …`) / unknown command |
| `2` | Unexpected or missing hard-required file |

**Soft-refuse vs K11:** Unfreeze/emit soft-refuse must **not** use exit 0 — Lumina treats exit 0 as success (`“Unfreeze applied”`, `“temp_gate_raise emitted”`). Live recommend uses exit 0 **after** a false-positive ledger-mutation confirm because it is explicit guidance with `NO_ENGINE_RECOMMEND`, not a claimed side-effect.

### Dual-ledger place-ack / abandon semantics

**Problem:** Classic log is 7-col. Lumina open risk is **Pending + ConfirmedPlaced** (`utils.ts`). Engine writes `ConfirmedPlaced` into rich bets.csv.

**Decision: extend classic Result vocabulary (Option D1).**

| Result | Open risk? | Settled sample? | Classic bankroll |
|--------|------------|-----------------|------------------|
| Pending | Yes | No | pending stake |
| ConfirmedPlaced | Yes | No | pending stake (same as Pending) |
| Abandoned | No | No | P/L 0; not pending; not realized |
| Win/Loss/… | No | Yes | realized P/L |

**Blocking requirement (Issue 2):** After place-ack, **settlement must still work**.

PR2 **must** update in the same change set:

1. `safe_bet_log_edit.compute_bankroll_figures` — open risk = Pending **or** ConfirmedPlaced; Abandoned excluded from pending and realized.
2. `safe_bet_log_edit.settle_bet` — match open rows where Result in `{Pending, ConfirmedPlaced}` (not Pending-only).
3. `settle_from_results.load_pending` — same open set (rename conceptually to `load_open` if helpful).
4. `sync_to_luminant.normalize_result` — map `confirmedplaced`→`ConfirmedPlaced`, `abandoned`→`Abandoned` (today title-case fallback yields wrong `"Confirmedplaced"`).
5. `sync_to_luminant.figures_from_rows` — open risk for both; Abandoned not realized; bankroll formula string matches Lumina.
6. **Skills + AGENTS** — Result vocabulary + settle open set (K14); required for PR2, not optional.

**Mutators:**

```
safe_bet_log_edit place_ack <date> <match> <selection>
safe_bet_log_edit abandon <date> <match> <selection> [reason]
```

Bridge CLI:

```
run_nt.py place-ack --ids id1,id2
run_nt.py abandon --ids id1 --reason not_placed
```

**ID resolution:** same `bet_id = sha1(f"{date}|{match}|{selection}|{odds}")[:12]` as sync. Map from live classic log. Desync → error “run refresh/sync”.

**Do not ship PR3 without PR2.** **Decided (K17):** PR3 + PR4 ship as a **single release train** — place-ack is not operator-advertised until SettleDesk E2E (items-json + ConfirmedPlaced settle) is green in the same cut (see Rollout / PR Plan).

### Settle integration (primary path: SettleDesk)

#### A. `settle --items-json` (Key Decision K13 — primary UI apply)

Verified UI (`SettleDesk.tsx` ~322–331):

1. Writes `inbox/_settle_items.json` with shape `{ "results": [ { bet_id, outcome, score, retro… } ] }`.
2. Runs `settle --items-json inbox/_settle_items.json`.
3. Parses stdout via `extractSettleJson` (**last balanced `{...}` object** — prefer this for apply; draft load uses first `{` + `JSON.parse`).
4. Reads `settled` array length, `equity`, `errors`, optional `review`.

**Bridge v1 contract:**

```text
1. Load JSON from path (resolve under tracker root).
2. items = data if list else data.get("results") or data.get("items") or [].
3. For each item with outcome/result:
   a. Resolve bet_id → classic row via bet_id map (date|match|selection|odds).
   b. Require classic Result in OPEN_RESULTS (pending | confirmedplaced).
   c. Map UI outcome token → classic Result via table below (never bare capitalize).
   d. Compute p_l_nok if omitted (table below).
   e. Call settle_bet with allowed token (win|loss|void|halfwin|halfloss|refunded)
      or equivalent in-process mutate + backup (store canonical Result e.g. Refunded).
4. Run sync_to_luminant.sync().
5. Print JSON (last/only object) matching engine-shaped keys SettleDesk sniffs:
```

**UI outcome → classic Result (required — SettleDesk emits only `win`|`loss`|`refund`):**

| UI `outcome` (SettleDesk) | Pass to `settle_bet` / stored Result | Default P/L if omitted |
|---------------------------|--------------------------------------|-------------------------|
| `win` | `Win` (arg `win`) | `+stake * (odds - 1)` |
| `loss` | `Loss` (arg `loss`) | `-stake` |
| `refund` | **`Refunded`** (arg **`refunded`**, not `refund`) | `0` (stake returned) |
| `void` (if ever sent) | `Void` (arg `void`) | `0` |
| `halfwin` / `halfloss` | `HalfWin` / `HalfLoss` | half formulas if needed |

**Why not `.capitalize()`:** classic `settle_bet` allows `{win, loss, void, halfwin, halfloss, refunded}` and does `new_result.capitalize()`. Mapping UI `refund` via capitalize yields **`Refund`**, which is **not** in the allowed set and is not `Refunded` — settle fails. Bridge **must** map `refund` → `refunded` / `Refunded` before calling the mutator.

```json
{
  "settled": [{"bet_id": "…", "result": "Win", "p_l_nok": 10.0}],
  "errors": [],
  "equity": 525.6,
  "phase": "1A",
  "daily_cap": 41.25,
  "review": {
    "summary": "bridge settle",
    "narrative": ["Settled N via classic_bridge"],
    "n_proposals": 0
  }
}
```

- Exit `0` if no errors; `1` if any item errors (partial settle OK if some `settled` filled).
- Engine reference: `nt/__main__.py` `cmd_settle` + `nt/settle.py` `run_settle_items` → keys above. **PR4 must paste engine sample fixtures** for parity check.
- Retro/score fields: store in rounds note or luminant notes only (classic 7-col has no columns); optional append short note via existing short-notes discipline.

#### B. `settle --draft` [`--no-fetch`]

Stdout JSON (draft load uses first `{` in `SettleDesk.tsx` ~214–216 — keep stdout clean: **prefer pure JSON only** for draft to avoid parse issues):

```json
{
  "n_pending": 3,
  "n_auto_suggested": 0,
  "n_high_confidence": 0,
  "suggestions_by_fetcher": {},
  "fetchers_available": [],
  "draft": [
    {
      "bet_id": "5490df3d627c",
      "date": "2026-07-28",
      "match": "Eala, Alexandra vs Zheng, Qinwen",
      "selection": "Vinner: Eala, Alexandra",
      "decimal_odds": 2.05,
      "stake_nok": 15,
      "sport": "tennis",
      "research_grade": "B",
      "suggested_outcome": null,
      "needs_manual": true,
      "include": false
    }
  ],
  "generated_at": "2026-07-28T12:00:00Z"
}
```

- Open set: **Pending + ConfirmedPlaced**.
- Accept `--no-fetch` (ignored; no fetchers in bridge).
- Do not print log lines before JSON on draft path.

#### C. `settle --results PATH` (Ops aux + skills Stage 0)

| Input | Action |
|-------|--------|
| `inbox/results.txt` (classic pipe/CSV) | Invoke `settle_from_results` (open set after PR2) |
| Path missing | If PATH looks like engine YAML template (`results_template.yaml`) or missing, **auto-fallback** to `inbox/results.txt` when present; else exit 1 with remediation string |
| Engine YAML with results | v1: refuse with message “use classic results.txt or SettleDesk items-json”; optional v2 converter later |

Ops defaults `resultsPath` to `inbox/results_template.yaml` — bridge fallback prevents silent fail on skills desk.

### Recommend path (explicit non-engine) — K11

```mermaid
flowchart LR
  subgraph do["Bridge recommend"]
    Dry["--dry-run"]
    Live["live recommend"]
    Dry --> Msg1["List pending + PLACE_THESE<br/>Instruct: run Grok skills"]
    Live --> Msg2["exit 0 · first line NO_ENGINE_RECOMMEND<br/>Never append bets"]
  end
  Skills["Grok nt-betting-workflow"] --> Append["safe_bet_log_edit append_pending"]
  Append --> Sync2["sync_to_luminant"]
```

**Live recommend (K11):**

- Exit **0**.
- First stdout line: `NO_ENGINE_RECOMMEND` / `BRIDGE_GUIDANCE`.
- Body: skills checklist; path to PLACE_THESE; pending inventory.
- **No row mutation** — pytest asserts classic + luminant row counts unchanged.
- Accept `--allow-low-coverage` as no-op flag (do not error).

**Stock Lumina confirm mismatch:** `ntSafety.ts` still says live recommend “will append Pending rows.” Until optional PR7 patch (detect `project.mode: classic_skills_bridge` or bridge banner), document that confirm copy is **over-scary but harmless** when bridge never mutates. Preferred PR7: Ops banner + softer confirm when config mode is bridge.

### Research board / ready (D14 soft stubs)

- **board:** Resolve `--odds` under root (`inbox/…`, `inbox/odds/…`); if default engine path missing, try newest `inbox/odds/current_odds_*.txt`. Optionally rebuild structured odds. Accept `--write-scaffolds` as no-op or coverage_health touch. Print `BOARD_OK path=…`. Exit 0.
- **ready:** Odds exists + remaining risk ≥ min stake → READY else NOT_READY with reasons. Exit 0 when structurally usable for sticky flow.

### Refresh / status / validate / learn

| Command | Behavior |
|---------|----------|
| `refresh` | `sync()`; structured odds rebuild **iff** raw odds mtime &gt; structured mtime (K12) |
| `status` | Human-readable + equity one-liner |
| `validate` | Dual-ledger integrity; open-risk math; exit 1 hard fail |
| `learn` | Rebuild learning; print thin buckets; mults stay 1.0 |

### Learning floor (locked)

```yaml
learning:
  min_sample: 10
  stake_mult_min: 1.0
  stake_mult_max: 1.0
```

`last_narrative` **always** `string[]`. Sync already correct; optional Lumina coerce for stale files.

### Secure Variant A (display apply) — clamp specified

Pure functions (PR6):

```text
ref = capital_segments.unit_hwm_reset_equity_nok  # baseline 500
floor = phase.daily_risk_floor                    # from phase ladder / config (e.g. 30 for 1A)
  # Note: floor is phase.daily_risk_floor (absolute NOK), NOT daily_risk_cap_nok

if equity >= 1.50 * ref:           # hard
    secure_raw = 0.30 * (equity - 1.50 * ref)
elif equity >= 1.25 * ref:         # soft
    secure_raw = 0.15 * (equity - 1.25 * ref)
else:
    secure_raw = 0

liquid = equity - pending_open_risk
# Never reduce display liquid below daily_risk_floor via skim:
# max secure such that (liquid - secure) >= floor  (if liquid > floor)
secure = min(secure_raw, max(0, liquid - floor))

working_equity_nok = equity - secure   # display only
riskable_liquid_nok = liquid - secure  # display only
```

**Examples (pending=0, floor=30, ref=500):**

| equity | band | secure_raw | secure (after clamp) |
|--------|------|------------|----------------------|
| 516 | below soft | 0 | 0 |
| 700 | soft (≥625) | 0.15×75 = 11.25 | 11.25 |
| 800 | soft | 0.15×175 = 26.25 | 26.25 |
| 1000 | hard (≥750) | 0.30×250 = 75 | 75 |

**Dual display:** classic `current_bankroll.md` remains **equity / pending / liquid without SECURE** (skills SSOT). Lumina `risk.json` / `capital_segments.json` show display secure. Do not invent transfer history until a real threshold crossing is logged optionally as a note.

### Calibration rebuild

Settled Win/Loss with `p_model=` in notes → `calibration.jsonl`. Skip open + Abandoned.

### Evidence / edges / reasoning (K18 — richer evidence from rounds)

**Decided:** v1 does **not** stop at minimal stubs. On `sync()` / `refresh` / PR6 evidence rebuild:

1. Keep/overwrite `evidence/{bet_id}.json` with structured payload when data exists.
2. **Primary sources (skills artifacts, not engine FEH):**
   - `nt-betting-tracker/rounds/*.md` — Stage 2 research + settlement round writeups (match name, selection, narrative, sources)
   - bet `notes` in luminant/classic (p_model, EV, grade)
   - existing stub fields if rounds miss a bet
3. **Target evidence JSON fields** (bridge schema `classic_bridge_v1` extended):

```json
{
  "bet_id": "5490df3d627c",
  "match": "…",
  "selection": "…",
  "p_model": 0.6,
  "ev": 0.23,
  "summary": "…from rounds excerpt or notes…",
  "failure_modes": "…if mentioned in settlement section…",
  "sources": [{"url": "rounds/….md", "takeaway": "…"}],
  "round_path": "nt-betting-tracker/rounds/….md",
  "schema": "classic_bridge_v1"
}
```

4. Matching: fuzzy match round headings / body lines to bet match+selection (same norms as settle fuzzy match); prefer newest round file that mentions the fixture.
5. **Not required:** full FEH checklist scores, live web fetch, or engine deep-pack quality grades.

| Asset | Strategy |
|-------|----------|
| `evidence/{bet_id}.json` | **PR6:** build/upgrade from rounds/*.md + notes (not thin-only) |
| evidence_links.jsonl | Emit one link per evidence file on sync (PR6) |
| bet_decisions.jsonl | Optional synthetic from notes + evidence summary |
| reasoning_chains.jsonl | Empty OK in bridge matrix |

### Inbox / odds / results path alignment

| UI default | Bridge resolution |
|------------|-------------------|
| Odds `inbox/current_odds_01.txt` | Fallback newest `inbox/odds/current_odds_*.txt` |
| Results `inbox/results_template.yaml` | Fallback `inbox/results.txt` if YAML missing/empty |

Optional Lumina: when `project.mode: classic_skills_bridge`, default paths to classic layout (PR7).

### File layout (concrete)

```
nt-betting-export/
  run_nt.py
  nt_bridge/… (as above; state.py)
  tests/
    test_bet_id.py
    test_figures_open_risk.py
    test_place_ack_abandon.py
    test_recommend_invariant.py
    test_settle_items_json.py
  scripts/sync_to_luminant.py          # EXTEND
  nt-betting-tracker/scripts/
    safe_bet_log_edit.py               # EXTEND open set + place_ack/abandon
    settle_from_results.py             # EXTEND open set
  .grok/skills/
    nt-bet-log-manager/SKILL.md        # REQUIRED Result vocab (PR2)
    nt-bankroll-tracker/SKILL.md       # open risk Pending+ConfirmedPlaced
    nt-betting-workflow/SKILL.md       # Stage 0 open set note
  AGENTS.md
  docs/LUMINANT_*.md
```

### Critical interfaces

**`run_nt.py`:**

```python
#!/usr/bin/env python3
from __future__ import annotations
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from nt_bridge.cli import main
if __name__ == "__main__":
    raise SystemExit(main())
```

### Test plan (required — not manual-only)

Pytest under `nt-betting-export/tests/` (PR1 skeleton; PR2–PR4 add cases):

| Test | Assert | PR |
|------|--------|-----|
| `test_bet_id_matches_sync` | bridge ledger.bet_id == sync_to_luminant.bet_id | PR1/2 |
| `test_figures_pending_and_confirmed` | open risk = sum both; liquid correct | PR2 |
| `test_figures_abandoned_excluded` | Abandoned not pending not realized | PR2 |
| `test_normalize_result_taxonomy` | ConfirmedPlaced/Abandoned canonical | PR2 |
| `test_settle_bet_accepts_confirmed` | settle_bet on ConfirmedPlaced succeeds | PR2 |
| `test_settle_from_results_open_set` | load_open includes ConfirmedPlaced | PR2 |
| `test_place_ack_round_trip` | classic + luminant after place_ack + sync | PR3 |
| `test_abandon_frees_risk` | pending drops; equity same | PR3 |
| `test_recommend_row_count_invariant` | dry-run + live: no new rows | PR5 |
| `test_settle_items_json_by_bet_id` | items-json settles ConfirmedPlaced | PR4 |
| `test_settle_items_json_refund_maps_to_refunded` | UI `refund` → classic `Refunded` / settle_bet `refunded`; pl=0; not `Refund` | PR4 |
| `test_settle_draft_json_shape` | n_pending, draft[], parseable pure JSON | PR4 |
| `test_soft_refuse_exit_1` | capital unfreeze + control-signals emit → exit 1, `BRIDGE_UNSUPPORTED` prefix | PR6 |
| `test_evidence_from_rounds` | bet with matching rounds/*.md gets non-empty summary/sources in evidence JSON | PR6 |
| `test_unknown_command_no_traceback` | BRIDGE_UNSUPPORTED exit 1 | PR1 |

Map to staged validation checklist below.

### Risks

| Risk | Severity | Mitigation |
|------|----------|------------|
| place-ack then cannot settle | **Critical** | PR2 open-set + tests before PR3; staged validation place-ack→settle both paths |
| Live recommend invents bets | **High** | Never append; pytest invariant |
| Dual-ledger desync | **Med** | validate; classic wins on refresh |
| SettleDesk expects engine JSON | **Med** | Match keys; fixtures from engine samples |
| False-risk recommend confirm | **Med** | Docs + PR7 banner/confirm; bridge exit 0 guidance |
| Operators treat Recommend as engine OK | **Med** | Fidelity matrix + LIMITATIONS update in PR3/PR5 not only PR7 |
| Secure display ≠ classic bankroll.md | **Low** | Document dual display |
| Rollback leaves ConfirmedPlaced rows | **Med** | Recovery command `run_nt.py migrate --confirmed-to-pending` |
| Skills miss ConfirmedPlaced | **High** | PR2 required skill/AGENTS updates |

---

## API / Interface Changes

### New public CLI surface (export)

```
python run_nt.py status
python run_nt.py validate
python run_nt.py refresh
python run_nt.py learn
python run_nt.py place-ack --ids id1,id2
python run_nt.py abandon --ids id1 --reason not_placed
python run_nt.py settle --results inbox/results.txt
python run_nt.py settle --items-json inbox/_settle_items.json
python run_nt.py settle --draft [--no-fetch]
python run_nt.py recommend --odds PATH [--dry-run] [--allow-low-coverage]
python run_nt.py research board --odds PATH [--write-scaffolds]
python run_nt.py research ready --odds PATH
python run_nt.py capital status
python run_nt.py capital unfreeze --confirm --actor … --reason …   # soft-refuse exit 1
python run_nt.py calibrate rebuild
python run_nt.py control-signals emit …                            # soft-refuse exit 1
python run_nt.py migrate --confirmed-to-pending                    # recovery
```

### Classic mutator CLI additions

```
python nt-betting-tracker/scripts/safe_bet_log_edit.py place_ack …
python nt-betting-tracker/scripts/safe_bet_log_edit.py abandon …
# settle_bet: open set Pending|ConfirmedPlaced
```

### Optional LuminaNT patches (PR7)

| Patch | File | Why |
|-------|------|-----|
| Coerce `last_narrative` string→array | `Learnings.tsx` | Stale state crash-proof |
| Bridge mode banner | `Ops.tsx` / TopBar | Recommend ≠ engine picks |
| Soften recommend confirm when bridge mode | `ntSafety.ts` / data-store | Confirm copy matches K11 |
| Default odds/results paths for bridge | `Ops.tsx` | `inbox/odds/…`, `inbox/results.txt` |

---

## Data Model Changes

### Classic `bet_log.csv`

- 7 columns unchanged.
- Result enum: `Pending | ConfirmedPlaced | Abandoned | Win | Loss | Void | Refunded | HalfWin | HalfLoss`.
- No migration of historical rows required.

### Lumina `data/bets.csv`

- Unchanged header; result values include ConfirmedPlaced / Abandoned.

### State JSON

| File | Change |
|------|--------|
| bankroll.json | open_risk = Pending+ConfirmedPlaced; formula string |
| risk.json | secure_nok display math |
| capital_segments.json | same |
| learning_proposals.json | last_narrative always string[] |
| calibration.jsonl | from notes |
| evidence_links.jsonl | from sync |

### Migration / recovery

```
python run_nt.py migrate --confirmed-to-pending
```

Rewrites classic ConfirmedPlaced → Pending (backup first); runs sync. Use after rollback of place-ack feature if skills temporarily cannot settle.

**Normal rollback:** remove `run_nt.py`; if ConfirmedPlaced rows remain, run migrate via temporary restore of run_nt or one-liner script documented in AGENTS.

---

## Alternatives Considered

### A — Thin CLI shim in export (CHOSEN)

**Pros:** Small; skills recommend unchanged; dual-ledger; matches `run_nt.py`.  
**Cons:** Soft research; capital soft-refuse; not engine parity.  
**Trade-off:** Acceptable for bridge fidelity matrix goals.

### B — Vendor full `nt` package

**Rejected** — violates skills-only recommend non-goal; dual brains; Windows `nt` clash.

### C — Dual-root (Lumina → full engine)

**Rejected** — splits daily workflow; not “integrate into export.”

### D — Lumina-only TS mutators

**Rejected** — duplicates ledger rules; worse than shim.

### E — ConfirmedPlaced only in luminant CSV

**Rejected** — sync from classic wipes it every refresh.

### F — Notes-only place-ack (Pending forever; annotate notes)

**Rejected** — Lumina open risk and Shortlist place-ack CTAs key off **result taxonomy** (`isConfirmedPlaced`, filters, open blotter), not notes. Notes-only would leave UI stuck on Pending and break Confirmed vs Pending UX.

---

## Security & Privacy Considerations

| Topic | Handling |
|-------|----------|
| Path traversal | Resolve under export root; Lumina `resolve_under_root` for UI writes |
| Ledger mutation | Confirm dialogs + classic backups |
| No network v1 | No settle auto-fetch |
| Audit | Archives + abandon retains rows |

---

## Observability

| Signal | Mechanism |
|--------|-----------|
| CLI log | Lumina command log |
| Sync line | `LuminaNT sync OK: …` |
| Bridge stamp | `phase.phase_model = classic_bridge_v1` |
| Unsupported | `BRIDGE_UNSUPPORTED` / `NO_ENGINE_RECOMMEND` tags |
| Optional | `data/state/bridge_cli.jsonl` |

---

## Rollout Plan

### Sizes (rough)

| PR | Size | Notes |
|----|------|--------|
| PR1 | **S** | Scaffold + read-only + unknown-cmd handler + test skeleton |
| PR2 | **M/L** | Taxonomy + settle open-set + skills/AGENTS + tests (highest risk) |
| PR3 | **S** | place-ack/abandon CLI after PR2 — **ships with PR4 (K17)** |
| PR4 | **M** | SettleDesk E2E items-json + draft + fixtures — **ships with PR3 (K17)** |
| PR5 | **S** | board/ready/recommend guidance |
| PR6 | **M** | capital display + calibrate + soft-refuse + **evidence from rounds/*.md** (K18) |
| PR7 | **S** | Docs fidelity matrix + optional Lumina |

### Staging rules

1. **PR2 must merge before PR3** (hard dependency).  
2. **K17 (decided):** **PR3 + PR4 = single release train** — one operator-ready cut. Do not advertise or document place-ack as live on main until both PRs are merged and place-ack→settle (results.txt + items-json) validation is green. Reviews may still be separate PRs; **merge/release is coupled**.  
3. Update `LUMINANT_LIMITATIONS.md` when the **PR3+PR4 train** lands (place-ack yes; settle E2E yes) — interim draft OK in either PR.  
4. PR5 docs: Recommend = guidance; skills brain.  
5. PR5 parallel after PR1 OK; PR6 after PR1 (evidence independent of place-ack train).

### Staged validation checklist

- [ ] `status` / `validate` / `refresh` / `learn` exit 0  
- [ ] figures: Pending+ConfirmedPlaced risk; Abandoned excluded (pytest)  
- [ ] place-ack → ConfirmedPlaced both ledgers; risk same  
- [ ] place-ack → **settle via results.txt** succeeds  
- [ ] place-ack → **settle via --items-json** succeeds  
- [ ] abandon frees risk  
- [ ] recommend dry-run/live: **no row increase**  
- [ ] SettleDesk draft parse + submit toast equity  
- [ ] Board sticky stamps; capital unfreeze / control-signals emit soft-refuse **exit 1** + `BRIDGE_UNSUPPORTED`  
- [ ] SettleDesk `refund` outcome → classic Refunded  
- [ ] Learnings no crash; mults 1.0  
- [ ] migrate --confirmed-to-pending recovery works  

### Rollback

1. Delete/rename `run_nt.py` → Ops fails closed.  
2. If ConfirmedPlaced rows exist: restore `run_nt.py` briefly → `migrate --confirmed-to-pending`, or manual Result rewrite + validate.  
3. Revert safe_bet_log_edit / settle_from_results if needed.

---

## Key Decisions

| # | Decision | Rationale |
|---|----------|-----------|
| K1 | Thin `run_nt.py` + `nt_bridge` — not full engine | Skills recommend brain; small surface |
| K2 | Skills sole recommend brain | Product non-goal |
| K3 | Classic bet_log.csv SSOT | Existing mutators |
| K4 | Classic Result includes ConfirmedPlaced / Abandoned | Survives refresh; Lumina taxonomy |
| K5 | Package name `nt_bridge` not `nt` | Windows builtin shadow |
| K6 | Learning mults locked until n≥10 | User rule |
| K7 | Secure Variant A = display math only | Capital strip without full capital_v2 |
| K8 | Prefer export changes over Lumina rewrites | Stock Lumina works; optional PR7 polish |
| K9 | Settle SSOT via classic mutators | Single settlement truth |
| K10 | Research board/ready soft stubs | D14 UX only |
| **K11** | **Live recommend: exit 0, `NO_ENGINE_RECOMMEND`, zero mutations; accept unused flags** | Avoid red badge; confirm copy mismatch documented/PR7 |
| **K12** | **Refresh rebuilds structured odds only if raw mtime newer** | Cheap; avoid thrash |
| **K13** | **SettleDesk apply = `settle --items-json` by bet_id → classic open set; YAML path soft-fallback to results.txt; refuse opaque engine YAML body in v1** | Matches verified UI; closes prior Open Q4 |
| **K14** | **Skill + AGENTS Result/open-risk vocabulary updated in PR2 (required before PR3)** | Stage 0 must settle ConfirmedPlaced |
| **K15** | **No-op soft-refuse → exit 1 + first line `BRIDGE_UNSUPPORTED <cmd>`** (capital unfreeze, control-signals emit, unknown unsupported mutations). **Not exit 0.** | Lumina treats exit 0 as success toasts (“Unfreeze applied”, “temp_gate_raise emitted”). Contrast K11 recommend guidance (exit 0 intentional). |
| **K16** | **SettleDesk outcome map: `win`→Win, `loss`→Loss, `refund`→`Refunded`/`refunded` (never capitalize-only `Refund`)** | UI only emits win/loss/refund; classic `settle_bet` rejects `Refund` |
| **K17** | **PR3 + PR4 single release train** — place-ack and SettleDesk E2E ship as one operator-ready cut | Avoids place-ack without settle eligibility on main |
| **K18** | **Evidence v1 parses `nt-betting-tracker/rounds/*.md` (+ notes) into richer `evidence/*.json`** — not thin stubs only | Skills artifacts already hold Stage 2 / settlement narrative; Evidence view should use them |

---

## Open Questions

1. ~~Live recommend exit code~~ → **Closed: K11.**  
2. ~~Refresh odds policy~~ → **Closed: K12.**  
3. ~~Skill doc timing~~ → **Closed: K14 (PR2 required).**  
4. ~~Settle YAML / items-json~~ → **Closed: K13.**  
5. ~~Evidence richness from `rounds/*.md`~~ → **Closed: K18** — parse rounds + notes into evidence JSON in PR6 (not thin-only; not full FEH).  
6. ~~control-signals soft-refuse exit code~~ → **Closed: K15 (exit 1 + BRIDGE_UNSUPPORTED; no silent append).**  
7. ~~PR3+PR4 single release train vs sequential~~ → **Closed: K17** — **single release train** (reviews may be separate PRs; merge/release coupled).

---

## References

| Resource | Path |
|----------|------|
| Lumina loader / paths / CLI | `LuminaNT/src-tauri/src/nt/{loader,paths,cli}.rs` |
| Ops | `LuminaNT/src/views/Ops.tsx` |
| SettleDesk items-json + draft | `LuminaNT/src/components/ops/SettleDesk.tsx` |
| settle JSON extract (last balanced object) | `LuminaNT/src/lib/settleJson.ts` |
| runNt / confirm | `LuminaNT/src/stores/data-store.ts`, `ntSafety.ts` |
| Open risk | `LuminaNT/src/lib/utils.ts` |
| Shortlist place-ack | `LuminaNT/src/components/research/ShortlistBoard.tsx` |
| Capital unfreeze | `LuminaNT/src/views/Dashboard.tsx`, `CapitalPlanPanel.tsx` |
| control-signals emit | `LuminaNT/src/views/Calibration.tsx` |
| Bridge sync | `nt-betting-export/scripts/sync_to_luminant.py` |
| Classic mutator / settle | `…/safe_bet_log_edit.py`, `settle_from_results.py` |
| Skills | `nt-betting-export/.grok/skills/nt-bet-log-manager/SKILL.md` |
| Engine settle (fixture source) | `nt-betting-tracker/nt/settle.py`, `__main__.py` `cmd_settle` |
| Engine place-ack | `nt-betting-tracker/nt/ledger_ops.py` |
| Engine run_nt | `nt-betting-tracker/run_nt.py` |

---

## PR Plan

### PR1 — `feat(bridge): run_nt.py + status/validate/refresh/learn` (**S**)

| | |
|--|--|
| **Files** | `run_nt.py`; `nt_bridge/{cli,state,ledger}.py`; commands status/validate/refresh/learn; unknown-cmd handler; `tests/` skeleton; `docs/LUMINANT_CLI_SHIM.md` |
| **Depends** | — |
| **Description** | Read-only Ops path. `refresh`/`learn` call sync. Unknown → `BRIDGE_UNSUPPORTED`. Pytest skeleton. |

### PR2 — `feat(ledger): open-risk taxonomy + settle eligibility + skills` (**M/L**)

| | |
|--|--|
| **Files** | `safe_bet_log_edit.py` (figures, settle_bet open set, place_ack/abandon actions); `settle_from_results.py` (load open); `sync_to_luminant.py` (normalize, figures, formula); **`.grok/skills/nt-bet-log-manager`**, **nt-bankroll-tracker**, **nt-betting-workflow** (Result/open-risk); `AGENTS.md`; tests open-risk + settle ConfirmedPlaced |
| **Depends** | — (parallel to PR1; **required before PR3**) |
| **Description** | Atomic taxonomy. ConfirmedPlaced is open risk and **settleable**. Abandoned excluded. Skills/AGENTS no longer Pending-only for settle. Non-goal clarified: recommend math unchanged; operational Result vocab updated. |

### PR3 — `feat(bridge): place-ack and abandon CLI` (**S**) — **release train with PR4 (K17)**

| | |
|--|--|
| **Files** | `nt_bridge/commands/place_ack.py`, `abandon.py`; ledger ID map; tests round-trip |
| **Depends** | **PR1 + PR2** |
| **Release** | **Must merge/release with PR4** as one operator-ready cut. Do not document place-ack as production-ready until PR4 acceptance is green. |
| **Description** | Lumina Ops/Shortlist place lifecycle. LIMITATIONS updated when train lands (with PR4). |

### PR4 — `feat(bridge): SettleDesk E2E (--draft + --items-json + --results)` (**M**) — **release train with PR3 (K17)**

| | |
|--|--|
| **Files** | `nt_bridge/commands/settle.py`; fixtures from engine stdout samples; tests items-json + draft shape; joint LIMITATIONS update with PR3 |
| **Depends** | PR1, **PR2** (open set); **release-coupled with PR3** |
| **Acceptance** | |
| | [ ] `settle --draft` pure JSON parseable by SettleDesk (first `{`); includes Pending **and** ConfirmedPlaced |
| | [ ] `--no-fetch` accepted |
| | [ ] `settle --items-json` applies by bet_id; classic SSOT; sync; stdout has `settled`, `equity`, `errors`, optional `review` (last balanced object OK) |
| | [ ] Settles rows that are ConfirmedPlaced |
| | [ ] **UI outcomes: `win`/`loss`/`refund` mapped per K16; `refund` → `Refunded` (pytest `test_settle_items_json_refund_maps_to_refunded`)** |
| | [ ] Default P/L: Win stake×(odds−1), Loss −stake, Refunded/Void 0 |
| | [ ] `settle --results` classic path; missing YAML template falls back to `inbox/results.txt` |
| | [ ] Engine sample fixtures committed for shape check |
| | [ ] **Joint train:** place-ack → settle via results.txt **and** items-json validated before advertising place-ack |

### PR5 — `feat(bridge): board/ready soft stubs + recommend guidance` (**S**)

| | |
|--|--|
| **Files** | research.py, recommend.py; tests recommend invariant; LIMITATIONS recommend = guidance |
| **Depends** | PR1 |
| **Description** | D14 sticky; K11 recommend; flags accepted. |

### PR6 — `feat(bridge): capital + calibrate + soft-refuse + evidence from rounds` (**M**)

| | |
|--|--|
| **Files** | capital.py; calibrate.py; control_signals.py; `scripts/sync_to_luminant.py` (secure math, evidence rebuild, evidence_links); optional `nt_bridge/evidence_from_rounds.py`; tests |
| **Depends** | PR1 |
| **Acceptance** | |
| | [ ] capital status/segments dump display state (Variant A math when thresholds hit) |
| | [ ] **`capital unfreeze …` soft-refuse: exit 1, first line `BRIDGE_UNSUPPORTED capital unfreeze`, no freeze mutation** (K15) |
| | [ ] **`control-signals emit …` soft-refuse: exit 1, first line `BRIDGE_UNSUPPORTED control-signals emit`** |
| | [ ] pytest `test_soft_refuse_exit_1` |
| | [ ] calibrate rebuild/report from notes p_model |
| | [ ] **Evidence (K18):** parse `nt-betting-tracker/rounds/*.md` + bet notes into `evidence/{bet_id}.json` with match, selection, p_model/EV when available, summary excerpt, sources (at least round file path) |
| | [ ] evidence_links.jsonl one entry per evidence file on sync/refresh |
| | [ ] pytest `test_evidence_from_rounds` (fixture round md + bet → non-empty summary/sources) |
| | [ ] Bets without rounds still get note-based or minimal stub (no crash; Evidence view not empty for open researched tickets when notes have p_model) |
| **Description** | Variant A display; soft-refuse exit codes; richer Evidence from skills rounds (not FEH engine packs). |

### PR7 — `docs + optional Lumina harden` (**S**)

| | |
|--|--|
| **Files** | LIMITATIONS fidelity matrix final; README; AGENTS migrate recovery; optional Lumina Learnings coerce, Ops banner, ntSafety bridge confirm, default paths |
| **Depends** | PR3–PR6 preferred for accurate matrix; can land partial earlier |

### Dependency graph

```mermaid
flowchart TD
  PR1[PR1 read-only CLI S]
  PR2[PR2 taxonomy+skills M/L]
  PR3[PR3 place-ack S]
  PR4[PR4 SettleDesk E2E M]
  PR5[PR5 board/recommend S]
  PR6[PR6 capital+evidence M]
  PR7[PR7 docs + UI S]
  PR1 --> PR3
  PR2 --> PR3
  PR1 --> PR4
  PR2 --> PR4
  PR3 -.K17 release train.-> PR4
  PR1 --> PR5
  PR1 --> PR6
  PR3 --> PR7
  PR4 --> PR7
  PR5 --> PR7
  PR6 --> PR7
```

**Decided merge order (K17):** PR1 → PR2 → **(PR3 + PR4 single release train)** → PR5 → PR6 → PR7.  
PR5/PR6 may parallel after PR1. **Place-ack is not operator-ready until the PR3+PR4 train is fully merged and joint validation (place-ack→settle both paths) is green.**

---

## Success criteria (definition of done)

Tied to [Bridge fidelity matrix](#bridge-fidelity-matrix), not engine parity:

1. Matrix rows marked **Works fully** / **Works with bridge semantics** behave as specified without UI crashes on core paths.  
2. Known CLI argvs return defined results (success, soft-refuse, or validation error) — no uncaught tracebacks.  
3. place-ack / abandon dual-ledger correct; **settlement works for Pending and ConfirmedPlaced** via results.txt and `--items-json`.  
4. SettleDesk load + submit works without full engine.  
5. Board stamps D14 sticky; recommend does not create skill-less bets (pytest).  
6. Learning mults remain 1.0 until n≥10.  
7. Skills recommend math unchanged; skill docs updated for Result vocabulary (PR2).  
8. Dual ledger intact; recovery migrate documented.  
9. Docs state clearly: skills sole recommend brain; fidelity matrix is operator SSOT for “what works.”
10. Evidence files enriched from `rounds/*.md` + notes after PR6 (K18); not thin-only stubs for researched tickets.

---

*End of design document (rev 4).*
