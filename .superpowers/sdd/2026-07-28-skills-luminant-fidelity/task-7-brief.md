### Task 7: Live BANKROLL_PLAN + phase progress (A4)

**Files:**
- Modify: `scripts/sync_to_luminant.py` — `write_bankroll_plan_doc`, extend `pick_phase` / phase.json
- Modify: `docs/BANKROLL_PLAN.md` (generated content)
- Modify: `tests/test_skills_mode_state.py`

**Interfaces:**
- Phase progress toward next phase by equity:

```python
# next phase enter_equity from config ladder hardcode matching pick_phase table
# 1A→1B enter_equity=580
progress = 0.0
if next_enter is None:
    progress = 1.0
else:
    prev_enter = current_enter  # 0 for 1A
    if equity >= next_enter:
        progress = 1.0
    else:
        span = max(1e-9, next_enter - prev_enter)
        progress = max(0.0, min(1.0, (equity - prev_enter) / span))
```

Add to `phase.json` / risk if useful:

```python
"equity_progress_pct": round(progress * 100, 1),
"next_phase_id": "1B",
"next_phase_enter_equity_nok": 580.0,
"phase_enter_equity_nok": 0.0,
```

Lumina “0%” often reads a progress field — set both `equity_progress_pct` and `progress_pct` if needed (same value).

- [ ] **Step 1: write_bankroll_plan_doc(figs, phase, risk)**

```python
def write_bankroll_plan_doc(figs: dict, phase: dict, risk: dict) -> None:
    path = ROOT / "docs" / "BANKROLL_PLAN.md"
    manual = ""
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if "## Manual notes" in text:
            manual = text.split("## Manual notes", 1)[1]
            manual = "## Manual notes" + manual
    body = f"""# Bankroll plan

**Mode:** classic_skills_bridge  
**Baseline:** {BASELINE:.2f} NOK (era start locked)  
**Equity:** {figs['equity_nok']:.2f} NOK  
**Pending (open risk):** {figs['pending_at_risk_nok']:.2f} NOK  
**Liquid:** {figs['liquid_nok']:.2f} NOK  
**Phase:** {phase['phase_id']} ({phase.get('label','')})  
**Daily risk cap:** {risk.get('daily_risk_cap_nok')} NOK (remaining {risk.get('remaining_risk_nok')})  
**Equity progress to next phase:** {phase.get('equity_progress_pct', 0)}% → next={phase.get('next_phase_id')} @ {phase.get('next_phase_enter_equity_nok')} NOK  

Auto-updated by `scripts/sync_to_luminant.py`. Do not hand-edit the numbers above.

"""
    if manual:
        body += "\n" + manual.strip() + "\n"
    else:
        body += "\n## Manual notes\n\n(operator notes go here; preserved across sync)\n"
    path.write_text(body, encoding="utf-8")
```

Call from `sync()` after risk/phase written.

- [ ] **Step 2: Unit test progress math**

```python
def test_phase_progress_1a_toward_1b():
    from nt_bridge.skills_state import equity_progress_pct
    # equity 531.85, 1A enter 0, 1B enter 580 → ~91.7%
    pct = equity_progress_pct(equity=531.85, enter=0.0, next_enter=580.0)
    assert 90.0 <= pct <= 93.0
```

- [ ] **Step 3: Run sync smoke**

```powershell
python scripts/sync_to_luminant.py
python -c "import json; from pathlib import Path; p=json.loads(Path('data/state/phase.json').read_text(encoding='utf-8')); print(p.get('equity_progress_pct'), p.get('next_phase_id'))"
Get-Content docs/BANKROLL_PLAN.md -TotalCount 20
```

- [ ] **Step 4: Commit**

```powershell
git add scripts/sync_to_luminant.py nt_bridge/skills_state.py docs/BANKROLL_PLAN.md tests/test_skills_mode_state.py
git commit -m "feat(state): live BANKROLL_PLAN and phase equity progress for Lumina"
```

---

