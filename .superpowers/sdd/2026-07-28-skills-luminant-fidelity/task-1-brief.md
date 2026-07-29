 Skills fidelity checklist + notes convention (B1 docs)

**Files:**
- Modify: `nt-betting-tracker/playbook.md`
- Modify: `AGENTS.md`
- Modify: `.grok/skills/nt-betting-workflow/SKILL.md` (path may be under export root `.grok/skills/` if present; else `nt-betting-tracker` skill docs — use paths that exist in this repo)
- Modify: `.grok/skills/post-settlement-learning-reviewer/SKILL.md` if present under export; else add short section in playbook only

**Interfaces:**
- Produces: documented Notes token grammar  
  - `sources=url1|url2` (pipe-separated absolute https URLs)  
  - `NO_WEB=timeout|no_results|offline|user_skip`  
  - mutually exclusive preference: if both present, prefer `sources=` and ignore `NO_WEB` for evidence  
- Consumes: existing Short Notes Rule

- [ ] **Step 1: Locate skill files**

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
Get-ChildItem -Recurse -Filter "SKILL.md" .grok, nt-betting-tracker -ErrorAction SilentlyContinue | Select-Object FullName
```

- [ ] **Step 2: Add “Skills Fidelity Checklist” section to playbook.md**

Insert (near Core Betting Workflow) a section with:

1. Stage 0 results first if any  
2. Bankroll verify  
3. Stage 1 full odds scan  
4. Stage 2: attempt live web per pick  
5. Each logged pick Notes must include `sources=` **or** `NO_WEB=`  
6. Diversify + min stake 10  
7. Log only on confirm/auto-confirm  
8. **After every settle batch in the same turn:** run post-settlement-learning-reviewer (then nt-learning-reviewer tracker note if edges change)

Also document the Notes tokens example:

```
p_model=0.55; EV=+0.10; grade=B; cat=HUB; sources=https://a.example/x|https://b.example/y;
p_model=0.55; EV=+0.10; grade=B; cat=HUB; NO_WEB=no_results;
```

- [ ] **Step 3: Mirror checklist in AGENTS.md**

Add a short “Fidelity checklist” bullet list pointing at playbook; state: auto-confirm does not skip web attempt or `NO_WEB`.

- [ ] **Step 4: Update nt-betting-workflow SKILL.md**

Add under Stage 2: mandatory web attempt; append `sources=` or `NO_WEB=` before portfolio log.  
Add under Post-Settlement: **always same turn as settle**, not optional.

- [ ] **Step 5: Commit**

```powershell
git add nt-betting-tracker/playbook.md AGENTS.md .grok/skills
git commit -m "docs: skills fidelity checklist (web sources/NO_WEB, same-turn learning)"
```

---

