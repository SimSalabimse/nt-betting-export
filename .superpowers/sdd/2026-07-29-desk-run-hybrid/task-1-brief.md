### Task 1: Collector pure helpers (TDD, no network)

**Files:**
- Create: `nt_bridge/collector.py` (start with pure functions only)
- Create: `tests/test_collector_unit.py`
- Test: `tests/test_collector_unit.py`

**Interfaces:**
- Produces: `frac_to_decimal(up, down) -> float | None`, `selection_odds(sel: dict) -> float | None`, `parse_markets(markets: list) -> list[dict]`, `format_nt_dump(events: list[dict]) -> str` (must emit `Sport:`, `Kick-off:`, `Event:`)

- [ ] **Step 1: Write failing tests** (copy intent from nt-desk tests)

```python
# tests/test_collector_unit.py
from nt_bridge.collector import frac_to_decimal, selection_odds, parse_markets, format_nt_dump

def test_frac_to_decimal():
    assert frac_to_decimal(1, 1) == 2.0
    assert frac_to_decimal(4, 5) == 1.8

def test_selection_odds_fields():
    assert selection_odds({"priceup": 4, "pricedown": 5}) == 1.8
    assert selection_odds({"currentpriceup": 1, "currentpricedown": 1}) == 2.0

def test_parse_markets():
    mk = parse_markets([{
        "name": "HUB",
        "selections": [
            {"name": "Home", "priceup": 4, "pricedown": 5},
            {"name": "Uavgjort", "priceup": 5, "pricedown": 2},
            {"name": "Away", "priceup": 3, "pricedown": 1},
        ],
    }])
    assert len(mk) == 1 and len(mk[0]["outcomes"]) == 3

def test_format_dump_has_sport_kickoff_event():
    events = [{
        "idfoevent": "1",
        "event": "Home - Away",
        "home": "Home",
        "away": "Away",
        "sport": "Football",
        "kickoff": "2026-07-28T18:00:00+02:00",
        "is_live": False,
        "markets": [{
            "market": "HUB",
            "outcomes": [
                {"outcome": "Home", "odds": 1.8},
                {"outcome": "Uavgjort", "odds": 3.5},
                {"outcome": "Away", "odds": 4.2},
            ],
        }],
    }]
    dump = format_nt_dump(events)
    assert "Sport: Football" in dump
    assert "Event: Home - Away" in dump
    assert "Kick-off:" in dump
    assert "HUB" in dump
```

- [ ] **Step 2: Run tests â€” expect FAIL**

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/test_collector_unit.py -v
```

Expected: import/collection errors.

- [ ] **Step 3: Implement pure helpers in `nt_bridge/collector.py`**

Port from `C:\Users\Sander\Documents\GitHub\nt-desk\ntdesk\collector.py` the functions: `frac_to_decimal`, `selection_odds`, `selection_name`, `market_name`, `parse_markets`, `format_nt_dump`, plus any small helpers they need. **Do not** import `ntdesk.*`. Inline `utc_now` as:

```python
def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
```

Kick-off in dump must be human form `YYYY-MM-DD HH:MM` when parsing ISO kickoff (match existing export dumps).

- [ ] **Step 4: Run tests â€” expect PASS**

```powershell
python -m pytest tests/test_collector_unit.py -v
```

- [ ] **Step 5: Commit**

```powershell
git add nt_bridge/collector.py tests/test_collector_unit.py
git commit -m "feat(collector): pure NT dump helpers ported from nt-desk"
```

---

