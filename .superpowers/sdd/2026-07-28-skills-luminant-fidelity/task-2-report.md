# Task 2 report — Parse sources/NO_WEB into evidence (B2)

## STATUS

**DONE**

## COMMIT

- **SHA:** `ae10ed6225aad023110dfe573d072fb89e637ee7`
- **Message:** `feat(evidence): parse sources= and NO_WEB from notes into evidence packs`
- **Branch:** `feature/skills-luminant-fidelity`
- **Files:**
  - `nt_bridge/evidence_from_rounds.py`
  - `tests/test_evidence_sources.py` (new)

## SUMMARY

### `parse_notes_meta`

Extended return dict with:

| Key | Type | Behavior |
|-----|------|----------|
| `sources` | `list[str]` | Always present; `[]` when absent. Parsed from `sources=...` up to `;`, pipe-split, only tokens starting with `http`. |
| `no_web` | `str \| None` | Parsed from `NO_WEB=<reason>` (`[A-Za-z0-9_\-]+`). |

Existing `p_model` / `ev` / `grade` unchanged.

### `build_evidence_payload`

1. Build round / summary sources as before.
2. If `note_meta["sources"]` non-empty → **prepend** each as `{url, takeaway: "Stage 2 web source"}` (order preserved via reverse-insert).
3. **Elif** `note_meta["no_web"]` → prepend `{url: "NO_WEB", takeaway: "Web research not available: <reason>"}`.
4. If still empty → existing `classic_skills_bridge` stub (sources never empty).
5. `bet_notes` appendix only when notes have `p_model=` **and** no web `sources=` (avoids noisy duplicate when Stage 2 URLs already lead).
6. Set `payload["label"] = match`.

Preference rule: **`sources=` wins over `NO_WEB`** when both appear in notes (elif branch).

### Tests

```
tests/test_evidence_sources.py — 4 passed
tests/test_pr6_capital_evidence.py — 10 passed (no regressions)
```

## CONCERNS

1. **URLs only if `http*`:** Non-http pseudo-sources in `sources=` are dropped by design (brief). Relative paths / `file:` not accepted.
2. **`NO_WEB` reason charset:** Only `[A-Za-z0-9_\-]` — multi-word reasons like `user skip` would not fully match; known tokens (`timeout`, `no_results`, `offline`, `user_skip`) are fine.
3. **`sync_to_luminant` / evidence_links `label`:** Not touched this task (brief allows defer to Task 4). Payload now has `label`; links jsonl may still omit it until that work.
4. **Runtime evidence not rewritten by this commit** — live `evidence/*.json` updates only on next `refresh` / sync write path. No data/ or bet_log staged.
5. **Insert order:** Brief loop would reverse multi-URL lists; implementation uses reverse-iterate + `insert(0)` so listed URL order is preserved (first URL first in payload).
