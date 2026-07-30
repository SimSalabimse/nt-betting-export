# LuminaNT vs classic bridge — what works

Connected root: `nt-betting-export` (skills + bridge).  
Full engine: `nt-betting-tracker` with `python -m nt …` (reference only; not required here).

**Operator entry:** skill **`/desk-run`** (primary day path) + `python run_nt.py …` (thin `nt_bridge` package).  
**Operator SSOT** for “what works” is the **Bridge fidelity matrix** below (final after place-ack / settle / board / recommend / capital). Aligned with `docs/DESIGN_LUMINANT_FULL_INTEGRATION.md` and `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md`. Skills remain the sole recommend brain.

---

## Bridge fidelity matrix

| Workspace / capability | Fidelity | Notes |
|------------------------|----------|--------|
| **Daily desk-run** (`/desk-run`) | **Works fully** (skills orchestrator) | Requires `from`/`to`/`live`; Stage 0 settle → learn=` table → assert-can-bet → collect → Stage 1–2 → auto-log → PLACE_THESE; never auto-places on NT |
| **desk_run_events progress** | **Works with bridge semantics** | `data/state/desk_run_events.jsonl` via `run_nt.py desk-event`; Lumina reads tail for stage strip |
| **Place-ack queue (Pending)** | **Works with bridge semantics** | Open Pending from `data/bets.csv` + PLACE_THESE; operator place-ack CLI |
| **Collect (live Oddsen)** | **Works fully** (bridge CLI) | `python run_nt.py collect --from HH:MM --to HH:MM --live yes\|no`; empty board → exit **1** fail-closed; dump + `data/odds/latest.json` |
| Dashboard equity / liquid / open risk | **Works fully** (bridge math) | Open risk = Pending + ConfirmedPlaced; live from sync |
| Bets explorer + filters + charts | **Works fully** | Needs settled+pending data; Refresh |
| Odds board | **Works fully** if structured JSON present | `refresh` / collect rebuild structured when raw `current_odds*.txt` newer than `data/odds/latest.json` / `artifacts/odds_structured.json`; else skips |
| Shortlist PLACE_THESE | **Works with bridge semantics** | Skills/desk-run write `outbox/PLACE_THESE.md`; Ops Recommend only previews; place-ack CTAs |
| Coverage Health | **Works with skills shortlist semantics** | `coverage_health.json` source/mode `classic_skills`; shortlist_n = open Pending+ConfirmedPlaced; deep share from notes `sources=` http URLs vs `NO_WEB` / missing — **not** empty engine FEH mystery |
| Deep queue | **Works with skills shortlist semantics** | `deep_queue.json` source `classic_skills`; open picks (match/selection/grade/`has_web_sources`); not engine FEH deep research |
| Learnings (buckets, floor, proposals empty) | **Works with bridge semantics** | Mults locked 1.0 until `min_sample=10` per bucket; proposals empty; narrative points skills → `sport_edges_and_filters.md` (additive, edge-gated by `learn=` / `may_update_edges`); no engine learn mult moves |
| Evidence | **Works with bridge semantics** | `rounds/*.md` + notes → `evidence/{bet_id}.json`; list via `evidence_links.jsonl` with **match / label / selection**; notes `sources=` or `NO_WEB=` → pack `sources[]` (not full FEH packs) |
| Bankroll plan / phase progress | **Works with bridge semantics** | Sync rewrites live `docs/BANKROLL_PLAN.md` + `phase.json` equity progress (`equity_progress_pct` toward next phase enter); preserve Manual notes |
| Case File / decisions / reasoning chains | **Thin / optional** | Synthetic decisions from notes + evidence links |
| Calibration report | **Works with bridge semantics** | From notes `p_model` + settled |
| Capital strip / Variant A SECURE display | **Works with bridge semantics** | Display skim math; classic bankroll.md has no SECURE line |
| Capital unfreeze / unlock-secure | **Soft refuse** | exit 1 + `BRIDGE_UNSUPPORTED capital unfreeze` / `… capital unlock-secure` (P2 backlog — no fake stubs) |
| Ops status / validate / refresh / learn | **Works with bridge semantics** | `python run_nt.py …`; refresh = dual-ledger sync + conditional odds rebuild + evidence/coverage/deep_queue/learning/bankroll plan |
| Ops Board / Ready | **Soft honesty (P1)** | Board: dump path + structured `n_events` when present, else collect/desk-run remediation; Ready: open pending + `sources=` vs `NO_WEB` counts + risk gate — **not** engine shortlist |
| Ops Recommend | **Soft guidance** | Never invents bets / never `append_pending`; skills PLACE_THESE only; zero ledger mutations |
| Ops Place-ack / Abandon | **Works fully** | Dual ledger via `run_nt.py` |
| Ops Settle (file path button) | **Works with bridge semantics** | Prefer `inbox/results.txt`; YAML soft-fallback; after successful settle batch see `POST_SETTLE_LEARNING_REQUIRED` + desk-run Stage 0c `learn=` table |
| SettleDesk load draft + submit | **Works with bridge semantics** | `--draft` + `--items-json`; no auto-fetch; same-turn learning banner after apply |
| control-signals emit (Calibration) | **Soft refuse** | exit 1 + `BRIDGE_UNSUPPORTED control-signals emit` (P2 backlog) |
| Agent write tools | **Out of scope** | Agent remains read-oriented |

**Operator-facing summary:** `/desk-run` or skills recommend → classic log → bridge sync → Lumina displays and place-ack/settle. Lumina Ops **Recommend** does not generate picks. Coverage / deep queue show **classic_skills shortlist** counts from open tickets — not engine FEH deep research.

---

## Feature quick table

| Feature | Bridge (this repo) | Full engine |
|---------|--------------------|-------------|
| **/desk-run** day path | Yes — skills skill; CLI helpers only | Engine day pipeline |
| **Collect live** (`from`/`to`/`live`) | Yes — `run_nt.py collect`; empty → exit 1 | Collector + CLI |
| Dashboard equity / pending / liquid | Yes (sync live) | Yes |
| Bets table + sport labels | Yes | Yes |
| Equity / P-L charts | Yes (needs settled rows; Refresh) | Yes |
| Odds board | Yes if structured present; **refresh/collect rebuild when raw newer** | Collector + CLI |
| Shortlist cards (PLACE_THESE) | Yes — **skills-authored** `outbox/PLACE_THESE.md` | Yes |
| Coverage Health / Deep queue | Skills shortlist semantics (`classic_skills`) from open pending | FEH engine deep research |
| EV / p_model on tickets | Yes in **notes** when researched (`p_model=` / `EV=`) | Written by recommend |
| Learnings view | Mults **unlock at n≥10** (`nt_bridge.learning_mults`); thin stays ×1.0; history appends on mult change; proposals `applied_bridge`; desk-run may scale stake 10–12 | `nt learn` mult proposals |
| Evidence packs | Match **label** + `sources=` / `NO_WEB=` from notes + rounds | Deep research packs |
| Bankroll plan / phase progress | Live `BANKROLL_PLAN.md` + `equity_progress_pct` on sync | Engine capital/phase |
| Ops Board / Ready | Soft honesty: structured `n_events` + open sources inventory (not engine shortlist) | Full shortlist pipeline |
| Ops **Recommend** | Guidance only — `NO_ENGINE_RECOMMEND`, zero ledger mutations | Engine sizes / may append Pending |
| **Place-ack / Abandon** | Yes — classic SSOT + sync | Yes |
| SettleDesk draft / items-json / results | Yes — dual ledger; **POST_SETTLE_LEARNING_REQUIRED** after successful settle | Yes |
| Secure Variant A **skim** | Display (Variant A math when thresholds hit) | Live capital_v2 |
| Calibration bins | From notes p_model + settled | Full |
| capital unfreeze / control-signals emit | Soft-refuse exit 1 (P2 backlog) | Live |

---

## Place-ack / Abandon (bridge)

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python run_nt.py place-ack --ids <bet_id>[,<bet_id>…]
python run_nt.py abandon --ids <bet_id> --reason not_placed
```

- **place-ack:** classic `Pending` → `ConfirmedPlaced` (still open risk); then `sync_to_luminant`.
- **abandon:** open (`Pending`|`ConfirmedPlaced`) → `Abandoned`, `P_L_NOK=0`, excluded from open risk; sync.
- **IDs:** 12-char `bet_id` from `data/bets.csv` (same as classic `sha1(date|match|selection|odds)[:12]`).
- Alias: `place_ack` is accepted the same as `place-ack`.

---

## SettleDesk / settle (bridge)

```powershell
python run_nt.py settle --draft
python run_nt.py settle --draft --no-fetch
python run_nt.py settle --items-json path\to\results.json
python run_nt.py settle --results inbox\results.txt
```

- Draft includes **Pending and ConfirmedPlaced**.
- UI outcomes: `win`/`loss`/`refund` → classic `Win`/`Loss`/`Refunded` (refund maps to Refunded).
- Default P/L: Win stake×(odds−1), Loss −stake, Refunded/Void 0.
- Missing YAML template falls back to `inbox/results.txt`.
- **Skills desk / same-turn learning:** after any successful settle batch (not dry-run), `settle_from_results.py` prints  
  `POST_SETTLE_LEARNING_REQUIRED: run post-settlement-learning-reviewer …`  
  Operator must run **post-settlement-learning-reviewer** (+ **nt-learning-reviewer** if edges change) in the **same turn** before Stage 1 odds. Banner is not printed on dry-run or zero settles.

---

## Recommend = guidance (skills brain)

Ops **Recommend** on this root does **not** generate picks and does **not** append
`Pending` rows (K11). First stdout lines are `NO_ENGINE_RECOMMEND` / `BRIDGE_GUIDANCE`.

| Mode | Exit | Ledger |
|------|------|--------|
| `--dry-run` | 0 | unchanged |
| live (no dry-run) | 0 | unchanged |

Workflow: `/desk-run` or Grok skills (`nt-betting-workflow` Stage 0–2) →
`safe_bet_log_edit` append → skills `outbox/PLACE_THESE.md` →
`python run_nt.py refresh` → place on NT → `place-ack` when live.

Stock Lumina confirm text may still say recommend “will append Pending rows” — that
copy is **over-scary but harmless** in bridge mode (no mutation). Skills remain SSOT
for pick generation. **Ops Recommend never mutates** classic or luminant ledgers.

---

## Board / Ready soft honesty (D14 + desk-run P1)

```powershell
python run_nt.py research board
python run_nt.py research ready
```

- **Board:** checks odds dump exists, optional structured rebuild, writes
  `data/state/board_sticky.json` (odds path + mtime ms). Prints `BOARD_OK path=…`
  plus **structured odds path + `n_events`** when `data/odds/latest.json` (or
  `artifacts/odds_structured.json`) is present; else tells operator to run
  **collect / desk-run**. Mentions skills PLACE_THESE path when present.
- **Ready:** odds present + remaining risk ≥ min stake → `READY`, else `NOT_READY`
  with reasons. Also prints **open pending count** and how many Notes have
  `sources=` vs `NO_WEB=` vs neither. Exit 0 when odds exist (sticky-usable even
  if risk-blocked).

Not the engine research shortlist / evidence scaffold pipeline.

---

## Soft-refuse (K15)

These print `BRIDGE_UNSUPPORTED …` on the **first stdout line** and exit **1**
(so Lumina does not show false “applied” toasts):

```powershell
python run_nt.py capital unfreeze --confirm
# → BRIDGE_UNSUPPORTED capital unfreeze
python run_nt.py capital unlock-secure
# → BRIDGE_UNSUPPORTED capital unlock-secure
python run_nt.py control-signals emit --kind temp_gate_raise
# → BRIDGE_UNSUPPORTED control-signals emit
```

`capital status|segments`, `calibrate rebuild|report`, and `control-signals list` work
with bridge semantics.

---

## Secure Variant A

**Active as policy in config** (`capital_v2.enabled` + `secure_variant: A`).

Rules (engine SSOT when live; bridge **displays** the same thresholds):

- Soft skim when equity ≥ **1.25×** reference HWM → **15%** of overage to SECURE  
- Hard skim when equity ≥ **1.50×** → **30%** (replaces soft)  
- Never skim liquid below phase daily risk floor  

**Typical:** equity ~516 vs baseline 500 → **below 1.25× (625)** → **SECURE = 0**.  
Lumina shows SECURE when `risk.capital_v2_enabled` and capital_segments load.

---

## Learnings min 10 + skills edges

`learning.config_snapshot.min_sample = 10`.  
All buckets with n&lt;10 are **thin**, `stake_mult=1.0`, `ev_boost=0`.  
No Lumina mult proposals until sample floor met.  
Skills learning narrative: additive updates go to `nt-betting-tracker/sport_edges_and_filters.md` (not engine mult moves).

---

## Coverage Health / Deep queue (skills mode)

Not empty stubs and not FEH engine deep research:

| File | Semantics |
|------|-----------|
| `data/state/coverage_health.json` | `source`/`mode`: `classic_skills`; shortlist counts from open Pending+ConfirmedPlaced; deep share from notes `sources=` (http) vs `NO_WEB` / neither |
| `data/state/deep_queue.json` | `source`: `classic_skills`; queue entries = open picks (match, selection, grade, has_web_sources) |

Rebuilt on every `sync` / `python run_nt.py refresh`.

---

## After sync / refresh

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python run_nt.py refresh
# or: python scripts\sync_to_luminant.py
```

Refresh (skills bridge): dual-ledger projection + **conditional odds rebuild** (raw newer than structured) + evidence links (match/label) + coverage/deep_queue + learning snapshot + live BANKROLL_PLAN / phase progress.

Then LuminaNT **Refresh Data**.

---

## Recovery (migrate / dual-ledger)

If Lumina and classic diverge:

1. Treat `nt-betting-tracker/bet_log.csv` as **SSOT** (never treat `data/bets.csv` as primary).
2. `python run_nt.py validate`
3. `python run_nt.py refresh`
4. Lumina **Refresh Data**

If validate fails, fix classic ledger via skills / `safe_bet_log_edit` before re-sync.  
**Do not hand-edit `data/bets.csv` as primary** — it is a projection rebuilt by refresh.

---

## Related

- CLI operator matrix: `docs/LUMINANT_CLI_SHIM.md`
- Bridge overview: `docs/LUMINANT_BRIDGE.md`
- Design: `docs/DESIGN_LUMINANT_FULL_INTEGRATION.md`
- Desk-run hybrid: `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md`
- P2 backlog (no fake stubs): `docs/superpowers/specs/2026-07-29-luminant-p2-backlog.md`
