# Task 1 Report: Collector pure helpers (TDD, no network)

**Status:** DONE  
**Date:** 2026-07-29  
**Commit:** `fc5e59dc0f3879be2ae8f2e4ca7870eab351aadf` — `feat(collector): pure NT dump helpers ported from nt-desk`

---

## Summary

Phase A pure collector helpers were ported from `nt-desk/ntdesk/collector.py` into `nt_bridge/collector.py` with no network code and no `ntdesk.*` imports. Unit tests were written first (RED via missing module), then implementation (GREEN, 4/4 passed).

---

## Files owned / changed

| File | Action |
|------|--------|
| `nt_bridge/collector.py` | Created — pure helpers only |
| `tests/test_collector_unit.py` | Created — TDD unit tests |

**Not committed:** unrelated dirty ledger/odds/state files (left untouched in working tree).

---

## TDD trail

### Step 1 — Write failing tests

`tests/test_collector_unit.py` with:

- `test_frac_to_decimal` — 1/1 → 2.0, 4/5 → 1.8
- `test_selection_odds_fields` — priceup/pricedown and currentprice* pairs
- `test_parse_markets` — HUB with 3 selections → 1 market, 3 outcomes
- `test_format_dump_has_sport_kickoff_event` — Sport/Event/Kick-off/HUB lines; extra assertion that ISO kickoff becomes `Kick-off: 2026-07-28 18:00`

### Step 2 — RED

```
ModuleNotFoundError: No module named 'nt_bridge.collector'
ERROR tests/test_collector_unit.py (collection)
```

### Step 3 — Implement

Ported pure surface from nt-desk:

| Function | Role |
|----------|------|
| `utc_now()` | Inline ISO-Z stamp (no ntdesk import) |
| `frac_to_decimal(up, down)` | Fractional → decimal (1 + u/d), clamped 1.01–1000 |
| `selection_odds(sel)` | Prefer currentprice*, then price*, then decimal fields |
| `selection_name(sel)` | name / selectionname / hadvalue / shortname |
| `market_name(m)` | name / marketname / typename |
| `parse_markets(markets)` | selections/foselections → `{market, outcomes[]}` |
| `parse_ts(ts)` | ISO (+ optional +HHMM) → CEST datetime (helper for dump) |
| `format_nt_dump(events)` | HUB/Vinner opener + Sport/Event/Kick-off (+ LIVE, idfoevent, Competition) |

**Constraints honored:**

- No `ntdesk.*` imports
- No network / API / RateLimiter / collect_* code
- Kick-off human form `YYYY-MM-DD HH:MM` via `parse_ts` + `strftime`, with string fallback `T` → space `[:16]`
- Dump emits `Sport:`, `Kick-off:`, `Event:` matching existing NT inbox dumps

### Step 4 — GREEN

```
tests/test_collector_unit.py::test_frac_to_decimal PASSED
tests/test_collector_unit.py::test_selection_odds_fields PASSED
tests/test_collector_unit.py::test_parse_markets PASSED
tests/test_collector_unit.py::test_format_dump_has_sport_kickoff_event PASSED
4 passed in 0.02s
```

### Step 5 — Commit

```
git add nt_bridge/collector.py tests/test_collector_unit.py
git commit -m "feat(collector): pure NT dump helpers ported from nt-desk"
# fc5e59dc0f3879be2ae8f2e4ca7870eab351aadf
# 2 files changed, 267 insertions(+)
```

---

## Self-review

| Check | Result |
|-------|--------|
| Interfaces from brief present | Yes: `frac_to_decimal`, `selection_odds`, `parse_markets`, `format_nt_dump` (+ helpers) |
| No ntdesk import | Yes |
| No network | Yes — no urllib, no call_api, no collect_* |
| Only task files committed | Yes — 2 files only |
| Kick-off human form | Yes — `2026-07-28 18:00` from ISO `+02:00` |
| Sport / Kick-off / Event lines | Yes |
| TDD RED → GREEN | Yes |
| Logic parity with nt-desk pure helpers | Yes for listed functions; network/normalize_event intentionally out of scope |

**Notes / non-blockers:**

- `parse_ts` and `CEST` included as pure helpers required by `format_nt_dump` (same as source).
- `normalize_event`, `sport_label`, `CODE_MAP`, live/prematch collectors deferred to later tasks (network + config).
- Brief test block did not require the `Kick-off: 2026-07-28 18:00` exact string; added as extra assertion per kick-off constraint.

---

## Test summary

**4 passed, 0 failed** (`python -m pytest tests/test_collector_unit.py -v`)
