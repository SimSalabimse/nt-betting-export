# Task 6 Report: Results dirty detector helper

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `nt_bridge/results_dirty.py` | Created |
| `tests/test_results_dirty.py` | Created |

## Interfaces

```python
def results_body_nonempty(path: Path) -> bool:
    """True if any non-comment, non-blank line exists."""

def results_needs_processing(path: Path) -> bool:
    """Alias: body nonempty (archive clears body after --archive)."""
```

### Behavior

- Blank lines and `#` comment lines are ignored
- Any other stripped non-empty line → dirty / needs processing
- Missing file / read error → `False` (clean)
- `results_needs_processing` is a thin alias of `results_body_nonempty`

## Tests

```text
python -m pytest tests/test_results_dirty.py -v
# 5 passed
# - test_comments_only_is_clean
# - test_freeform_block_is_dirty
# - test_pipe_line_is_dirty
# - test_missing_file_is_clean
# - test_alias_matches_body
```

## Commit

```text
d5edcf8 feat: detect unprocessed freeform results body
```

Owned files only (`nt_bridge/results_dirty.py`, `tests/test_results_dirty.py`).
