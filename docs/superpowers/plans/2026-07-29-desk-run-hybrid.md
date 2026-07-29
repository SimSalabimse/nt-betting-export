# Desk-run Hybrid Host Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make `nt-betting-export` a complete hybrid desk: native Oddsen collect, `/desk-run` skill (settle → learn → can_bet halt → collect → research → auto-log → Lumina refresh → PLACE_THESE + place-ack), learning taxonomy D, and phased Lumina engine-parity honesty.

**Architecture:** Classic skills remain the recommend brain; `bet_log.csv` is SSOT; `nt_bridge` + `run_nt.py` expose collect/assert-can-bet/refresh; collector is a self-contained port of `nt-desk/ntdesk/collector.py` with **required** kick-off window + live flag; Lumina reads `data/*` only.

**Tech Stack:** Python 3.11+, pytest, urllib (collector), PowerShell ops, Grok skills (`.grok/skills/`), LuminaNT (React) for UI-only P1/P2 slices.

**Spec:** `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md` (commit `503813f`)

## Global Constraints

- **Place mode B:** auto-log + PLACE_THESE + place-ack reminders; never automate Norsk Tipping ticket submit.
- **Collect window E:** `--from`, `--to`, `--live yes|no` always required (skill + CLI); no silent default window.
- **Learning D:** `learn=process_miss|unforeseeable|mixed|monitor`; only process_miss / process half of mixed may update `sport_edges_and_filters.md`.
- **Run entry:** Grok skill primary; CLI helpers only.
- **Min stake 10 NOK;** max 2 per category; ≥2 sports/types; phase 1A bands; daily risk from `config.yaml` + risk.json.
- **Date** = Kick-off calendar day from odds; era-day charts use `bankroll.era_start`.
- **Skills sole pick author;** Ops Recommend must not invent Pending rows.
- **Personal-use only** for Oddsen content API; rate limits; document ToS residual risk.
- Prefer TDD; commit after each task; do not commit unrelated dirty ledger/odds files with feature commits unless the task owns them.

## File map (planned)

| Path | Responsibility |
|------|----------------|
| `nt_bridge/collector.py` | Ported Oddsen collector (self-contained; no ntdesk import) |
| `nt_bridge/commands/collect.py` | CLI: `run_nt.py collect --from --to --live` |
| `nt_bridge/commands/assert_can_bet.py` | CLI: exit 0/1 on `can_bet` |
| `nt_bridge/cli.py` | Register `collect`, `assert-can-bet` |
| `config.yaml` | `collector:` block |
| `docs/COLLECTOR.md` | Ops + ToS notes |
| `tests/test_collector_unit.py` | Offline collector unit tests |
| `tests/test_collect_cli.py` | CLI arg validation / empty fail |
| `tests/test_assert_can_bet.py` | Exit codes |
| `nt_bridge/learning_tags.py` | Parse/validate `learn=` tokens; edge-gate helper |
| `tests/test_learning_tags.py` | Tag + edge gate |
| `.grok/skills/desk-run/SKILL.md` | Full `/desk-run` orchestrator skill |
| `AGENTS.md` | Point to desk-run as daily law |
| `nt-betting-tracker/playbook.md` | Checklist align |
| `.grok/skills/nt-betting-workflow/SKILL.md` | Cross-link desk-run |
| `outbox/PLACE_THESE.md` / `outbox/DESK_RUN_*.md` | Skill-written artifacts (runtime) |
| `docs/LUMINANT_LIMITATIONS.md` | Update matrix after P1 |
| `LuminaNT` (separate repo, Phase D/E) | Board/Ready/Recommend honesty only when export bridge ready |

---

### Task 1: Collector pure helpers (TDD, no network)

**Files:**
- Create: `nt_bridge/collector.py` (start with pure functions only)
- Create: `tests/test_collector_unit.py`
- Test: `tests/test_collector_unit.py`

**Interfaces:**
- Produces: `frac_to_decimal(up, down) -> float | None`, `selection_odds(sel: dict) -> float | None`, `parse_markets(markets: list) -> list[dict]`, `format_nt_dump(events: list[dict]) -> str` (must emit `Sport:`, `Kick-off:`, `Event:`)

- [ ] **Step 1: Write failing tests** (copy intent from nt-desk tests)

```python
# tests/test_collector_unit.py
from nt_bridge.collector import frac_to_decimal, selection_odds, parse_markets, format_nt_dump

def test_frac_to_decimal():
    assert frac_to_decimal(1, 1) == 2.0
    assert frac_to_decimal(4, 5) == 1.8

def test_selection_odds_fields():
    assert selection_odds({"priceup": 4, "pricedown": 5}) == 1.8
    assert selection_odds({"currentpriceup": 1, "currentpricedown": 1}) == 2.0

def test_parse_markets():
    mk = parse_markets([{
        "name": "HUB",
        "selections": [
            {"name": "Home", "priceup": 4, "pricedown": 5},
            {"name": "Uavgjort", "priceup": 5, "pricedown": 2},
            {"name": "Away", "priceup": 3, "pricedown": 1},
        ],
    }])
    assert len(mk) == 1 and len(mk[0]["outcomes"]) == 3

def test_format_dump_has_sport_kickoff_event():
    events = [{
        "idfoevent": "1",
        "event": "Home - Away",
        "home": "Home",
        "away": "Away",
        "sport": "Football",
        "kickoff": "2026-07-28T18:00:00+02:00",
        "is_live": False,
        "markets": [{
            "market": "HUB",
            "outcomes": [
                {"outcome": "Home", "odds": 1.8},
                {"outcome": "Uavgjort", "odds": 3.5},
                {"outcome": "Away", "odds": 4.2},
            ],
        }],
    }]
    dump = format_nt_dump(events)
    assert "Sport: Football" in dump
    assert "Event: Home - Away" in dump
    assert "Kick-off:" in dump
    assert "HUB" in dump
```

- [ ] **Step 2: Run tests — expect FAIL**

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python -m pytest tests/test_collector_unit.py -v
```

Expected: import/collection errors.

- [ ] **Step 3: Implement pure helpers in `nt_bridge/collector.py`**

Port from `C:\Users\Sander\Documents\GitHub\nt-desk\ntdesk\collector.py` the functions: `frac_to_decimal`, `selection_odds`, `selection_name`, `market_name`, `parse_markets`, `format_nt_dump`, plus any small helpers they need. **Do not** import `ntdesk.*`. Inline `utc_now` as:

```python
def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
```

Kick-off in dump must be human form `YYYY-MM-DD HH:MM` when parsing ISO kickoff (match existing export dumps).

- [ ] **Step 4: Run tests — expect PASS**

```powershell
python -m pytest tests/test_collector_unit.py -v
```

- [ ] **Step 5: Commit**

```powershell
git add nt_bridge/collector.py tests/test_collector_unit.py
git commit -m "feat(collector): pure NT dump helpers ported from nt-desk"
```

---

### Task 2: Explicit window filter + collect_all write paths

**Files:**
- Modify: `nt_bridge/collector.py`
- Modify: `tests/test_collector_unit.py`
- Modify: `config.yaml` (add `collector:` block)

**Interfaces:**
- Produces: `parse_oslo_hhmm(s: str, day: date) -> datetime`, `filter_events_by_kickoff(events, start: datetime, end: datetime) -> list`, `collect_all(cfg, *, window_from: str, window_to: str, live: bool, day: str | None = None, mode_network: bool = True) -> dict`
- Consumes: pure helpers from Task 1
- Paths (export): dump → `ROOT/nt-betting-tracker/inbox/odds/current_odds_{day}_{HHMM}.txt` and `ROOT/inbox/odds/` if junction; structured → `data/odds/latest.json`, `artifacts/odds_structured.json`, audit → `data/odds/collections/collection_{stamp}.json`

- [ ] **Step 1: Failing tests for window filter (no network)**

```python
from datetime import datetime, timezone, timedelta
from nt_bridge.collector import filter_events_by_kickoff, parse_oslo_window

CEST = timezone(timedelta(hours=2))

def test_filter_events_by_kickoff_inclusive():
    events = [
        {"event": "A - B", "kickoff": "2026-07-29T13:00:00+02:00", "markets": []},
        {"event": "C - D", "kickoff": "2026-07-29T20:00:00+02:00", "markets": []},
        {"event": "E - F", "kickoff": "2026-07-29T23:30:00+02:00", "markets": []},
    ]
    start = datetime(2026, 7, 29, 14, 0, tzinfo=CEST)
    end = datetime(2026, 7, 29, 23, 0, tzinfo=CEST)
    out = filter_events_by_kickoff(events, start, end)
    names = [e["event"] for e in out]
    assert "C - D" in names
    assert "A - B" not in names
    assert "E - F" not in names

def test_parse_oslo_window_hhmm():
    start, end = parse_oslo_window("14:00", "23:00", day="2026-07-29")
    assert start.hour == 14 and end.hour == 23
```

- [ ] **Step 2: Run — expect FAIL**

```powershell
python -m pytest tests/test_collector_unit.py::test_filter_events_by_kickoff_inclusive tests/test_collector_unit.py::test_parse_oslo_window_hhmm -v
```

- [ ] **Step 3: Implement window helpers + `collect_all` skeleton**

1. Port network pieces from nt-desk: `RateLimiter`, `call_api`, `normalize_event`, `collect_live`, `collect_prematch` (adapt prematch to use **explicit** `start/end` instead of only `compute_prematch_window` default horizon).  
2. After collecting events, always `filter_events_by_kickoff` for prematch; live events included only if `live=True`.  
3. `collect_all` signature:

```python
def collect_all(
    cfg: dict[str, Any],
    *,
    window_from: str,
    window_to: str,
    live: bool,
    day: str | None = None,
) -> dict[str, Any]:
    """
    Required window_from/window_to (HH:MM or YYYY-MM-DD HH:MM) Europe/Oslo.
    live: include live markets.
    Returns meta dict with ok, n_events, dump_path, error?.
    """
```

4. Write dump to export inbox odds path with name `current_odds_{YYYY-MM-DD}_{HHMM}.txt`.  
5. Also write structured JSON via existing layout (or call `scripts/inbox_odds_to_structured.py` after dump). Prefer: write dump then invoke structured rebuild function.

6. Add to `config.yaml`:

```yaml
collector:
  enabled: true
  api_url: "https://www-opr1.sport2.norsk-tipping.no/services/content/get"
  rate_limit_seconds: 0.15
  max_workers: 8
  max_prematch_events: 200
  max_live_events: 80
  region: "1355"
  include_live_default: false  # CLI/skill still must pass live explicitly
```

- [ ] **Step 4: Offline test for empty write**

Add test that `format_nt_dump([])` is empty-ish and a pure function `write_collect_outputs(events, root, stamp)` writes files under `tmp_path` (monkeypatch ROOT). No network.

```python
def test_write_collect_outputs(tmp_path, monkeypatch):
    from nt_bridge import collector as col
    monkeypatch.setattr(col, "ROOT", tmp_path)
    (tmp_path / "nt-betting-tracker" / "inbox" / "odds").mkdir(parents=True)
    (tmp_path / "data" / "odds").mkdir(parents=True)
    (tmp_path / "artifacts").mkdir(parents=True)
    meta = col.write_collect_outputs(
        [{
            "idfoevent": "1", "event": "H - A", "sport": "Football",
            "kickoff": "2026-07-29T18:00:00+02:00", "is_live": False,
            "markets": [{"market": "HUB", "outcomes": [{"outcome": "H", "odds": 1.9}]}],
        }],
        window_from="14:00",
        window_to="23:00",
        live=False,
    )
    assert meta["ok"] is True
    assert meta["n_events"] == 1
    assert Path(meta["dump_path"]).is_file()
```

- [ ] **Step 5: Run unit tests PASS**

```powershell
python -m pytest tests/test_collector_unit.py -v
```

- [ ] **Step 6: Commit**

```powershell
git add nt_bridge/collector.py tests/test_collector_unit.py config.yaml
git commit -m "feat(collector): explicit kickoff window filter and write paths"
```

---

### Task 3: CLI `collect` + required args

**Files:**
- Create: `nt_bridge/commands/collect.py`
- Modify: `nt_bridge/cli.py` (add to KNOWN_COMMANDS, subparser)
- Create: `tests/test_collect_cli.py`
- Create: `docs/COLLECTOR.md`

**Interfaces:**
- CLI: `python run_nt.py collect --from 14:00 --to 23:00 --live yes|no [--date YYYY-MM-DD]`
- Exit 2 if missing required args; exit 1 if collect ok=False or n_events==0; exit 0 on success
- Prints dump path and n_events

- [ ] **Step 1: Failing CLI test**

```python
# tests/test_collect_cli.py
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def test_collect_requires_args():
    r = subprocess.run(
        [sys.executable, "run_nt.py", "collect"],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert r.returncode != 0
    assert "from" in (r.stderr + r.stdout).lower() or "required" in (r.stderr + r.stdout).lower()
```

- [ ] **Step 2: Run — FAIL**

```powershell
python -m pytest tests/test_collect_cli.py::test_collect_requires_args -v
```

- [ ] **Step 3: Implement command**

```python
# nt_bridge/commands/collect.py
def run(argv: list[str] | None = None) -> int:
    # argparse: --from, --to, --live {yes,no}, --date optional
    # load config.yaml
    # meta = collector.collect_all(...)
    # if not meta.get("ok") or meta.get("n_events", 0) == 0: return 1
    # print summary; return 0
```

Register in `cli.py`: add `"collect"` to `KNOWN_COMMANDS` and wire subparser + dispatch like `settle`.

- [ ] **Step 4: Write `docs/COLLECTOR.md`** from nt-desk COLLECTOR.md adapted to export paths + required window/live.

- [ ] **Step 5: Tests PASS + commit**

```powershell
python -m pytest tests/test_collect_cli.py tests/test_collector_unit.py -v
git add nt_bridge/commands/collect.py nt_bridge/cli.py tests/test_collect_cli.py docs/COLLECTOR.md
git commit -m "feat(cli): run_nt.py collect with required from/to/live"
```

---

### Task 4: CLI `assert-can-bet`

**Files:**
- Create: `nt_bridge/commands/assert_can_bet.py`
- Modify: `nt_bridge/cli.py`
- Create: `tests/test_assert_can_bet.py`

**Interfaces:**
- `python run_nt.py assert-can-bet` → exit 0 if `risk.json` can_bet true; exit 1 if false/missing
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

### Task 5: Learning tags module (taxonomy D)

**Files:**
- Create: `nt_bridge/learning_tags.py`
- Create: `tests/test_learning_tags.py`

**Interfaces:**

```python
LEARN_VALUES = frozenset({"process_miss", "unforeseeable", "mixed", "monitor"})

def parse_learn_token(notes: str) -> str | None:
    """Return learn value from notes or None."""

def may_update_edges(learn: str | None) -> bool:
    """True only for process_miss or mixed."""

def format_learn_note(learn: str, result_sources: list[str] | None = None) -> str:
    """learn=…; result_sources=url|url  or NO_WEB_RESULT=…"""
```

- [ ] **Step 1: Tests**

```python
from nt_bridge.learning_tags import parse_learn_token, may_update_edges, format_learn_note

def test_parse_learn():
    assert parse_learn_token("p_model=0.5; learn=process_miss;") == "process_miss"
    assert parse_learn_token("learn=unforeseeable") == "unforeseeable"

def test_edge_gate():
    assert may_update_edges("process_miss") is True
    assert may_update_edges("mixed") is True
    assert may_update_edges("unforeseeable") is False
    assert may_update_edges("monitor") is False
    assert may_update_edges(None) is False

def test_format_learn_note():
    s = format_learn_note("process_miss", ["https://example.com/a"])
    assert "learn=process_miss" in s
    assert "https://example.com/a" in s
```

- [ ] **Step 2: Implement + PASS + commit**

```powershell
python -m pytest tests/test_learning_tags.py -v
git add nt_bridge/learning_tags.py tests/test_learning_tags.py
git commit -m "feat(learning): process_miss edge gate and learn= tokens"
```

---

### Task 6: Results dirty detector helper

**Files:**
- Create: `nt_bridge/results_dirty.py`
- Create: `tests/test_results_dirty.py`

**Interfaces:**

```python
def results_body_nonempty(path: Path) -> bool:
    """True if any non-comment, non-blank line exists."""

def results_needs_processing(path: Path) -> bool:
    """Alias: body nonempty (archive clears body after --archive)."""
```

- [ ] **Step 1: Tests** with temp results.txt (comments only → false; freeform block → true)

- [ ] **Step 2: Implement + commit**

```powershell
python -m pytest tests/test_results_dirty.py -v
git add nt_bridge/results_dirty.py tests/test_results_dirty.py
git commit -m "feat: detect unprocessed freeform results body"
```

---

### Task 7: `/desk-run` skill (primary orchestrator)

**Files:**
- Create: `.grok/skills/desk-run/SKILL.md`
- Modify: `AGENTS.md` (daily order points to desk-run)
- Modify: `.grok/skills/nt-betting-workflow/SKILL.md` (link: full day → desk-run)
- Modify: `nt-betting-tracker/playbook.md` (one paragraph: desk-run entry)

**Interfaces (skill contract — agent-facing, not Python):**

Required: `from`, `to`, `live`  
Optional: `date`, `hold`, `odds`

Stage order exact copy from spec §4.

- [ ] **Step 1: Write SKILL.md** with:

1. YAML frontmatter name `desk-run`, description triggers: `/desk-run`, “full run”, “daily desk run”.  
2. Required args table.  
3. Numbered stages 0a–8 with exact shell commands:

```powershell
python nt-betting-tracker/scripts/settle_from_results.py --archive
python run_nt.py refresh
python run_nt.py assert-can-bet
# if exit 1 → STOP after learning
python run_nt.py collect --from … --to … --live yes|no
# Stage 1–2 research (skills narrative + Firecrawl)
# auto-log via safe_bet_log_edit append_pending …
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

### Task 9: Settle path — append learn tags on settle (optional Notes)

**Files:**
- Modify: `nt-betting-tracker/scripts/safe_bet_log_edit.py` (`settle_bet` optional note already exists)
- Modify: `.grok/skills/post-settlement-learning-reviewer/SKILL.md` (if present under export `.grok/skills`)
- Modify: `.grok/skills/desk-run/SKILL.md` Stage 0c steps

**Behavior:**
- After freeform settle, agent classifies each bet and may re-open notes via settle additional_note or round file only if CSV Notes hard to update post-settle.
- Prefer: round settlement file **must** include `learn=` table; optionally append to Notes with a small helper:

```python
# optional in safe_bet_log_edit or new script
def append_note_token(date, match, selection, token: str) -> None:
    """Append ; token to Notes for matching row (7→8 col aware)."""
```

- [ ] **Step 1: Test append_note_token** if implemented  
- [ ] **Step 2: Wire desk-run Stage 0c** to require learn table in chat + round file  
- [ ] **Step 3: Edge gate reminder** in post-settlement skill: call out `may_update_edges`  
- [ ] **Step 4: Commit**

```powershell
git commit -m "feat(learning): desk-run Stage 0 requires learn= classification"
```

---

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

### Task 11: Lumina P1 honesty (export docs + bridge first)

**Files:**
- Modify: `docs/LUMINANT_LIMITATIONS.md` (matrix → desk-run + collect live)  
- Modify: `nt_bridge/commands/research.py` if Board/Ready can point at latest odds + PLACE_THESE  
- Modify: `nt_bridge/commands/recommend.py` — ensure message says skills PLACE_THESE only, zero mutations  

**Behavior:**
- Board: if structured odds exist, print path + event count; else tell operator to run collect/desk-run.  
- Ready: print open pending count + how many have `sources=` vs `NO_WEB` in notes.  
- Recommend: print guidance + last `outbox/PLACE_THESE.md` excerpt if present; **never** append_pending.

- [ ] **Step 1: Tests for recommend still zero mutations** (existing `test_recommend_invariant.py` must stay green)  
- [ ] **Step 2: Soft improvements to board/ready text**  
- [ ] **Step 3: Update limitations matrix**  
- [ ] **Step 4: Commit**

```powershell
git commit -m "feat(bridge): Board/Ready/Recommend honesty for desk-run parity P1"
```

---

### Task 12: LuminaNT UI copy (P1) — separate repo

**Files (LuminaNT repo):**
- Modify: `src/views/Ops.tsx` and/or Board/Ready labels if they say “engine” misleadingly  
- Modify: docs in LuminaNT if any  

**Constraint:** Only label/skills-mode honesty + ensure Odds view reads structured files; no engine port in this task.

- [ ] **Step 1: Grep LuminaNT for “FEH” / “engine shortlist” user-visible strings**  
- [ ] **Step 2: Replace with classic_skills / desk-run wording where false**  
- [ ] **Step 3: Commit in LuminaNT repo**

```powershell
cd C:\Users\Sander\Documents\GitHub\LuminaNT
git add -A
git commit -m "docs(ui): skills/desk-run honest labels for board/ready/recommend"
```

---

### Task 13: Phase E placeholders as explicit backlog (no fake impl)

**Files:**
- Create: `docs/superpowers/specs/2026-07-29-luminant-p2-backlog.md`

List only:
- capital unfreeze / unlock-secure  
- control-signals emit  
- learn mult proposals when n≥10 and process_miss  

Each line: “Not in Phase A–D; implement only with real bridge behavior.”

- [ ] **Step 1: Write backlog file**  
- [ ] **Step 2: Commit**

```powershell
git add docs/superpowers/specs/2026-07-29-luminant-p2-backlog.md
git commit -m "docs: Lumina P2 capital/control-signals backlog (no fake stubs)"
```

---

## Spec coverage checklist

| Spec section | Tasks |
|--------------|-------|
| Architecture hybrid host | 1–4, 7 |
| Collect native + window E | 1–3 |
| `/desk-run` skill | 7–8 |
| can_bet halt | 4, 7 |
| Learning D + sources | 5, 9 |
| Auto-log place B | 7–8 |
| PLACE_THESE + place-ack | 7–8 |
| Freeform results | 6, 7 (existing settle_from_results) |
| Lumina P1 | 11–12 |
| Lumina P2 | 13 (backlog only) |
| DESK_RUN artifact | 8 |
| COLLECTOR docs / ToS | 3 |

## Plan self-review

- No TBD steps; collector port references concrete source file and function list.  
- `collect_all` signature uses required window/live consistently.  
- Skills remain pick author; recommend invariant preserved in Task 11.  
- P2 not faked—backlog only.

---

## Execution handoff

Plan complete and saved to `docs/superpowers/plans/2026-07-29-desk-run-hybrid.md`.

**Two execution options:**

1. **Subagent-Driven (recommended)** — fresh subagent per task, review between tasks  
2. **Inline Execution** — this session with executing-plans and checkpoints  

**Which approach?**
