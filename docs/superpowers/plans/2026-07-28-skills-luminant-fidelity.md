# Skills + LuminaNT Fidelity Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make research/settle skills fidelity checkable (web sources or `NO_WEB`, always post-settle learning), then make Lumina show honest skills-mode state (odds, evidence names/sources, coverage/deep queue, bankroll plan, phase progress).

**Architecture:** Classic notes remain SSOT for research tokens (`sources=` / `NO_WEB=`). Sync + evidence builder project them into Lumina files. No hard-block on append; no fake FEH engine queue. Priority B (process) then A (display).

**Tech Stack:** Python 3.11, pytest, `nt_bridge/`, `scripts/sync_to_luminant.py`, Grok skills markdown under `.grok/skills/` and `nt-betting-tracker/`.

**Spec:** `docs/superpowers/specs/2026-07-28-skills-luminant-fidelity-design.md`

## Global Constraints

- Best-effort web only — allow log with `NO_WEB=<reason>`; never invent URLs
- Do not auto-accept Lumina learning mult proposals before `min_sample=10`
- Do not implement full engine FEH deep queue
- Do not hard-block `append_pending` without sources
- Skills remain sole recommend brain
- Min stake 10 NOK; dual-ledger: classic `bet_log.csv` SSOT
- Prefer existing patterns in `nt_bridge/evidence_from_rounds.py` and `scripts/sync_to_luminant.py`
- Commits: small, conventional (`docs:`, `feat:`, `fix:`, `test:`)

## File map

| Path | Responsibility |
|------|----------------|
| `nt-betting-tracker/playbook.md` | Skills fidelity checklist + settle→learning + notes tokens |
| `AGENTS.md` | Operator checklist mirror |
| `.grok/skills/nt-betting-workflow/SKILL.md` | Stage 2 web + same-turn learning |
| `.grok/skills/post-settlement-learning-reviewer/SKILL.md` | Trigger: always after settle |
| `nt_bridge/evidence_from_rounds.py` | Parse `sources=` / `NO_WEB=`; emit sources[]; `label` |
| `nt_bridge/commands/research.py` / `state.py` | Odds rebuild on refresh (verify/fix K12) |
| `scripts/sync_to_luminant.py` | coverage_health, deep_queue, learning narrative, BANKROLL_PLAN, phase progress |
| `docs/BANKROLL_PLAN.md` | Live bankroll block (generated) |
| `docs/LUMINANT_LIMITATIONS.md` | Matrix notes for skills-mode panels |
| `tests/test_evidence_sources.py` | Notes → evidence sources |
| `tests/test_skills_mode_state.py` | coverage/deep_queue/phase progress/bankroll plan |
| `tests/test_odds_rebuild.py` | refresh rebuilds when raw newer |

---

### Task 1: Skills fidelity checklist + notes convention (B1 docs)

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

### Task 2: Parse sources/NO_WEB into evidence (B2)

**Files:**
- Modify: `nt_bridge/evidence_from_rounds.py` — extend `parse_notes_meta` and `build_evidence_payload`
- Create: `tests/test_evidence_sources.py`
- Modify: `scripts/sync_to_luminant.py` only if evidence write path needs `label` on links (see Task 4 if deferred)

**Interfaces:**
- Consumes: notes string  
- Produces: `parse_notes_meta(notes) -> dict` including:
  - existing: `p_model`, `ev`, `grade`
  - new: `sources: list[str]` (URLs)
  - new: `no_web: str | None` (reason)
- Produces: evidence payload with `sources: list[{url, takeaway}]`, `match`, `label` (= match), `selection`

- [ ] **Step 1: Write failing tests**

Create `tests/test_evidence_sources.py`:

```python
from nt_bridge.evidence_from_rounds import parse_notes_meta, build_evidence_payload

def test_parse_sources_pipe_urls():
    m = parse_notes_meta(
        "p_model=0.55; EV=+0.10; grade=B; "
        "sources=https://example.com/a|https://example.com/b;"
    )
    assert m["sources"] == ["https://example.com/a", "https://example.com/b"]
    assert m.get("no_web") is None

def test_parse_no_web():
    m = parse_notes_meta("p_model=0.5; NO_WEB=timeout;")
    assert m["no_web"] == "timeout"
    assert m.get("sources") in (None, [])

def test_build_evidence_prefers_web_sources():
    row = {
        "bet_id": "abc123",
        "match": "Home vs Away",
        "selection": "HUB: Home",
        "notes": "p_model=0.6; sources=https://news.example/x;",
    }
    payload = build_evidence_payload(row, rounds=[])
    assert payload["match"] == "Home vs Away"
    assert payload.get("label") == "Home vs Away"
    urls = [s["url"] for s in payload["sources"]]
    assert "https://news.example/x" in urls

def test_build_evidence_no_web_flag():
    row = {
        "bet_id": "abc124",
        "match": "A vs B",
        "selection": "ML A",
        "notes": "NO_WEB=no_results;",
    }
    payload = build_evidence_payload(row, rounds=[])
    urls = [s["url"] for s in payload["sources"]]
    assert "NO_WEB" in urls
    take = next(s["takeaway"] for s in payload["sources"] if s["url"] == "NO_WEB")
    assert "no_results" in take
```

- [ ] **Step 2: Run tests — expect FAIL**

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/test_evidence_sources.py -v
```

Expected: FAIL (missing keys / `label` / NO_WEB handling).

- [ ] **Step 3: Implement parse_notes_meta extensions**

In `parse_notes_meta`:

```python
# after grade parse
out["sources"] = []
out["no_web"] = None
m = re.search(r"sources\s*=\s*([^;]+)", text, re.I)
if m:
    raw = m.group(1).strip()
    out["sources"] = [u.strip() for u in raw.split("|") if u.strip().startswith("http")]
m = re.search(r"NO_WEB\s*=\s*([A-Za-z0-9_\-]+)", text, re.I)
if m:
    out["no_web"] = m.group(1).strip()
```

- [ ] **Step 4: Implement build_evidence_payload source merge**

After round sources / fallback stubs, if `note_meta["sources"]`:

```python
for url in note_meta["sources"]:
    sources.insert(0, {"url": url, "takeaway": "Stage 2 web source"})
```

Elif `note_meta["no_web"]`:

```python
sources.insert(0, {
    "url": "NO_WEB",
    "takeaway": f"Web research not available: {note_meta['no_web']}",
})
```

Set `payload["label"] = match` (same as match).

Ensure `sources` is never empty (keep existing classic_skills_bridge fallback last).

- [ ] **Step 5: Run tests — expect PASS**

```powershell
python -m pytest tests/test_evidence_sources.py -v
```

- [ ] **Step 6: Commit**

```powershell
git add nt_bridge/evidence_from_rounds.py tests/test_evidence_sources.py
git commit -m "feat(evidence): parse sources= and NO_WEB from notes into evidence packs"
```

---

### Task 3: Settle → learning always (B3 docs + optional script note)

**Files:**
- Modify: `nt-betting-tracker/playbook.md` (if not already complete from Task 1)
- Modify: `AGENTS.md`
- Modify: `nt-betting-tracker/scripts/settle_from_results.py` — print post-settle reminder banner (no auto-LLM; agent still runs skill)
- Modify: `docs/LUMINANT_LIMITATIONS.md` — one line under settle: learning always same turn in skills desk

**Interfaces:**
- Produces: stdout footer after successful settle when not dry-run:

```
POST_SETTLE_LEARNING_REQUIRED: run post-settlement-learning-reviewer now (same turn)
```

- [ ] **Step 1: Add footer to settle_from_results.py main()**

After `print(f"Done. settled={ok}...")` and when `ok > 0 and not args.dry_run`:

```python
print(
    "POST_SETTLE_LEARNING_REQUIRED: "
    "run post-settlement-learning-reviewer (+ nt-learning-reviewer if edges change) "
    "in this same operator turn before new odds Stage 1."
)
```

- [ ] **Step 2: Manual dry-run smoke**

```powershell
python nt-betting-tracker/scripts/settle_from_results.py --dry-run
# should NOT print POST_SETTLE_LEARNING_REQUIRED if no settles / dry-run
```

- [ ] **Step 3: Commit**

```powershell
git add nt-betting-tracker/scripts/settle_from_results.py AGENTS.md docs/LUMINANT_LIMITATIONS.md
git commit -m "docs+chore: require same-turn post-settlement learning after settle"
```

---

### Task 4: Odds rebuild on refresh (A1)

**Files:**
- Modify: `nt_bridge/state.py` — `odds_needs_rebuild` / `run_odds_structured` if needed
- Modify: `nt_bridge/commands/refresh.py` — always report rebuild status; ensure K12 runs
- Modify: `scripts/inbox_odds_to_structured.py` — ensure meta lists all files (verify)
- Create: `tests/test_odds_rebuild.py`

**Interfaces:**
- `odds_needs_rebuild() -> bool`: True if newest `current_odds*.txt` mtime > max(structured outputs mtime) or structured missing
- `run_odds_structured(quiet=True) -> None`

- [ ] **Step 1: Write failing test with tmp paths**

```python
# tests/test_odds_rebuild.py
import time
from pathlib import Path
import nt_bridge.state as state

def test_odds_needs_rebuild_when_raw_newer(tmp_path, monkeypatch):
    root = tmp_path
    odds_dir = root / "nt-betting-tracker" / "inbox" / "odds"
    odds_dir.mkdir(parents=True)
    data_odds = root / "data" / "odds"
    data_odds.mkdir(parents=True)
    structured = data_odds / "latest.json"
    structured.write_text("{}", encoding="utf-8")
    time.sleep(0.05)
    raw = odds_dir / "current_odds_test.txt"
    raw.write_text("HUB\nA\n2.0\nUavgjort\n3.0\nB\n4.0\n", encoding="utf-8")

    monkeypatch.setattr(state, "ROOT", root)
    monkeypatch.setattr(state, "DATA", root / "data")
    # if resolve_odds_dir uses ROOT candidates, ensure it finds odds_dir
    assert state.odds_needs_rebuild() is True
```

Adapt monkeypatch targets to actual `state.py` constants (`ROOT`, `DATA`, candidate dirs).

- [ ] **Step 2: Run test — FAIL if rebuild logic wrong**

```powershell
python -m pytest tests/test_odds_rebuild.py -v
```

- [ ] **Step 3: Fix odds_needs_rebuild if needed**

Ensure comparison uses max mtime of raw `current_odds*.txt` vs structured outputs listed in `state.py` today (`data/odds/latest.json`, `artifacts/odds_structured.json`).

- [ ] **Step 4: Confirm refresh.py calls rebuild when needed**

`refresh.run` already calls `odds_needs_rebuild` / `run_odds_structured` — verify; if not, wire it.

- [ ] **Step 5: Run full pytest subset**

```powershell
python -m pytest tests/test_odds_rebuild.py tests/test_bridge_cli.py -q
```

- [ ] **Step 6: Commit**

```powershell
git add nt_bridge/state.py nt_bridge/commands/refresh.py scripts/inbox_odds_to_structured.py tests/test_odds_rebuild.py
git commit -m "feat(odds): rebuild structured odds when raw inbox dumps are newer"
```

---

### Task 5: Evidence links label + match for UI (A2)

**Files:**
- Modify: `nt_bridge/evidence_from_rounds.py` — `write_evidence_links`
- Modify: `scripts/sync_to_luminant.py` if it has a parallel links writer
- Modify: `tests/test_evidence_sources.py` (add link shape test)

**Interfaces:**
- Each evidence_links.jsonl line must include at least:  
  `bet_id`, `path`, `match`, `selection`, `label` (copy of match), `has_p_model`, `updated_at`, `source`

- [ ] **Step 1: Extend write_evidence_links**

```python
# for each payload
rec = {
    "bet_id": bid,
    "path": f"evidence/{bid}.json",
    "match": payload.get("match") or "",
    "selection": payload.get("selection") or "",
    "label": payload.get("label") or payload.get("match") or bid,
    "has_p_model": payload.get("p_model") is not None,
    "updated_at": _now_iso(),
    "source": "classic_bridge_k18",
}
if payload.get("round_path"):
    rec["round_path"] = payload["round_path"]
```

- [ ] **Step 2: Test**

```python
def test_evidence_links_include_label(tmp_path):
    from nt_bridge.evidence_from_rounds import write_evidence_links
    payloads = [{
        "bet_id": "deadbeef0001",
        "match": "Alpha vs Beta",
        "selection": "HUB: Alpha",
        "label": "Alpha vs Beta",
        "p_model": 0.5,
        "sources": [],
    }]
    state = tmp_path / "state"
    state.mkdir()
    path = write_evidence_links(payloads, state_dir=state)
    line = path.read_text(encoding="utf-8").strip().splitlines()[0]
    import json
    rec = json.loads(line)
    assert rec["label"] == "Alpha vs Beta"
    assert rec["match"] == "Alpha vs Beta"
```

- [ ] **Step 3: Commit**

```powershell
git add nt_bridge/evidence_from_rounds.py tests/test_evidence_sources.py
git commit -m "feat(evidence): expose match label on evidence_links for Lumina list"
```

---

### Task 6: Honest coverage_health + deep_queue (A3)

**Files:**
- Modify: `scripts/sync_to_luminant.py` — replace stub writers with skills-mode builders
- Create: `tests/test_skills_mode_state.py`

**Interfaces:**
- Produces `coverage_health.json`:

```python
{
  "schema_version": 1,
  "source": "classic_skills",
  "mode": "classic_skills",
  "updated_at": iso,
  "shortlist_n": <open pending count>,
  "shortlist_with_deep_n": <open with sources= in notes>,
  "shortlist_deep_pct": float,
  "deep_n": same as shortlist_with_deep_n for skills semantics,
  "deep_survivable_n": deep_n,
  "deep_survivable_pct": 1.0 if deep_n else 0.0,
  "mid_unresearched_n": <open with NO_WEB or neither>,
  "empty_slip_risk": open_n == 0,
  "level": "ok" | "thin",
  "reasons": ["classic skills shortlist — not engine FEH deep queue", ...],
  "force_coverage_active": False,
  "soft_gate": False,
}
```

- Produces `deep_queue.json`:

```python
{
  "schema_version": 1,
  "source": "classic_skills",
  "updated_at": iso,
  "day": "YYYY-MM-DD",
  "deep_queue": [
    {"bet_id": "...", "match": "...", "selection": "...", "grade": "B", "has_web_sources": True}
  ],
  "deep_queue_composition": {
    "n": len(queue),
    "preferred_n": n,
    "short_main_n": 0,
    "preferred_share": 1.0 if n else 0.0,
    "short_main_share": 0.0,
    "meets_preferred_floor": True,
    "meets_short_main_cap": True,
  },
  "preferred_share": ...,
  "short_main_share": 0.0,
}
```

Open set = Result in Pending/ConfirmedPlaced (use existing OPEN_RESULTS / figures helpers).

- [ ] **Step 1: Write failing tests** for builder functions (extract pure functions if needed, e.g. `build_coverage_health(rows)`, `build_deep_queue(rows)` in sync module or small `nt_bridge/skills_state.py`)

Prefer new file `nt_bridge/skills_state.py` to avoid bloating sync:

```python
# nt_bridge/skills_state.py
def build_coverage_health(rows: list[dict], *, now_iso: str) -> dict: ...
def build_deep_queue(rows: list[dict], *, day: str, now_iso: str) -> dict: ...
```

Where `rows` are luminant-shaped dicts with `result`, `match`, `selection`, `bet_id`, `notes`.

- [ ] **Step 2: Implement + call from sync() after rows written**

Replace the stub block that always writes zeros for coverage_health/deep_queue.

- [ ] **Step 3: Learning proposals narrative**

When writing `learning_proposals.json`, set:

```python
"last_narrative": [
  "Skills learning updates sport_edges_and_filters.md (additive).",
  "Lumina mult proposals stay empty until min_sample=10 per bucket; mults locked at 1.0.",
]
```

- [ ] **Step 4: pytest**

```powershell
python -m pytest tests/test_skills_mode_state.py -v
```

- [ ] **Step 5: Commit**

```powershell
git add nt_bridge/skills_state.py scripts/sync_to_luminant.py tests/test_skills_mode_state.py
git commit -m "feat(state): skills-mode coverage_health and deep_queue from open pending"
```

---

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

## Spec coverage checklist

| Spec item | Task |
|-----------|------|
| Notes `sources=` / `NO_WEB=` | 1, 2 |
| Evidence sources from notes | 2 |
| Same-turn post-settle learning | 1, 3 |
| In-repo checklist | 1 |
| Odds rebuild when raw newer | 4 |
| Evidence match/label for UI | 2, 5 |
| Honest coverage_health | 6 |
| Honest deep_queue | 6 |
| Learning narrative mult lock | 6 |
| Live BANKROLL_PLAN | 7 |
| Phase equity progress | 7 |
| LIMITATIONS update | 8 |
| No hard append gate | (global — not implemented) |
| No FEH fake deep queue | 6 uses classic_skills source |

## Out of plan (explicit)

- Inbox file watcher  
- Lumina Tauri/FE code changes (if UI still shows bet_id after label fields — open FE ticket)  
- Auto-accept mult proposals  
- Hard refuse append without web  

---

## Execution handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-28-skills-luminant-fidelity.md`.

**Two execution options:**

1. **Subagent-Driven (recommended)** — fresh subagent per task, review between tasks  
2. **Inline Execution** — this session, executing-plans with checkpoints  

Which approach?
