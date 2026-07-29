# Task 1 Report — Skills fidelity checklist + notes convention (B1 docs)

**STATUS:** DONE  
**COMMIT:** `bd1801a71bdb459c26240a09f89c618038e93442`  
**BRANCH:** `feature/skills-luminant-fidelity`  
**MESSAGE:** `docs: skills fidelity checklist (web sources/NO_WEB, same-turn learning)`

## Summary

Documented Skills Fidelity Checklist, Notes evidence tokens (`sources=` / `NO_WEB=`), Stage 2 mandatory web attempt, and same-turn post-settlement learning across playbook, AGENTS, and both skill SKILL.md files.

## Files changed (commit only)

| Path | Change |
|------|--------|
| `nt-betting-tracker/playbook.md` | New **Skills Fidelity Checklist** (8 steps); Notes token grammar table + examples; Stage 2 / recommendations / post-settlement cross-links |
| `AGENTS.md` | **Fidelity checklist** mirror; auto-confirm does not skip web/`sources=`/`NO_WEB=` |
| `.grok/skills/nt-betting-workflow/SKILL.md` | Stage 2 mandatory web + tokens; same-turn post-settlement; strict rules + description |
| `.grok/skills/post-settlement-learning-reviewer/SKILL.md` | Always same turn as settle batch (description + body) |

## Requirements coverage

- [x] Notes grammar: `sources=url1|url2` (absolute https, pipe-separated)
- [x] `NO_WEB=timeout|no_results|offline|user_skip`
- [x] Mutual preference: if both, prefer `sources=`, ignore `NO_WEB` for evidence
- [x] Short Notes Rule retained; examples match brief
- [x] Checklist items 1–8 per brief (Stage 0 → bankroll → Stage 1 → Stage 2 web → tokens → diversify/min 10 → log on confirm → same-turn learning)
- [x] Auto-confirm does not skip web attempt or `NO_WEB`/`sources=`
- [x] Post-settlement learning **always same turn** as settle (not “when meaningful” only)
- [x] Commit only listed docs; no `data/`, evidence, inbox runtime, or `bet_log.csv`

## Verification

- `git show --stat HEAD` → 4 files, +66/−9
- Working tree still has unrelated live dirt (data/, evidence/, inbox, bet_log) — intentionally unstaged

## Concerns

None for Task 1 scope.
