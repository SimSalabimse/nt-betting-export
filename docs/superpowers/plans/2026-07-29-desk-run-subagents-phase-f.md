# Desk-run Phase F — Sub-agents, Safety Rails, Lumina Progress

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make `/desk-run` a reliable multi-agent day path with mutation monopoly, dual-ledger CI, board quality gate, `desk_run_events.jsonl`, and thin Lumina place-ack/progress UX — without a second recommend brain or NT auto-place.

**Architecture:** Main session (desk-run skill) orchestrates specialized sub-agents. Research seats are read-only. Only the mutator path may `append_pending` and write PLACE_THESE. Export writes events; Lumina only reads. Classic `bet_log.csv` remains SSOT; `data/*` is projection via refresh/sync.

**Tech Stack:** Python 3.11+, pytest, Grok skills (`.grok/skills/desk-run/`), optional spawn_subagent / workflow later, LuminaNT React (separate repo) for B1/B2 UI.

**Spec:** `docs/superpowers/specs/2026-07-29-desk-run-subagents-phase-f-design.md`  
**Parent:** `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md` (complete)

## Global Constraints

- **Skills sole recommend brain** — research/portfolio agents never invent append outside mutator; Ops Recommend stays zero-mutation.
- **Classic SSOT** — `nt-betting-tracker/bet_log.csv`; never hand-edit `data/bets.csv` as primary.
- **Open risk** = Pending + ConfirmedPlaced; Abandoned excluded from open risk and realized sample.
- **Place mode B** — auto-log + PLACE_THESE + place-ack checklist; **never** submit tickets on Norsk Tipping.
- **Collect** — `from`/`to`/`live` required; empty board → exit 1 fail-closed; do not wipe prior good board on empty.
- **Stage 2** — every auto-logged seat must have `sources=` or `NO_WEB=` in Notes.
- **Learning** — edges only for `process_miss` / process half of `mixed`.
- **Min stake 10 NOK**; max 2/category; ≥2 sports/types; Date = Kick-off day.
- **Research parallel cap N ≤ 4**.
- **P2 deferred** — capital unfreeze / control-signals / learn mults stay soft-refuse.
- Prefer TDD; commit after each task; do not commit dirty live ledger/odds dumps unless the task owns them.
- Operator usability at every merge: place-ack and settle must keep working.

## File map (planned)

| Path | Responsibility |
|------|----------------|
| `nt_bridge/desk_run_events.py` | Append-only event lines; `run_id`, stage, status, detail, halt |
| `nt_bridge/board_quality.py` | HUB-only / diversify gate over structured odds + shortlist tags |
| `nt_bridge/commands/desk_events.py` (optional) | CLI peek last run (debug) |
| `tests/test_desk_run_events.py` | Event writer unit tests |
| `tests/test_board_quality.py` | Gate unit tests |
| `tests/test_phase_f_invariants.py` | Dual-ledger + recommend zero-mutation pack (extend existing) |
| `.grok/skills/desk-run/SKILL.md` | Orchestrator + agent contracts + monopoly + board gate + events |
| `.grok/skills/desk-run/research-seat.md` (or section in SKILL) | Research-seat prompt contract |
| `.grok/skills/desk-run/mutator.md` (or section) | Mutator checklist |
| `docs/templates/DESK_RUN_TEMPLATE.md` | Note events path |
| `AGENTS.md` | Phase F one-liner |
| `docs/LUMINANT_LIMITATIONS.md` | Fidelity rows for events + place-ack queue |
| `data/state/desk_run_events.jsonl` | Runtime artifact (gitignore optional; or commit empty) |
| **LuminaNT** `src/lib/deskRunEvents.ts` | Parse jsonl |
| **LuminaNT** `src/components/...` | Progress strip + place-ack queue |

---

### Task 1: Dual-ledger invariant CI pack (D2)

**Files:**
- Create: `tests/test_phase_f_invariants.py` (or extend `tests/test_recommend_invariant.py`, `tests/test_place_ack_abandon.py`, `tests/test_collect_cli.py`)
- Prefer one discovery module that imports/reuses existing tests if already present

**Interfaces:**
- Produces: pytest suite that fails CI if dual-ledger / recommend / collect / place-ack laws regress
- Consumes: existing bridge modules, fixtures under `tests/`

- [ ] **Step 1: Inventory existing coverage**

Run:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/test_recommend_invariant.py tests/test_place_ack_abandon.py tests/test_collect_cli.py tests/test_assert_can_bet.py tests/test_freeform_results.py -q --collect-only
```

Document which of these are already green: open risk, recommend no mutation, collect empty exit 1, place-ack, abandon, refund→Refunded.

- [ ] **Step 2: Write failing/missing invariant tests**

Add `tests/test_phase_f_invariants.py` with at least:

```python
"""Phase F dual-ledger / desk-run hard-law pack."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

# Import sync / recommend / collect helpers as project already does in sibling tests


def test_open_risk_includes_confirmed_placed_excludes_abandoned():
    """Open risk = Pending + ConfirmedPlaced stakes only."""
    rows = [
        {"result": "Pending", "stake_nok": "10"},
        {"result": "ConfirmedPlaced", "stake_nok": "10"},
        {"result": "Abandoned", "stake_nok": "10"},
        {"result": "Win", "stake_nok": "10", "p_l_nok": "5"},
    ]
    # Use project's figures_from_rows or equivalent
    from scripts.sync_to_luminant import figures_from_rows  # adjust if import path differs

    figs = figures_from_rows(rows)  # may need row shape adapter
    assert figs["pending_at_risk_nok"] == 20.0


def test_recommend_dry_run_and_live_zero_ledger_mutation(tmp_path, monkeypatch):
    """Ops recommend never appends Pending (existing test may already cover — assert here)."""
    # Delegate to existing recommend invariant or re-run CLI
    pass  # implement by calling run_nt recommend --dry-run and live against temp log


def test_collect_cli_missing_args_exit_2():
    from nt_bridge.commands.collect import run as collect_run

    assert collect_run([]) == 2


def test_phase_json_emits_progress_inside_phase_after_pick_phase():
    from scripts.sync_to_luminant import pick_phase

    _pid, _lab, phase = pick_phase(equity=516.65, settled=18)
    assert phase["progress_inside_phase"] == pytest.approx(0.891, abs=0.01)
    assert phase["phase_state"]["equity_score"] == phase["progress_inside_phase"]
```

Adapt imports to match real module layout (if `figures_from_rows` is not public, test via `safe_bet_log_edit` bankroll math or `nt_bridge.ledger`).

- [ ] **Step 3: Run pack — fix only if new tests fail for missing coverage**

```powershell
python -m pytest tests/test_phase_f_invariants.py -v
```

Expected: PASS (or FAIL only on missing helpers you then implement in this task — no skill rewrite yet).

- [ ] **Step 4: Commit**

```powershell
git add tests/test_phase_f_invariants.py
git commit -m "test: Phase F dual-ledger and desk-run hard-law pack"
```

**Acceptance:** Full invariant pack green; recommend still zero-mutation; collect empty / missing args still fail closed.

---

### Task 2: desk_run_events writer (B1 export)

**Files:**
- Create: `nt_bridge/desk_run_events.py`
- Create: `tests/test_desk_run_events.py`
- Modify: `.gitignore` only if jsonl should not be committed (prefer write path under `data/state/`; allow local file)

**Interfaces:**
- Produces:

```python
def new_run_id(now: datetime | None = None) -> str: ...
def append_event(
    *,
    stage: str,
    status: str,  # ok | warn | error | skipped
    detail: dict | None = None,
    halt: bool = False,
    run_id: str | None = None,
    path: Path | None = None,  # default ROOT/data/state/desk_run_events.jsonl
) -> dict: ...
def read_last_run(path: Path | None = None, max_lines: int = 200) -> list[dict]: ...
```

- Stages (enum-like constants): `start`, `settle`, `learn`, `can_bet`, `collect`, `stage1`, `research`, `portfolio`, `auto_log`, `place_these`, `done`, `halt`

- [ ] **Step 1: Failing tests**

```python
# tests/test_desk_run_events.py
from pathlib import Path
from nt_bridge.desk_run_events import append_event, read_last_run, new_run_id

def test_append_and_read_roundtrip(tmp_path: Path):
    p = tmp_path / "desk_run_events.jsonl"
    rid = new_run_id()
    append_event(stage="start", status="ok", run_id=rid, path=p, detail={"from": "22:10"})
    append_event(stage="collect", status="ok", run_id=rid, path=p, detail={"n_events": 3})
    lines = read_last_run(path=p)
    assert len(lines) == 2
    assert lines[0]["stage"] == "start"
    assert lines[1]["detail"]["n_events"] == 3
    assert lines[1]["run_id"] == rid

def test_halt_flag(tmp_path: Path):
    p = tmp_path / "e.jsonl"
    append_event(stage="can_bet", status="error", halt=True, path=p, detail={"can_bet": False})
    assert read_last_run(path=p)[-1]["halt"] is True
```

- [ ] **Step 2: Run — expect FAIL**

```powershell
python -m pytest tests/test_desk_run_events.py -v
```

- [ ] **Step 3: Implement `nt_bridge/desk_run_events.py`**

- JSON lines, UTF-8, append mode, create parent dirs  
- `ts` ISO-8601 UTC  
- Validate `status` in {ok, warn, error, skipped}  
- Invalid stage → ValueError (or allow free string + document allowed set)

- [ ] **Step 4: Tests PASS**

```powershell
python -m pytest tests/test_desk_run_events.py -v
```

- [ ] **Step 5: Commit**

```powershell
git add nt_bridge/desk_run_events.py tests/test_desk_run_events.py
git commit -m "feat(bridge): desk_run_events.jsonl append-only progress log"
```

**Acceptance:** Round-trip tests pass; default path is `data/state/desk_run_events.jsonl` relative to tracker ROOT.

---

### Task 3: Board quality gate (E1)

**Files:**
- Create: `nt_bridge/board_quality.py`
- Create: `tests/test_board_quality.py`

**Interfaces:**
- Produces:

```python
def market_family(market_name: str) -> str:
    """Return HUB | TOTALS | BTTS | ML | HC | GAMES | OTHER."""

def assess_board(
    events: list[dict],
    shortlist: list[dict] | None = None,
    *,
    hub_only_shortlist_threshold: float = 0.9,
) -> dict:
    """
    Returns:
      {
        "ok": bool,
        "reasons": list[str],
        "n_events": int,
        "sports": list[str],
        "non_hub_market_count": int,
        "shortlist_hub_fraction": float | None,
        "action": "pass" | "rebuild_shortlist" | "recollect_once" | "stop",
      }
    """
```

**Gate rule (from spec):** If shortlist is provided and ≥90% of seats are HUB **and** board has ≥2 sports with non-HUB markets available → `ok=False`, `action=rebuild_shortlist`. If shortlist missing and board is single-sport HUB-only with no diversify markets → still `pass` (cannot invent). If board empty → `action=stop`.

- [ ] **Step 1: Failing tests**

```python
from nt_bridge.board_quality import assess_board, market_family

def test_market_family_hub():
    assert market_family("HUB") == "HUB"
    assert market_family("Totalt antall mål - Over/Under 2.5") == "TOTALS"
    assert market_family("Begge lag scorer") == "BTTS"
    assert market_family("Vinner") == "ML"

def test_hub_shortlist_rejected_when_board_has_diversify():
    events = [
        {"sport": "Football", "markets": [{"market": "HUB", "outcomes": []}, {"market": "Begge lag scorer", "outcomes": []}]},
        {"sport": "Tennis", "markets": [{"market": "Vinner", "outcomes": []}, {"market": "Totalt antall games 21.5", "outcomes": []}]},
    ]
    shortlist = [
        {"cat": "HUB"}, {"cat": "HUB"}, {"cat": "HUB"}, {"cat": "HUB"},
        {"cat": "HUB"}, {"cat": "HUB"}, {"cat": "HUB"}, {"cat": "HUB"},
        {"cat": "HUB"}, {"cat": "BTTS"},  # 90% hub
    ]
    r = assess_board(events, shortlist)
    assert r["ok"] is False
    assert r["action"] == "rebuild_shortlist"

def test_diversified_shortlist_passes():
    events = [{"sport": "Football", "markets": [{"market": "HUB"}]}, {"sport": "Tennis", "markets": [{"market": "Vinner"}]}]
    shortlist = [{"cat": "HUB"}, {"cat": "ML"}, {"cat": "GamesTotal"}, {"cat": "Runline"}]
    r = assess_board(events, shortlist)
    assert r["ok"] is True
    assert r["action"] == "pass"
```

- [ ] **Step 2: Implement + pass tests**

- [ ] **Step 3: Commit**

```powershell
git commit -m "feat(bridge): board quality gate for HUB-only shortlists"
```

**Acceptance:** Gate pure (no network); deterministic; skill will call it or reimplement rule text that matches these tests.

---

### Task 4: desk-run skill rewrite — orchestrator + monopoly (A1)

**Files:**
- Modify: `.grok/skills/desk-run/SKILL.md`
- Modify: `AGENTS.md` (short Phase F pointer)
- Modify: `docs/templates/DESK_RUN_TEMPLATE.md` (events path line)

**Interfaces:**
- Skill documents stages 0–8 mapping to agents (settle-learn, collect, stage1, research-seat×N, portfolio, mutator)
- Explicit **mutation monopoly** section: only mutator/`append_pending` after portfolio
- Emit `append_event` at each stage (operator/agent runs `python -c` or small CLI if added later; for v1 skill may shell:

```powershell
python -c "from nt_bridge.desk_run_events import append_event; append_event(stage='collect', status='ok', detail={...})"
```

Or add `run_nt.py desk-event --stage collect --status ok` in optional micro-task if preferred.

- [ ] **Step 1: Edit SKILL.md structure**

Required sections (copy from design §4):

1. Required args (unchanged)  
2. Stage order with agent owner column  
3. Mutation monopoly table  
4. Board quality gate (call Task 3 rules)  
5. Research N ≤ 4  
6. hold / dry table  
7. Events emit points  
8. Stage 8 reply sections (unchanged)  
9. Anti-patterns: research must not append; no Confirm A wait (unless hold)

- [ ] **Step 2: AGENTS.md** — under Daily order add:

```markdown
**Phase F:** desk-run may spawn sub-agents for research; only the mutator step may `append_pending`. See `docs/superpowers/specs/2026-07-29-desk-run-subagents-phase-f-design.md`.
```

- [ ] **Step 3: Manual skill review checklist** (no pytest for markdown — self-check)

- [ ] from/to/live still required  
- [ ] can_bet halt after learn  
- [ ] auto-log unless hold  
- [ ] sources=/NO_WEB= before log  
- [ ] place-ack checklist  

- [ ] **Step 4: Commit**

```powershell
git commit -m "docs(skill): desk-run Phase F orchestrator and mutation monopoly"
```

**Acceptance:** Skill alone is enough for an agent to run multi-agent desk-run without inventing a second brain.

---

### Task 5: Research-seat + mutator contracts (A2)

**Files:**
- Create: `.grok/skills/desk-run/research-seat.md`  
- Create: `.grok/skills/desk-run/mutator.md`  
- Or embed both as large sections in SKILL.md if prefer single file  

**research-seat.md must specify:**

```markdown
# Research seat (read-only)

## Inputs
- 1–3 candidates: match, selection options, odds lines, sport, competition
- sport_edges_and_filters.md excerpts if relevant

## Outputs (JSON or bullet block)
- match, selection, odds, stake suggestion (≥10), p_model, EV, grade, cat
- sources=https://...|https://...  OR  NO_WEB=timeout|no_results|offline|user_skip
- reject: true + reason if drop

## Forbidden
- append_pending, place-ack, abandon, settle, editing bet_log.csv
- inventing odds not on the board

## Cap
- Parent assigns max 4 concurrent seats
```

**mutator.md must specify:**

```markdown
# Mutator

## Inputs
- Final portfolio list from portfolio step
- hold / dry flags

## Steps
1. If hold or dry: write PLACE_THESE proposed only; emit place_these skipped; stop
2. For each seat: verify sources= or NO_WEB= present; else drop seat
3. append_pending Date Match Selection Odds Stake Notes
4. run_nt.py refresh
5. Write outbox/PLACE_THESE.md with bet_ids
6. Write DESK_RUN day file
7. append_event auto_log ok + place_these ok + done
8. Print place-ack: python run_nt.py place-ack --ids ...

## Forbidden
- Re-research from scratch (use portfolio numbers)
- Logging seats without sources token
```

- [ ] **Step 1: Write both contract files**  
- [ ] **Step 2: Link from desk-run SKILL.md**  
- [ ] **Step 3: Commit**

```powershell
git commit -m "docs(skill): Phase F research-seat and mutator contracts"
```

**Acceptance:** Contracts are copy-pasteable into subagent prompts.

---

### Task 6: Optional `run_nt.py desk-event` CLI (ergonomics)

**Files:**
- Create: `nt_bridge/commands/desk_event.py`
- Modify: `nt_bridge/cli.py` register `desk-event`
- Create: `tests/test_desk_event_cli.py`

**CLI:**

```powershell
python run_nt.py desk-event --stage collect --status ok --run-id RID --detail "{\"n_events\":19}"
python run_nt.py desk-event --tail 20
```

- [ ] **Step 1: Tests for parse + tail**  
- [ ] **Step 2: Implement**  
- [ ] **Step 3: Commit**

```powershell
git commit -m "feat(cli): desk-event append and tail for desk_run_events"
```

**Acceptance:** Skill can emit events without inline python one-liners. If skipped, Task 2 still enough.

---

### Task 7: hold/dry end-to-end skill verification (D1)

**Files:**
- Modify: `.grok/skills/desk-run/SKILL.md` hold/dry table (if not complete in Task 4)
- Create: `tests/test_desk_run_helpers_smoke.py` extension OR manual checklist in `docs/superpowers/specs/...` 

**No ledger mutation in automated test.** Smoke:

```python
def test_hold_means_no_append_in_skill_text():
    text = Path(".grok/skills/desk-run/SKILL.md").read_text(encoding="utf-8")
    assert "hold" in text.lower()
    assert "append_pending" in text
    # hold path must say no append
    assert "no `append_pending`" in text or "no append_pending" in text.lower() or "unless `hold`" in text
```

- [ ] **Step 1: Assert skill text encodes hold/dry matrix**  
- [ ] **Step 2: Commit**

**Acceptance:** hold/dry cannot auto-log by skill law.

---

### Task 8: Lumina — parse desk_run_events (B1 UI)

**Repo:** `LuminaNT` (sibling)

**Files:**
- Create: `src/lib/deskRunEvents.ts`
- Create: `src/lib/deskRunEvents.test.ts`
- Modify: loader or path join to `data/state/desk_run_events.jsonl` if not auto-loaded

**Interfaces:**

```typescript
export type DeskRunEvent = {
  ts: string;
  run_id: string;
  stage: string;
  status: "ok" | "warn" | "error" | "skipped" | string;
  detail?: Record<string, unknown>;
  halt?: boolean;
};

export function parseDeskRunEventsJsonl(text: string): DeskRunEvent[];
export function lastRunEvents(events: DeskRunEvent[]): DeskRunEvent[];
export function currentStage(events: DeskRunEvent[]): DeskRunEvent | null;
```

- [ ] **Step 1: Vitest for parse + last run grouping**  
- [ ] **Step 2: Implement**  
- [ ] **Step 3: Wire file into TrackerSnapshot if needed (loader.rs / paths)** — only if jsonl not already in generic state load; prefer reading via existing state dir scan  
- [ ] **Step 4: Commit in LuminaNT**

```powershell
git commit -m "feat(ui): parse desk_run_events.jsonl for desk progress"
```

**Acceptance:** Pure parse tests pass; missing file → empty list (no crash).

---

### Task 9: Lumina — progress strip + place-ack queue (B2)

**Repo:** `LuminaNT`

**Files:**
- Modify: `src/components/layout/DeskStrip.tsx` and/or new `src/components/ops/DeskRunProgress.tsx`
- Modify: `src/components/research/ShortlistBoard.tsx` or Ops view for place-ack queue
- Modify: `docs` / HelpOverlay one line if needed

**UI behavior:**

1. **Progress:** last run’s stages as chips; red if `halt`; show `detail.n_events` on collect.  
2. **Place-ack queue:** bets where `result === "Pending"`; show match, selection, odds, stake, bet_id; button “Copy place-ack CLI” building:

```text
python run_nt.py place-ack --ids id1,id2
```

3. **ConfirmedPlaced** subsection: “On NT — still open risk”.  
4. No write tools.

- [ ] **Step 1: Implement components**  
- [ ] **Step 2: Manual smoke** — point at export root with sample jsonl + Pending rows  
- [ ] **Step 3: Commit + push LuminaNT**

```powershell
git commit -m "feat(ui): desk-run progress strip and place-ack queue"
```

**Acceptance:** Empty events / no pending → calm empty states; bridge banner still honest on Recommend.

---

### Task 10: Fidelity docs + integration checklist

**Files:**
- Modify: `docs/LUMINANT_LIMITATIONS.md` — matrix rows:

| Capability | Fidelity | Notes |
|------------|----------|-------|
| desk_run_events progress | Works with bridge semantics | `data/state/desk_run_events.jsonl` |
| Place-ack queue UI | Works with bridge semantics | Pending from data/bets.csv |

- Modify: design status → **Approved** if not already  
- Create: `docs/superpowers/sdd` progress stub optional

**Manual integration checklist (operator):**

1. `python run_nt.py assert-can-bet`  
2. Dry skill path with `hold` (no append) — events still written if orchestrator emits  
3. Real mini run with 1 research seat + mutator if room  
4. Lumina Refresh → progress + Pending queue  
5. place-ack still works  

- [ ] **Step 1: Doc updates**  
- [ ] **Step 2: Commit export**

```powershell
git commit -m "docs: Phase F fidelity matrix and operator checklist"
```

**Acceptance:** Limitations matrix matches shipped behavior; no P2 soft-refuse regressions claimed as “works fully”.

---

### Task 11: Full regression + dual push

**Files:** none (verification)

- [ ] **Step 1: Export tests**

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/ -q --tb=line
```

Expected: all green (or only skip network tests).

- [ ] **Step 2: LuminaNT tests**

```powershell
cd C:\Users\Sander\Documents\GitHub\LuminaNT
npm test -- --run
```

- [ ] **Step 3: Push both remotes** (if user wants public update)

```powershell
# export
git push origin master
# luminant
git push origin main
```

- [ ] **Step 4: Mark design Status: Implemented** in spec header

**Acceptance:** Green tests; remotes updated; operator path unbroken.

---

## Rollback / recovery

| Failure | Recovery |
|---------|----------|
| Bad Pending seats from mutator | `python run_nt.py abandon --ids … --reason not_placed` |
| Projection desync | Fix classic → `python run_nt.py refresh` |
| Events file corrupt | Delete `data/state/desk_run_events.jsonl` (non-critical) |
| Lumina crash on parse | Guard empty/malformed lines; ship fix |
| Skill too aggressive auto-log | Use `hold` until mutator contract fixed |

Existing: `migrate --confirmed-to-pending` if place-ack vocabulary drifts (if present in bridge).

---

## Spec coverage checklist (self-review)

| Spec requirement | Task |
|------------------|------|
| Sub-agent map A1 | Task 4 |
| Research seats A2 N≤4 | Task 5 |
| Mutation monopoly | Task 4–5 |
| desk_run_events B1 | Task 2, 6, 8 |
| Place-ack queue B2 | Task 9 |
| hold/dry D1 | Task 4, 7 |
| Dual-ledger CI D2 | Task 1, 11 |
| Board quality E1 | Task 3 |
| Lumina thin only | Task 8–9 |
| P2 deferred | Global constraints + Task 10 |
| No NT auto-place | Global + skill anti-patterns |
| sources=/NO_WEB= before log | Task 5 mutator |
| Rollback | Rollback section |

**Placeholder scan:** none intentional.  
**Order preserves usability:** Task 1 CI first; skill before Lumina; place-ack CLI unchanged throughout.

---

## Execution handoff

**Plan complete and saved to** `docs/superpowers/plans/2026-07-29-desk-run-subagents-phase-f.md`.

**Two execution options:**

1. **Subagent-Driven (recommended)** — fresh subagent per task, review between tasks  
2. **Inline Execution** — this session, batch with checkpoints  

**Do not start implementation until you explicitly approve this plan** (reply “approve plan” + option 1 or 2).
