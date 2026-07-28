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
| Ops Board / Ready | **Soft stub** — odds exist + D14 mtime sticky file; not engine shortlist | Full shortlist pipeline |
| Ops **Recommend** | **Guidance only** — exit 0, `NO_ENGINE_RECOMMEND`, **zero ledger mutations**; skills remain the pick brain | Engine sizes / may append Pending |
| Place-ack / Abandon | **No** — needs full engine or later bridge PRs | Yes |
| Secure Variant A **skim** | Display only (`secure_nok=0` until thresholds + engine) | Live capital_v2 |
| Calibration bins | Only bets with p_model in notes + settled | Full |

## Recommend = guidance (skills brain)

Ops **Recommend** on this root does **not** generate picks and does **not** append
`Pending` rows (K11). First stdout line is `NO_ENGINE_RECOMMEND` / `BRIDGE_GUIDANCE`.

| Mode | Exit | Ledger |
|------|------|--------|
| `--dry-run` | 0 | unchanged |
| live (no dry-run) | 0 | unchanged |

Workflow: Grok skills (`nt-betting-workflow` Stage 0–2) → `safe_bet_log_edit` append →
`python run_nt.py refresh` → place on NT manually.

Stock Lumina confirm text may still say recommend “will append Pending rows” — that
copy is **over-scary but harmless** in bridge mode (no mutation). Skills remain SSOT
for pick generation.

## Board / Ready soft stubs (D14)

- **Board:** checks odds file exists, optional structured rebuild, writes
  `data/state/board_sticky.json` (odds path + mtime ms). Prints `BOARD_OK path=…`.
- **Ready:** odds present + remaining risk ≥ min stake → `READY`, else `NOT_READY`
  with reasons. Exit 0 when odds exist (sticky-usable even if risk-blocked).

Not the engine research shortlist / evidence scaffold pipeline.

## Place-ack button

Ops **Place-ack** runs the Python engine (`place-ack`).  
This export has **no `nt/` package**, so the button will fail or no-op until a later
bridge PR.

Workflow here: place on Norsk Tipping manually → keep ledger **Pending** or settle via `results.txt`.  
To use Place-ack, connect LuminaNT to the full engine repo.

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
