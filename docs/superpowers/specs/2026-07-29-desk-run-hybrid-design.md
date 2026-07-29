# Desk-run hybrid host — end-to-end design

**Date:** 2026-07-29  
**Status:** Approved for implementation planning  
**Repos:** `nt-betting-export` (primary), `LuminaNT` (UI), port from `nt-desk` (collector only)  
**Approach:** Hybrid host (Approach 2) — skills brain + classic SSOT + bridge projection + native Oddsen collect  

---

## 1. Problem

The operator wants a single, reliable **day run** that:

1. Settles freeform results and learns correctly (process miss vs unforeseeable).  
2. Halts when betting is not allowed (after learnings).  
3. Collects Norsk Tipping odds for an **explicit** kick-off window (+ optional live).  
4. Runs Stage 1–2 with real sources for place decisions.  
5. Auto-logs portfolio and updates LuminaNT data.  
6. Produces PLACE_THESE + place-ack reminders (no automated placement on NT).  
7. Makes every Lumina chart/function work honestly toward **full engine parity** (phased).

Today these pieces are split across skills memory, manual odds paste, thin bridge stubs, and a collector that only lives in `nt-desk`.

---

## 2. Decisions (locked)

| Topic | Decision |
|-------|----------|
| Architecture | Hybrid host: export remains Lumina root + classic SSOT |
| Place meaning | **B** — auto-log + PLACE_THESE + place-ack reminders; **no** NT browser/API bet submission |
| Collect window | **E** — always supplied in skill/command (`from`, `to`, `live`); no silent default |
| Learning | **D** — structured `learn=` tags; only `process_miss` / process half of `mixed` may update edges |
| Run entry | **Grok skill only** as primary; CLI helpers underneath |
| Lumina success | **Full engine parity** via phased panel matrix (not fake FEH) |

---

## 3. Architecture

```text
Operator → /desk-run --from --to --live
                │
                ▼
        nt-betting-export
   ┌────────────────────────────────────┐
   │ Stage 0 settle + learning D        │
   │ can_bet halt                       │
   │ collect (port of nt-desk)          │
   │ Stage 1–2 skills research          │
   │ auto-log → safe_bet_log_edit       │
   │ refresh → sync_to_luminant         │
   │ PLACE_THESE + place-ack checklist  │
   └────────────────────────────────────┘
        │                    │
        ▼                    ▼
  bet_log.csv (SSOT)    data/* (Lumina projection)
```

### Unit boundaries

| Unit | Responsibility | Non-responsibility |
|------|----------------|--------------------|
| Collector | Oddsen pull → dump + structured JSON | Pick selection / stakes |
| Settle path | Freeform/pipe results → settle open risk | Invent results |
| `/desk-run` skill | Orchestrate stages, research, learning narrative, auto-log | Submit tickets on NT website |
| Bridge CLI | status, can_bet, settle, place-ack, collect, refresh | Sole recommend brain |
| LuminaNT | Display + Ops calling bridge | Bankroll SSOT |

### Non-goals

- Automated stake placement on Norsk Tipping.  
- Silent collect time windows.  
- Fake engine FEH metrics to simulate parity.  
- Big-bang re-home of SSOT to full `nt-betting-tracker` in this program.

---

## 4. Run skill contract (`/desk-run`)

### Required arguments

| Arg | Required | Meaning |
|-----|----------|---------|
| `from` | Yes | Kick-off window start Europe/Oslo (`HH:MM` or `YYYY-MM-DD HH:MM`) |
| `to` | Yes | Kick-off window end Europe/Oslo |
| `live` | Yes | `yes` \| `no` |
| `date` | No | Calendar day for window (default: today Europe/Oslo) |
| `hold` | No | If set: research + PLACE_THESE only; **no** `append_pending` |
| `odds` | No | Skip collect; use existing dump path (still after Stage 0) |

Example: `/desk-run from=14:00 to=23:00 live=yes`

### Stage order (hard law)

1. **0a** Detect results update (`results.txt` non-comment body and/or content vs last archive).  
2. **0b** If updates → freeform settle → bankroll verify.  
3. **0c** Same-turn learning D (classify + print; edges only if allowed).  
4. **0d** `can_bet` — if false → **STOP** after learning (no collect, no new picks).  
5. **1** Collect (unless `--odds`): window + live → `inbox/odds/current_odds_*.txt` + structured rebuild.  
6. **2** Stage 1 full scan → shortlist.  
7. **3** Stage 2 deep research + live web; Notes `sources=` or `NO_WEB=`.  
8. **4** Portfolio: min stake 10 NOK, max 2/category, ≥2 sports/types, daily/phase caps.  
9. **5** Auto-log Pending (unless `--hold`); Date = Kick-off match day.  
10. **6** `refresh` / `sync_to_luminant`.  
11. **7** Write `outbox/PLACE_THESE.md` + place-ack checklist with `bet_id`s.  
12. **8** Operator reply: Stage 0, learning, can_bet, collect meta, portfolio, sources, next place-ack.

### Halt rules

| Condition | Action |
|-----------|--------|
| Settle MISS on any result line | Report; default **stop** before collect |
| `can_bet: false` | Learning complete → stop |
| Collect empty | Fail closed; no invented board |
| Stage 2 no sources token | Do not auto-log that seat; prefer fewer picks |
| `--hold` | No append_pending |

### Outputs

- Odds dump + structured JSON  
- Updated `bet_log.csv` / `current_bankroll.md`  
- `rounds/*` settlement + portfolio notes  
- `outbox/PLACE_THESE.md`  
- Optional `outbox/DESK_RUN_YYYY-MM-DD.md` checklist artifact  
- Lumina `data/*` after refresh  
- Chat: learning block + place-ack command line  

### Place-ack (mode B)

Auto-log creates **Pending** open risk. Operator places on Oddsen manually, then:

```text
python run_nt.py place-ack --ids <id>[,<id>…]
```

Skill must always print Pending table + this command template.

---

## 5. Collector (native Oddsen)

### Port

| Source (`nt-desk`) | Destination (`nt-betting-export`) |
|--------------------|-------------------------------------|
| `ntdesk/collector.py` | Package/module under export (e.g. `nt_bridge/collector.py` or `collect/` package) |
| `docs/COLLECTOR.md` | `docs/COLLECTOR.md` (paths adapted) |
| `tests/test_collector_unit.py` | `tests/test_collector_*.py` |
| Rate/caps config | `config.yaml` (`collector:` / related) |

No runtime dependency on the nt-desk repo after port.

### CLI helper

```text
python run_nt.py collect --from … --to … --live yes|no [--date YYYY-MM-DD]
```

### Outputs

- `nt-betting-tracker/inbox/odds/current_odds_YYYY-MM-DD_HHMM.txt`  
- `data/odds/latest.json`, `artifacts/odds_structured.json`  
- `data/odds/collections/collection_*.json` (audit)  
- Dump must retain **`Sport:`**, **`Kick-off:`**, **`Event:`** for sport labels and match Date  

### Behavior

- Prematch: Kick-off in `[from, to]` Europe/Oslo.  
- Live: included only if `--live yes`.  
- Empty board: non-zero exit / skill halt.  
- Manual paste remains valid via desk-run `--odds`.  

### Compliance note

Public Oddsen content API as used by the web app; personal research; rate limits; structure may change; no feed redistribution. Document in COLLECTOR.md.

---

## 6. Sources + learning taxonomy D

### Placement (Stage 2)

- Best-effort live web per shortlist seat.  
- Notes require `sources=https://…|…` **or** `NO_WEB=timeout|no_results|offline|user_skip`.  
- Auto-log does not skip this requirement.  
- Prefer drop seat over log without token.  

### Results (Stage 0, same turn)

- Attempt post-match verification when tools allow → `result_sources=` or `NO_WEB_RESULT=`.  
- Required learning tag:

| Token | Meaning | May update `sport_edges_and_filters.md` |
|-------|---------|----------------------------------------|
| `learn=process_miss` | Should have been knowable pre-match | **Yes** (additive, sample discipline) |
| `learn=unforeseeable` | Not fairly knowable pre-match / pure variance / late news | **No** |
| `learn=mixed` | Both | **Only process_miss half** |
| `learn=monitor` | Unclear / small sample | **No** hard edge |

Storage: Notes tokens when practical; full narrative in `rounds/*`; optional `data/state/settlement_reviews.jsonl`.

### Edge gate (hard)

```text
unforeseeable | monitor → no additive edges from that bet alone
process_miss            → may propose additive edges
mixed                   → may propose only process_miss clause
```

Learning summary **must** appear in the operator chat every settle batch.

---

## 7. LuminaNT full engine parity (phased)

### Levels

- **P0 Live** — works now / first slice  
- **P1 Parity** — must work with desk-run data  
- **P2 Engine-grade** — capital/control-signals/learn mults as needed  
- **Out** — explicit non-goal  

### Matrix

| Area | Target | Definition |
|------|--------|------------|
| Dashboard equity / open risk / era-day Edge decay | P0 | Dual-ledger + era_start series |
| Equity / P-L / heatmaps | P0 | Match vs settlement day modes documented |
| Bets explorer + sport labels | P0 | Sport from odds SSOT |
| Odds board | P1 | Native collect feeds structured odds |
| PLACE_THESE / shortlist | P1 | Skill writes; Lumina shows open + notes |
| Evidence + sources + learn tags | P1 | Visible in evidence packs / notes |
| Coverage / deep queue | P1 | Skills shortlist semantics labeled; no fake FEH |
| Calibration | P1 | p_model on logged picks; rebuild on refresh |
| Learnings mults | P2 | Locked until sample; process_miss only influences proposals narrative |
| Ops SettleDesk / place-ack / abandon | P0–P1 | Freeform + banners |
| Ops Board / Ready | P1 | Post-collect board; ready = research completeness for shortlist |
| Ops Recommend | P1–P2 | **No invent bets**; show guidance / last PLACE_THESE; skills remain pick author |
| Capital unfreeze / control-signals | P2 | Implement or clearly unsupported |
| Agent write tools | Out | Read-oriented |

### Timestamp / chart field rules

| Field | Meaning |
|-------|---------|
| `date` | Match Kick-off calendar day (Europe/Oslo from odds) |
| Era-day charts | Settlement calendar day relative to `bankroll.era_start` (Day 1 = era_start) |
| Settlement-day charts | Europe/Oslo settlement day (prefer true settle timestamp when present) |

Do not force `created_at`/`updated_at` in a way that breaks era-day or settlement charts. Match-day charting uses `date`.

### Skills vs engine recommend

**Skills remain the sole author of positive place set** in this design. Engine-style Ops Recommend does not invent or append Pending rows.

---

## 8. Improvements explicitly in design

1. `outbox/DESK_RUN_YYYY-MM-DD.md` run checklist artifact.  
2. Results dirty detector (body/hash vs archive).  
3. can_bet preflight print (daily remaining, open risk, phase).  
4. Place-ack queue (Pending not acked).  
5. Keep `docs/LUMINANT_LIMITATIONS.md` matrix updated per parity slice.  

---

## 9. Risks and mitigations

| Risk | Mitigation |
|------|------------|
| NT API shape change | Unit tests + manual paste fallback |
| ToS / rate limits | Document; caps; personal use only |
| Daily cap ignored | Hard can_bet stop after learning |
| Over-learning | unforeseeable/monitor cannot write edges |
| Ledger corruption | Mutations only via safe_bet_log_edit; validate after run |
| Scope explosion | Ship collect + desk-run first; P2 capital later |

---

## 10. Implementation phases (for writing-plans)

**Phase A — Collector + desk-run skeleton**  
Port collector; `run_nt.py collect`; skill `/desk-run` stage order with halt; wire refresh.

**Phase B — Research + auto-log fidelity**  
Stage 1–2 rules; sources tokens; auto-log; PLACE_THESE; place-ack checklist; match Date.

**Phase C — Learning D**  
Tags; result sources; edge gate; chat learning block; optional settlement_reviews.jsonl.

**Phase D — Lumina P1 parity**  
Odds board from collect; Board/Ready/Recommend honesty; evidence/calibration; limitations doc.

**Phase E — Lumina P2**  
Capital unfreeze / control-signals / learn mult narrative as justified by sample.

---

## 11. Success criteria

One operator day:

```text
Update results.txt (freeform)
→ /desk-run from=… to=… live=…
→ settle + visible learnings
→ if can_bet: collect → research with sources → auto-log
→ PLACE_THESE + place-ack ids
→ Lumina Refresh: equity, era-day ROI, odds, evidence correct
→ place on Oddsen → place-ack
```

If `can_bet` false: learning still delivered; no collect; no new risk.

---

## 12. Spec self-review notes

- No TBD placeholders left for core path.  
- Place B vs “place on NT” consistently non-automated.  
- Window E consistently required on skill and collect CLI.  
- Full engine parity is **phased matrix**, not same PR as collector.  
- Ambiguity resolved: skills own picks; Ops Recommend does not invent.

---

## 13. Next step

User reviews this file. On approval → **writing-plans** skill produces implementation plan for Phase A→E (or agreed first slice).
