# LuminaNT vs classic bridge — what works

Connected root: `nt-betting-export` (skills + bridge).  
Full engine: `nt-betting-tracker` with `python -m nt …` (reference only; not required here).

**Operator entry:** `python run_nt.py …` (thin `nt_bridge` package).  
**Operator SSOT** for “what works” is the **Bridge fidelity matrix** below (final after place-ack / settle / board / recommend / capital). Aligned with `docs/DESIGN_LUMINANT_FULL_INTEGRATION.md`. Skills remain the sole recommend brain.

---

## Bridge fidelity matrix

| Workspace / capability | Fidelity | Notes |
|------------------------|----------|--------|
| Dashboard equity / liquid / open risk | **Works fully** (bridge math) | Open risk = Pending + ConfirmedPlaced |
| Bets explorer + filters + charts | **Works fully** | Needs settled+pending data; Refresh |
| Odds board | **Works fully** if structured JSON present | `inbox_odds_to_structured` / refresh mtime |
| Shortlist PLACE_THESE | **Works with bridge semantics** | Skills research notes → EV/grade; place-ack CTAs |
| Learnings (buckets, floor, proposals empty) | **Works with bridge semantics** | Mults locked until n≥10; no engine learn mult moves |
| Evidence | **Works with bridge semantics** | Parse `rounds/*.md` + bet notes → `evidence/{bet_id}.json` (not full FEH packs) |
| Case File / decisions / reasoning chains | **Thin / optional** | Synthetic decisions from notes + evidence links |
| Calibration report | **Works with bridge semantics** | From notes `p_model` + settled |
| Capital strip / Variant A SECURE display | **Works with bridge semantics** | Display skim math; classic bankroll.md has no SECURE line |
| Capital unfreeze / unlock-secure | **Soft refuse** | exit 1 + `BRIDGE_UNSUPPORTED capital unfreeze` / `… capital unlock-secure` |
| Ops status / validate / refresh / learn | **Works with bridge semantics** | `python run_nt.py …` |
| Ops Board / Ready | **Soft stub** | D14 sticky / odds existence; not engine shortlist |
| Ops Recommend | **Soft guidance** | Never invents bets; skills remain brain |
| Ops Place-ack / Abandon | **Works fully** | Dual ledger via `run_nt.py` |
| Ops Settle (file path button) | **Works with bridge semantics** | Prefer `inbox/results.txt`; YAML soft-fallback |
| SettleDesk load draft + submit | **Works with bridge semantics** | `--draft` + `--items-json`; no auto-fetch |
| control-signals emit (Calibration) | **Soft refuse** | exit 1 + `BRIDGE_UNSUPPORTED control-signals emit` |
| Agent write tools | **Out of scope** | Agent remains read-oriented |

**Operator-facing summary:** Skills recommend → classic log → bridge sync → Lumina displays and place-ack/settle. Lumina Ops **Recommend** does not generate picks.

---

## Feature quick table

| Feature | Bridge (this repo) | Full engine |
|---------|--------------------|-------------|
| Dashboard equity / pending / liquid | Yes | Yes |
| Bets table + sport labels | Yes | Yes |
| Equity / P-L charts | Yes (needs settled rows; Refresh) | Yes |
| Odds board | Yes if `artifacts/odds_structured.json` or `data/odds/latest.json` | Collector + CLI |
| Shortlist cards (PLACE_THESE) | Yes (bridge table + notes) | Yes |
| EV / p_model on tickets | Yes in **notes** when researched (`p_model=` / `EV=`) | Written by recommend |
| Learnings view | Yes — mults **locked 1.0 until n≥10** per sport/market/band | `nt learn` |
| Evidence packs | Bridge semantics from rounds + notes | Deep research packs |
| Ops Board / Ready | Soft stub (D14 sticky) | Full shortlist pipeline |
| Ops **Recommend** | Guidance only — `NO_ENGINE_RECOMMEND`, zero ledger mutations | Engine sizes / may append Pending |
| **Place-ack / Abandon** | Yes — classic SSOT + sync | Yes |
| SettleDesk draft / items-json / results | Yes — dual ledger | Yes |
| Secure Variant A **skim** | Display (Variant A math when thresholds hit) | Live capital_v2 |
| Calibration bins | From notes p_model + settled | Full |
| capital unfreeze / control-signals emit | Soft-refuse exit 1 | Live |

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
- **Skills desk:** after any successful settle batch (not dry-run), run **post-settlement-learning-reviewer** same turn before Stage 1 odds (`settle_from_results.py` prints `POST_SETTLE_LEARNING_REQUIRED`).

---

## Recommend = guidance (skills brain)

Ops **Recommend** on this root does **not** generate picks and does **not** append
`Pending` rows (K11). First stdout lines are `NO_ENGINE_RECOMMEND` / `BRIDGE_GUIDANCE`.

| Mode | Exit | Ledger |
|------|------|--------|
| `--dry-run` | 0 | unchanged |
| live (no dry-run) | 0 | unchanged |

Workflow: Grok skills (`nt-betting-workflow` Stage 0–2) → `safe_bet_log_edit` append →
`python run_nt.py refresh` → place on NT → `place-ack` when live.

Stock Lumina confirm text may still say recommend “will append Pending rows” — that
copy is **over-scary but harmless** in bridge mode (no mutation). Skills remain SSOT
for pick generation.

---

## Board / Ready soft stubs (D14)

```powershell
python run_nt.py research board
python run_nt.py research ready
```

- **Board:** checks odds file exists, optional structured rebuild, writes
  `data/state/board_sticky.json` (odds path + mtime ms). Prints `BOARD_OK path=…`.
- **Ready:** odds present + remaining risk ≥ min stake → `READY`, else `NOT_READY`
  with reasons. Exit 0 when odds exist (sticky-usable even if risk-blocked).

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

## Learnings min 10

`learning.config_snapshot.min_sample = 10`.  
All buckets with n&lt;10 are **thin**, `stake_mult=1.0`, `ev_boost=0`.  
No proposals until sample floor met.

---

## After sync / refresh

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python run_nt.py refresh
# or: python scripts\sync_to_luminant.py
```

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
