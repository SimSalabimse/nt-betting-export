# Desk-run Phase F — Sub-agents, safety rails, Lumina progress

**Date:** 2026-07-29  
**Status:** Implemented (Phase F v1)  
**Repos:** `nt-betting-export` (primary), `LuminaNT` (thin read-only UX)  
**Parent:** `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md` (complete)  
**Brainstorm choice:** Phase F full package (A1+A2 + mutation monopoly + D1/D2/E1 + B1/B2)

---

## 1. Problem

Hybrid desk-run is **operationally complete** but still fails under pressure in three ways:

1. **Monolithic context** — Stage 1 board + Stage 2 multi-sport research + portfolio + auto-log in one agent turn degrades research quality and reintroduces thin HUB-only slips.  
2. **Operator visibility gap** — Lumina shows bankroll/PLACE_THESE after the fact; no live stage progress or place-ack queue during the day.  
3. **Law drift risk** — without invariant tests and a hard mutation monopoly, parallel research agents could accidentally append Pending or skip `sources=` / halt rules.

Phase F addresses reliability and research quality **without** a second recommend brain, without NT auto-place, and without fake P2 capital/signals.

---

## 2. Goals & non-goals

### Goals

1. **Sub-agent desk-run** with clear contracts: settle-learn → can_bet → collect → stage1 → parallel research seats → portfolio → **mutator-only** auto-log → PLACE_THESE → reply.  
2. **Mutation monopoly** — only one path may call `append_pending` / write PLACE_THESE / drive place-ack checklist after portfolio.  
3. **Safety rails** — dry/hold end-to-end, dual-ledger invariant CI, HUB-only board quality gate.  
4. **Lumina thin UX** — read `desk_run_events.jsonl` + Pending queue; no invent bankroll rules.  
5. Preserve all hybrid hard laws (AGENTS.md, dual-ledger, learn= edge gate, fail-closed collect).

### Non-goals

- Capital unfreeze / unlock-secure / control-signals emit (remain soft-refuse; P2 backlog).  
- Learn mult proposals (remain locked until separate P2 design).  
- Engine `nt recommend` or Ops Recommend appending bets.  
- Automated Norsk Tipping placement.  
- Monorepo / submodule merge of Lumina + export.  
- Unbounded parallel research (hard cap **N ≤ 4** seats).  
- Lumina Agent **write** tools.

---

## 3. Architecture

```mermaid
flowchart TB
  OP["Operator /desk-run from to live"] --> ORCH["Orchestrator\n(desk-run skill main session)"]

  ORCH --> SL["settle-learn agent\n0a–0c"]
  SL --> CB["can-bet check\n0d assert-can-bet"]
  CB -->|can_bet false| HALT["STOP after learning"]
  CB -->|ok| COL["collect agent\nStage 1 CLI"]
  COL -->|empty| FAIL["FAIL CLOSED"]
  COL -->|ok| S1["stage1-scan\nshortlist 8–15"]
  S1 -->|HUB-only| GATE["board quality gate\nre-collect once or stop"]
  S1 --> PAR["parallel research-seat × N≤4"]
  PAR --> PORT["portfolio agent\nproposal only"]
  PORT -->|hold| HOLD["PLACE_THESE proposed only"]
  PORT -->|place B| MUT["mutator\nappend_pending + refresh\nPLACE_THESE + DESK_RUN"]
  MUT --> EV["desk_run_events.jsonl"]
  MUT --> OUT["outbox/PLACE_THESE.md"]
  MUT --> SYNC["data/* projection"]
  EV --> LUM["LuminaNT read-only\nprogress + place-ack queue"]
  OUT --> LUM
  SYNC --> LUM
```

### Unit boundaries

| Unit | Responsibility | Must not |
|------|----------------|----------|
| **Orchestrator** | Stage order, halt, spawn/join, Stage 8 reply | Skip learn=; skip sources rule |
| **settle-learn** | Freeform settle + learn= table + optional edges | Collect; append new bets |
| **collect** | Window collect; audit by_sport | Invent board |
| **stage1-scan** | Full market scan → shortlist | Append; final portfolio |
| **research-seat** | Deep research 1–3 candidates; sources\|NO_WEB | Any ledger mutation |
| **portfolio** | Diversify + caps + final set | Append |
| **mutator** | `append_pending` × seats; PLACE_THESE; DESK_RUN; refresh; events | Research judgment from scratch |
| **Lumina** | Display events + open Pending; Ops CLI | Invent picks / bankroll law |

### Data artifacts (export)

| Path | Writer | Reader |
|------|--------|--------|
| `data/state/desk_run_events.jsonl` | Orchestrator / mutator (append-only lines) | Lumina progress strip |
| `outbox/PLACE_THESE.md` | Mutator (or orchestrator on hold) | Operator + Lumina shortlist |
| `outbox/DESK_RUN_YYYY-MM-DD.md` | Mutator / orchestrator | Operator + Lumina |
| `nt-betting-tracker/bet_log.csv` | Mutator via safe_bet_log_edit only | SSOT |
| `data/bets.csv` | refresh/sync only | Lumina |

---

## 4. Agent contracts

### 4.1 Orchestrator (main session / desk-run skill)

| Field | Contract |
|-------|----------|
| **Inputs** | `from`, `to`, `live` (required); `date`, `hold`, `odds` optional |
| **Outputs** | Stage 8 chat sections; ensures artifacts exist |
| **Side-effects** | Spawns agents; may run CLI; **delegates** append to mutator |
| **Halt** | Missing from/to/live; settle MISS (default); can_bet false; collect empty; board gate fail after one retry |

### 4.2 settle-learn

| Field | Contract |
|-------|----------|
| **Inputs** | `inbox/results.txt`, open risk set |
| **Outputs** | Settled count; learn= table (one row per settled bet); edge proposals only if `may_update_edges` |
| **Side-effects** | `settle_from_results.py --archive` and/or bridge settle; optional edge md update |
| **Halt** | MISS line → report + recommend stop (orchestrator enforces) |

### 4.3 collect

| Field | Contract |
|-------|----------|
| **Inputs** | from/to/live/date or `--odds` path |
| **Outputs** | `ok`, `n_events`, `dump_path`, `by_sport` |
| **Side-effects** | Odds dump + structured JSON (existing collect) |
| **Halt** | `n_events==0` or exit≠0 → fail closed; do not wipe good board (existing collector law) |

### 4.4 stage1-scan

| Field | Contract |
|-------|----------|
| **Inputs** | structured odds / dump |
| **Outputs** | Shortlist 8–15 with rough EV + market family tags |
| **Side-effects** | Optional event lines only |
| **Halt** | After board quality gate fails |

**Board quality gate (E1):** If ≥90% of shortlist candidates are HUB-only **and** ≥2 sports with non-HUB markets exist on the board, reject shortlist and either (a) re-run collect enrichment once or (b) force shortlist rebuild across market families. Never ship 2× HUB-only portfolio when diversifying markets exist.

### 4.5 research-seat (parallel, N ≤ 4)

| Field | Contract |
|-------|----------|
| **Inputs** | 1–3 shortlist candidates + sport edges md + odds lines |
| **Outputs** | Per seat: match, selection, odds, p_model, EV, grade, cat, `sources=` **or** `NO_WEB=`, reject reason if drop |
| **Side-effects** | **None** on ledger |
| **Halt** | Drop seat if neither sources nor NO_WEB; never invent odds |

**Isolation:** Prefer `capability_mode=read-only` or general-purpose with explicit “no shell mutators” instruction. Worktrees optional (only if research writes temp files).

### 4.6 portfolio

| Field | Contract |
|-------|----------|
| **Inputs** | Researched seats + bankroll/risk + open pending |
| **Outputs** | Final ordered list (stake ≥10, max 2/cat, ≥2 sports/types, daily remaining) |
| **Side-effects** | None |
| **Halt** | Empty portfolio → NO BETS PLACE_THESE |

### 4.7 mutator

| Field | Contract |
|-------|----------|
| **Inputs** | Final portfolio; hold flag |
| **Outputs** | bet_ids; PLACE_THESE; DESK_RUN; place-ack command line |
| **Side-effects** | If not hold: `append_pending` per seat → `run_nt.py refresh` → write outbox + append events |
| **Halt** | hold → no append; any append must include sources\|NO_WEB in Notes |

---

## 5. desk_run_events.jsonl schema

Append-only JSON lines under `data/state/desk_run_events.jsonl`:

```json
{
  "ts": "2026-07-29T20:00:00Z",
  "run_id": "2026-07-29T20-desk",
  "stage": "collect",
  "status": "ok",
  "detail": {"n_events": 19, "by_sport": {"Football": 7}},
  "halt": false
}
```

| stage values | status |
|--------------|--------|
| `start`, `settle`, `learn`, `can_bet`, `collect`, `stage1`, `research`, `portfolio`, `auto_log`, `place_these`, `done`, `halt` | `ok` \| `warn` \| `error` \| `skipped` |

Lumina reads **tail** (last run_id or last 50 lines). Never invent progress client-side.

---

## 6. LuminaNT thin UX (B1 + B2)

Prefer export-side artifacts; Lumina patches minimal:

1. **Desk progress strip** (DeskStrip or Capital/Ops): parse `desk_run_events.jsonl` if present; show current stage + last halt reason.  
2. **Place-ack queue:** list `result in {Pending}` from bets with selection/odds/stake; CTA copy:

   `python run_nt.py place-ack --ids …`

3. **ConfirmedPlaced** shown separately as “on NT, open risk”.  
4. No new write tools for Agent.  
5. Keep soft-refuse capital/signals unchanged.

---

## 7. Safety rails

### 7.1 Dry / hold (D1)

| Mode | Research | append_pending | PLACE_THESE | events |
|------|----------|----------------|------------|--------|
| normal (place B) | yes | yes | final + ids | full |
| `--hold` | yes | **no** | proposed, no bet_ids or “not logged” | full through portfolio |
| dry (new optional `dry=yes`) | yes | no | proposed | full; mutator skipped |

Skill must default **auto-log** unless hold/dry (existing permanent rule).

### 7.2 Dual-ledger CI (D2)

pytest (export) must keep green:

| Test | Assert |
|------|--------|
| open risk | Pending + ConfirmedPlaced stakes; Abandoned excluded |
| recommend | zero mutation of bet_log / bets.csv |
| collect empty | exit 1; no board wipe of prior good dump when empty |
| refund map | UI/bridge refund → classic `Refunded` |
| place-ack | Pending → ConfirmedPlaced still open risk |
| abandon | frees open risk; P/L 0 |
| settle open set | settles ConfirmedPlaced too |
| progress fields | phase `progress_inside_phase` + `phase_state.equity_score` present after sync |
| mutator monopoly | documented; optional guard test if mutator helper script introduced |

### 7.3 Board quality (E1)

Implemented as orchestrator/stage1 rule (skill text + optional small Python helper reading `latest.json`). Fail closed toward re-scan, not toward inventing diversifying picks.

---

## 8. Integration with existing surface

| Existing | Phase F change |
|----------|----------------|
| `.grok/skills/desk-run/SKILL.md` | Stage map → agent roles; mutation monopoly; events; board gate |
| `run_nt.py` | Optional: `desk-run-events` is file-only; no new invent-recommend |
| `sync_to_luminant.py` | Unchanged dual-ledger; already emits progress fields |
| PLACE_THESE templates | Unchanged shape; mutator fills |
| AGENTS.md | Note Phase F orchestrator + mutator-only append |
| LUMINANT_LIMITATIONS.md | Desk progress + place-ack queue fidelity rows |
| P2 backlog | Still deferred |

---

## 9. Success criteria

1. Desk-run with ≥2 research seats can complete without research agents calling `append_pending`.  
2. Every auto-logged seat has `sources=` or `NO_WEB=`.  
3. Halt paths (MISS, can_bet, empty collect) still stop before new risk.  
4. After auto-log, PLACE_THESE has bet_ids and place-ack one-liner.  
5. `desk_run_events.jsonl` has stages through `done` or `halt`.  
6. Dual-ledger CI suite green.  
7. Lumina shows last run stage + Pending place-ack list after Refresh.  
8. HUB-only portfolio not shipped when non-HUB markets exist on board.

---

## 10. Rollback / recovery

| Failure | Recovery |
|---------|----------|
| Bad auto-log seats | `abandon --ids … --reason not_placed` |
| Projection desync | classic SSOT fix → `run_nt.py refresh` |
| Stuck ConfirmedPlaced | existing migrate / settle open set |
| Events file garbage | truncate or delete jsonl; non-critical |
| Parallel research partial | portfolio with fewer seats; never invent |

---

## 11. Doc updates required on implement

- `AGENTS.md` — Phase F one-pager (orchestrator / mutator)  
- `.grok/skills/desk-run/SKILL.md` — agent stage map  
- `docs/LUMINANT_LIMITATIONS.md` — progress + place-ack queue rows  
- Optional: `docs/templates/DESK_RUN_TEMPLATE.md` — events note  

---

## 12. Implementation order (preview — full plan after approval)

1. D2 invariant test pack (no behavior change).  
2. desk_run_events writer helper + skill emit points.  
3. desk-run skill rewrite (contracts, monopoly, board gate, hold/dry).  
4. Research-seat prompt template + N≤4 parallel pattern.  
5. Mutator checklist (script optional; skill-enforced ok for v1).  
6. Lumina: events strip + Pending queue.  
7. Integration dry-run on hold; then live auto-log once.  

**No production code ships until this design is approved and a writing-plans plan is approved.**

---

## 13. Spec self-review

| Check | Result |
|-------|--------|
| Placeholders | None intentional; P2 explicitly out of scope |
| Consistency | Mutation monopoly vs research-seat no-side-effects aligned |
| Scope | Phase F only; not monorepo/P2 capital |
| Ambiguity | N≤4 seats; board gate thresholds explicit; hold vs dry table explicit |
