### Task 2: Explicit window filter + collect_all write paths

**Files:**
- Modify: `nt_bridge/collector.py`
- Modify: `tests/test_collector_unit.py`
- Modify: `config.yaml` (add `collector:` block)

**Interfaces:**
- Produces: `parse_oslo_hhmm(s: str, day: date) -> datetime`, `filter_events_by_kickoff(events, start: datetime, end: datetime) -> list`, `collect_all(cfg, *, window_from: str, window_to: str, live: bool, day: str | None = None, mode_network: bool = True) -> dict`
- Consumes: pure helpers from Task 1
- Paths (export): dump â†’ `ROOT/nt-betting-tracker/inbox/odds/current_odds_{day}_{HHMM}.txt` and `ROOT/inbox/odds/` if junction; structured â†’ `data/odds/latest.json`, `artifacts/odds_structured.json`, audit â†’ `data/odds/collections/collection_{stamp}.json`

- [ ] **Step 1: Failing tests for window filter (no network)**

```python
from datetime import datetime, timezone, timedelta
from nt_bridge.collector import filter_events_by_kickoff, parse_oslo_window

CEST = timezone(timedelta(hours=2))

def test_filter_events_by_kickoff_inclusive():
    events = [
        {"event": "A - B", "kickoff": "2026-07-29T13:00:00+02:00", "markets": []},
        {"event": "C - D", "kickoff": "2026-07-29T20:00:00+02:00", "markets": []},
        {"event": "E - F", "kickoff": "2026-07-29T23:30:00+02:00", "markets": []},
    ]
    start = datetime(2026, 7, 29, 14, 0, tzinfo=CEST)
    end = datetime(2026, 7, 29, 23, 0, tzinfo=CEST)
    out = filter_events_by_kickoff(events, start, end)
    names = [e["event"] for e in out]
    assert "C - D" in names
    assert "A - B" not in names
    assert "E - F" not in names

def test_parse_oslo_window_hhmm():
    start, end = parse_oslo_window("14:00", "23:00", day="2026-07-29")
    assert start.hour == 14 and end.hour == 23
```

- [ ] **Step 2: Run â€” expect FAIL**

```powershell
python -m pytest tests/test_collector_unit.py::test_filter_events_by_kickoff_inclusive tests/test_collector_unit.py::test_parse_oslo_window_hhmm -v
```

- [ ] **Step 3: Implement window helpers + `collect_all` skeleton**

1. Port network pieces from nt-desk: `RateLimiter`, `call_api`, `normalize_event`, `collect_live`, `collect_prematch` (adapt prematch to use **explicit** `start/end` instead of only `compute_prematch_window` default horizon).  
2. After collecting events, always `filter_events_by_kickoff` for prematch; live events included only if `live=True`.  
3. `collect_all` signature:

```python
def collect_all(
    cfg: dict[str, Any],
    *,
    window_from: str,
    window_to: str,
    live: bool,
    day: str | None = None,
) -> dict[str, Any]:
    """
    Required window_from/window_to (HH:MM or YYYY-MM-DD HH:MM) Europe/Oslo.
    live: include live markets.
    Returns meta dict with ok, n_events, dump_path, error?.
    """
```

4. Write dump to export inbox odds path with name `current_odds_{YYYY-MM-DD}_{HHMM}.txt`.  
5. Also write structured JSON via existing layout (or call `scripts/inbox_odds_to_structured.py` after dump). Prefer: write dump then invoke structured rebuild function.

6. Add to `config.yaml`:

```yaml
collector:
  enabled: true
  api_url: "https://www-opr1.sport2.norsk-tipping.no/services/content/get"
  rate_limit_seconds: 0.15
  max_workers: 8
  max_prematch_events: 200
  max_live_events: 80
  region: "1355"
  include_live_default: false  # CLI/skill still must pass live explicitly
```

- [ ] **Step 4: Offline test for empty write**

Add test that `format_nt_dump([])` is empty-ish and a pure function `write_collect_outputs(events, root, stamp)` writes files under `tmp_path` (monkeypatch ROOT). No network.

```python
def test_write_collect_outputs(tmp_path, monkeypatch):
    from nt_bridge import collector as col
    monkeypatch.setattr(col, "ROOT", tmp_path)
    (tmp_path / "nt-betting-tracker" / "inbox" / "odds").mkdir(parents=True)
    (tmp_path / "data" / "odds").mkdir(parents=True)
    (tmp_path / "artifacts").mkdir(parents=True)
    meta = col.write_collect_outputs(
        [{
            "idfoevent": "1", "event": "H - A", "sport": "Football",
            "kickoff": "2026-07-29T18:00:00+02:00", "is_live": False,
            "markets": [{"market": "HUB", "outcomes": [{"outcome": "H", "odds": 1.9}]}],
        }],
        window_from="14:00",
        window_to="23:00",
        live=False,
    )
    assert meta["ok"] is True
    assert meta["n_events"] == 1
    assert Path(meta["dump_path"]).is_file()
```

- [ ] **Step 5: Run unit tests PASS**

```powershell
python -m pytest tests/test_collector_unit.py -v
```

- [ ] **Step 6: Commit**

```powershell
git add nt_bridge/collector.py tests/test_collector_unit.py config.yaml
git commit -m "feat(collector): explicit kickoff window filter and write paths"
```

---

