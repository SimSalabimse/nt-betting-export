### Task 6: Results dirty detector helper

**Files:**
- Create: `nt_bridge/results_dirty.py`
- Create: `tests/test_results_dirty.py`

**Interfaces:**

```python
def results_body_nonempty(path: Path) -> bool:
    """True if any non-comment, non-blank line exists."""

def results_needs_processing(path: Path) -> bool:
    """Alias: body nonempty (archive clears body after --archive)."""
```

- [ ] **Step 1: Tests** with temp results.txt (comments only â†’ false; freeform block â†’ true)

- [ ] **Step 2: Implement + commit**

```powershell
python -m pytest tests/test_results_dirty.py -v
git add nt_bridge/results_dirty.py tests/test_results_dirty.py
git commit -m "feat: detect unprocessed freeform results body"
```

---

