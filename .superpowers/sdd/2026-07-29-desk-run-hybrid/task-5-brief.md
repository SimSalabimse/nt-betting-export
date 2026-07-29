### Task 5: Learning tags module (taxonomy D)

**Files:**
- Create: `nt_bridge/learning_tags.py`
- Create: `tests/test_learning_tags.py`

**Interfaces:**

```python
LEARN_VALUES = frozenset({"process_miss", "unforeseeable", "mixed", "monitor"})

def parse_learn_token(notes: str) -> str | None:
    """Return learn value from notes or None."""

def may_update_edges(learn: str | None) -> bool:
    """True only for process_miss or mixed."""

def format_learn_note(learn: str, result_sources: list[str] | None = None) -> str:
    """learn=â€¦; result_sources=url|url  or NO_WEB_RESULT=â€¦"""
```

- [ ] **Step 1: Tests**

```python
from nt_bridge.learning_tags import parse_learn_token, may_update_edges, format_learn_note

def test_parse_learn():
    assert parse_learn_token("p_model=0.5; learn=process_miss;") == "process_miss"
    assert parse_learn_token("learn=unforeseeable") == "unforeseeable"

def test_edge_gate():
    assert may_update_edges("process_miss") is True
    assert may_update_edges("mixed") is True
    assert may_update_edges("unforeseeable") is False
    assert may_update_edges("monitor") is False
    assert may_update_edges(None) is False

def test_format_learn_note():
    s = format_learn_note("process_miss", ["https://example.com/a"])
    assert "learn=process_miss" in s
    assert "https://example.com/a" in s
```

- [ ] **Step 2: Implement + PASS + commit**

```powershell
python -m pytest tests/test_learning_tags.py -v
git add nt_bridge/learning_tags.py tests/test_learning_tags.py
git commit -m "feat(learning): process_miss edge gate and learn= tokens"
```

---

