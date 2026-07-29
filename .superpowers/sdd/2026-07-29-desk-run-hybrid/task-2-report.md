# Task 2 Report: Explicit window filter + collect_all write paths

**Status:** DONE  
**Commit:** `0a11ef3` — `feat(collector): explicit kickoff window filter and write paths`  
**Date:** 2026-07-29  
**Repo:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Summary

Extended `nt_bridge/collector.py` (Task 1 pure helpers retained) with:

1. Europe/Oslo kickoff window parsing and inclusive filter
2. Offline-safe `write_collect_outputs` under monkeypatchable `ROOT`
3. `collect_all` requiring explicit `window_from` / `window_to` / `live`
4. Full network port from `nt-desk/ntdesk/collector.py` (no `ntdesk` imports)
5. `config.yaml` `collector:` block

## Files committed

| File | Change |
|------|--------|
| `nt_bridge/collector.py` | Window helpers, network port, write paths, `collect_all` |
| `tests/test_collector_unit.py` | Filter / parse window / write_outputs offline tests |
| `config.yaml` | `collector:` block |

## Interfaces added

### Window

- `parse_oslo_hhmm(s: str, day: date | str) -> datetime` — HH:MM on calendar day, `tzinfo=CEST` (+02)
- `parse_oslo_window(window_from, window_to, day=None) -> (start, end)` — accepts `HH:MM` or `YYYY-MM-DD HH:MM` / ISO-ish
- `filter_events_by_kickoff(events, start, end) -> list` — inclusive `[start, end]`; uses `kickoff_dt` or `parse_ts(kickoff)`

### Write

- `write_collect_outputs(events, *, window_from, window_to, live, day=None, stamp=None, audits=None, now=None) -> meta`
  - `ROOT/nt-betting-tracker/inbox/odds/current_odds_{day}_{HHMM}.txt`
  - Mirror to `ROOT/inbox/odds/` if present and distinct
  - `data/odds/latest.json`
  - `artifacts/odds_structured.json`
  - `data/odds/collections/collection_{stamp}.json`
  - `data/odds/latest_meta.json`

### Collect

- `collect_all(cfg, *, window_from, window_to, live, day=None, mode_network=True) -> dict`
  - Requires window; `live` gates live markets
  - Prematch uses explicit `start/end` (not only default horizon)
  - After prematch: always `filter_events_by_kickoff`
  - Live only when `live=True` (not window-filtered — KO typically past)
  - `mode_network=False` skips API (offline write path still works with empty list via `write_collect_outputs`)
  - `collector.enabled: false` → `{ok: False, error: "collector.disabled"}`

### Network (ported, self-contained)

- `RateLimiter`, `call_api`, `sport_label`, `normalize_event`
- `collect_live`, `collect_prematch` (optional `start`/`end`)
- `compute_prematch_window`, `_extract_mgs`, `_events_from_event_group`
- `events_to_serializable`, `_count_sport`, `collector_cfg`

## Config (`config.yaml`)

```yaml
collector:
  enabled: true
  api_url: "https://www-opr1.sport2.norsk-tipping.no/services/content/get"
  rate_limit_seconds: 0.15
  max_workers: 8
  max_prematch_events: 200
  max_live_events: 80
  region: "1355"
  include_live_default: false
```

## Tests

```text
python -m pytest tests/test_collector_unit.py -v
# 9 passed in 0.07s
```

| Test | Intent |
|------|--------|
| `test_frac_to_decimal` | Task 1 regression |
| `test_selection_odds_fields` | Task 1 regression |
| `test_parse_markets` | Task 1 regression |
| `test_format_dump_has_sport_kickoff_event` | Task 1 regression |
| `test_format_nt_dump_empty` | empty dump is empty-ish |
| `test_filter_events_by_kickoff_inclusive` | mid-window keep; outside drop |
| `test_parse_oslo_window_hhmm` | 14:00–23:00 on day |
| `test_filter_inclusive_endpoints` | bounds inclusive |
| `test_write_collect_outputs` | `tmp_path` + `ROOT` monkeypatch; dump name + JSON paths |

**No network** in unit tests.

## Design notes / concerns

1. **Live vs window:** Prematch is window-filtered; live events (when `live=True`) are not re-filtered by kickoff, because in-play KOs are usually before the prematch window. Matches brief: “filter prematch; live only if live=True.”
2. **Timezone:** Uses fixed `CEST = +02:00` like nt-desk source (not full `zoneinfo` Europe/Oslo). Fine for current CEST season; winter CET (+01) would need zoneinfo later.
3. **Structured JSON shape:** Writes serializable collector events (same as nt-desk), not re-parsing via `inbox_odds_to_structured.py`. Dump format still matches inbox convention so converter remains usable offline.
4. **CLI not in this task:** `run_nt.py collect --from --to --live` is a later plan task; `collect_all` is the library entry point.
5. **Network untested live here:** Port is complete enough for real `collect_all(mode_network=True)` but no integration/network test was run (by design).
6. **`include_live_default`:** Config flag documented; `collect_all` still requires explicit `live=` argument (not read as silent default for include).

## Verification commands

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/test_collector_unit.py -v
git log -1 --oneline
# 0a11ef3 feat(collector): explicit kickoff window filter and write paths
```

---

## Fix: structured odds via dump parser SSOT

**Status:** DONE  
**Commit:** `1a2f1d8` — `fix(collector): rebuild structured odds via dump parser SSOT`  
**Files:** `nt_bridge/collector.py`, `tests/test_collector_unit.py` only

### Problem

`write_collect_outputs` wrote collector-serializable events to `data/odds/latest.json` and `artifacts/odds_structured.json`, diverging from the existing board SSOT produced by `scripts/inbox_odds_to_structured.py` (`competition`, `kickoff` human, `kickoff_iso`, `sport_source`, `sport_confidence`, inbox-style `idfoevent`).

### Fix

1. After writing the NT text dump, call `structured_events_from_dump(dump)` which loads `scripts/inbox_odds_to_structured.py` via `importlib` from `_PKG_ROOT` (real repo root, not monkeypatched `ROOT`) and runs `merge_unique(parse_dump(...))`.
2. Board files (`latest.json`, `odds_structured.json`) get **converter-shape** events only.
3. `data/odds/collections/collection_*.json` keeps **rich collector audit** (`events` = serializable collector payload + window/audits).
4. `latest_meta.json` notes `source: dump_parser_ssot`, `n_events` = board count, `n_events_collected` = raw collect count.

### Test updates

`test_write_collect_outputs` now asserts board rows have converter keys (`competition`, `kickoff_iso`, `sport_source`) and audit collection retains collector `idfoevent`.

### Tests

```text
python -m pytest tests/test_collector_unit.py -v
# 9 passed
```
