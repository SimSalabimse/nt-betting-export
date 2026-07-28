# LuminaNT CLI shim (classic skills bridge)

Point LuminaNT **Tracker repository** at this repo root. Ops buttons that run
`python run_nt.py …` use the thin **`nt_bridge`** package — not the full engine
`nt/` package (and not `python -m nt`, which is broken on Windows).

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
| `refresh` | `scripts/sync_to_luminant.sync()`; structured odds rebuild **only if** raw mtime &gt; structured (same odds root as converter). **Stdout = pure JSON**; progress on stderr. Also rebuilds evidence from `rounds/*.md` + notes (K18) and calibration |
| `learn` | Rebuild learning via sync; mults stay **1.0** until `min_sample` (10); `--accept`/`--reject` soft no-op. **Stdout = pure JSON** |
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

## Related

- Design: `docs/DESIGN_LUMINANT_FULL_INTEGRATION.md`
- Bridge overview: `docs/LUMINANT_BRIDGE.md`
- Limits: `docs/LUMINANT_LIMITATIONS.md`
