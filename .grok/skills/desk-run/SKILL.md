---
name: desk-run
description: Primary daily desk orchestrator. Activate on /desk-run, “full run”, “daily desk run”, or when the operator supplies a kick-off window (from/to/live) for settle → learn → can_bet → collect → coverage ledger → research → desk-pipeline → auto-log → PLACE_THESE. Requires from, to, live. Never auto-places on Norsk Tipping.
---

# Desk-run (coverage machine + urgent / later waves)

**Single operator day path.** Skills remain the sole pick author. Classic `bet_log.csv` is SSOT. Bridge CLI is helpers only.

**Place mode B:** auto-log Pending + write `outbox/PLACE_THESE.md` + print place-ack checklist. **Never** submit tickets on the NT website/API.

Specs: `docs/superpowers/specs/2026-08-12-coverage-machine-pipeline-design.md`, `docs/superpowers/specs/2026-08-12-urgent-later-waves-design.md`, `docs/superpowers/specs/2026-08-13-desk-run-u-clock-speed-design.md`, `docs/superpowers/specs/2026-08-17-desk-run-audit-before-seats-design.md`

## Constitution (operating law)

1. **The file is the job.** Every this-run collection event gets a place-or-reject row on the coverage ledger.
2. **Wave-2 finishes unread events in the current band**, not a ticket quota. It does **not** fire because `n_logged < 3`, remaining risk, or `rich_board`.
3. **0 pipeline survivors after a complete pass → one automated re-scan.** Still 0 → `full_coverage_empty` (legal, not celebrated).
4. **Every family stays eligible.** Thin products need more automated evidence, not a ban. ExactSets / corners / 1H compete when the floor is met.
5. **Same bar in a heater and a fade.** Recent family ROI does not raise, lower, or freeze anything.
6. **Auto-log stays.** Pipeline filters. Operator drops a bad seat after `PLACE_THESE` (`abandon` / do not place). No extra yes-gate.
7. **2–6 is a Stage 8 report, not a trigger.** One honest ticket after a finished file is a finished run.
8. **Clock is law.** Operator starts **15–20 min before first kick-off**. **Wave U** (urgent) hard **5 / ~7 min from collect**. **Wave L** (later) soft **8 / 12 min from L start** (after U PLACE_THESE is in chat) — not leftover time from collect. Two mutator pulses. A slip that arrives after urgent games have started is a process miss.

`quality_mode.json` **enabled** means: coverage ledger + these floors are ON. It does **not** mean any family is illegal.

## Time budget (urgent / later waves — 2026-08-13)

Two **independent** clocks. Print `elapsed_u=` (from collect) and `elapsed_l=` (**from L start**, not collect) in Stage 8.

Collect **once**. Then two research+log pulses.

| Pulse | Clock starts | Target | Stop |
|-------|--------------|--------|------|
| Collect + coverage + ledger INIT | collect | 45s | 90s |
| Stage 1c `machine_board` (optional) | after INIT | **2s** | **5s abort** |
| **Wave U** (urgent only) | collect | **5 min** | **~7 min** hard |
| **Wave L** (later only) | **L start** (after U PLACE_THESE is in the operator chat) | **8 min** | **12 min** soft |
| Wave-2 inside U | U clock | if time remains | 2 min |
| Wave-2 / re-scan inside L | L clock | only if **≥2 min** remain on L 12-min clock | 2 min |
| Pipeline + pack + mutator | that wave | 45s per pulse | 60s |

**N per wave:** `N = min(n_research_seats(n_band), 4)`. Do **not** spawn 5–8 seats. If `n_urgent=0`, skip Wave U seats, go Wave L.

**Wave U seat order:** live (KO ≤5 min ago) first, then soonest prematch KO.

**Skip Wave L if any of:** no later events · remaining risk <10 · phase max already full from U (1B: **4**) · hold/dry after U. Check `python -m nt_bridge.coverage_ledger --status --ledger PATH --remaining-risk N`.

**Stale at INIT:** KO **>5 min ago** (Europe/Oslo) → ledger auto-closes `untradable`. No research. `live=yes` still **collects** live; it does **not** mean place into a 51st-minute game.

**Do not reopen** Wave U `missing_evidence` in Wave L.

**Pass wait (not the same for U and L):**

| Wave | Seat writes JSON | Parent waits at most | Then |
|------|------------------|----------------------|------|
| **U** | **3:00** | **4 min — APPLY at T+4:00 even if seats are still running. Do not wait for a late “good” file.** | APPLY whatever exists |
| **L** | **8:00** | **8 min** target · **12 min** hard | APPLY whatever exists |

Missing seat file after that wait → orchestrator writes `missing_evidence` for that slice (not another agent). **Do not** apply the U 4-minute wait to L. Later KOs paid for an 8–12 minute dig.

**Wave-2 / re-scan vs clock:** if the trigger is true but remaining wall time is below the table, **do not spawn**. Close leftover unfinished rows **in this band** as `missing_evidence` and go to pipeline. Time-box close is **not** fail-closed. Fail-closed “skip wave-2 → no mutator” applies only when you had time and skipped anyway.

**Settle-learn:** if ≥3 matches just settled, orchestrator writes the `learn=` table in **<60s** (no 4-minute seats). Spawn settle-learn seats only when **≤2 matches** and ≥3 min remain before collect.

**Seat web:** U = **≤2 P1 pulls per event** (see `research-seat.md` vital pair). L = max 1–2 lookups, deeper ok. Scan quota `min(4, n_mid)` is **board lines**. U seats write at T+3:00. L seats write at T+8:00. Unread events on that seat → `missing_evidence`.

**Two mutator pulses:** auto-log after U pipeline and **print PLACE_THESE in chat** before starting L. Then again after L if L ran. Empty L after a real pass = `waveL_empty`, not a failed night if U logged.

**Do not** fold Stage 1c into the collect+INIT **45s / 90s** box. **Do not** steal Wave L’s 8 / 12 clock for `machine_board`. 1c is optional, CPU-only, **2s target / 5s hard abort**. Abort = no partial file + `machine_board=aborted`; seats continue. Card audit still stands.

## Canonical path (code is law)

```
collect (once; auto rates-prefetch unless --no-rates — audit rides along; do NOT call machine_board from collect)
  → python -m nt_bridge.board_coverage --collection … --json outbox/board_coverage_<stamp>.json
  → python -m nt_bridge.coverage_ledger --init --coverage … --out outbox/coverage_ledger_<stamp>.json
       (urgency on every row; stale closed untradable)
  → Stage 1c (optional, after INIT, before Wave U seat_pack):
       python -m nt_bridge.machine_board --collection … --rates outbox/rates_<stamp>.json --coverage outbox/board_coverage_<stamp>.json --out outbox/machine_board_<stamp>.json
       (--rates / --machine-board / --out default from collection stamp)
  → Wave U: python -m nt_bridge.seat_pack --collection … --band urgent --ledger LEDGER --out-dir outbox/seat_packs_<stamp>_U
       research-seat × N_u write outbox/research_seat_<ID>_<stamp>_U.json
       APPLY --wave U --seats-dir outbox --run-id <stamp>
       desk-pipeline --wave U --seats-dir outbox --run-id <stamp> --ledger PATH
       pack → auto-log → PLACE_THESE
  → Skip L? (no later / risk<10 / 1B full / hold|dry)
  → python -m nt_bridge.coverage_ledger --apply --ledger PATH --wave L
  → Wave L: python -m nt_bridge.seat_pack --collection … --band later --ledger LEDGER --out-dir outbox/seat_packs_<stamp>_L
       research-seat × N_l write outbox/research_seat_<ID>_<stamp>_L.json
       APPLY --wave L --seats-dir outbox --run-id <stamp>
       desk-pipeline --wave L --seats-dir outbox --run-id <stamp> --ledger PATH
       pack → auto-log again
```

Fail closed (no mutator): empty collect · unassigned after init · `wave2_should_run` and wave-2 skipped · assigned event with no seat row after the last pass · desk-pipeline not run.

`--no-rates` / prefetch fail / tennis `ok` card without `h2h_n_deduped`: print `audit_miss=`; **do not invent flags**; **do not** add this to the fail-closed list (night still completes). Orchestrator already prints the prefetch trap table (PR2) before seats — 1c is not required for that table. Missing/quarantined `machine_board` → `seat_pack` joins **card** `blocking_by_side` only. No new yes-gate. Never auto-place NT.

Honest empty (mutator no-ops, empty PLACE_THESE): `coverage_complete` · re-scan done **or** re-scan pool empty · 0 pipeline survivors.

**Mutation monopoly:** only the mutator step may `append_pending`. Research / portfolio never mutate the log.

## Required arguments

| Arg | Required | Meaning |
|-----|----------|---------|
| `from` | **Yes** | Kick-off window start Europe/Oslo |
| `to` | **Yes** | Kick-off window end Europe/Oslo |
| `live` | **Yes** | `yes` \| `no` — default operator intent is **prematch + live together** |
| `date` | No | Calendar day for HH:MM (default today Europe/Oslo) |
| `hold` / `dry` | No | Research + coverage + wave-2 + re-scan still run; mutator does not append |
| `odds` | No | Existing dump; skip collect (still after Stage 0) |

Halt if `from`, `to`, or `live` is missing. No silent default window.

Hold / dry / NT closed: coverage + Wave U research + wave-2 still run; mutator does not append. **Skip Wave L** after a hold/dry U pulse.

## Stage 0 — results → settle → learn → can_bet

**Both result files:** `inbox/results.txt` **and** `nt-betting-tracker/inbox/results.txt`. Sync with `nt_bridge.desk_tight.sync_dirty_results` (copy the dirty one onto the other) before settle. Tonight (2026-08-13) the tracker inbox was clean while the root inbox was dirty — settle saw nothing.

**Tight?** First KO in the window **<12 min** away (Europe/Oslo) **or** operator said “tight”. Helper: `nt_bridge.desk_tight.is_tight(now, first_ko, operator_tight=…)`.

### Tight path (KO <12 min)

0a. Sync dirty results (both paths) → settle first. Never scan new odds while unprocessed results sit.
0b. `python nt-betting-tracker/scripts/settle_from_results.py --archive` then `python run_nt.py refresh` then `python run_nt.py assert-can-bet`. Target **<45s**.
0c. **Skip** post-settlement-learning-reviewer and **do not run** `settle-learn-check` before collect.
0d. `can_bet=false` → STOP (no collect).
0e. NT hours same as below.
0f. After the **first** `PLACE_THESE` is printed in operator chat: write `learn=` table + `nt-betting-tracker/rounds/YYYY-MM-DD_settle_learn_<hhmm>.md`. `may_update_edges` only for `process_miss` / `mixed`. Never delay U for that.

Tight path (KO <12 min): **always run audit** (in 1a, inside collect). Run 1c only if the **5s abort** still leaves U write slack. Do **not** skip audit.

### Plenty of time (≥15 min to first KO)

0a. Dirty results on **either** inbox path → settle first.
0b. `python nt-betting-tracker/scripts/settle_from_results.py --archive` then `python run_nt.py refresh`
0c. **post-settlement-learning-reviewer** + settle-learn seats **one per unique match**. `settle-learn-check --n-settled N --n-matches M --n-seats M` exit 1 → do not collect. Print `learn=` table. If ≥3 matches just settled, orchestrator writes the `learn=` table in **<60s** (no 4-minute seats).
0d. `python run_nt.py assert-can-bet` — exit 1 → STOP after learning (no collect).
0e. NT closed ≈ 03:00–07:00 Europe/Oslo. **02:50 ≤ t < 06:00:** settle-only halt (no collect / no mutator) unless operator overrides. **06:00–07:00:** collect+research OK; mutator dry by default.

## Stage 1 — Collect (this-run SSOT)

```powershell
python run_nt.py collect --from <from> --to <to> --live <yes|no> [--date YYYY-MM-DD]
```

Empty / non-zero exit → fail closed. `--odds` skips network collect. Mutator re-locks prices from **this** collection only.

`collect` already calls `rates-prefetch` unless `--no-rates`. Card audit rides along in 1a. **Do not** call `machine_board` from collect.

## Stage 1b — Board coverage + ledger INIT

```powershell
python -m nt_bridge.board_coverage --collection <collection_*.json> --out outbox/board_coverage_<stamp>.md --json outbox/board_coverage_<stamp>.json
python -m nt_bridge.coverage_ledger --init --coverage outbox/board_coverage_<stamp>.json --out outbox/coverage_ledger_<stamp>.json
```

- Parse **ALL** events (not angle-hunt). Mid-band 1.45–2.80 is inventory, not a product ban.
- After init: **0 unassigned**; every row has `seat_id` (stale `"-"`, later deferred `"L"`). Any unassigned → fail closed.
- Print `n_urgent` / `n_later` / `n_stale`. Stale is already closed.
- `N_u = min(n_research_seats(n_urgent), 4)`. Football on the **urgent** slice still gets a seat.
- `rich_board` is **display only** — not a fill or wave-2 trigger.
- Print gap table (family/sport n from `bet_log.csv`) for learning context. It does **not** force a thin-family quota.

`assess_board`: rebuild a HUB-only shortlist when other families exist. Do not invent non-board markets.

## Stage 1c — optional `machine_board` (after INIT, before Wave U `seat_pack`)

```powershell
python -m nt_bridge.machine_board --collection <collection_*.json> --rates outbox/rates_<stamp>.json --coverage outbox/board_coverage_<stamp>.json --out outbox/machine_board_<stamp>.json
```

`--rates` / `--machine-board` / `--out` default from the collection stamp. Target **2s**, hard abort **5s**. On abort or exception: do not write a partial file; print `machine_board=aborted`; continue. No HTTP. Optional trap artifact — G1–G7 do **not** depend on it. `ev_machine` is never seat `p_model`.

## Stage 2 — Research seats

Spawn **N** research-seat subagents (`research-seat.md`) **per wave**. Wave U seats see **only urgent**. Wave L seats see **only later**. **Zero seats spawned in a wave that has events → no auto-log for that wave.** If both bands are empty (all stale), empty PLACE_THESE.

Each seat gets: this-run collection path · **band** (`urgent`|`later`) · coverage slice · `event_key` list · mid-band inventory (`seat_pack --band …`) · learning.json + edges for assigned sports.

Every assigned event: a **reject/place row** with `event_key` and a **closed** reason (or a placeable). Silence leaves the event `assigned` (unfinished).

Closed `reject_reason`: `no_mid_band` · `no_honest_ev` · `missing_evidence` · `untradable` · `already_open` · `not_packed` · `invalid_row`. Any other string or a missing reason = unfinished.

Place bar: **EV > 0** (`p_model × odds − 1`) for **every** family after floors. Match-path `sources=` or honest `NO_WEB=`. No TODAY DISCIPLINE floor hike. No explore-0.02 hunting license.

Floors (family stays legal if it fails):

| Who | Must have |
|-----|-----------|
| Every placeable | match, selection, odds, `p0`, `p_model`, `EV`, `cat` · sources/`NO_WEB=` · EV > 0 |
| Football goals | λ or xG; `cannot_estimate` / `prior_only` → not placeable; P1 host when rates claimed |
| ExactSets | ≥1 numeric 3-set / hold-serve / H2H-BO3 field **and n≥5**. Blog-only = `missing_evidence` |
| Corners / cards / 1H totals | team rate or period-goal numbers |
| MLB / WNBA totals | starter or pace/total number |
| HUB / ML | universal bar **plus** tennis line-side audit flags (`favorite_vs_h2h_dog` / `h2h_vs_form_conflict`; football HUB is not this gate) |

Football seat when FB is on the dump (prematch and/or live). Specialty seat when specialty markets exist. Structure-balance seat always. **No dog+HC autopilot.**

Seats never append. Apply:

```powershell
python -m nt_bridge.coverage_ledger --apply --ledger outbox/coverage_ledger_<stamp>.json --seats-dir outbox --run-id <stamp> --wave U
python -m nt_bridge.coverage_ledger --status --ledger outbox/coverage_ledger_<stamp>.json
```

Seats write `outbox/research_seat_<ID>_<stamp>_U.json` (Wave L: `_L.json`). Do **not** reuse untagged `_<stamp>.json` across pulses.

## Stage 3b — Wave-2 (finish the file)

**Fires** only if `--status` says `wave2_should_run` **inside the current band** (`wave=U` or `wave=L`):

- an event **in this band** is `unassigned` or `assigned` without a row, **or**
- a sport **in this band** has zero finished rows, **or**
- a row in this band is `invalid_row`

**Does not fire** because `n_logged < 3`, remaining daily risk, or `rich_board`. Does **not** pull later events into Wave U, or U `missing_evidence` into Wave L.

Spawn **2–4** new seats (hard max 8, not exceeding unfinished-in-band) on **only unfinished events in this band**. Max **one** wave-2 **per wave**. APPLY again.

**Fail closed:** trigger true, **≥120s remain**, and wave-2 skipped → **no mutator**.  
If **<120s remain:** do not spawn; close unfinished as `missing_evidence`; continue to pipeline.

## Stage 4 — desk-pipeline (only seat → ticket path)

```powershell
python run_nt.py desk-pipeline --seats-dir outbox --run-id <stamp> --wave U --ledger outbox/coverage_ledger_<stamp>.json
```

Wave L: `--apply --wave L` (no seats) **before** L research, then `--wave L` on APPLY and desk-pipeline.

Floors + honest-EV rank. **Not** `SUSPENDED_FAMILIES` as a hard zero. **Not** `enforce_core_share` as a reject. **Not** `EV × data_quality × maturity × (1 − repetition)` as a kill. **Not** learning `action=ban` on this path.

Match-sim stays advisory and **fail-closed on `prior_only` football goals**.

Then `--status --n-survivors <n>`. If `rescan_should_run` **and time remains** (U clock, or **≥2 min** on L soft clock):

- Pool **in:** `missing_evidence`; `invalid_row`; `no_mid_band` only if the event still has other listed markets.
- Pool **out:** finished `no_honest_ev` (p_model + p0 + sources/`NO_WEB=`); `untradable`; `already_open`; `not_packed`.
- Rank pool by **board facts** (data-rich sport, `n_mid_band`, core families), not seat EV. Up to **12** events, **2–3** seats. **Once.**
- APPLY + desk-pipeline again.

Wave-3 does not exist. Ticket count never retriggers wave-2 or re-scan.

## Stage 5–7 — Pack + mutator + PLACE_THESE

Walk pipeline survivors in honest-EV order. Take if: exact market+odds still on this-run collection · not `DUPLICATE_OPEN` / not a third open seat on the match · remaining daily risk ≥ 10 · phase max-per-round not full (1B: 4) · stake in phase band (10–15). Learning mults stay **×1.0** until tags parse on real leaves.

When the **next two** candidates are within **0.03 EV**, prefer a different `cat=` or sport. Shape gates that stay: no all-dog+HC slip when another structure cleared; homepage-only `sources=` refused.

Skipped survivors → ledger `rejected` / `not_packed` (finished; out of re-scan). Packed → `placed` (or would-have-appended on hold/dry).

**Auto-log immediately after each wave’s pipeline** unless `hold` / `dry` / NT closed / user said do not log. No Confirm-A. Wave U writes `PLACE_THESE` first; Wave L appends a second pulse if it ran.

```powershell
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending …
python run_nt.py refresh
```

Write `outbox/PLACE_THESE.md` + `outbox/DESK_RUN_YYYY-MM-DD.md`. Print place-ack ids.

0 survivors after coverage + re-scan → `full_coverage_empty` · empty PLACE_THESE · do not invent.

## Stage 8 — required fields

`elapsed_u=` · `elapsed_l=` · `n_urgent=` · `n_later=` · `n_stale=` · `wave=` · `waveL_empty=yes|no` · `wave_l_skip_reason=` · `coverage_complete` · `n_unfinished` · `wave2` · `rescan` · `n_survivors` · `n_logged` · `full_coverage_empty=yes|no` · reject-reason histogram · `collection_path=` · `n_h2h_inflated=` · `n_fav_vs_h2h_dog=` · `audit_miss=` · `machine_board=ok|missing|aborted` · `machine_board_ms=`

Also: Stage 0 / learning / can_bet / NT hours / n_seats_spawned / football seat ran? / sources confirm / place-ack line.

## Phase G (unchanged)

Max **2** open seats per match · dog+HC share check before append · homepage `sources=` refused · settle-learn one seat per match · min stake **10** · phase 1B band · daily cap · Date = kick-off calendar day.

```powershell
python run_nt.py portfolio-check --seats-json …
python run_nt.py settle-learn-check --n-settled N --n-matches M --n-seats M
```

## Ban: post-loss EV floor bumps

**Forbidden:** TODAY DISCIPLINE / “prefer ≥0.04 today” / any informal floor above **EV > 0**. Re-estimate `p_model` from match facts only.

## Anti-patterns (never)

- Invent a board when collect is empty
- Wait for Confirm A before `append_pending` (unless hold)
- Auto-place on Norsk Tipping
- Skip ledger INIT or leave `unassigned` after init
- Wave-2 because `n_logged < 3` / remaining risk / `rich_board`
- Skip wave-2 when `wave2_should_run` **and ≥120s remain**
- Skip the one re-scan when `rescan_should_run` **and ≥90s remain**
- Let Wave U exceed **~7 min** from collect
- Cut Wave L to the U 4-minute seat wait, or start the L clock at collect (L is **8 / 12 from L start**)
- Keep Wave L past the **12 min** soft stop **from L start**
- Wait more than **4 minutes** for **Wave U** seats (L wait is **8 / 12**)
- Wait past U **T+4:00** for a late seat file (APPLY what exists; ignore late JSON)
- Place a ticket whose kick-off was **>5 min ago** (stale — already closed at INIT)
- Spawn 5–8 research seats in one wave
- Reopen Wave U `missing_evidence` in Wave L
- Pack later events into a Wave U seat (`seat_pack --band urgent` only)
- Treat empty slip as process success (legal only as `full_coverage_empty`)
- Park ExactSets / corners / 1H / thin families
- Apply learning `ban` or core-share reject on desk-pipeline
- TODAY DISCIPLINE EV floor
- Homepage-only `sources=`
- Skip football seat when Football is on the dump
- Treat `live=yes` as live-only
- Mutate the log from a research seat
- Stale odds from a prior collect
- Expand collect+INIT **45s / 90s** to include Stage 1c
- Steal Wave L clock for `machine_board`
- Call `machine_board` from collect
- Invent `audit_miss` flags or fail-close the night on `--no-rates` / missing 1c
- Treat `ev_machine` / machine +EV as tickets / extra yes-gate

## Related

| Skill / doc | Role |
|-------------|------|
| `research-seat.md` | Seat contract + closed reject table |
| `mutator.md` | append_pending monopoly |
| `docs/QUALITY_MODE.md` | Floors, not parks |
| `nt-betting-workflow` | Partial days; full day with window → this skill |
| `betting-value-calculator` | EV / stakes |
| `post-settlement-learning-reviewer` | Stage 0c |

Events: `python run_nt.py desk-event --stage … --status ok|warn|error|skipped`
