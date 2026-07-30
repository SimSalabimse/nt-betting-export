---
name: desk-run
description: Primary daily desk orchestrator. Activate on /desk-run, “full run”, “daily desk run”, or when the operator supplies a kick-off window (from/to/live) for settle → learn → can_bet → collect → Stage 1–2 research → auto-log → PLACE_THESE. Requires from, to, live. Never auto-places on Norsk Tipping.
---

# Desk-run (primary daily entry)

**Single operator day path.** Skills remain the sole pick author. Classic `bet_log.csv` is SSOT. Bridge CLI is helpers only.

**Place mode B:** auto-log Pending + write `outbox/PLACE_THESE.md` + print place-ack checklist. **Never** submit tickets on the NT website/API.

## Phase F — sub-agents + mutation monopoly

| Stage | Owner | Side-effects |
|-------|--------|--------------|
| 0a–0c | **settle-learn** | settle + learn= table; edges only if `may_update_edges` |
| 0d | orchestrator | `assert-can-bet`; halt if exit 1 |
| 1 collect | **collect** | `run_nt.py collect`; empty → fail closed |
| 2 stage1 | **stage1-scan** | shortlist 8–15; **board quality gate** |
| 3 research | **research-seat** × **N ≤ 4** (parallel) | **none** on ledger — see `research-seat.md` |
| 4 portfolio | **portfolio** | proposal only; **no** append |
| 5–7 | **mutator** only | `append_pending` + refresh + PLACE_THESE — see `mutator.md` |
| 8 reply | orchestrator | operator sections |

**Mutation monopoly (hard):** research-seat and portfolio **must not** call `append_pending`, place-ack, abandon, or settle. Only the mutator step may append Pending after portfolio.

**Board quality gate:** after stage1 shortlist, evaluate with `nt_bridge.board_quality.assess_board(events, shortlist)`. If `action=rebuild_shortlist`, rebuild across market families (not 2× HUB-only when diversifying markets exist). Optional re-collect once if board thin.

### Phase F hard checklist (do not skip — fail closed)

Before **mutator** / auto-log, the orchestrator **must** have done all of:

1. **Collect honesty** — read CLI banner `--- collect honesty ---` (`n_events_raw_in_window_prematch`, live count, sports outside window). State in Stage 8 reply whether board is window-thin vs collect failure.  
2. **`assess_board`** — run Python `from nt_bridge.board_quality import assess_board` on structured events + shortlist `cat` tags; if `rebuild_shortlist`, rebuild once; do not mutator on HUB-only slip when diversify markets exist.  
3. **Research seats** — spawn **≥1 and ≤4** parallel research-seat subagents (or sequential seats with the same contract in `research-seat.md`) for the shortlist; each seat returns `sources=` or `NO_WEB=`. **If zero research seats ran → do not auto-log** (halt or `--hold` only).  
4. **Settlement sources (Stage 0c)** — for each settled bet this turn, best-effort `result_sources=https://…|…` **or** `NO_WEB_RESULT=…` in the learn= table / round file (not optional silent skip when tools work).  
5. **Duplicate open** — `append_pending` refuses `DUPLICATE_OPEN_REFUSED`; never force double-log.

**Events:** emit progress via:

```powershell
python run_nt.py desk-event --stage <start|settle|learn|can_bet|collect|stage1|research|portfolio|auto_log|place_these|done|halt> --status ok|warn|error|skipped [--detail "{...}"] [--halt]
```

Log path: `data/state/desk_run_events.jsonl`.

**hold / dry:**

| Mode | Research | append_pending | PLACE_THESE |
|------|----------|----------------|------------|
| normal | yes | **yes** (mutator) | final + bet_ids |
| `hold` | yes | **no** `append_pending` | proposed only |
| `dry=yes` | yes | **no** | proposed only |

## Required arguments

| Arg | Required | Meaning |
|-----|----------|---------|
| `from` | **Yes** | Kick-off window start Europe/Oslo (`HH:MM` or `YYYY-MM-DD HH:MM`) |
| `to` | **Yes** | Kick-off window end Europe/Oslo |
| `live` | **Yes** | `yes` \| `no` |
| `date` | No | Calendar day for HH:MM window (default: today Europe/Oslo) |
| `hold` | No | Research + PLACE_THESE only; **no** `append_pending` |
| `dry` | No | Same as hold for mutator (no append); still emit events |
| `odds` | No | Path to existing odds dump; skip collect (still after Stage 0) |

Example: `/desk-run from=14:00 to=23:00 live=yes`

**Halt immediately** if `from`, `to`, or `live` is missing. No silent default window.

## Stage order (hard law)

### 0a — Detect results update

- Read `nt-betting-tracker/inbox/results.txt` (also root `inbox/results.txt` junction).
- Dirty if any non-comment, non-blank body line exists (see `nt_bridge/results_dirty.py` helpers).
- Freeform multi-line blocks are the **default** user format (also pipe/CSV).

### 0b — Settle if updates

If dirty:

```powershell
python nt-betting-tracker/scripts/settle_from_results.py --archive
```

- Open-risk settle set: Result `Pending` **or** `ConfirmedPlaced` (not `Abandoned`).
- Re-read `bet_log.csv` + `current_bankroll.md`. Confirm open-risk count dropped.
- **MISS on any result line** → report; default **STOP** before collect.
- If results clean/empty → note “no settlements” and continue.

Then project state:

```powershell
python run_nt.py refresh
```

### 0c — Learning D (same turn as settle)

**Always** run **post-settlement-learning-reviewer** in the same turn as any settle batch (not optional, not deferred). Then **nt-learning-reviewer** if edges/tracker change.

#### Required: `learn=` classification table (hard)

After every settle batch (including zero-MISS clean settles), **before** Stage 0d `assert-can-bet`:

1. **Chat** — print a learning table with **one row per settled bet**, each with exactly one `learn=` token (never silent-skip; if no settles this turn, one-line “no settlements — learning N/A”).
2. **Round file** — the settlement round note under `nt-betting-tracker/rounds/` **must** include the same `learn=` table (Match | Selection | Result | P/L | learn= | edge allowed? | result_sources/NO_WEB_RESULT). Prefer the DESK_RUN learning section shape.
3. Do **not** proceed to collect / Stage 1 until (1) and (2) are done for that settle batch.

Classify each settled bet with exactly one:

| Token | Meaning | May update `sport_edges_and_filters.md` |
|-------|---------|----------------------------------------|
| `learn=process_miss` | Should have been knowable pre-match | **Yes** (additive, sample discipline) |
| `learn=unforeseeable` | Not fairly knowable / pure variance / late news | **No** |
| `learn=mixed` | Both | **Only process_miss half** |
| `learn=monitor` | Unclear / small sample | **No** hard edge |

**Edge gate (hard)** — use `nt_bridge.learning_tags.may_update_edges(learn)`:

```text
may_update_edges("process_miss") → True  (may propose additive edges)
may_update_edges("mixed")        → True  (process_miss half only)
may_update_edges("unforeseeable")→ False
may_update_edges("monitor")      → False
may_update_edges(None)           → False
```

```text
unforeseeable | monitor → no additive edges from that bet alone
process_miss            → may propose additive edges
mixed                   → may propose only process_miss clause
```

**Hard (when tools work):** post-match verification → every settled row in the learn= table must include `result_sources=https://…|…` **or** `NO_WEB_RESULT=timeout|no_results|offline|user_skip`. Freeform `results.txt` alone is not enough without one of these tokens in the round table.

**Notes path (optional):** prefer the round settlement file for `learn=` audit. If the classic log has an 8th Notes column, you may also append a short `learn=…` token via `settle_bet` additional_note or a Notes helper — **only when clean** (do not bloat Notes; Short Notes Rule). Round file remains the required SSOT for the classification table.

### 0d — can_bet halt

```powershell
python run_nt.py assert-can-bet
```

- Exit **0** → continue.
- Exit **1** (`can_bet` false/missing) → **STOP after learning** (no collect, no new picks). Still deliver Stage 0 + learning + halt reason in the reply.

Print remaining risk / daily cap from the command output (and `data/state/risk.json` if needed).

### 1 — Collect (unless `--odds`)

If `odds` path supplied: use that dump; skip network collect; rebuild structured odds if needed (`scripts/inbox_odds_to_structured.py` / refresh path).

Else:

```powershell
python run_nt.py collect --from <from> --to <to> --live <yes|no> [--date YYYY-MM-DD]
```

- Empty board / non-zero exit → **fail closed**; do **not** invent a board.
- Expect dump under `nt-betting-tracker/inbox/odds/current_odds_*.txt` with `Sport:`, `Kick-off:`, `Event:`.
- Structured: `data/odds/latest.json`, `artifacts/odds_structured.json`.

### 2 — Stage 1 rough EV scan

- Parse every market in the dump (`nt-betting-workflow` Stage 1).
- Flag rough positive EV (prob × odds > 1.05+) or misprices.
- Shortlist **8–15** candidates with rough EV + why. Never skip a major market category.
- **Board quality gate (Phase F):** run `assess_board` on structured events + shortlist (`cat` tags). If `rebuild_shortlist`, force diversify across TOTALS/BTTS/ML/HC/GAMES when those markets exist. If the dump is essentially HUB-only with no diversify markets, re-collect once or accept thin board honestly — **do not** invent non-board markets. Never silently ship 2× HUB football when other sports/markets are on the board.
- Web sources are **evidence**, not a reason to shrink the portfolio to fewer market types.
- Emit: `desk-event --stage stage1 --status ok|warn`.

### 3 — Stage 2 deep research + live web (**research-seat** × N≤4)

- Spawn parallel **research-seat** agents (see `research-seat.md`); cap **N ≤ 4**.
- Invoke **betting-value-calculator** for EV/stakes (orchestrator or seat).
- Best-effort live web per shortlisted seat.
- Before mutator, every candidate Notes string **must** append either:
  - `sources=https://…|https://…` — pipe-separated absolute https URLs, **or**
  - `NO_WEB=timeout|no_results|offline|user_skip`
- If both tokens appear, prefer `sources=`.
- Prefer **drop seat** over log without a sources token.
- Hard filters: max **2** per category; ≥ **2** sports/types; stake **≥ 10 NOK**; phase band + daily/portfolio caps; no doubles in 1A.
- **Research seats never append Pending.**
- Emit: `desk-event --stage research --status ok`.

### 4 — Portfolio

- Final place set only: min stake 10 NOK, diversification, daily/phase caps from `config.yaml` + `current_bankroll.md` / `risk.json`.
- Skills sole author — never invent Pending rows outside this research path.
- Portfolio agent: **proposal only** (no append).
- Emit: `desk-event --stage portfolio --status ok`.

### 5 — Auto-log via **mutator** (unless `--hold` / dry)

**Do not wait for “Confirm A”.** After Stage 2 portfolio is ready, mutator appends immediately unless `hold` / `dry` / user said do not log. See `mutator.md`.

**Learning mults (when n≥10 stable in `data/state/learning.json`):** mutator applies `nt_bridge.learning_mults.suggest_stake_nok` using sport/market/band `stake_mult` (clamp phase 10–12 NOK). Tag Notes with `learn_stake=` / `learn_mult_*`. Thin buckets stay ×1.0 → stake 10.

```powershell
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending <match_kickoff_date> <match> <selection> <odds> <stake> "p_model=…; EV=…; sources=https://…|…"
```

- **Date** = Kick-off calendar day from odds (script resolves when possible), **not** session “today”.
- One `append_pending` per seat; Result=`Pending`.
- Round notes → `nt-betting-tracker/rounds/YYYY-MM-DD_*.md`.
- If `--hold`: write PLACE_THESE / DESK_RUN with proposed portfolio only; **no** append.

### 6 — Refresh Lumina projection

```powershell
python run_nt.py refresh
```

Rebuilds `data/bets.csv` + `data/state/*` from classic SSOT. Operator may Refresh Data in LuminaNT.

### 7 — PLACE_THESE + place-ack checklist

Write (overwrite each run):

| Artifact | Path |
|----------|------|
| Place sheet | `outbox/PLACE_THESE.md` |
| Run checklist | `outbox/DESK_RUN_YYYY-MM-DD.md` (session calendar day Europe/Oslo) |

**Templates (copy structure from each run):**

- `docs/templates/PLACE_THESE_TEMPLATE.md` → fill → `outbox/PLACE_THESE.md`
- `docs/templates/DESK_RUN_TEMPLATE.md` → fill → `outbox/DESK_RUN_YYYY-MM-DD.md`

#### PLACE_THESE content

- Header: place on NT **manually**, then place-ack command.
- Table: Match | Selection | Odds | Stake | EV | Grade | bet_id (or row key) | Notes tokens.
- Empty portfolio: explicit NO BETS row (do not invent).

#### Place-ack checklist (always print in chat + DESK_RUN)

After operator places on Oddsen:

```text
python run_nt.py place-ack --ids <id>[,<id>…]
```

Include every newly logged Pending `bet_id` (from sync / ledger / PLACE_THESE table). If hold / no log: print proposed table only and omit live place-ack ids (or note “not logged — no place-ack yet”).

Abandon path (not placed):

```text
python run_nt.py abandon --ids <id> --reason not_placed
```

### 8 — Operator reply (mandatory sections)

End every desk-run turn with:

1. **Args** — from / to / live / date / hold / odds  
2. **Stage 0** — settled count (or none); MISS if any  
3. **Learning D** — required `learn=` table (chat + round file) per settled bet; edge proposals only if `may_update_edges` else “none”  
4. **can_bet** — true/false + remaining risk; halt reason if stopped  
5. **Collect meta** — n_events, dump path (or `--odds` path); or “skipped (halt)”  
6. **Portfolio** — table + bet_ids (or hold / empty)  
7. **Sources** — confirm each logged seat has `sources=` or `NO_WEB=`  
8. **Next** — place-ack command line with ids  

If halted early (MISS / can_bet / empty collect): still print learning + halt reason; skip collect/research/log.

## Sources rules (summary)

| Phase | Required token |
|-------|----------------|
| Stage 2 place | `sources=` **or** `NO_WEB=` before auto-log |
| Stage 0 results | `result_sources=` **or** `NO_WEB_RESULT=` best-effort |
| Learning | `learn=process_miss\|unforeseeable\|mixed\|monitor` per settled bet |

Auto-log does **not** skip Stage 2 web or sources tokens.

## Anti-patterns (never)

- Invent odds board when collect empty or failed  
- Wait for “Confirm A” before `append_pending` (unless `--hold` / user hold)  
- Auto-place or browser/API submit on Norsk Tipping  
- Silent default collect window  
- Skip learning print after settle  
- Update edges from `unforeseeable` / `monitor` alone  
- Hand-edit `data/bets.csv` as primary (refresh from classic)  
- Ops Recommend inventing Pending rows  

## Related skills

| Skill | Role under desk-run |
|-------|---------------------|
| `nt-betting-workflow` | Stage 1–2 narrative detail (sub-steps) |
| `betting-value-calculator` | EV / stakes |
| `nt-bet-log-manager` | append_pending / settle discipline |
| `nt-bankroll-tracker` | Equity / open risk verify |
| `post-settlement-learning-reviewer` | Stage 0c same-turn learning |
| `nt-learning-reviewer` | Edge tracker when process_miss allows |

For partial days (settle-only, research-only), you may use `nt-betting-workflow` alone — but **full day with window** → this skill.
