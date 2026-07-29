# Task final fix report — empty collect board wipe

**Date:** 2026-07-29  
**Commit:** `4061b90` — `fix(collector): do not wipe odds board on empty collect`  
**Scope:** `nt_bridge/collector.py`, `tests/test_collector_unit.py` only

---

## Finding

Empty collect (`n_events==0` / empty events after filter) still called `write_collect_outputs`, which wrote empty converter JSON to:

- `data/odds/latest.json`
- `artifacts/odds_structured.json`

That wiped a previously good structured odds board.

---

## Fix

In `write_collect_outputs`:

- When `len(events) == 0`:
  - **Do not** write `latest.json` or `odds_structured.json`
  - Still write dump, `collections/collection_*.json`, and `latest_meta.json`
  - Return `ok=False`, `n_events=0`, `error=empty_collect`, `board_overwritten=False`, note that board was preserved
- When events non-empty: unchanged board write path; `board_overwritten=True`

CLI already exits 1 on `not ok or n_events == 0` (`nt_bridge/commands/collect.py`).

**Optional (done):** `parse_oslo_window` / `parse_oslo_hhmm` use `ZoneInfo("Europe/Oslo")` when available, else fixed `CEST` (+02) fallback via `OSLO_TZ`.

---

## Tests

```text
pytest tests/test_collector_unit.py tests/test_collect_cli.py -v
→ 14 passed
```

New: `test_write_collect_outputs_empty_preserves_board` — seeds prior board, empty `write_collect_outputs`, asserts file bytes unchanged and meta flags.

---

## Status

**Done.** Empty collect no longer wipes structured odds board; meta/audit still recorded; CLI exit 1 retained.
