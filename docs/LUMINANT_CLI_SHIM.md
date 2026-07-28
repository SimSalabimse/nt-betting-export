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
```

Optional: `python -m nt_bridge status` (same router).

## PR1 commands

| Command | Behavior |
|---------|----------|
| `status` | Read `data/state/{bankroll,phase,risk}.json` — equity / pending / phase / daily cap |
| `validate` | Classic 7-col log + luminant `data/bets.csv` integrity; dual-ledger counts; exit **1** on hard fail |
| `refresh` | `scripts/sync_to_luminant.sync()`; structured odds rebuild **only if** raw `current_odds*.txt` mtime &gt; structured output |
| `learn` | Rebuild learning via sync; mults stay **1.0** until `min_sample` (10); `--accept`/`--reject` soft no-op |

## Unknown / future commands

Any command not implemented in the current PR prints a first line:

```text
BRIDGE_UNSUPPORTED <cmd>
```

and exits **1** (no traceback). Later PRs add place-ack, settle, recommend guidance, etc.

## What this is not

- **Recommend is skills-driven** — Grok Stage 0–2 / `nt-betting-workflow`. Do not treat Ops Recommend as engine pick generation (engine recommend is not implemented here).
- Classic SSOT remains `nt-betting-tracker/bet_log.csv`. Luminant files under `data/` are projections rebuilt by sync/refresh.

## Related

- Design: `docs/DESIGN_LUMINANT_FULL_INTEGRATION.md`
- Bridge overview: `docs/LUMINANT_BRIDGE.md`
- Limits: `docs/LUMINANT_LIMITATIONS.md`
