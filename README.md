# Norsk Tipping Betting Tracker — Grok Build + LuminaNT bridge

Classic **CSV + skills** workflow with a **LuminaNT-compatible** layout so you can open the same bankroll/ledger in the desktop dashboard.

**Bankroll:** 500 NOK clean (PC reset 2026-07-28).

**Recommendation brain:** Grok skills only (`nt-betting-workflow` Stage 0–2). Lumina Ops **Recommend** never invents bets.

---

## Connect LuminaNT

1. Launch **LuminaNT**.
2. **Settings → Tracker repository** → set path to:

   ```
   C:\Users\Sander\Documents\GitHub\nt-betting-export
   ```

3. Click **Connect now** (must see “Valid tracker root”).
4. Click **Refresh Data** (important after sync / new odds / new bets).

### Where things appear

| What | LuminaNT view | File |
|------|----------------|------|
| Bankroll 500 / liquid / pending | Dashboard | `data/state/bankroll.json` |
| Placed / pending bets | **Bets** explorer | `data/bets.csv` |
| Odds board (lines/markets) | **Odds** | `artifacts/odds_structured.json` or `data/odds/latest.json` |
| Shortlist | Shortlist / PLACE_THESE | `outbox/PLACE_THESE.md` |
| Evidence | Evidence | `evidence/{bet_id}.json` (from `rounds/*.md` + notes) |
| Raw `.txt` dumps | Ops → Inbox list only | `inbox/*.txt` |

**Important:** Inbox `.txt` files are **not** the Odds board. LuminaNT needs structured JSON.  
Rebuild from inbox anytime:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python scripts\inbox_odds_to_structured.py
```

(Or copy a collection from the full engine’s `data/odds/collections/`.)

### What works in LuminaNT (bridge fidelity)

| Feature | Status |
|---------|--------|
| Dashboard equity / liquid / open risk | **Yes** — bridge math (open = Pending + ConfirmedPlaced) |
| Bets explorer + filters + charts | **Yes** after Refresh |
| Odds board | **Yes** if structured JSON present |
| Shortlist PLACE_THESE | **Yes** (bridge format + place-ack CTAs) |
| EV / p_model | In ticket **notes** (`EV=` / `p_model=`) + Shortlist |
| Learnings | **Yes** — mults locked until n≥10 |
| Evidence | **Yes** — bridge semantics from `rounds/*.md` + notes |
| Calibration report | **Yes** — from notes `p_model` + settled |
| Capital strip / Variant A SECURE display | **Yes** — display skim math |
| Capital unfreeze / unlock-secure | Soft refuse exit 1 (`BRIDGE_UNSUPPORTED`) |
| Ops status / validate / refresh / learn | **Yes** — `python run_nt.py …` |
| Ops Board / Ready | Soft stub (D14 sticky / odds gate) |
| Ops Recommend | Soft **guidance only** — skills remain sole pick brain |
| Ops Place-ack / Abandon | **Yes** — dual ledger via `run_nt.py` |
| Ops Settle / SettleDesk | **Yes** — `--draft` / `--items-json` / `--results` |
| control-signals emit | Soft refuse exit 1 |
| Agent write tools | Out of scope |

**Operator path:** Skills recommend → classic log → bridge sync → Lumina displays and place-ack/settle.

Full matrix: **`docs/LUMINANT_LIMITATIONS.md`**.  
This project is a **ledger + display bridge**, not a full `nt` engine clone.

---

## Daily Ops (`run_nt.py`)

Point Lumina Ops at this root; buttons invoke the same CLI:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export

python run_nt.py status
python run_nt.py validate
python run_nt.py refresh
python run_nt.py learn

python run_nt.py research board
python run_nt.py research ready
python run_nt.py recommend --dry-run   # guidance only; never appends bets

python run_nt.py place-ack --ids <bet_id>
python run_nt.py abandon --ids <bet_id> --reason not_placed
python run_nt.py settle --draft
python run_nt.py settle --items-json path\to\items.json
python run_nt.py settle --results inbox\results.txt

python run_nt.py capital status
python run_nt.py calibrate rebuild
python run_nt.py calibrate report
```

Soft-refuse (exit 1, no mutation): `capital unfreeze`, `control-signals emit`.  
Command details: **`docs/LUMINANT_CLI_SHIM.md`**.

---

## Inbox layout & daily order

```
inbox/                          (junction → nt-betting-tracker/inbox)
  results.txt                   ← fill results FIRST
  odds/
    current_odds_*.txt          ← new dumps SECOND
```

```powershell
# 1) Settlements (classic or bridge SettleDesk)
python nt-betting-tracker\scripts\settle_from_results.py
# or: python run_nt.py settle --results inbox\results.txt

# 2) Odds → LuminaNT board (optional)
python scripts\inbox_odds_to_structured.py
# or: python run_nt.py research board

# 3) Then run /nt-betting-workflow for new picks
# 4) After log: python run_nt.py refresh  →  Lumina Refresh Data
# 5) After placing live on NT: python run_nt.py place-ack --ids …
```

## Dual ledger (important)

| Role | Path |
|------|------|
| **Classic SSOT** (Grok skills, append/settle) | `nt-betting-tracker/bet_log.csv` |
| **LuminaNT projection** (dashboard) | `data/bets.csv` + `data/state/*.json` |

Sync is automatic after every `safe_bet_log_edit.py` action, or:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python run_nt.py refresh
# or: python scripts\sync_to_luminant.py
```

If ledgers diverge: classic SSOT → `validate` → `refresh` → Lumina **Refresh Data**.  
**Do not hand-edit `data/bets.csv` as primary.**

---

## Grok skills first run

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
grok
```

Odds live in `inbox/odds/`. Results in `inbox/results.txt`.

```text
/nt-betting-workflow
```

Workflow always: **process results.txt first**, then odds.

On confirm, log via `safe_bet_log_edit.py` (auto-syncs LuminaNT).

Guidelines snapshot: **`docs/GUIDELINES_OVERVIEW.md`**.

---

## Layout

```
nt-betting-export/                 ← point LuminaNT here
  config.yaml
  run_nt.py                        ← Lumina Ops CLI entry
  nt_bridge/                       ← bridge command modules
  data/bets.csv
  data/state/bankroll.json|phase.json|risk.json|status.md
  inbox/                           ← junction → classic inbox
  outbox/PLACE_THESE.md
  evidence/
  scripts/sync_to_luminant.py
  nt-betting-tracker/              ← classic skills data + mutator
    bet_log.csv
    current_bankroll.md
    playbook.md
    scripts/safe_bet_log_edit.py
  .grok/skills/                    ← 6 betting skills
```

See `docs/LUMINANT_BRIDGE.md`, `docs/LUMINANT_LIMITATIONS.md`, and `AGENTS.md`.
