### Task 4: Odds rebuild on refresh (A1)

**Files:**
- Modify: `nt_bridge/state.py` — `odds_needs_rebuild` / `run_odds_structured` if needed
- Modify: `nt_bridge/commands/refresh.py` — always report rebuild status; ensure K12 runs
- Modify: `scripts/inbox_odds_to_structured.py` — ensure meta lists all files (verify)
- Create: `tests/test_odds_rebuild.py`

**Interfaces:**
- `odds_needs_rebuild() -> bool`: True if newest `current_odds*.txt` mtime > max(structured outputs mtime) or structured missing
- `run_odds_structured(quiet=True) -> None`

- [ ] **Step 1: Write failing test with tmp paths**

```python
# tests/test_odds_rebuild.py
import time
from pathlib import Path
import nt_bridge.state as state

def test_odds_needs_rebuild_when_raw_newer(tmp_path, monkeypatch):
    root = tmp_path
    odds_dir = root / "nt-betting-tracker" / "inbox" / "odds"
    odds_dir.mkdir(parents=True)
    data_odds = root / "data" / "odds"
    data_odds.mkdir(parents=True)
    structured = data_odds / "latest.json"
    structured.write_text("{}", encoding="utf-8")
    time.sleep(0.05)
    raw = odds_dir / "current_odds_test.txt"
    raw.write_text("HUB\nA\n2.0\nUavgjort\n3.0\nB\n4.0\n", encoding="utf-8")

    monkeypatch.setattr(state, "ROOT", root)
    monkeypatch.setattr(state, "DATA", root / "data")
    # if resolve_odds_dir uses ROOT candidates, ensure it finds odds_dir
    assert state.odds_needs_rebuild() is True
```

Adapt monkeypatch targets to actual `state.py` constants (`ROOT`, `DATA`, candidate dirs).

- [ ] **Step 2: Run test — FAIL if rebuild logic wrong**

```powershell
python -m pytest tests/test_odds_rebuild.py -v
```

- [ ] **Step 3: Fix odds_needs_rebuild if needed**

Ensure comparison uses max mtime of raw `current_odds*.txt` vs structured outputs listed in `state.py` today (`data/odds/latest.json`, `artifacts/odds_structured.json`).

- [ ] **Step 4: Confirm refresh.py calls rebuild when needed**

`refresh.run` already calls `odds_needs_rebuild` / `run_odds_structured` — verify; if not, wire it.

- [ ] **Step 5: Run full pytest subset**

```powershell
python -m pytest tests/test_odds_rebuild.py tests/test_bridge_cli.py -q
```

- [ ] **Step 6: Commit**

```powershell
git add nt_bridge/state.py nt_bridge/commands/refresh.py scripts/inbox_odds_to_structured.py tests/test_odds_rebuild.py
git commit -m "feat(odds): rebuild structured odds when raw inbox dumps are newer"
```

---

