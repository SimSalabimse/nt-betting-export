### Task 9: Settle path â€” append learn tags on settle (optional Notes)

**Files:**
- Modify: `nt-betting-tracker/scripts/safe_bet_log_edit.py` (`settle_bet` optional note already exists)
- Modify: `.grok/skills/post-settlement-learning-reviewer/SKILL.md` (if present under export `.grok/skills`)
- Modify: `.grok/skills/desk-run/SKILL.md` Stage 0c steps

**Behavior:**
- After freeform settle, agent classifies each bet and may re-open notes via settle additional_note or round file only if CSV Notes hard to update post-settle.
- Prefer: round settlement file **must** include `learn=` table; optionally append to Notes with a small helper:

```python
# optional in safe_bet_log_edit or new script
def append_note_token(date, match, selection, token: str) -> None:
    """Append ; token to Notes for matching row (7â†’8 col aware)."""
```

- [ ] **Step 1: Test append_note_token** if implemented  
- [ ] **Step 2: Wire desk-run Stage 0c** to require learn table in chat + round file  
- [ ] **Step 3: Edge gate reminder** in post-settlement skill: call out `may_update_edges`  
- [ ] **Step 4: Commit**

```powershell
git commit -m "feat(learning): desk-run Stage 0 requires learn= classification"
```

---

