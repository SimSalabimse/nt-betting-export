# Norsk Tipping Betting Tracker — Grok Build + LuminaNT bridge

Classic **CSV + skills** workflow with a **LuminaNT-compatible** layout so you can open the same bankroll/ledger in the desktop dashboard.

**Bankroll:** 500 NOK clean (PC reset 2026-07-28).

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
| Raw `.txt` dumps | Ops → Inbox list only | `inbox/*.txt` |

**Important:** Inbox `.txt` files are **not** the Odds board. LuminaNT needs structured JSON.  
Rebuild from inbox anytime:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python scripts\inbox_odds_to_structured.py
```

(Or copy a collection from the full engine’s `data/odds/collections/`.)

### What works in LuminaNT

| Feature | Status |
|---------|--------|
| Dashboard equity / liquid / pending | Yes |
| Bets explorer + charts | Yes after Refresh (settled + pending) |
| EV / p_model | In ticket **notes** (`EV=` / `p_model=`) + Shortlist table |
| Learnings | Yes — **mults locked until n≥10** per sport/market/band |
| Evidence | Minimal stubs under `evidence/` |
| Shortlist PLACE_THESE | Yes (bridge format) |
| Secure Variant A | Policy on; **SECURE=0** until equity ≥1.25× baseline |
| Place-ack / live Recommend | **No** — needs full engine `python -m nt` |
| Odds board | Yes if structured JSON present |

Details: **`docs/LUMINANT_LIMITATIONS.md`**.  
This project is a **ledger + display bridge**, not a full `nt` engine clone.

---

## Inbox layout & daily order

```
inbox/                          (junction → nt-betting-tracker/inbox)
  results.txt                   ← fill results FIRST
  odds/
    current_odds_*.txt          ← new dumps SECOND
```

```powershell
# 1) Settlements
python nt-betting-tracker\scripts\settle_from_results.py

# 2) Odds → LuminaNT board (optional)
python scripts\inbox_odds_to_structured.py

# 3) Then run /nt-betting-workflow for new picks
```

## Dual ledger (important)

| Role | Path |
|------|------|
| **Classic SSOT** (Grok skills, append/settle) | `nt-betting-tracker/bet_log.csv` |
| **LuminaNT SSOT** (dashboard) | `data/bets.csv` + `data/state/*.json` |

Sync is automatic after every `safe_bet_log_edit.py` action, or manual:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python scripts\sync_to_luminant.py
```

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

See `docs/LUMINANT_BRIDGE.md` and `AGENTS.md`.
