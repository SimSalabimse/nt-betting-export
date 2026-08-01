# NT Betting Tracker — Grok Build + LuminaNT bridge

Always follow this AGENTS.md by the letter.

## Daily order (mandatory)

**Primary entry:** skill **`desk-run`** (`/desk-run`, “full run”, “daily desk run”).  
**Required every full day:** `from`, `to`, `live` (no silent default window). Optional: `date`, `hold`, `dry`, `odds`.

**Phase F:** desk-run may spawn sub-agents for research (N≤4); only the **mutator** step may `append_pending`. Progress: `data/state/desk_run_events.jsonl` via `python run_nt.py desk-event …`. Spec: `docs/superpowers/specs/2026-07-29-desk-run-subagents-phase-f-design.md`.

**Learning mults (v2 tree):** `data/state/learning.json` nests **markets under each sport** (`sports.football.markets["Match result (HUB)"]`). Stake× / EV unlock at **n≥10 per leaf** (thin leaf stays ×1.0 — no sport→market fallback). **Odds bands stay global.** No global market mash. **Auto-log:** `append_pending` always calls `resolve_mults` from `learning.json` (stake + `learn_*` Notes tags). Spec: `docs/superpowers/specs/2026-07-31-sport-market-learning-tree-design.md`.

**Phase F enforcement:** `append_pending` refuses open duplicates (`DUPLICATE_OPEN_REFUSED`). Collect prints window honesty banner. Desk-run must **spawn research-seat subagents (N=2–4)** + `assess_board` + settlement `result_sources=`/`NO_WEB_RESULT=` before auto-log. **Zero seats spawned → no auto-log.** After settles: **spawn settle-learn seats** (one per settled bet) before collect. See desk-run SKILL hard checklist + `settle-learn-seat.md`.

**Odds SSOT:** every desk-run **must** collect (or explicit `--odds`) **this turn**; mutator re-locks prices from that collection only. No stale boards.

**Learnings in research:** shortlist/research seats **must** open `data/state/learning.json` + `sport_edges_and_filters.md`. Mults auto-apply at append via `resolve_mults` (n≥10 leaves).

**Exploration mandate (early sample):** every full desk-run prints a **gap table** (n by market family/sport), prefers **≥1 zero/thin** placeable seat (n&lt;3) when EV ≥ ~0.02+ with sources, and must not fill 2× familiar family while another thin placeable sits unused.

**Selection law (playbook restored):** Web = **sources/evidence only**, not a veto vs sharp books. Place when honest **EV &gt; 0** after research (stake ≥10); aim **2–6** quality seats when risk allows. Empty/1-bet on a full board when several +EV seats exist = process miss. **No dog+HC autopilot** — balance fav/mid/totals with underdogs. **Match-specific sources only** (no homepage fakes). **DNB ≠ Dobbelsjanse ≠ HUB.** See desk-run SKILL “Selection law”.

Full path (skill orchestrates; CLI helpers only):

1. **Stage 0** — results first → settle → same-turn learning D → `assert-can-bet` (halt after learning if exit 1)
2. **Collect** — `python run_nt.py collect --from … --to … --live yes|no` (unless `--odds`)
3. **Stage 1–2** — research with live web → `sources=` or `NO_WEB=` → portfolio
4. **Auto-log** Pending (unless `--hold`) → `refresh` → `outbox/PLACE_THESE.md` + place-ack checklist
5. Operator places on NT **manually** → `python run_nt.py place-ack --ids …`

Manual / partial fallback (same laws):

1. **Results first** — `inbox/results.txt` (junction from repo root `inbox/`)
   ```bash
   python nt-betting-tracker/scripts/settle_from_results.py --archive
   # or: python run_nt.py settle --results inbox/results.txt
   ```
   Freeform blocks are the **default user format** (not optional). Parser must accept them.
2. **Same turn:** bankroll verify + **post-settlement-learning-reviewer** (report learnings in the reply — do not silent-skip)
3. **Then odds** — collect with explicit window/live, or `inbox/odds/current_odds_*.txt` only after settlements
4. Stage 1 + Stage 2 (live web per pick → `sources=` or `NO_WEB=`) → **auto-log portfolio**
5. After log / place live on NT: `python run_nt.py refresh` (or rely on auto-sync), then place-ack when ticket is live

### Auto-log (permanent — user rule)

- **Do not wait for “Confirm A”.** After Stage 1+2 portfolio is ready, **append_pending immediately**.
- Only skip auto-log if user explicitly says hold / dry-run / do not log.
- Auto-log does **not** skip Stage 2 web or `sources=` / `NO_WEB=`.

### Date = match played day (permanent)

- Classic `Date` and Lumina `date` / chart timestamps = **Kick-off calendar day** from odds (`Kick-off: YYYY-MM-DD`), not the session “today” when we logged or settled.
- `append_pending` resolves Kick-off via odds index when possible.
- Sync must **not** set `updated_at` to sync clock for charting (match day only).

Never scan new odds while unprocessed results sit in `results.txt`.

## Inbox layout

```
nt-betting-tracker/inbox/     (= repo root inbox/ via junction)
  results.txt                 settlements
  odds/                       current_odds_*.txt dumps
  results_archive/            after --archive
```

## Dual compatibility

| Consumer | Root | Needs |
|----------|------|--------|
| Grok skills | this repo | skills + classic log |
| LuminaNT | **this repo root** | `config.yaml` + `data/` + `run_nt.py` |

| Role | Path |
|------|------|
| **Classic SSOT** | `nt-betting-tracker/bet_log.csv` |
| **Lumina projection** | `data/bets.csv` + `data/state/*.json` |

**Do not hand-edit `data/bets.csv` as primary.** It is rebuilt by `sync_to_luminant` / `run_nt.py refresh`.

## Classic mutators

```bash
python nt-betting-tracker/scripts/safe_bet_log_edit.py append_pending ...
python nt-betting-tracker/scripts/safe_bet_log_edit.py settle_bet ...
python nt-betting-tracker/scripts/settle_from_results.py
python scripts/sync_to_luminant.py          # auto after edit
python scripts/inbox_odds_to_structured.py  # odds board for LuminaNT
```

## Bridge CLI (Lumina Ops)

```bash
python run_nt.py status
python run_nt.py validate
python run_nt.py refresh
python run_nt.py learn
python run_nt.py assert-can-bet          # exit 1 → desk-run stops after learning
python run_nt.py collect --from HH:MM --to HH:MM --live yes|no [--date YYYY-MM-DD]
python run_nt.py place-ack --ids <bet_id>
python run_nt.py abandon --ids <bet_id> --reason not_placed
python run_nt.py settle --draft | --items-json PATH | --results PATH
python run_nt.py research board
python run_nt.py research ready
python run_nt.py recommend --dry-run    # guidance only; never invents bets
python run_nt.py capital status
python run_nt.py calibrate rebuild
```

Skills remain the **sole recommend brain**. Ops Recommend does not append Pending rows.

## Migrate / dual-ledger recovery

If Lumina dashboard and classic log disagree (counts, open risk, missing tickets):

1. Treat **`nt-betting-tracker/bet_log.csv` as SSOT** — fix classic first via skills / `safe_bet_log_edit`.
2. `python run_nt.py validate` — hard fail means repair classic (or luminant integrity) before continuing.
3. `python run_nt.py refresh` — rebuilds `data/bets.csv` + `data/state/*` (+ evidence/calibration).
4. In LuminaNT: **Refresh Data**.

Do **not** hand-edit `data/bets.csv` to “fix” the dashboard. Re-run refresh from classic.

## Bankroll era

```
Equity = 500 + live terminal P/L (Win/Loss/Void/Refunded/Half*; not Abandoned)
Open risk = sum stakes where Result in {Pending, ConfirmedPlaced}
Liquid = Equity - Open risk
```

## Result vocabulary (open risk)

| Result | Open risk | Settleable (Stage 0) | Realized sample |
|--------|-----------|----------------------|-----------------|
| Pending | Yes | Yes | No |
| ConfirmedPlaced | Yes | Yes | No |
| Abandoned | No | No | No |
| Win / Loss / Void / Refunded / Half* | No | — | Yes |

`settle_bet` / `settle_from_results` / bridge `settle` settle **Pending and ConfirmedPlaced** (not Pending-only).  
`place-ack` moves Pending → ConfirmedPlaced (still open risk).  
`abandon` moves open → Abandoned (P/L 0; frees open risk).

## Hard rules

- Min stake **10 NOK**; phase 1A band **10–12** (config)
- Max **2** per category; ≥2 sports/types; **no doubles** in 1A
- Daily risk ~**40 NOK** at 500 equity; portfolio open ≤ **18% liquid**
- Short Notes Rule; complete validate before reply

## Fidelity checklist

Full detail: **`nt-betting-tracker/playbook.md`** → Skills Fidelity Checklist.

1. Stage 0 results first if any (**freeform results.txt supported**)
2. Bankroll verify + **print settlement + learning summary in the user reply**
3. Stage 1 full odds scan
4. Stage 2: attempt live web per pick (and for result verification when settling)
5. Logged Notes: `sources=` **or** `NO_WEB=` (`timeout` \| `no_results` \| `offline` \| `user_skip`); if both, prefer `sources=`
6. Diversify + min stake 10
7. **Auto-log** portfolio when Stage 2 complete (no confirm gate unless user holds)
8. After every settle batch **same turn**: post-settlement-learning-reviewer (+ nt-learning-reviewer if edges change) — **surface the learning block in chat**

**Auto-log does not skip** the Stage 2 web attempt or the requirement to append `sources=` / `NO_WEB=` before log.

## Guidelines summary

See **`docs/GUIDELINES_OVERVIEW.md`** for max risk, stake bands, phase ladder, and live interpretation.  
Bridge limits: **`docs/LUMINANT_LIMITATIONS.md`**.

## Skills

| Skill | When |
|-------|------|
| **`desk-run`** | **Primary daily entry** — settle → learn → can_bet → collect → research → auto-log → PLACE_THESE (`from`/`to`/`live` required) |
| `nt-betting-workflow` | Stage 1–2 detail / partial days; full day with window → prefer `desk-run` |
| `betting-value-calculator` | EV / stakes |
| `nt-bet-log-manager` | Append / settle |
| `nt-bankroll-tracker` | After log changes |
| `post-settlement-learning-reviewer` | After Stage 0 batch |
| `nt-learning-reviewer` | Patterns / edges |
