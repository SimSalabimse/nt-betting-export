# LuminaNT bridge

Point LuminaNT **Tracker repository** at:

`C:\Users\Sander\Documents\GitHub\nt-betting-export`

Requirements met: `config.yaml` + `data/bets.csv` + `data/state/*` + `run_nt.py`.

After classic log edits, run `python scripts/sync_to_luminant.py` (automatic from safe_bet_log_edit.py) or `python run_nt.py refresh`.

## Ops CLI

Lumina Ops buttons invoke the bridge entry (not full-engine `python -m nt`):

```powershell
python run_nt.py status
python run_nt.py validate
python run_nt.py refresh
python run_nt.py place-ack --ids <bet_id>
python run_nt.py settle --draft
# …
```

See **`docs/LUMINANT_CLI_SHIM.md`** for the full command matrix and
**`docs/LUMINANT_LIMITATIONS.md`** for the **bridge fidelity matrix** (what works fully,
bridge semantics, soft stubs, soft-refuse).

**Recommendation brain:** Grok skills only. Ops Recommend is guidance (`NO_ENGINE_RECOMMEND`);
it does not invent picks or append Pending rows.

Classic SSOT: `nt-betting-tracker/bet_log.csv`. Lumina `data/` is a projection.
