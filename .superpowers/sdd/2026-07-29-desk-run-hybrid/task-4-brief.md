### Task 4: CLI `assert-can-bet`

**Files:**
- Create: `nt_bridge/commands/assert_can_bet.py`
- Modify: `nt_bridge/cli.py`
- Create: `tests/test_assert_can_bet.py`

**Interfaces:**
- `python run_nt.py assert-can-bet` â†’ exit 0 if `risk.json` can_bet true; exit 1 if false/missing
- Prints one line JSON or key=value: `can_bet=`, `remaining_risk_nok=`, `daily_risk_cap_nok=`

- [ ] **Step 1: Failing test with temp risk.json**

```python
def test_assert_can_bet_exit_codes(tmp_path, monkeypatch):
    import json
    from nt_bridge.commands import assert_can_bet as acb
    state = tmp_path / "data" / "state"
    state.mkdir(parents=True)
    (state / "risk.json").write_text(json.dumps({
        "can_bet": False, "remaining_risk_nok": 1.0, "daily_risk_cap_nok": 40
    }))
    monkeypatch.setattr(acb, "RISK_PATH", state / "risk.json")
    assert acb.run() == 1
    (state / "risk.json").write_text(json.dumps({
        "can_bet": True, "remaining_risk_nok": 30.0, "daily_risk_cap_nok": 40
    }))
    assert acb.run() == 0
```

- [ ] **Step 2: Implement + register `assert-can-bet` / alias `assert_can_bet`**

- [ ] **Step 3: PASS + commit**

```powershell
python -m pytest tests/test_assert_can_bet.py -v
git add nt_bridge/commands/assert_can_bet.py nt_bridge/cli.py tests/test_assert_can_bet.py
git commit -m "feat(cli): assert-can-bet exit 0/1 for desk-run halt"
```

---

