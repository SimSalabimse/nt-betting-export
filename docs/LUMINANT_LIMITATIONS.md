# LuminaNT vs classic bridge — what works

Connected root: `nt-betting-export` (skills + bridge).  
Full engine: `nt-betting-tracker` with `python -m nt …`.

| Feature | Bridge (this repo) | Full engine |
|---------|--------------------|-------------|
| Dashboard equity / pending / liquid | Yes | Yes |
| Bets table + sport labels | Yes | Yes |
| Equity / P-L charts | Yes (needs settled rows; Refresh) | Yes |
| Odds board | Yes if `artifacts/odds_structured.json` or `data/odds/latest.json` | Collector + CLI |
| Shortlist cards (PLACE_THESE) | Yes (bridge table + notes) | Yes |
| EV / p_model on tickets | Yes in **notes** when researched (`p_model=` / `EV=`) | Written by recommend |
| Learnings view | Yes — mults **locked 1.0 until n≥10** per sport/market/band | `nt learn` |
| Evidence packs | Minimal JSON stubs under `evidence/` | Deep research packs |
| **Place-ack / Abandon** | **Yes (PR3)** — classic SSOT + sync | Yes |
| SettleDesk `--items-json` / draft | **Later (PR4)** | Yes |
| Recommend live | **No** — skills brain; soft guidance later (PR5) | Engine recommend |
| Secure Variant A **skim** | Display only (`secure_nok=0` until thresholds + engine) | Live capital_v2 |
| Calibration bins | Only bets with p_model in notes + settled | Full |

## Place-ack / Abandon (bridge)

Ops **Place-ack** and **Abandon** work via `run_nt.py` (no full `nt/` package required):

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python run_nt.py place-ack --ids <bet_id>[,<bet_id>…]
python run_nt.py abandon --ids <bet_id> --reason not_placed
```

- **place-ack:** classic `Pending` → `ConfirmedPlaced` (still open risk); then `sync_to_luminant`.
- **abandon:** open (`Pending`|`ConfirmedPlaced`) → `Abandoned`, `P_L_NOK=0`, excluded from open risk; sync.
- **IDs:** 12-char `bet_id` from `data/bets.csv` (same as classic `sha1(date|match|selection|odds)[:12]`).
- **Settle after place-ack:** Stage 0 / `settle_bet` accepts **Pending and ConfirmedPlaced** (PR2). SettleDesk items-json lands in PR4.

Alias: `place_ack` is accepted the same as `place-ack`.

## Secure Variant A

**Active as policy in config** (`capital_v2.enabled` + `secure_variant: A`).

Rules (engine SSOT when live):

- Soft skim when equity ≥ **1.25×** reference HWM → **15%** of overage to SECURE  
- Hard skim when equity ≥ **1.50×** → **30%** (replaces soft)  
- Never skim liquid below phase daily risk floor  

**Right now:** equity ~516 vs baseline 500 → **below 1.25× (625)** → **SECURE = 0** (not skimming yet).  
Lumina shows SECURE when `risk.capital_v2_enabled` and capital_segments load — amount stays 0 until thresholds.

## Learnings min 10

`learning.config_snapshot.min_sample = 10`.  
All buckets with n&lt;10 are **thin**, `stake_mult=1.0`, `ev_boost=0`.  
No proposals until sample floor met.

## After sync

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python scripts\sync_to_luminant.py
```

Then LuminaNT **Refresh Data**.
