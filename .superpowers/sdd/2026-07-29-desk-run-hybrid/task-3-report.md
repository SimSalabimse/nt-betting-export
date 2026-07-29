# Task 3 Report: CLI `collect` + required args

**Status:** DONE  
**Commit:** `94de34c` — `feat(cli): run_nt.py collect with required from/to/live`  
**Date:** 2026-07-29  
**Repo:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Summary

Wired `python run_nt.py collect` with **always-required** `--from`, `--to`, `--live yes|no` (optional `--date`), loading `ROOT/config.yaml` and calling `collector.collect_all`. Documented export paths and ToS notes in `docs/COLLECTOR.md`.

## Files committed

| File | Change |
|------|--------|
| `nt_bridge/commands/collect.py` | **Create** — argparse, config load, collect_all, exit codes, summary print |
| `nt_bridge/cli.py` | **Modify** — `KNOWN_COMMANDS`, subparser, dispatch, help string |
| `tests/test_collect_cli.py` | **Create** — missing-args subprocess + mocked exit 0/1 |
| `docs/COLLECTOR.md` | **Create** — export paths, required window, ops, residual risk |

## CLI

```powershell
python run_nt.py collect --from 14:00 --to 23:00 --live yes|no [--date YYYY-MM-DD]
```

### Exit codes

| Code | Condition |
|------|-----------|
| 0 | `ok` and `n_events > 0` |
| 1 | `ok=false` or `n_events==0` or collect exception |
| 2 | Missing/invalid required args (argparse) |

Stdout: `ok=`, `n_events=`, `dump_path=` (+ optional `odds_latest`, `collection_path`, `by_sport`).

### Config

`load_config()` → `yaml.safe_load(ROOT / "config.yaml")`; passes full dict to `collect_all` (uses `collector:` block from Task 2).

## Registration (`cli.py`)

- `"collect"` in `KNOWN_COMMANDS`
- Subparser with required `--from` / `--to` / `--live` and optional `--date`
- Dispatch: `collect_run(raw[1:])` so validation lives once in the command module
- Unsupported-help blurb mentions `collect --from --to --live`

## Docs (`docs/COLLECTOR.md`)

Adapted from nt-desk COLLECTOR.md:

- **Required window E** (no silent defaults)
- Export write paths: classic dump, junction mirror, `data/odds/*`, `artifacts/odds_structured.json`
- Rate limits / `config.yaml` keys
- Personal-use ToS residual risk
- Fallback: manual paste still valid

## Tests

```text
python -m pytest tests/test_collect_cli.py tests/test_collector_unit.py -v
# 13 passed in 0.21s
```

| Test | Intent |
|------|--------|
| `test_collect_requires_args` | bare `collect` → nonzero; stderr/stdout mentions from/required |
| `test_collect_missing_live_exit_nonzero` | missing `--live` fails |
| `test_collect_run_empty_events_exit_1` | mocked `n_events=0` → exit 1 |
| `test_collect_run_success_exit_0` | mocked success prints dump/n_events → exit 0 |
| collector unit (9) | regression Task 1–2 |

Smoke: `python run_nt.py collect` → exit 2 with argparse required-args error.

## Notes

- Accidental live network collect during an early mock-path mistake left **untracked/dirty** odds/meta under `data/odds/`, `inbox/odds/`, etc. **Not committed** (task owns only the four files above).
- `collect_all` remains network-on by default; CLI tests that would call the network are mocked at `nt_bridge.commands.collect.collect_all`.
