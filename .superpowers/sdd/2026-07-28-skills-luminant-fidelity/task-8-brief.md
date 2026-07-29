### Task 8: Docs matrix + full regression

**Files:**
- Modify: `docs/LUMINANT_LIMITATIONS.md` — coverage/deep_queue/odds/evidence/learning rows
- Modify: `docs/LUMINANT_CLI_SHIM.md` if refresh/odds notes outdated

- [ ] **Step 1: Update fidelity matrix rows** to match new skills-mode behavior (not “empty” — “skills shortlist semantics”).

- [ ] **Step 2: Full test suite**

```powershell
python -m pytest tests/ -q
```

Expected: all pass (including prior 65+ new tests).

- [ ] **Step 3: Manual operator checklist smoke**

1. `python run_nt.py refresh` after newest odds present  
2. Lumina Refresh Data  
3. Evidence list shows match names after refresh  
4. Coverage/deep queue non-zero if open pending  
5. BANKROLL_PLAN equity matches status  

- [ ] **Step 4: Commit**

```powershell
git add docs/LUMINANT_LIMITATIONS.md docs/LUMINANT_CLI_SHIM.md
git commit -m "docs: update Lumina fidelity matrix for skills-mode state panels"
```

---

