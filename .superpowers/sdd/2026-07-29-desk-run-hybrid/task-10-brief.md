### Task 10: Smoke integration (manual + automated dry)

**Files:**
- Create: `tests/test_desk_run_helpers_smoke.py` (no live NT network)

**Checks:**
1. `results_needs_processing` on sample freeform  
2. `assert-can-bet` with fixture risk  
3. `parse_oslo_window` + filter  
4. `learning_tags.may_update_edges`  
5. Full pytest suite green

```powershell
python -m pytest tests/ -q
python run_nt.py assert-can-bet
python run_nt.py collect --from 14:00 --to 15:00 --live no
# network: ok if events>=0; if 0, document empty board exit 1 as expected off-hours
python run_nt.py validate
```

- [ ] **Step 1: Run full suite**  
- [ ] **Step 2: Fix any regressions from Notes column / CLI registration**  
- [ ] **Step 3: Commit smoke test**

```powershell
git add tests/test_desk_run_helpers_smoke.py
git commit -m "test: desk-run helper smoke without live research"
```

---

