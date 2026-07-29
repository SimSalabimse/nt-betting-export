# Task 5 Report: Learning tags module (taxonomy D)

**Status:** complete  
**Date:** 2026-07-29  
**Work root:** `C:\Users\Sander\Documents\GitHub\nt-betting-export`

## Deliverables

| Path | Action |
|------|--------|
| `nt_bridge/learning_tags.py` | Created |
| `tests/test_learning_tags.py` | Created |

## Interfaces

```python
LEARN_VALUES = frozenset({"process_miss", "unforeseeable", "mixed", "monitor"})

def parse_learn_token(notes: str) -> str | None
def may_update_edges(learn: str | None) -> bool  # True only process_miss | mixed
def format_learn_note(learn: str, result_sources: list[str] | None = None) -> str
```

### Behavior

- `parse_learn_token` — regex `learn=` from notes; lowercased; only values in `LEARN_VALUES`; else `None`
- `may_update_edges` — `True` only for `process_miss` or `mixed` (edge proposals to `sport_edges_and_filters.md`)
- `format_learn_note` — `learn=…; result_sources=url|url` when URLs given; else `learn=…; NO_WEB_RESULT=no_results`

## Tests

```text
python -m pytest tests/test_learning_tags.py -v
# 4 passed
# - test_learn_values_taxonomy
# - test_parse_learn
# - test_edge_gate
# - test_format_learn_note
```

## Commit

```text
9330072 feat(learning): process_miss edge gate and learn= tokens
```

Owned files only (`nt_bridge/learning_tags.py`, `tests/test_learning_tags.py`).
