### Task 11: Lumina P1 honesty (export docs + bridge first)

**Files:**
- Modify: `docs/LUMINANT_LIMITATIONS.md` (matrix â†’ desk-run + collect live)  
- Modify: `nt_bridge/commands/research.py` if Board/Ready can point at latest odds + PLACE_THESE  
- Modify: `nt_bridge/commands/recommend.py` â€” ensure message says skills PLACE_THESE only, zero mutations  

**Behavior:**
- Board: if structured odds exist, print path + event count; else tell operator to run collect/desk-run.  
- Ready: print open pending count + how many have `sources=` vs `NO_WEB` in notes.  
- Recommend: print guidance + last `outbox/PLACE_THESE.md` excerpt if present; **never** append_pending.

- [ ] **Step 1: Tests for recommend still zero mutations** (existing `test_recommend_invariant.py` must stay green)  
- [ ] **Step 2: Soft improvements to board/ready text**  
- [ ] **Step 3: Update limitations matrix**  
- [ ] **Step 4: Commit**

```powershell
git commit -m "feat(bridge): Board/Ready/Recommend honesty for desk-run parity P1"
```

---

