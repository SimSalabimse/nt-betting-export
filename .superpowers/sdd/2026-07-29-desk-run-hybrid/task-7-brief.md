### Task 7: `/desk-run` skill (primary orchestrator)

**Files:**
- Create: `.grok/skills/desk-run/SKILL.md`
- Modify: `AGENTS.md` (daily order points to desk-run)
- Modify: `.grok/skills/nt-betting-workflow/SKILL.md` (link: full day â†’ desk-run)
- Modify: `nt-betting-tracker/playbook.md` (one paragraph: desk-run entry)

**Interfaces (skill contract â€” agent-facing, not Python):**

Required: `from`, `to`, `live`  
Optional: `date`, `hold`, `odds`

Stage order exact copy from spec Â§4.

- [ ] **Step 1: Write SKILL.md** with:

1. YAML frontmatter name `desk-run`, description triggers: `/desk-run`, â€œfull runâ€, â€œdaily desk runâ€.  
2. Required args table.  
3. Numbered stages 0aâ€“8 with exact shell commands:

```powershell
python nt-betting-tracker/scripts/settle_from_results.py --archive
python run_nt.py refresh
python run_nt.py assert-can-bet
# if exit 1 â†’ STOP after learning
python run_nt.py collect --from â€¦ --to â€¦ --live yes|no
# Stage 1â€“2 research (skills narrative + Firecrawl)
# auto-log via safe_bet_log_edit append_pending â€¦
python run_nt.py refresh
# write outbox/PLACE_THESE.md + outbox/DESK_RUN_YYYY-MM-DD.md
```

4. Learning D rules + must print learning block.  
5. Sources rules for place and results.  
6. Place-ack checklist template with `bet_id`s.  
7. Anti-patterns: no invent board, no confirm wait, no NT auto-place.

- [ ] **Step 2: Update AGENTS.md daily order** to lead with desk-run skill and required window/live.

- [ ] **Step 3: Commit**

```powershell
git add .grok/skills/desk-run/SKILL.md AGENTS.md .grok/skills/nt-betting-workflow/SKILL.md nt-betting-tracker/playbook.md
git commit -m "docs(skill): add /desk-run orchestrator as primary daily entry"
```

---

