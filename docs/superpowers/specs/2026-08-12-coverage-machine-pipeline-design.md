# Design: Coverage machine + one pipeline (Approach 2)

| Field | Value |
|-------|--------|
| **Title** | Coverage ledger, wave-2 on unfinished events, one empty-board re-scan, evidence floors (not parks), auto-log fill |
| **Date** | 2026-08-12 |
| **Status** | Approved in design dialogue — awaiting operator review of this file |
| **Repos** | `nt-betting-export` |
| **Approach** | 2 — coverage machine + existing `desk-pipeline` (no third brain) |
| **Parents** | `2026-07-29-desk-run-subagents-phase-f-design.md`, `2026-08-06-desk-run-full-board-coverage-design.md`, `2026-08-07-soft-cycle-break-evidence-rep-design.md`, `2026-08-11-stage2-research-quality-probability-design.md` |
| **Overrides on conflict** | Aug 6 **hybrid volume ≥3 logged**; Aug 12 quality-mode **family parks** / `empty slip = success`; desk-run **wave-2 if n_logged < 3**; **exploration quota** (≥ half shortlist thin) |
| **Does not override** | Mutator monopoly · auto-log · min stake 10 · phase 1B band · daily cap · max 2 open/match · homepage `sources=` refuse · no TODAY DISCIPLINE EV-floor hike · no auto-place on NT · `bet_log.csv` SSOT · BE-first `p0` |

---

## 1. Problem

Post-reset live book (28 Jul–12 Aug 2026):

- 3–5 Aug: 33 tickets, **+42% ROI**, equity 521 → 662. Low run count, mid-price HUB + ExactSets, mean claimed EV **+6.2%**, hit **69%**.
- 8 Aug: equity **peak 681**.
- 9–12 Aug: HUB **1–6 (−51)** and ExactSets **0–4 (−44)** at *higher* claimed EV (**+7.4%**), hit **42%**. Almost the entire −100 giveback.

Two failures, not one:

1. **Unread file.** Agents researched a slice of 40–60 event dumps. Wave-2 was wired to `n_logged < 3`, so it *invented tickets* instead of opening unread matches.
2. **Factory, then over-correction.** Winning templates were industrialized. Quality mode (12 Aug) then **parked** those families and treated empty slip as success — the opposite error (leave a data-backed line on the table; stop looking).

Heater/loser brakes and hard parks treat a small sample as law. That is the same trap as the factory.

---

## 2. Operating law (C)

1. **The file is the job.** Every collection event gets a place-or-reject row.
2. **Wave-2 finishes unread events**, not a ticket quota.
3. **0 placeables after a complete pass → one automated re-scan.** Still 0 → `full_coverage_empty` (legal, not celebrated).
4. **Every family stays eligible.** Thin products need more *automated evidence*, not a ban.
5. **Same bar in a heater and a fade.** Recent family ROI does not raise, lower, or freeze anything.
6. **Auto-log stays.** Pipeline filters. Operator drops a bad seat after `PLACE_THESE` (`abandon` / do not place). No extra yes-gate.
7. **2–6 is a report**, not a trigger. One honest ticket after a finished file is a finished run.

---

## 3. Goals and non-goals

### Goals

| ID | Goal |
|----|------|
| G1 | Machine-readable **coverage ledger** — one row per this-run collection event |
| G2 | Wave-2 **only** when the ledger is unfinished (or a sport has zero finished rows) |
| G3 | Exactly **one** re-scan when coverage is complete and pipeline placeables = 0 |
| G4 | `desk-pipeline` is the only seat → ticket path; **floors not parks** |
| G5 | Auto-log packed survivors; ticket count never retriggers research |
| G6 | Delete contradictory volume / explore / suspend / empty=success sentences from skills + quality-mode code |
| G7 | Pytest proves G1–G5 without live NT |

### Non-goals

| ID | Non-goal |
|----|----------|
| NG1 | Auto-place on Norsk Tipping |
| NG2 | Per-family pricing engines (ExactSets Poisson, corners model) — later project |
| NG3 | Freeze/delete of unused `nt/` recommend brain — separate workstream |
| NG4 | Shadow book / CLV / weekly calibration product — separate workstream |
| NG5 | Heater brake, loser ice, or hard family cool-down |
| NG6 | Operator veto on `p_model` / EV before append |
| NG7 | Changing min stake, phase 1B band, daily cap, or Equity formula |
| NG8 | New `nt/` module or a second recommend brain |
| NG9 | Rewarding empty slip as process success |

---

## 4. Architecture

No third brain. Extend the path that already runs:

```
collect (this-run SSOT)
  → board_coverage.build_coverage
  → coverage ledger INIT          (new)
  → research seats (existing N table, event slices)
  → ledger APPLY
  → wave-2 IFF unfinished         (replaced trigger)
  → desk-pipeline                 (floors, not parks)
  → re-scan IFF complete && 0 survivors && not yet run
  → desk-pipeline again if re-scan ran
  → mutator pack / auto-log
```

New code lives in `nt_bridge` (thin `coverage_ledger.py` plus hooks in `board_coverage`, `quality_mode`, `desk/shortlist_pipeline`, CLI). Skills become a short constitution that **points at** that path.

`nt/` recommend, `research_gates`, and `outbox/_finalize_*.py` are **not** on this path.

---

## 5. Coverage ledger

### 5.1 Identity

`event_key` = `"{sport}|{kickoff}|{event}"` using the same label helpers as `board_coverage` (`_event_label`, sport, kickoff/start).

Init copies every event from `build_coverage(...)["events"]`. After `assign_event_slices`, every row must have a `seat_id`. Any `unassigned` after init is a **code bug**: fail closed before research is treated as done.

### 5.2 Schema (`coverage_ledger_v1`)

Artifact: `outbox/coverage_ledger_<stamp>.json`  
Pointer: `data/state/coverage_last.json`

```text
run_id, collection_path, n_events
events[]:
  event_key, match, sport, kickoff, is_live
  seat_id                  # null only before init completes (illegal after)
  status                   # unassigned | assigned | rejected | placed
  reject_reason            # required if rejected; closed set below
  placeable_ids[]          # seat candidate ids if they offered a line
  n_mid_band, families_present[]
counts: {unassigned, assigned, rejected, placed}
coverage_complete: bool    # no unassigned, no assigned-without-row
sports_missing_finished: []  # sports on collect with zero rejected|placed
wave2_ran: bool
rescan_ran: bool
full_coverage_empty: bool
```

**Closed `reject_reason` set:**

| Reason | Meaning |
|--------|---------|
| `no_mid_band` | No outcome in 1.45–2.80; event may still have other markets |
| `no_honest_ev` | Looked; `p_model` + `p0` + sources/`NO_WEB=` present; EV ≤ 0 |
| `missing_evidence` | Would be a candidate; evidence floor not met |
| `untradable` | Line gone, live unreadable, not on this-run collection |
| `already_open` | Duplicate / max-per-match |
| `not_packed` | Placeable cleared the floor; packing stopped (risk / round full / lost the 0.03 mix). **Finished.** Out of re-scan pool. |
| `invalid_row` | Missing reason, empty, or `not_my_sport` — **does not count as finished** |

Any other string, or a missing reason, leaves status `assigned` (unfinished).

### 5.3 APPLY

Seats must return, for every assigned `event_key`, either:

- a placeable (`match`, `selection`, `odds`, `p0`, `p_model`, `EV`, `cat`), or
- a reject with a closed-set reason

Silence → stays `assigned`. `placed` is set only after mutator successfully appends (or, on `hold`/`dry`, after packing would have appended). Pipeline drops do **not** mark `placed`; they stay `rejected` with `missing_evidence` / `no_honest_ev` as appropriate. Survivors packing skips (risk / round / mix) → `rejected` / `not_packed` so the file stays **complete** and wave-2 does not re-open them.

---

## 6. Wave-2 and re-scan

These are different machines. Mixing them is how `n_logged < 3` became ticket invention.

### 6.1 Wave-2 — finish the file

**Fires** after pass-1 APPLY if any of:

- an event is `unassigned` or `assigned`
- a sport on this collect has zero events in `rejected` | `placed`
- a row is `invalid_row`

**Does not fire** because `n_logged < 3`, remaining daily risk, or `rich_board`.

**Does:** spawn 2–4 new seats (same hard max 8 as pass-1, not exceeding remaining unfinished count). They receive **only unfinished events**. If football is on the dump and has no finished FB rows, those events go here. Max **one** wave-2. APPLY again.

**Fail closed:** trigger true and wave-2 skipped → **no mutator**.

### 6.2 Re-scan — 0 after a full pass is suspicious

**Fires** only if all of:

- `coverage_complete`
- pipeline survivors = 0
- `rescan_ran` is false

**Pool in:** `missing_evidence`; `invalid_row`; `no_mid_band` **only if** the event still has listed markets outside mid-band.

**Pool out:** `no_honest_ev` that already has `p_model` + `p0` + match-path sources or honest `NO_WEB=`; `untradable`; `already_open`; `not_packed`.

**Rank the pool by board facts, not seat EV:** data-rich sport (football, baseball, …), `n_mid_band`, core families present. Take up to **12** events, **2–3** seats. **Once.** Then APPLY + pipeline again.

After re-scan the ledger is final for this run:

- still 0 survivors → `full_coverage_empty` · empty `PLACE_THESE` · Stage 8 reject histogram · **not** called success
- ≥1 survivor → packing (section 8)

Ticket count never retriggers wave-2 or re-scan. Wave-3 does not exist.

### 6.3 Caps

| Rule | Value |
|------|--------|
| Wave-2 | 0 or 1 |
| Re-scan | 0 or 1 |
| Hold / dry / NT closed | coverage + wave-2 + re-scan still run; mutator does not append |

`rich_board` remains a **display** flag on the coverage map. It is not a fill or wave-2 trigger.

---

## 7. Pipeline bar (floors, not parks)

`python run_nt.py desk-pipeline` remains the only seat JSON → placeable path.

### 7.1 Two layers

1. **Evidence floor (hard).** Fail → `missing_evidence` or `no_honest_ev`. Family stays legal. Wave-2 / re-scan may retry.
2. **Rank survivors** by honest `EV = p_model × odds − 1`. Highest first. `data_quality` is a **gate**, not a multiplier that zeros a good line.

### 7.2 Floors (code-checkable)

| Who | Must have |
|-----|-----------|
| Every placeable | match, selection, odds, `p0`, `p_model`, `EV`, `cat` · match-path `sources=` **or** `NO_WEB=` · `EV > 0` |
| Football goals (HUB / 1X2 / BTTS / TOTALS / DNB / team totals) | λ or xG; explicit `cannot_estimate` / `prior_only` → **not placeable**. P1 host in sources when rates are claimed |
| ExactSets | ≥1 numeric 3-set / hold-serve / H2H-BO3 field. A preview blog is not enough |
| Corners / cards / 1H totals | team rate or period-goal numbers |
| MLB / WNBA totals | starter or pace/total number |
| HUB / ML (any sport) | universal bar only — no essay gate. If they cannot write `p_model` from match facts they already fail EV / `prior_only` |

If the numbers are present, ExactSets **competes with HUB**. Place bar is **EV > 0** for every family (no lower “explore 0.02” hunting license).

Match-sim stays advisory and **fail-closed on `prior_only` football goals** (missing data, not a park).

### 7.3 Delete from this path

- `SUSPENDED_FAMILIES` as a hard zero in `score_candidate`
- `enforce_core_share` as a **reject** (70% core dropping a data-backed exotic)
- `EV × data_quality × maturity × (1 − repetition)` as a kill formula
- Learning seats writing `action=ban` from last week’s P/L onto the desk path
- `repetition_penalty` as a reject

`quality_mode.json` **`enabled` means:** coverage ledger + these floors are ON. It does **not** mean “ExactSets illegal until calibration recovers.”

Core vs thin is a **fill preference** (section 8), not a veto.

---

## 8. Auto-log and the 2–6 fill

Pipeline survivors only. Mutator appends immediately unless `hold` / `dry` / NT closed. No Confirm-A. Operator drops after the fact.

### 8.1 Packing

Walk survivors in EV order. Take a seat if all hold:

- this-run collection still has that **exact** market + odds (price lock unchanged)
- not `DUPLICATE_OPEN` / not a third open seat on the same match
- remaining daily risk ≥ 10 and phase max-per-round not full (1B: 4)
- stake in phase band (10–15). **Learning mults stay ×1.0** until `learn_sport` / `cat=` parse on real leaves — no silent 1.1 from `NA`

Stop when the list is empty or risk/round is full.

**2–6 is a Stage 8 report, not a trigger.** `n_logged < 3` does not start wave-2.

### 8.2 Soft mix

When the **next two** candidates are within **0.03 EV**, prefer a different `cat=` or sport. If the exotic is clearly best and cleared the floor, it goes on the slip.

Shape gates that **stay:** no all-dog+HC slip when another structure cleared; homepage-only `sources=` refused.

### 8.3 Empty vs almost empty

| After coverage + re-scan | Action |
|--------------------------|--------|
| 0 survivors | `full_coverage_empty` · empty `PLACE_THESE` · do not invent |
| 1+ survivors | auto-log what packing accepts · `PLACE_THESE` + place-ack ids |

### 8.4 Stage 8 (required fields)

`coverage_complete` · `n_unfinished` · `wave2` · `rescan` · `n_survivors` · `n_logged` · `full_coverage_empty=yes|no` · reject-reason histogram · `collection_path=`

---

## 9. Skill and doc rewrite

`.grok/skills/desk-run/SKILL.md` is cut to a short constitution that points at:

`board_coverage` → coverage ledger → seats → wave-2 / re-scan CLI → `desk-pipeline` → mutator.

Leftover “≥3 or miss”, “empty slip = success”, “ExactSets suspended”, or “wave-2 if n_logged < 3” in that file after implementation is a **spec bug**.

Also align (delete or one-line pointer, no stacked amendments):

- `docs/QUALITY_MODE.md`
- `desk-run/research-seat.md` (reject table must use closed reasons + `event_key`)
- `AGENTS.md` daily-order bullets that repeat the old volume quota
- `quality_mode.py` / `market_family.py` park lists as **hard zeros**

**Keep unchanged:** collect + price lock · mutator monopoly · auto-log · min 10 · phase 1B · daily cap · max 2/match · no TODAY DISCIPLINE · no auto-place · football on the dump still gets a seat (coverage, not a product ban).

---

## 10. CLI

```powershell
python -m nt_bridge.coverage_ledger --init --coverage outbox/board_coverage_<stamp>.json --out outbox/coverage_ledger_<stamp>.json
python -m nt_bridge.coverage_ledger --apply --ledger PATH --seats-dir outbox
python -m nt_bridge.coverage_ledger --status --ledger PATH
# status JSON includes: coverage_complete, unfinished_keys, sports_missing_finished,
# wave2_should_run, rescan_should_run, rescan_pool_keys
```

`run_nt.py desk-pipeline` unchanged as the name; scoring semantics change per section 7.

Orchestrator fail-closed if `--status` says `wave2_should_run` and no wave-2 seats ran, or `rescan_should_run` and re-scan was skipped.

---

## 11. Fail-closed vs honest empty

**No mutator:**

- collect empty / non-zero collect exit
- `unassigned` after ledger init
- wave-2 required and skipped
- assigned event with no seat row after the last research pass that was supposed to finish it
- `desk-pipeline` not run

**Honest empty (mutator no-ops, empty PLACE_THESE):**

- `coverage_complete`
- re-scan done **or** re-scan pool empty
- 0 pipeline survivors

---

## 12. Tests

`tests/test_coverage_ledger.py` (new) plus updates to `tests/test_quality_mode.py` / `tests/test_board_coverage.py`. No live NT.

| ID | Assert |
|----|--------|
| T1 | 60-event coverage → 0 `unassigned` after init; every row has `seat_id` |
| T2 | Pass-1 leaves 8 `assigned` → `wave2_should_run` true |
| T3 | `n_logged=2` with `coverage_complete` → `wave2_should_run` false |
| T4 | Complete coverage + 0 placeables + thin rejects → `rescan_should_run` true; second status after `rescan_ran` → false |
| T5 | ExactSets + numeric 3-set field + EV>0 **survives** pipeline |
| T6 | Same family with only a blog URL → `missing_evidence`, not `suspended_family` |
| T7 | 1 pipeline survivor → packing logs 1; does not set `wave2_should_run` |
| T8 | `reject_reason=suspended_family_quality_mode` must not be produced |
| T9 | `no_honest_ev` with p0/p_model/sources is **out** of re-scan pool |
| T10 | Invalid / missing reject reason → event stays unfinished |

---

## 13. Implementation order (for the later plan, not this spec)

1. Ledger schema + init/apply/status + T1–T3, T10  
2. Wave-2 / re-scan flags + T4, T9  
3. Pipeline floors (un-park, EV rank) + T5, T6, T8  
4. Packing report + T7  
5. Skill / QUALITY_MODE / AGENTS rewrite to this constitution  
6. Full pytest on the new module + existing quality/board tests  

Do not ship skill rewrite before T5/T6/T8 — otherwise agents still obey parks in code.

---

## 14. Explicit decisions (no ambiguity)

| Topic | Decision |
|-------|----------|
| Empty slip culture | Not success. Legal only as `full_coverage_empty` |
| Ticket target | Report 2–6; never a trigger |
| Place bar | EV > 0 after floors; no explore-0.02 quota |
| ExactSets / corners / 1H | Eligible if floor met |
| Recent ROI | Ignored for gates and rank |
| Operator | Auto-log; drop after the fact |
| `rich_board` | Display only |
| Learning `ban` | Not applied on desk-pipeline |
| Mults | ×1.0 until tags parse |
| Event identity | `sport\|kickoff\|event` |
| Re-scan rank | Board facts, not claimed EV |
| Wave-3 | Does not exist |

---

## 15. Out of scope follow-ups (do not sneak into this plan)

- Per-family models (Approach 3)
- Dual-brain freeze of `nt/`
- Shadow book / CLV dashboard
- Syncthing conflict purge
- `sport_edges` diary → 2-page card
- Raising stakes at 580–750
