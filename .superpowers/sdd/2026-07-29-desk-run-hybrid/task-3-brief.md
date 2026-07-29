### Task 3: CLI `collect` + required args

**Files:**
- Create: `nt_bridge/commands/collect.py`
- Modify: `nt_bridge/cli.py` (add to KNOWN_COMMANDS, subparser)
- Create: `tests/test_collect_cli.py`
- Create: `docs/COLLECTOR.md`

**Interfaces:**
- CLI: `python run_nt.py collect --from 14:00 --to 23:00 --live yes|no [--date YYYY-MM-DD]`
- Exit 2 if missing required args; exit 1 if collect ok=False or n_events==0; exit 0 on success
- Prints dump path and n_events

- [ ] **Step 1: Failing CLI test**

```python
# tests/test_collect_cli.py
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_collect_requires_args():
    r = subprocess.run(
        [sys.executable, "run_nt.py", "collect"],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert r.returncode != 0
    assert "from" in (r.stderr + r.stdout).lower() or "required" in (r.stderr + r.stdout).lower()
```

- [ ] **Step 2: Run â€” FAIL**

```powershell
python -m pytest tests/test_collect_cli.py::test_collect_requires_args -v
```

- [ ] **Step 3: Implement command**

```python
# nt_bridge/commands/collect.py
def run(argv: list[str] | None = None) -> int:
    # argparse: --from, --to, --live {yes,no}, --date optional
    # load config.yaml
    # meta = collector.collect_all(...)
    # if not meta.get("ok") or meta.get("n_events", 0) == 0: return 1
    # print summary; return 0
```

Register in `cli.py`: add `"collect"` to `KNOWN_COMMANDS` and wire subparser + dispatch like `settle`.

- [ ] **Step 4: Write `docs/COLLECTOR.md`** from nt-desk COLLECTOR.md adapted to export paths + required window/live.

- [ ] **Step 5: Tests PASS + commit**

```powershell
python -m pytest tests/test_collect_cli.py tests/test_collector_unit.py -v
git add nt_bridge/commands/collect.py nt_bridge/cli.py tests/test_collect_cli.py docs/COLLECTOR.md
git commit -m "feat(cli): run_nt.py collect with required from/to/live"
```

---

