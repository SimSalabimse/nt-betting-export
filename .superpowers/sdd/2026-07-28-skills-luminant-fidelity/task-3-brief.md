### Task 3: Settle → learning always (B3 docs + optional script note)

**Files:**
- Modify: `nt-betting-tracker/playbook.md` (if not already complete from Task 1)
- Modify: `AGENTS.md`
- Modify: `nt-betting-tracker/scripts/settle_from_results.py` — print post-settle reminder banner (no auto-LLM; agent still runs skill)
- Modify: `docs/LUMINANT_LIMITATIONS.md` — one line under settle: learning always same turn in skills desk

**Interfaces:**
- Produces: stdout footer after successful settle when not dry-run:

```
POST_SETTLE_LEARNING_REQUIRED: run post-settlement-learning-reviewer now (same turn)
```

- [ ] **Step 1: Add footer to settle_from_results.py main()**

After `print(f"Done. settled={ok}...")` and when `ok > 0 and not args.dry_run`:

```python
print(
    "POST_SETTLE_LEARNING_REQUIRED: "
    "run post-settlement-learning-reviewer (+ nt-learning-reviewer if edges change) "
    "in this same operator turn before new odds Stage 1."
)
```

- [ ] **Step 2: Manual dry-run smoke**

```powershell
python nt-betting-tracker/scripts/settle_from_results.py --dry-run
# should NOT print POST_SETTLE_LEARNING_REQUIRED if no settles / dry-run
```

- [ ] **Step 3: Commit**

```powershell
git add nt-betting-tracker/scripts/settle_from_results.py AGENTS.md docs/LUMINANT_LIMITATIONS.md
git commit -m "docs+chore: require same-turn post-settlement learning after settle"
```

---

