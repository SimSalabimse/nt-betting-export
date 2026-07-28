# Skills + LuminaNT fidelity design

**Date:** 2026-07-28  
**Status:** Approved for implementation planning (Approach 1)  
**Repo:** `nt-betting-export` (classic skills desk + LuminaNT bridge)  
**Priority:** **B over A** — process fidelity first, then Lumina display truthfulness  

## Context

The dual-ledger bridge (settle, place-ack, bankroll, `run_nt.py`) works well. Several Lumina panels still look like a full engine (coverage, deep queue, phase progress, evidence list labels) while the **recommend brain is Grok skills**, not `python -m nt recommend`.

Audit findings (baseline):

| Area | Reality today |
|------|----------------|
| Web sources for bets | Not enforced; notes often lack URLs; evidence sources are round paths / stubs |
| Settle → learning | Ledger settle is solid; post-settlement learning skills are not automatic |
| Calibration | Partially integrated: `calibration.jsonl` from notes `p_model` + settled; no engine force-review |
| Odds board | Rebuild only on refresh/board when mtime wins; drop-in inbox does not notify Lumina |
| Coverage Health | Stub zeros + “no engine deep queue” |
| Deep queue | Empty list stub |
| Learning proposals | Empty; mults locked until `min_sample=10` (by design) |
| Evidence list | Disk has `match`; UI often shows bet_id; sources thin |
| Bankroll / phase plan | Stub markdown; phase equity progress can show 0% without bridge progress fields |

## Goals

### Priority B — process fidelity

1. Stage 2 always **attempts** live web research; every logged pick carries **`sources=`** (URLs) or **`NO_WEB=<reason>`** in notes and evidence.
2. Settle path always continues in the **same turn**: settle → bankroll verify → dual-ledger refresh → **post-settlement learning**.
3. In-repo **Skills Fidelity Checklist** so compliance is checkable (not chat-only memory).

### Priority A — Lumina truthfulness (after B)

4. Odds structured rebuild when raw inbox odds are newer (via `run_nt.py refresh` / board).
5. Evidence list can show **match names**; sources always populated (web, `NO_WEB`, or round path).
6. Coverage / deep queue / learning narrative / bankroll plan / phase progress show **honest skills-mode state**.

## Non-goals (v1)

- Full engine FEH deep queue or real coverage engine
- Hard-block `append_pending` without web (best-effort only)
- Auto-accept Lumina learning **multiplier** proposals before `n≥10`
- Engine `nt recommend` as pick brain
- Inbox file watcher (optional later)
- Guaranteeing Lumina UI refresh without operator **Refresh Data** (unless app already watches disk)

## Architecture

```
Grok skills (brain)
  Stage 0 settle → bankroll → learning (always, same turn)
  Stage 1 scan → Stage 2 web (best-effort) → notes: sources= | NO_WEB=
  Confirm / auto-log → safe_bet_log_edit

sync_to_luminant / run_nt refresh
  → data/bets.csv, data/state/*, evidence/{bet_id}.json
  → structured odds if raw newer
  → honest coverage_health / deep_queue / learning_proposals narrative
  → live BANKROLL_PLAN snippet + phase progress fields

LuminaNT (display + ops)
  Reads projection; place-ack / settle via run_nt.py
```

**SSOT for research proof:** classic bet **Notes** (short structured tokens) + **evidence** derived on sync. No second parallel research database.

## Approach

**Approach 1 (chosen):** Process playbook + soft bridge fields.

- Codify checklist and notes tokens; capture sources/`NO_WEB` into evidence.
- Always chain learning after settle (skill/ops discipline; document in AGENTS/playbook).
- Display fixes so Lumina shows skills-mode truth, not silent empty engine panels.

Rejected for v1:

- **Approach 2** hard gates on append (too much friction for best-effort web).
- **Approach 3** fake FEH deep queue numbers (misleading).

---

## Priority B — detailed design

### B1. Stage 2 web rule (best-effort)

For every candidate that may enter the portfolio / log:

1. Attempt live web research (search and/or page fetch) for form, H2H, injuries, motivation, line context.
2. Persist in **short Notes** tokens (CSV-safe):

```
p_model=…; EV=…; grade=…; cat=…;
sources=https://example.com/a|https://example.com/b;
# OR when tools fail / no usable page:
NO_WEB=timeout|no_results|offline|user_skip;
```

3. Never invent URLs. Prefer 1–3 solid sources over padding.
4. Logging is allowed with `NO_WEB=…` (auto-confirm still applies unless operator overrides).
5. On sync, evidence copies the same: real URL entries and/or `{ "url": "NO_WEB", "takeaway": "<reason>" }`.

### B2. Stage 0 settle → learning (same turn, always)

When results are processed:

| Step | Action |
|------|--------|
| 1 | Parse/normalize results → settle open set (`Pending` + `ConfirmedPlaced`) |
| 2 | Bankroll verify (equity / pending / liquid) |
| 3 | Dual-ledger refresh (`sync` / `run_nt.py refresh`) |
| 4 | **Always** run post-settlement learning skill(s) in the same turn |
| 5 | Additive `sport_edges_and_filters.md` only when patterns meet skill rules; otherwise short “no edges change” |

### B3. Skills fidelity checklist (in-repo)

Document in playbook / AGENTS / `nt-betting-workflow` (and settle-related skill if needed):

- [ ] Stage 0 results first (if any)
- [ ] Bankroll verified
- [ ] Stage 1 full scan of odds dumps
- [ ] Stage 2 web attempted per pick
- [ ] Each pick: `sources=` **or** `NO_WEB=`
- [ ] Diversify + min stake 10 NOK
- [ ] Log only on confirm/auto-confirm
- [ ] After settle: learning always (same turn)

### B4. Learning mults (unchanged policy)

Lumina `learning_proposals` stay empty / mults locked until `min_sample=10`. Skills learning writes **edges markdown**, not engine mult auto-accept. Narrative must state this clearly (see A3).

---

## Priority A — detailed design

### A1. Odds board

- On `run_nt.py refresh` and `research board`: rebuild structured odds when any `current_odds*.txt` under resolved odds dir is newer than `data/odds/latest.json` / `artifacts/odds_structured.json`.
- `latest_meta.json` lists scanned files + newest mtime.
- Operator path (v1): drop odds → Grok session or `python run_nt.py refresh` → Lumina **Refresh Data**.
- Optional later: file watcher (out of v1).

### A2. Evidence names + sources

- Evidence JSON already has `match`; ensure `evidence_links.jsonl` and any list projection include **match** (and optional `label` = match if Lumina prefers `label`).
- Always emit non-empty `sources[]` for tickets after B1 parsing.
- Prefer fixing bridge payload over requiring Lumina source changes; if UI hardcodes bet_id only, document FE follow-up.

### A3. Coverage Health & Deep queue (honest skills mode)

Do **not** invent FEH deep research stats.

**coverage_health.json** (skills semantics):

- `source` / `mode`: `classic_skills`
- `shortlist_n`: open pending count (or last portfolio size)
- `reasons`: human-readable skills-mode explanation
- `level`: `ok` / `thin` from open risk and share of `NO_WEB` vs `sources=`

**deep_queue.json**:

- `source`: `classic_skills`
- `deep_queue`: optional list of current Pending picks (match, selection, grade from notes)
- Composition counts derived from that list
- Never imply engine FEH packs completed

### A4. Learning proposals narrative

- Keep proposals array empty until real mult proposals exist.
- `last_narrative` explains: skills → `sport_edges_and_filters.md`; Lumina mult proposals unlock at `min_sample=10`.

### A5. Plan section & phase equity progress

- On sync, rewrite live section of `docs/BANKROLL_PLAN.md` (baseline, equity, pending, liquid, phase, daily remaining). Preserve optional “Manual notes” section if present.
- Write phase progress fields compatible with Lumina phase health (e.g. progress toward next phase equity from `config.yaml` ladder). If UI expects specific keys, map them explicitly in implementation plan.

### A6. Tests (A)

- Refresh rebuilds odds when newer raw txt present.
- Evidence JSON has `match` + non-empty `sources` when notes have `sources=` or `NO_WEB=`.
- Coverage/deep_queue include `classic_skills` source and non-misleading reasons.
- Bankroll plan / phase progress reflect live figures after settle/sync.

---

## Rollout phases

| Phase | Work |
|-------|------|
| B1 | Checklist in playbook / AGENTS / workflow skill; Notes token convention |
| B2 | Evidence builder parses `sources=` / `NO_WEB=` |
| B3 | Settle workflow always chains learning (docs + Grok ops; helper text) |
| A1 | Odds rebuild + meta on refresh |
| A2 | Evidence title/label + sources always |
| A3 | Honest coverage_health + deep_queue |
| A4 | Live BANKROLL_PLAN + phase progress |

## Risks and mitigations

| Risk | Mitigation |
|------|------------|
| Grok skips web | `NO_WEB` visible in evidence; checklist + audit |
| Lumina ignores new fields | Prefer existing keys; add `label` if needed; document Refresh |
| Fake deep-queue confuses operators | Always `source: classic_skills` + reasons |
| Learning slows settle turn | Concise review; edges only when warranted |
| Overwriting BANKROLL_PLAN prose | Live block + optional Manual section |

## Success criteria

**B**

- [ ] New logged bets have `sources=` or `NO_WEB=` in notes
- [ ] Evidence shows corresponding sources
- [ ] After any settle batch, same turn includes learning review
- [ ] Checklist is in-repo

**A**

- [ ] New odds + `run_nt.py refresh` → structured odds/meta updated
- [ ] Evidence can show match names (bridge fields correct)
- [ ] Coverage / deep queue explain skills mode
- [ ] Learning panel explains mult lock vs skills edges
- [ ] Bankroll plan + phase progress reflect live equity/phase

## Decisions log

| Decision | Choice |
|----------|--------|
| Priority | B over A |
| Approach | 1 — process playbook + soft bridge fields |
| Web rule | Best-effort; allow log with `NO_WEB` |
| Post-settle learning | Always same turn |
| Mult proposals | No auto-approve before min_sample |
| Hard append gate | No (v1) |
| Inbox watcher | Out of v1 |

## Implementation next step

After user reviews this spec: run **writing-plans** to produce a phased implementation plan (B1→B3 then A1→A4), then implement via normal execute path.
