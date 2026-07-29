### Task 8: PLACE_THESE + DESK_RUN artifact templates

**Files:**
- Create: `docs/templates/PLACE_THESE_TEMPLATE.md`
- Create: `docs/templates/DESK_RUN_TEMPLATE.md`
- Modify: `.grok/skills/desk-run/SKILL.md` (reference templates)

**Interfaces:**
- Skill must write `outbox/PLACE_THESE.md` and `outbox/DESK_RUN_YYYY-MM-DD.md` each run

Template sections for DESK_RUN:
- Args (from/to/live)
- Stage 0 settle count + learning table (`learn=` per bet)
- can_bet + remaining risk
- Collect meta (n_events, dump path)
- Portfolio table + bet_ids
- place-ack command
- Halt reason if stopped early

- [ ] **Step 1: Add templates**  
- [ ] **Step 2: Skill references them**  
- [ ] **Step 3: Commit**

```powershell
git add docs/templates/PLACE_THESE_TEMPLATE.md docs/templates/DESK_RUN_TEMPLATE.md .grok/skills/desk-run/SKILL.md
git commit -m "docs: PLACE_THESE and DESK_RUN output templates"
```

---

