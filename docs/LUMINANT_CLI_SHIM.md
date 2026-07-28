# LuminaNT CLI shim (classic skills bridge)

Point LuminaNT **Tracker repository** at this repo root. Ops buttons that run
`python run_nt.py …` use the thin **`nt_bridge`** package — not the full engine
`nt/` package (and not `python -m nt`, which is broken on Windows).

Fidelity matrix (what each Ops surface means in bridge mode):
**`docs/LUMINANT_LIMITATIONS.md`**.

## Entry

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python run_nt.py status
python run_nt.py validate
python run_nt.py refresh
python run_nt.py learn
python run_nt.py capital status
python run_nt.py calibrate rebuild
```

Optional: `python -m nt_bridge status` (same router).

## Commands

| Command | Behavior |
|---------|----------|
| `status` | Read `data/state/{bankroll,phase,risk}.json` — equity / pending / phase / daily cap + short status blurb |
| `validate` | Classic 7-col + luminant integrity; dual-ledger counts; open-risk math vs `bankroll.json`; exit **1** on hard fail |
| `refresh` | `scripts/sync_to_luminant.sync()`; structured odds rebuild **only if** raw `current_odds*.txt` mtime &gt; structured (`data/odds/latest.json`, `artifacts/odds_structured.json`). **Stdout = pure JSON**; progress on stderr. Also: evidence (match/label + `sources=`/`NO_WEB=`), coverage_health + deep_queue (`classic_skills` shortlist), learning (min_sample=10 lock), live BANKROLL_PLAN / phase equity progress, calibration |
| `learn` | Rebuild learning via sync; mults stay **1.0** until `min_sample` (10); `--accept`/`--reject` soft no-op. **Stdout = pure JSON** |
| `place-ack --ids …` | Classic `Pending` → `ConfirmedPlaced` (still open risk); dual-ledger sync. Alias: `place_ack` |
| `abandon --ids …` | Open (`Pending`\|`ConfirmedPlaced`) → `Abandoned`, `P_L_NOK=0`; dual-ledger sync |
| `settle --draft` | Pure JSON draft of open bets (Pending + ConfirmedPlaced); `--no-fetch` accepted (no auto-fetchers) |
| `settle --items-json PATH` | SettleDesk primary apply; dual ledger |
| `settle --results PATH` | Classic results.txt path; missing YAML falls back to `inbox/results.txt` |
| `research board` | Soft stub (D14): odds exist + optional structured rebuild + `board_sticky.json` mtime |
| `research ready` | Soft stub: odds present + remaining risk ≥ min stake → READY / NOT_READY |
| `recommend` | **Guidance only** — first lines `NO_ENGINE_RECOMMEND` / `BRIDGE_GUIDANCE`; **zero ledger mutations** (dry-run and live). Skills remain sole pick brain |
| `capital status` / `segments` | Variant A **display** secure skim + freeze snapshot (JSON) |
| `capital unfreeze …` | **Soft-refuse (K15):** exit **1**, first line `BRIDGE_UNSUPPORTED capital unfreeze`, **no** freeze mutation |
| `calibrate rebuild` / `report` | Rebuild/report `calibration.jsonl` from settled notes `p_model` |
| `control-signals list` | Exit 0 + JSON (usually empty) |
| `control-signals emit` / `revoke` | **Soft-refuse (K15):** exit **1**, first line `BRIDGE_UNSUPPORTED control-signals emit` (or revoke); **no** append |

Root help: `python run_nt.py --help` (exit 0).

## Unknown / soft-refuse

Any command not implemented prints a first line:

```text
BRIDGE_UNSUPPORTED <cmd>
```

and exits **1** (no traceback). Soft-refuse mutations use the same exit **1** convention (never exit 0) so Lumina does not toast false success.

## What this is not

- **Recommend is skills-driven** — Grok Stage 0–2 / `nt-betting-workflow`. Do not treat Ops Recommend as engine pick generation (engine recommend is not implemented here).
- Classic SSOT remains `nt-betting-tracker/bet_log.csv`. Luminant files under `data/` are projections rebuilt by sync/refresh.
- Capital unfreeze / control-signals emit are **not** engine apply — display + soft-refuse only.
- Board / Ready are **soft stubs**, not the engine research shortlist pipeline.

## Dual-ledger recovery

1. Fix classic `nt-betting-tracker/bet_log.csv` (SSOT)
2. `python run_nt.py validate`
3. `python run_nt.py refresh`
4. Lumina **Refresh Data**

Do not hand-edit `data/bets.csv` as primary.

## Related

- Design: `docs/DESIGN_LUMINANT_FULL_INTEGRATION.md`
- Bridge overview: `docs/LUMINANT_BRIDGE.md`
- Limits (fidelity matrix SSOT): `docs/LUMINANT_LIMITATIONS.md`
