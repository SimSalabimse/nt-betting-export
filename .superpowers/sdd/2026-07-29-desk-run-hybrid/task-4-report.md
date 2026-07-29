# Task 4 Report: CLI `assert-can-bet`

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `nt_bridge/commands/assert_can_bet.py` | Created |
| `nt_bridge/cli.py` | Registered `assert-can-bet` + alias `assert_can_bet` |
| `tests/test_assert_can_bet.py` | Created |

## Behavior

- `python run_nt.py assert-can-bet` (alias: `assert_can_bet`)
- Reads monkeypatchable `RISK_PATH` → default `ROOT/data/state/risk.json`
- Prints one line: `can_bet=… remaining_risk_nok=… daily_risk_cap_nok=…`
- Exit **0** only when `can_bet is True`
- Exit **1** when false, missing file, or invalid JSON

## Tests

```text
python -m pytest tests/test_assert_can_bet.py -v
# 3 passed
# - test_assert_can_bet_exit_codes
# - test_assert_can_bet_missing_risk_exit_1
# - test_assert_can_bet_cli_alias_known
```

## Commit

```text
feat(cli): assert-can-bet exit 0/1 for desk-run halt
```

Owned files only (no ledger/odds dirt).

## Notes

- `RISK_PATH` is module-level so tests can `monkeypatch.setattr(acb, "RISK_PATH", …)`.
- Strict truth: only JSON `true` yields exit 0 (not truthy strings).
