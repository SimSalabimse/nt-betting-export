# Design: Machine-first card audit + score (Stage 1c)

| Field | Value |
|-------|--------|
| **Title** | Audit and rescore rates cards before research seats |
| **Author** | TBD |
| **Date** | 2026-08-17 |
| **Status** | Draft |
| **Repo** | `D:\Work\Code\GitHub\nt-betting-export` |
| **Parents** | `docs/superpowers/specs/2026-08-14-match-facts-prefetch-design.md`, `docs/superpowers/specs/2026-08-12-coverage-machine-pipeline-design.md`, `docs/superpowers/specs/2026-08-13-desk-run-u-clock-speed-design.md`, `docs/QUALITY_MODE.md` |
| **Does not override** | Mutator monopoly · no auto-place on NT · skills remain pick author · seats write JSON · `p0=1/odds` · football Δ cap ±0.05 · Wave U 5/~7 · Wave L 8/12 from L start · N = `n_wave_seats` (max 16) · no extra yes-gate · families stay eligible |

---

## Overview

The desk already collects NT odds and prefetches match facts (`rates-prefetch`: FotMob, Flashscore, MLB statsapi, ESPN, Liquipedia, Understat, FBref). Seats then read `outbox/rates_<stamp>.json` and jump to placeables. That hop is the remaining hole: **card facts are not audited or rescored before research seats**, so seats still over-trust dirty Flashscore H2H.

The Noskova vs Tauson class of miss is mechanical, not literary. The card listed **4** H2H (all Tauson 2–0 / 2–1). Independent H2H is **2–0**, third meeting. The seat treated 4/4 as T1 and printed Tauson ML @ 2.75 (+13.8% EV) against Noskova #8 (Wimbledon + Berlin 2026, 30–12) vs Tauson #42 (14–18). The market was 1.42 / 2.85. The “edge” was fake *n*. Evidence-rep already says tennis H2H is **T2**, and current rank/form is the contrary T2 — prompts did not stop the ticket.

**Proposed solution — the hole-close is rewrite *n* + line-side blocking flags, not a score file.** Split “machine-run” into:

- **(A) Required.** Audit mutates the rates card in-process at the end of prefetch (sport-split H2H dedupe, rewrite `played` / gf lists, attach `blocking_by_side` from **collection-wide** two-way ML, not mid-band).
- **(B) Optional trap artifact (Stage 1c).** `outbox/machine_board_<stamp>.json` is an operator monitor. It does **not** invent tennis *p*, and G1–G7 must not depend on it. `desk-pipeline --rates` already overwrites football `p_model`; tennis ML is never rescored (`rescore_football_placeable` returns at `line_score.py` ~427–428).

Seats remain pick authors. They **cannot invent *n*** (`h2h_n_used` ≤ `h2h_n_deduped`) and **cannot place a line-side blocked selection** without a mechanically valid `addressed_flags` row. **PR1 does not kill tennis ML.** The live Tauson ticket in `data/state/desk_pipeline_last.json` is `Vinner: Tauson, Clara` @ 2.75, `p_model=0.413636`, EV=+0.1375, `cat=ML`, `Tier_winner=T1`, `three_set_n=4`. ExactSets `n≥5` already rejected that event’s set markets; the ML survived. **PR4 flags kill that placeable.**

This is **not** “parent λ-closer instead of seats” and **not** pipeline-only auto-picks. Tickets still come from seats → pipeline → pack → `PLACE_THESE`.

---

## Background & Motivation

### Current state

Canonical `/desk-run` path (`.grok/skills/desk-run/SKILL.md`):

```
collect (once; auto rates-prefetch)
  → board_coverage + coverage_ledger --init
  → Wave U: seat_pack → research-seat × N_u → APPLY → desk-pipeline --rates → pack → PLACE_THESE
  → Wave L: same on later band
```

What already exists and works:

| Layer | Module | What it does |
|-------|--------|--------------|
| Prefetch | `nt_bridge/rates_prefetch.py` | FotMob + Flashscore merge; `finalize_football_cards`; `finalize_specialty_cards`; `coverage_audit` via `rates_needed.audit_cards` (holes only: “is λ present?”, not “is H2H *n* honest?”) |
| H2H merge | `nt_bridge/h2h_goals.py` `merge_h2h` | Keeps W/D/L *and* score lists when both providers write `h2h`. **Prefers the longer list** — this *rewards* Flashscore duplicates. |
| FS parse | `nt_bridge/flashscore.py` `parse_hh_facts` | Counts every Head-to-heads row up to 8. Fixture `tests/test_flashscore.py` itself treats two identical 2:0 rows as `h2h_n == 4`. Dates on the feed (`AD` / `KU`) are dropped. |
| Tennis rates | `nt_bridge/specialty_evidence.py` `tennis_set_rates` | BO3 3-set rate from `home_gf`/`away_gf` zip; writes `h2h_bo3` / `three_set_n` from **raw pair count**. Duplicates inflate *n* past the ExactSets floor. |
| Floors | `nt_bridge/quality_mode.py` `evidence_floor_reason` | Tennis ExactSets/Games: `n ≥ 5` on `h2h_bo3` / `three_set_n` / `hold_serve_n`. Does **not** check uniqueness or form/rank conflict. HUB/ML: universal bar only. |
| Football score | `nt_bridge/line_score.py` `score_selection` / `rescore_football_placeable` | `p0=1/odds`; `p_model = p0 + Δ` with `DELTA_MAX["medium"]=0.05`; `_h2h_cap_team_total` for never-cleared Overs. **Tennis ML is never rescored.** |
| Pipeline | `nt_bridge/desk/shortlist_pipeline.py` | Contract → `apply_card_haircuts` → floors → honest-EV rank. Haircuts are football `t1_against` flags only. |
| Seats | `.grok/skills/desk-run/research-seat.md` | Card-first; “do not invent p”; tennis n&lt;5 ExactSets/Games → `no_honest_ev`. **No machine *n*; no flag-address contract.** |

`rates_needed.audit_cards` is a **coverage hole detector** (`needed_fields` for tennis is just `h2h_or_form`). A card with four duplicate Tauson wins is `ok=true` and “got” `h2h_or_form`. That is why the remaining hole is not “prefetch more sites.”

### Recurring process (already patched, do not relitigate)

Parent λ-closer instead of seats; Flashscore replacing FotMob (fixed merge); H2H unused (fixed cap); specialty facts in notes not fields (fixed `copy_specialty_onto_placeable`); morning dry-mutator (fixed skill); tennis n&lt;5 ExactSets/Games (fixed floor). Each patch was real. The class that remains is **dirty H2H *n* + seats inventing p + pipeline ignoring tennis**.

### Pain: why prompts failed

`evidence-rep.md` §5 Tennis already says:

- **T1** = injury / RET / surface / void
- **T2** = H2H on surface + **rank+form together**
- T3 cannot carry; contrary T1/T2 must move *p*

The Tauson ticket treated sweep H2H as T1 and ignored contrary T2 (market 1.42 favorite; last-5 on the card `WLWWW` vs `WLLLW`). Season 30–12 / rank #8 vs #42 is **not on the card** and is **not** a v1 input (K6). Seat prompts have already been lengthened for this class. **Prefer code.**

### Load / latency (this-run, typical)

| Step | Target / hard | Notes |
|------|----------------|-------|
| Collect + coverage + ledger INIT | 45s / 90s | Skill table. **Do not expand** this box for 1c. |
| rates-prefetch (inside collect) | 30s / 45s | Network unless `--no-rates`. **Audit rides along here** (&lt;100ms CPU). |
| **New card audit** (in 1a) | **&lt;100ms** / must not fail prefetch | try/except; `audit_error` warn; cards left un-audited |
| Wave U seats | write 3:00; APPLY T+4:00 | 5 / ~7 **from collect** |
| **Stage 1c machine_board** (after INIT, **inside U clock**) | **2s target / 5s hard abort** | Optional artifact. Never 30–60s. Abort = no file + warn (K8). |
| Wave L seats | write 8:00; 8 / 12 from **L start** | Do not steal |
| machine_board JSON | ~0.5–2 MB | I/O is the real cost if written |

1c sits **after** INIT, so it is **outside** the 45/90 collect+INIT box and **inside Wave U**. A 30–60s wait after a 75s collect+1a+1b would leave ~45–75s before the U write deadline — that is why the hard abort is **5s**, not 30s. Extra work **must not** start during Wave L’s 8 minutes and **must not** add a second Flashscore crawl.

---

## Goals & Non-Goals

### Goals

| ID | Goal |
|----|------|
| G1 | Deduplicate H2H on every rates card **before** `tennis_set_rates` / fortress flags / seats see *n* |
| G2 | Persist `h2h_n_raw`, `h2h_n_deduped`, and a unique `matches` list on the card SSOT |
| G3 | Compute diagnostics (`h2h_n_inflated`, `h2h_thin`) on every card. **v1 line-side blocking** (`favorite_vs_h2h_dog` / `h2h_vs_form_conflict`) only when `"tennis" in sport`. Other sports: trap-table diagnostics only — football HUB already has λ rescore. |
| G4 | *(optional 1c)* If `machine_board` is written: football lines use existing `score_selection`; non-FB `p_model_machine = p0`. Never invent tennis ML *p* from H2H. **Not required to close G1–G3/G6–G9.** |
| G5 | *(optional 1c)* Emit `outbox/machine_board_<stamp>.json` as an operator trap table. `seat_pack` joins **card** `blocking_by_side` even when the file is absent. |
| G6 | Seats may place a **line-side blocked** selection only with structured `addressed_flags` whose `resolution` is a documented `place_*`; they cannot write *n* &gt; `h2h_n_deduped` |
| G7 | Pipeline / `evidence_floor_reason` **enforce** G6 (`no_honest_ev`) — prompts are commentary. **PR1 does not kill tennis ML; PR4 does.** |
| G8 | Audit fits inside 1a (&lt;100ms, fail-soft). Optional 1c: **2s / 5s abort**, never 30–60s; zero extra Wave L seconds; do not expand collect+INIT 45/90 |
| G9 | Pytest a **real Tauson-shaped placeable**: `cat=ML`, `selection="Vinner: Tauson, Clara"`, `odds=2.75`, `p_model=0.4136`, `h2h_n_deduped=2`, `three_set_n=2`, no `addressed_flags` → `evidence_floor_reason` == `no_honest_ev`. Favorite @ 1.42 **absent from mid-band**. ExactSets `n≥5` is **not** this proof. |

### Non-goals

| ID | Non-goal |
|----|----------|
| NG1 | Auto-place on Norsk Tipping; extra Confirm-A / human yes-gate |
| NG2 | Replace research seats with a parent λ-closer or pipeline-only shortlist |
| NG3 | Machine-invented *p* for tennis ML / specialty from H2H win-rate |
| NG4 | New ATP/WTA/Sofascore network crawl in Stage 1c (rank is optional if already on the card) |
| NG5 | Changing Wave U/L clocks, N table, mutator monopoly, or football Δ cap |
| NG6 | Ban ExactSets / tennis ML as families |
| NG7 | Using FEH / `nt/evidence_hierarchy` as a second recommend brain on the desk path |
| NG8 | Rewriting Flashscore HTML scrapers; stay on `df_hh_1_{id}` |

---

## Operator question: what is the best order?

The operator asked whether the workflow should be **collect NT → fetch data sites → machine-run on that data first → then subagents**, or something better.

**Do not rubber-stamp that as a single blob.** The sketch is the right *shape*; the right *split* is different.

### Decision (recommended order)

```
Stage 0     settle → learn → can_bet          (unchanged)
Stage 1     collect NT odds                   (must be first — SSOT for what exists)
Stage 1a    rates-prefetch (network)          (fetch sites)
            + **card audit in the same process**  (dedupe/rewrite n; no HTTP)
Stage 1b    board_coverage + ledger INIT      (mid-band + urgency SSOT)
Stage 1c    machine_board (optional trap)     (CPU, 2s/5s abort; after 1b; not the kill)
Stage 2     Wave U/L seats                    (read cleaned cards + blocking_by_side)
Stage 4     desk-pipeline --rates             (football overwrite + line-side flag floors)
Stage 5–7   pack → mutator → PLACE_THESE
```

**Why collect first.** Prefetch and audit have nothing to fetch until the collection names the events. `rates_needed.needed_fields` is collection-driven. This is already law.

**Why fetch before any machine score.** `score_selection` and tennis floors need card λ / H2H / form. Scoring the raw NT board without facts is just `p0` (EV=0) and wastes the 1c budget.

**Why audit inside 1a, not as a later “machine-run.”** `finalize_specialty_cards` → `tennis_set_rates` runs at the end of `prefetch_collection` today (`rates_prefetch.py` ~723–726). If we score first and dedupe later, ExactSets `h2h_bo3` is still inflated when seats and floors read the card. Audit **must mutate the card before** `finalize_specialty_cards`. That is not a separate research stage.

**Why score after 1b, not inside prefetch.** Mid-band (1.45–2.80) and urgency live in `board_coverage.extract_mid_band_markets` / `classify_urgency`. Prefetch does not own that SSOT. Scoring the whole collection’s markets twice (prefetch + board) would drift. Stage 1c consumes `collection_*` + cleaned `rates_*` + `board_coverage_*` and writes one `machine_board_*` both waves share.

**Why seats still come after the machine, not instead of it.** Constitution: skills remain pick author; seats write JSON; pipeline filters; operator drops after `PLACE_THESE`. Machine EV is **not** a ticket. Football `p_model` is still overwritten in pipeline so seats cannot invent Δ.

**Why 1c must be CPU-only and optional.** Clock is law. Collect+rates is already 30–45s network. 1c is **after** INIT, so every second comes out of Wave U. Hard abort **5s**. Rank/season W–L (Noskova 30–12) is **not required** to kill the Tauson class: **collection-wide** ML 1.42 vs 2.75 (favorite is **outside** mid-band 1.45–2.80) is enough for `favorite_vs_h2h_dog`. Last-5 on this fixture (`WLWWW` vs `WLLLW`) is a second, independent leader-form flag — not the only gate.

### Alternatives considered (workflow)

#### Alt A — Operator sketch as one “machine-run” after fetch, before board

Collect → fetch → **one combined audit+score** → board → seats.

| + | − |
|---|---|
| Matches the operator sentence | Scores before mid-band/urgency SSOT; duplicates `extract_mid_band_markets` or scores junk (all lines, including 1.20 / 4.50) |
| | Easy to grow into a second network crawl |
| | Specialty finalize still needs audit *before* it — so “one machine-run” is two moments anyway |

**Reject as a single stage.** Keep the *intent*; split A/B as above.

#### Alt B — Seats-first (current)

| + | − |
|---|---|
| No extra file | Seats invent *p* from dirty *n*; pipeline only rescored **football** |
| | Prompts already failed on T1 H2H vs T2 form |

**Reject.** This is the hole.

#### Alt C — Pipeline-only (no seats)

Score mid-band, auto-pack +EV football + empirical tennis rates.

| + | − |
|---|---|
| Fast; no LLM *n* | Violates “skills remain pick author”; no injury T1; would auto-pass thin HUB on λ noise |
| | Operator already rejected parent-closer and extra yes-gates; this is a closer |

**Reject.**

#### Alt D — Human confirm gate on flagged lines

| + | − |
|---|---|
| Would have stopped Tauson | Operator rejected extra yes-gates. Auto-log stays. Operator `abandon` after `PLACE_THESE` is the only human drop. |

**Reject.**

#### Alt E — Audit only in pipeline after seats

Add floors on dirty *n* at `apply_card_haircuts` time.

| + | − |
|---|---|
| Small diff; no new file | Seats still spend U/L minutes on fake EV; Wave-2/re-scan may retry the same trap; tennis `p_model` is **not** overwritten today |
| | `tennis_set_rates` still writes inflated `h2h_bo3` for the floor (`n≥5` from 2 unique + 3 dups = legal ExactSets) |

**Reject as the only fix.** Pipeline floors stay as **enforcement** (G7), not the first audit.

#### Alt F — Seat_pack-only score (per wave, no machine_board file)

Join scores inside `seat_pack` when packing a band.

| + | − |
|---|---|
| No new CLI; band-scoped | Two waves rescore; parent/Stage 8 cannot print a file-level trap table before seats spawn |
| | Tests and operator debug need a stable artifact |

**Reject as a scorer.** `seat_pack` **joins card `blocking_by_side`**; it does not own scoring. The trap table can print from **prefetch audit in PR2** without 1c.

### What we will not do

Do not fetch data sites before collect. Do not run seats before audit. Do not steal L’s 8 minutes for a second research machine. Do not treat machine +EV as `append_pending`.

---

## Key Decisions

| # | Decision | Rationale |
|---|----------|-----------|
| K1 | **Collect → prefetch+audit → board/INIT → (optional 1c) → seats → pipeline.** | Operator sketch is right about *machine before seats*. Audit must precede specialty finalize. 1c is a trap file, not the kill. |
| K2 | **Audit mutates the rates card SSOT** (`h2h.played` = deduped *n*, unique `matches`, rewritten `home_gf`/`away_gf`). | `merge_h2h` currently prefers the longer list. Floors and `tennis_set_rates` read those fields. A sidecar flag without rewrite leaves inflated `h2h_bo3`. |
| K3 | **Do not invent non-football *p*.** Optional 1c: football = `score_selection`; tennis ML `p_model_machine = p0`, `ev_machine = 0`. `naive_h2h_*` is diagnostic only. Pipeline never reads `ev_machine` as seat `p_model`. | Inventing `p = h2h_wins/n` is the Tauson +13.8% / +0.14-capped ticket. |
| K4 | **Only tennis line-side flags block in v1.** After K2 rewrite, `h2h_n_inflated` is **diagnostic** except `h2h_n_used > h2h_n_deduped`. Unaddressed `favorite_vs_h2h_dog` / `h2h_vs_form_conflict` apply **only** when `"tennis" in sport` and the selection is tennis ML/HUB. Football HUB dogs are **not** gated here (`rescore_football_placeable` + `t1_against` already own that sport). Flat `card.audit_flags` never copies onto every placeable. | Tauson hole is dirty tennis Flashscore *n*. Sport-agnostic floors would fail-close honest λ-backed football HUB 2s (no `basis=lambda` in v1). |
| K5 | **`addressed_flags` is mechanically closed.** A placed row on a blocked selection requires `resolution` ∈ {`place_h2h_dog`, `place_leader`, `place_favorite`} matching the side. `resolution=reject` on a placeable → drop. `basis=h2h_only` / `surface` never address fav-vs-dog. Ranks only from the **card**. | Seats cannot “address” with a paragraph or `Tier_winner=T2`. |
| K6 | **No new rank HTTP.** Last-5 from `form_*.last` / `form` / root string + collection-wide ML. Season W–L / ATP rank are not v1. | Clock + NG4. Tauson dies from 1.42 vs 2.75 even if last-5 is mild. |
| K7 | **Preserve dates when the feed actually has them.** `parse_hh_facts` keeps `AD`/`KU`/`KA` **if present**. `fotmob._h2h_home_wins` keeps `status.utcTime` onto `matches[].date` when present. PR1 must dump a real `df_hh_1_*` (or record that H2H rows have no dates). | In-repo Shang–Sonego fixture has **no** H2H dates. Do not pretend keys exist. |
| K8 | **1c is optional, CPU-only, 2s / 5s abort.** Fail-open on missing, empty, stamp-mismatch, or `n_lines==0` machine_board. **Card audit still applies.** Empty machine ≠ empty audit. `--no-rates` / tennis `ok` cards without `h2h_n_deduped` → `audit_miss=` warn; **do not invent flags**. | 1c is inside the U clock. A bogus file must not fail-close honest tickets. |
| K9 | **Do not auto-place machine +EV.** Skills remain pick author. | Constitution + NG2. |
| K10 | **Unaddressed `favorite_vs_h2h_dog` drops tennis HUB/ML regardless of `Tier_winner`.** Same for unaddressed `h2h_vs_form_conflict` on the tennis leader. `h2h_as_t1_illegal` is extra. **Non-tennis: no PR4 drop from these two flags.** | Aligns K4 with K10. Football dogs keep λ EV. |
| K11 | **`extract_two_way_ml` picks one match-winner pair.** Walk collection markets with `infer_family` ∈ {ML, HUB}. **Keep** the first two-sided pair whose market name matches `Vinner` / `Kampvinner` / `HUB` and does **not** contain `omgang` / `sett` / `set` / `map`. If several complete pairs remain, keep the one with the **shortest favorite price**. Never last-write-wins; never merge two incomplete half-pairs. Incomplete → `ml_pair_incomplete`, **no flag**. H2H tie → **no flag**. Tennis-only for blocking (K4); other sports may still store `ml_pair` for the trap table. | Two `Vinner` lines or HUB+DNB would invert favorite/dog. |
| K12 | **Sport-split dedup.** Tennis: collapse exact dups + undated reverse score-swaps (FS lists the same BO3 twice). Football: **do not** collapse same-score / reverse-score unless dates match. Preserve longer unique FotMob `home_gf` when match rows do not line up. | Same-score collapse fail-opens Lommel `h2h_never_cleared` (`min_n=3`). |
| K13 | **`card.blocking_by_side`** = `{h2h_dog, h2h_leader, favorite}` lists. `card.audit_flags` = diagnostics only. `attach_rates` copies diagnostics + the side map; pipeline resolves blocking from **selection vs sides**, never a flat list. | Issue 3 over-block / under-block. |
| K14 | **`form_win_rate` reads `form.last` / `form` / root string.** Count only `W`/`L`; **ignore `D` and other tokens in the denominator** (`WWDLD` → 2/4, not 2/5). Conflict threshold: leader W% ≤ opponent W% − 0.40, or leader starts `LL` and trailer `WW`. | Flashscore/FotMob form is a dict `{"last": "WLWWW", "gf_pg": …}`. |
| K15 | **`card.is_live` is copied from the collection event during audit; `attach_rates` copies it onto the placeable.** `_basis_ok(live_state)` is `pl.get("is_live") is True` only. Missing/`False` → illegal. | Floor has no event argument. Without this field, `basis=live_state` either never works or escapes prematch Tauson. |
| K16 | **Per-flag `resolution` must match the side that owns the flag.** `favorite_vs_h2h_dog` → `place_h2h_dog`. `h2h_vs_form_conflict` → `place_leader`. `basis=form` is **illegal** for `h2h_vs_form_conflict` (the flag *is* the form contradiction). | Dual-side Tauson (dog ∪ leader) cannot clear form-conflict with `place_leader` + `basis=form`. |

---

## Proposed Design

### 1. Architecture

```mermaid
flowchart TD
  collect["Stage 1 collect<br/>collection_STAMP.json"] --> prefetch["Stage 1a rates-prefetch<br/>FotMob + FS + MLB + …"]
  prefetch --> audit["audit_h2h_cards<br/>mutate cards in place"]
  audit --> spec["finalize_specialty_cards<br/>tennis_set_rates on unique n"]
  spec --> fb["finalize_football_cards"]
  fb --> rates["outbox/rates_STAMP.json"]
  rates --> board["Stage 1b board_coverage + ledger INIT"]
  rates --> pack["seat_pack joins blocking_by_side<br/>from the card"]
  board --> mboard["Stage 1c machine_board<br/>optional trap file 2s/5s"]
  mboard --> pack
  pack --> seats["Wave U/L research seats"]
  seats --> apply["coverage_ledger APPLY"]
  apply --> pipe["desk-pipeline --rates<br/>football rescore + flag floors"]
  pipe --> mut["pack + mutator + PLACE_THESE"]
```

### 2. Card audit (Stage 1a, in-process)

New module: `nt_bridge/h2h_audit.py`.

Called from `prefetch_collection` **after** FotMob/Flashscore/overlays merge and **before** `finalize_football_cards` / `finalize_specialty_cards` (today those run at `rates_prefetch.py` 723–726). Wrap the call in **try/except**: an audit exception must **not** fail `prefetch_collection`; leave the card un-audited, append `audit_error` to `errors`, continue. Re-run `derive_flags` after a successful rewrite so `h2h_home_fortress` cannot fire on duplicate wins.

Also call `extract_two_way_ml(event)` here (collection-wide; see K11) and store `card["ml_pair"]` + `blocking_by_side`. Set `card["is_live"] = bool(event.get("is_live"))` from the collection event (K15).

#### Dedup algorithm (sport-split — K12)

Input: `card["h2h"]["matches"]` (and/or `h2h["h2h"]` — both shapes exist; see `team_h2h_gf`).

Shared normalize:

1. Score: `2:0` / `2-0` / `2–0` → `(2, 0)` via existing `_split_score`.
2. Names: `rates_prefetch.normalize_name`.
3. Date: ISO / unix from `row.date`, `row.unix`, `AD`, `KU`, `KA`, FotMob `status.utcTime` — **only if present**.

**Tennis** (`"tennis" in sport`):

- Collapse **exact duplicate** rows (same names + same score, ignoring listing order).
- Collapse **undated reverse listings** (`A vs B 2-1` == `B vs A 1-2`). Flashscore lists the same BO3 twice; the Shang–Sonego fixture is this class.
- Same 2-0 in different years with **no dates** → accept under-*n* (ExactSets fail-closed at `n≥5`). Document expected Shang–Sonego as **`h2h_n_raw=4`, `h2h_n_deduped=2`** (2:1 + reverse 1:2 collapse to 1; two identical 2:0 collapse to 1).
- After rewrite, `home_gf`/`away_gf` are **set counts** for `tennis_set_rates` zip. Rebuild from unique match scores in listing order.

**Football** (and other team sports using goal lists):

- **Do not** collapse same-score or reverse-score unless **dates match** (or both providers emitted the same dated row).
- Two dated 1-1s stay *n*=2. Undated football same-score stays *n*=2 (fail-closed for never-cleared: keep more blanks).
- **Never discard a longer unique `home_gf` list** when match rows do not line up (FotMob `{home_gf:[0,1,0]}` + Flashscore `{matches:[…]}` must still satisfy `h2h_never_cleared`). Union: keep gf lists if they are longer than what unique matches rebuild; do not replace `[0,1,0]` with a shorter rebuilt list.

Then write:

```python
h2h["n_raw"] = n_raw
h2h["n_deduped"] = n_unique
h2h["played"] = n_unique          # SSOT for floors / fortress
h2h["h2h_n"] = n_unique
h2h["matches"] = unique_rows
h2h["wins"] = wins_after_dedupe
h2h["home_gf"] = ...              # tennis: from unique matches; football: max(unique rebuild, prior unique gf)
h2h["away_gf"] = ...
h2h["inflated"] = n_raw > n_unique
card["h2h_n_raw"] = n_raw
card["h2h_n_deduped"] = n_unique
```

PR1 tests (required):

- (a) two **dated** football 1-1s → `n_deduped=2`.
- (b) FotMob gf-only `[0,1,0]` + FS matches → `h2h_never_cleared` still true.
- (c) tennis undated 2:1 + 1:2 + two 2:0 → `raw=4`, `deduped=2`.

#### Current-shape from data already on the card (no HTTP)

After Flashscore enrich, `form_home` is a **dict** `{"last": "WLWWW", "gf_pg": …}` (`rates_prefetch.py` ~876–885). FotMob form is the same dict shape.

```python
def form_win_rate(form) -> float | None:
    # read form["last"] or form["form"] or a raw string
    # count only W/L; D and other tokens are dropped from the denominator
    # "WWDLD" → 2/4; "WLWWW" → 4/5; "WLLLW" → 2/5
```

Tennis `gf_pg` is sets — do **not** feed it to `h2h_never_cleared`. Optional ranks (`rank_home` / `rank_away`) if already on the card; never invent; never HTTP.

G9 form fixture (from `desk_pipeline_last.json`): `form_home.last="WLWWW"` (Noskova), `form_away.last="WLLLW"` (Tauson). H2H leader Tauson W% 0.40 vs Noskova 0.80 → Δ 0.40 → `h2h_vs_form_conflict` **does** fire on the **leader** under K14 (`≤ opponent − 0.40`). Season 14–18 / 30–12 is **not** used.

#### `merge_h2h` change (same PR as audit)

Today (`h2h_goals.py` 112–114): for `home_gf` / `matches` / `h2h`, keep the **longer** list. After this design:

1. Union match rows, then `dedupe_h2h` **with the sport-split key**.
2. Never prefer raw length as a merge rule.
3. `played` = unique count when matches exist; if only a gf list exists, `played = len(gf)` (do not drop the list).
4. Football: if unique matches rebuild a **shorter** gf list than an existing unique gf list, **keep the longer gf list** (`tests/test_h2h_and_needed.py` contract).

#### Flashscore + FotMob parsers

`parse_hh_facts`: keep date-like keys on each H2H row **if the feed sends them** (`AD` / `KU` / `KA`). Do not change section detection (`"head" in section`). **PR1 must fetch or attach one real `df_hh_1_*` body** and report whether H2H rows actually carry those keys. The in-repo Shang–Sonego string has **no** dates on H2H rows (only the day-list event has `AD`). If a live dump has no dates, document `dates_on_hh=false` and rely on tennis exact/reverse collapse.

`fotmob._h2h_home_wins`: today drops dates (`fotmob.py` 188–197). Copy `st.get("utcTime")` onto `matches[].date` when present. Football dated collapse depends on this.

### 3. Flags (diagnostics vs line-side blocking)

Computed in `h2h_audit` **during prefetch**, from the **collection event** (all odds), never from mid-band lines.

#### `extract_two_way_ml(event) -> dict`

Walk collection markets (`event["markets"]`), not mid-band. **Do not last-write-wins and do not merge incomplete half-pairs.**

1. Candidate market: `infer_family(market, outcome)` ∈ {`ML`, `HUB`} **and** market name matches `Vinner` / `Kampvinner` / `HUB` **and** name does **not** contain `omgang` / `sett` / `set ` / `map` (drops 1H HUB, set-winner, map ML). `"vinner" in t` in `market_family.py` ~162 still classifies `Vinner (inkludert …)` as `ML`; the name filter keeps the match-winner, not a set line.
2. Skip HUB draw (`uavgjort`, outcome `X`).
3. Map remaining outcomes onto card `home` / `away` with `normalize_name` / `name_score`. `"Tauson C."` vs `"Tauson, Clara"` must hit (`match_fs_row` surname path).
4. A pair is **complete** only if both sides have `odds > 1` on **that same market**. Two half-pairs from different markets never combine.
5. If several complete pairs: keep the one with the **shortest favorite price** (K11). If none: `{ok: false, reason: "ml_pair_incomplete"}` — **do not** set `favorite_vs_h2h_dog`.
6. Favorite = shorter price of the kept pair. Equal prices → no favorite flag.
7. H2H leader = side with strictly more unique-meeting wins. Tie → no `favorite_vs_h2h_dog`.

Store `card["ml_pair"] = {home_odds, away_odds, favorite, h2h_leader, h2h_dog, market, ok, reason}`.

**Blocking populate:** only if `"tennis" in str(card.get("sport") or event.get("sport") or "").lower()` and `ml_pair.ok`. Other sports may still store `ml_pair` and appear on the trap table as diagnostics (`audit_flags` only).

#### Stored fields (K13)

```python
card["audit_flags"] = ["h2h_n_inflated", "h2h_thin", ...]   # diagnostics only
card["blocking_by_side"] = {
    "h2h_dog": ["favorite_vs_h2h_dog"],      # Tauson ML
    "h2h_leader": ["h2h_vs_form_conflict"],  # only if form rule fires
    "favorite": [],                          # never favorite_vs_h2h_dog
}
```

`attach_rates_to_placeable` copies `h2h_n_*`, `audit_flags`, `blocking_by_side`, `ml_pair`, **`is_live`**. It does **not** copy a flat blocking list onto every placeable.

Pipeline / `seat_pack` resolve:

```python
_FLAG_RESOLUTION = {
    "favorite_vs_h2h_dog": "place_h2h_dog",
    "h2h_vs_form_conflict": "place_leader",
}

def blocking_for_selection(pl, card) -> list[str]:
    # v1: tennis ML/HUB only. Football HUB is λ-rescored; do not fail-close it here.
    sport = str(pl.get("sport") or card.get("sport") or "").lower()
    if "tennis" not in sport:
        return []
    if infer_family(pl.get("selection") or "") not in {"ML", "HUB"}:
        return []
    # A selection can be both h2h_dog and h2h_leader (Tauson). Union matching sides.
    mp = card.get("ml_pair") or pl.get("ml_pair") or {}
    sides = []
    if selection_is(pl, mp.get("h2h_dog")):
        sides.append("h2h_dog")
    if selection_is(pl, mp.get("h2h_leader")):
        sides.append("h2h_leader")
    if selection_is(pl, mp.get("favorite")):
        sides.append("favorite")
    out = []
    by = (card.get("blocking_by_side") or pl.get("blocking_by_side") or {})
    for s in sides:
        for f in by.get(s) or []:
            if f not in out:
                out.append(f)
    return out
```

ExactSets / Games / corners / the favorite ML get **no** `favorite_vs_h2h_dog`. `h2h_n_inflated` is **never** in `blocking_by_side` after K2 (honest *n* is already on the card). Invented *n* is the separate `h2h_n_used > h2h_n_deduped` check.

| Flag | When | Where it blocks |
|------|------|-----------------|
| `h2h_n_inflated` | `n_raw > n_deduped` | **Diagnostic only** after rewrite. Blocks solely via `h2h_n_used > h2h_n_deduped`. |
| `h2h_thin` | `n_deduped < 3` | Diagnostic. ExactSets/Games still use existing `n≥5` on **deduped**. |
| `favorite_vs_h2h_dog` | Tennis + two-way ML complete **and** shorter price ≠ H2H leader | **`blocking_by_side.h2h_dog` only** (non-tennis: diagnostic) |
| `h2h_vs_form_conflict` | Tennis + leader `form_win_rate` ≤ other − 0.40, or leader starts `LL` and trailer `WW` | **`blocking_by_side.h2h_leader` only** (non-tennis: diagnostic) |
| `ml_pair_incomplete` | Two-way ML missing a side | Diagnostic; **no** fav-vs-dog flag |
| `h2h_as_t1_illegal` | Tennis HUB/ML + `Tier_winner=T1` + For is H2H-only | Seat-time extra; **not** a substitute for fav-vs-dog |

Do **not** put these on football `t1_against` / `HAIRCUT_P`.

PR2 prints a trap table from this card data **before seats**, without waiting for 1c: one row per event with non-empty `blocking_by_side.h2h_dog` (match, dog selection, `n_raw→n_dedup`, favorite odds, dog odds).

### 4. Machine board (Stage 1c) — optional trap artifact

**1c is not the hole-close.** Football tickets already get `apply_card_haircuts` → `rescore_football_placeable`. Tennis `ev_machine=0` is unused for tickets (seat law: `ev_machine=0` is not `no_honest_ev`). The file’s job is a Stage 8 / pre-seat monitor and optional join onto `mid_band_lines`. Implementers must not treat `ev_machine` as seat `p_model`.

New module: `nt_bridge/machine_board.py`.

CLI (default `--out` / `--rates` / `--machine-board` from collection stamp, same convention as `shortlist_pipeline` falling back to `outbox/rates_{rid}.json`):

```powershell
python -m nt_bridge.machine_board `
  --collection data/odds/collections/collection_<stamp>.json `
  --rates outbox/rates_<stamp>.json `
  --coverage outbox/board_coverage_<stamp>.json `
  --out outbox/machine_board_<stamp>.json
```

Parent may run this after ledger INIT, before `seat_pack`. **Target 2s, hard abort 5s** (wall clock from process start). On abort or exception: do not write a partial file; print `machine_board=aborted`; continue. No HTTP.

**Quarantine (treat as missing / fail-open 1c, keep card audit):**

- `machine_board.stamp` ≠ collection stamp
- `n_lines == 0`
- unreadable JSON
- `n_trap_h2h_ev` &gt; 25% of tennis ML lines (bogus mass flag) — ignore **file** flags; card `blocking_by_side` still wins

Never let 1c flags override a more specific card-side map.

#### Scoring rules

Reuse `board_coverage.extract_mid_band_markets` + `seat_pack.enrich_mid_lines` / `selection_string` so selection strings match what seats see.

Cache `_score_matrix(λh, λa)` **once per card** (today each `score_selection` rebuilds the 11×11 Poisson). 200 cards × 1 matrix, then O(1) market lookup.

For each mid-band line:

```text
p0 = line_score.p0_from_odds(odds)     # never 0 if odds>1

if football goals family and card has usable λ:
    scored = line_score.score_selection(...)   # existing Δ cap; cached matrix
    p_model_machine = scored.p_model
    ev_machine = scored.EV
else:
    p_model_machine = p0
    ev_machine = 0.0                 # fair book; not a ticket

# diagnostics only — never seat p_model
naive_h2h_p = h2h_leader_wins / n_raw if n_raw>=1 and line is h2h_dog ML else null
naive_h2h_ev = naive_h2h_p * odds - 1 if naive_h2h_p else null
trap_h2h_ev = naive_h2h_ev is not null and naive_h2h_ev > 0.08
              and "favorite_vs_h2h_dog" in blocking_for_selection(...)
```

`trap_h2h_ev` is the operator detector. **Do not** require 1c for the pipeline kill.

ExactSets / Games: attach audited `three_set_rate` / `three_set_n`. Do **not** set `p_model_machine` from that rate.

#### Output schema (`machine_board_v1`)

```json
{
  "schema": "machine_board_v1",
  "stamp": "20260817_1830",
  "collection_path": "...",
  "rates_path": "...",
  "generated_at": "2026-08-17T16:30:00Z",
  "elapsed_ms": 740,
  "n_events": 86,
  "n_lines": 1420,
  "n_trap_h2h_ev": 3,
  "lines": [
    {
      "event_key": "Tennis|2026-08-17T18:00:00+02:00|Noskova L. - Tauson C.",
      "match": "Noskova L. - Tauson C.",
      "sport": "Tennis",
      "family": "ML",
      "selection": "Vinner: Tauson C.",
      "odds": 2.75,
      "p0": 0.363636,
      "p_model_machine": 0.363636,
      "ev_machine": 0.0,
      "h2h_n_raw": 4,
      "h2h_n_deduped": 2,
      "h2h_leader": "Tauson, Clara",
      "market_favorite": "Noskova, Linda",
      "naive_h2h_p": 1.0,
      "naive_h2h_ev": 1.75,
      "trap_h2h_ev": true,
      "flags": ["h2h_n_inflated", "favorite_vs_h2h_dog", "h2h_vs_form_conflict"],
      "blocking_flags": ["favorite_vs_h2h_dog", "h2h_vs_form_conflict"],
      "form_home": "WLWWW",
      "form_away": "WLLLW"
    }
  ]
}
```

Index by `(event_key, selection)`. Fallback `(event_key, family, odds)` is **weak** (two 2.75s). On join miss: do **not** invent line flags from the file; use card `blocking_by_side` only.

### 5. Sequence (one wave)

```mermaid
sequenceDiagram
  participant P as Parent desk-run
  participant C as collect
  participant R as rates-prefetch
  participant A as h2h_audit
  participant B as board+ledger
  participant M as machine_board
  participant S as research seats
  participant Q as desk-pipeline

  P->>C: collect --from --to --live
  C->>R: same process unless --no-rates
  R->>A: after provider merge
  A-->>R: cards with unique n
  R-->>P: rates_STAMP.json
  P->>B: board_coverage + ledger INIT
  P->>M: --collection --rates --coverage
  M-->>P: machine_board_STAMP.json
  P->>S: seat_pack (lines + flags) × N
  S-->>P: research_seat_*_W.json
  P->>Q: APPLY then desk-pipeline --rates
  Q-->>P: survivors / no_honest_ev on unaddressed flags
```

### 6. Seat contract (minimal prompt delta; code is law)

Skills remain pick author. Add **short** required fields — not another essay.

On a **reject** of a blocked dog (honest close):

```json
{
  "event_key": "…",
  "reason": "no_honest_ev",
  "h2h_n_used": 2,
  "addressed_flags": {
    "favorite_vs_h2h_dog": {"resolution": "reject", "basis": "form"}
  }
}
```

If they still **place** the blocked side, `resolution` must be the matching `place_*`:

```json
"addressed_flags": {
  "favorite_vs_h2h_dog": {
    "resolution": "place_h2h_dog",
    "basis": "injury"
  }
}
```

`seat_pack` joins from the **card** (`blocking_by_side` → per-line `blocking_flags`) even when `machine_board` is absent. Optional 1c columns (`p_model_machine`, `trap_h2h_ev`) are display-only.

**Laws (code-enforced):**

1. `h2h_n_used` must be ≤ `card.h2h_n_deduped`. Missing *n* → treat as deduped (flags still apply). **Greater → `no_honest_ev`.**
2. Every `blocking_for_selection` flag must appear in `addressed_flags`.
3. **Placed** row: each addressed flag’s `resolution` must be `_FLAG_RESOLUTION[flag]` (K16). `favorite_vs_h2h_dog` → `place_h2h_dog`. `h2h_vs_form_conflict` → `place_leader`. `resolution=reject` (or missing / wrong side) on a placeable → `no_honest_ev`.
4. Legal `basis` for a **place_***: `form` | `rank` | `injury` | `live_state`, except **`basis=form` is illegal for `h2h_vs_form_conflict`** (the flag *is* the form contradiction). **Illegal everywhere:** `h2h_only` | `surface` | `reject` | missing | prose-only. Surface is tennis T1 for ExactSets void/fit, **not** an address of fav-vs-dog or form-conflict.
5. `basis=form` + `place_h2h_dog` (fav-vs-dog only): card last-5 W% of the dog ≥ favorite (K14). Form missing → cannot use `form`. Dual-side Tauson still needs a **non-form** basis for `h2h_vs_form_conflict` (`injury` / `live_state` / `rank`).
6. `basis=rank`: both ranks present on the **card** (not the placeable). Seat-invented `rank_home` is ignored. Usually unavailable (K6).
7. `basis=injury`: `injury_conf=dual`.
8. `basis=live_state`: legal **iff** `pl.get("is_live") is True` (copied from `card.is_live` ← collection `event.is_live`). Missing or `False` → illegal. No typed set score. Prematch Tauson + `live_state` → drop.
9. Unaddressed `favorite_vs_h2h_dog` on **tennis** HUB/ML **drops regardless of `Tier_winner`** (K10). Non-tennis: these flags do not block. `h2h_as_t1_illegal` is extra when `Tier_winner=T1` and For is H2H-only.
10. `ev_machine=0` is **not** `no_honest_ev`. Scan quota unchanged.

Parent prompt (five lines): *“Tennis pack lines carry `h2h_n_deduped` and `blocking_flags`. You may not invent *n*. Each flag needs `resolution` matching that flag’s side (`place_h2h_dog` / `place_leader`). `basis=form` cannot address form-conflict. `live_state` only if `is_live=true`. Tennis H2H is T2. Football HUB is not this gate.”*

### 7. Pipeline / contract enforcement

Keep `evidence_floor_reason(pl)` **signature unchanged**. `run_shortlist_pipeline` already calls `apply_card_haircuts` before `_score_placeables`. Attach must copy enough that the floor does not need a card argument.

```python
def _audit_floor(pl) -> str:
    n_used = _as_int(pl.get("h2h_n_used"))
    n_ok = _as_int(pl.get("h2h_n_deduped"))
    if n_used is not None and n_ok is not None and n_used > n_ok:
        return "no_honest_ev"

    blocking = blocking_for_selection(pl, {
        "blocking_by_side": pl.get("blocking_by_side") or {},
        "home": pl.get("home"),
        "away": pl.get("away"),
        "ml_pair": pl.get("ml_pair") or {},
    })
    # never: pl.blocking_flags or card.audit_flags  (that is the Issue 3 bug)
    if not blocking:
        return ""
    addressed = pl.get("addressed_flags") or {}
    for flag in blocking:
        spec = addressed.get(flag) if isinstance(addressed.get(flag), dict) else None
        if spec is None:
            return "no_honest_ev"
        want = _FLAG_RESOLUTION.get(flag)
        if want is None or spec.get("resolution") != want:
            return "no_honest_ev"   # reject / wrong side / missing
        if flag == "h2h_vs_form_conflict" and spec.get("basis") == "form":
            return "no_honest_ev"
        if spec.get("basis") == "live_state" and pl.get("is_live") is not True:
            return "no_honest_ev"
        if not _basis_ok(flag, spec, pl):  # ranks/form from attached card fields only
            return "no_honest_ev"
    return ""
```

`attach_rates_to_placeable` copies: `h2h_n_raw`, `h2h_n_deduped`, `audit_flags` (diagnostic), `blocking_by_side`, `ml_pair`, **`is_live`**, `form_last_5` (already), `rank_*` if on card. `apply_card_haircuts` then may set `pl["blocking_flags"] = blocking_for_selection(pl, card)` as a **resolved** list for this selection only (never the union of all sides). Missing `is_live` is treated as not live (`live_state` illegal).

**`_score_placeables` reject rows** (same PR4) add `blocking_flags`, `h2h_n_used`, `h2h_n_deduped`, `addressed_flags` so `log_rejects` / `shortlist_rejects.jsonl` can audit the gate.

**`research_contract.validate_placeable`:** warning (not hard drop) `h2h_n_exceeds_card` / `unaddressed_blocking_flag` when those fields exist. Optional hard `h2h_n_exceeds_card` only if both ints are on the placeable. Tests without a card still pass.

**Football path unchanged:** `rescore_football_placeable` still overwrites seat `p_model`. New flags do not haircut football λ. Tennis `p_model` is **not** overwritten — the floor is the only tennis ML kill.

### 8. Parent / skill wiring

Add **one row** to the skill time-budget table (do not fold 1c into the 45/90 collect+INIT box):

| Pulse | Clock starts | Target | Stop |
|-------|--------------|--------|------|
| Stage 1c `machine_board` (optional) | after INIT | **2s** | **5s abort** |

Canonical path after INIT, before Wave U `seat_pack` (PR5 CLI hook; trap table already printed from prefetch in PR2):

```
→ python -m nt_bridge.machine_board --collection … --rates outbox/rates_<stamp>.json \
     --coverage outbox/board_coverage_<stamp>.json --out outbox/machine_board_<stamp>.json
```

`--rates` / `--machine-board` / `--out` default from collection stamp the same way `shortlist_pipeline` defaults `outbox/rates_{rid}.json` when `run_id` is set.

Print Stage 8: `n_h2h_inflated=` · `n_fav_vs_h2h_dog=` · `audit_miss=` · `machine_board=ok|missing|aborted` · `machine_board_ms=`.

`collect.py` already calls `rates_prefetch.main` unless `--no-rates` — audit rides along; **do not** call `machine_board` from collect.

`seat_pack --machine-board` defaults to `outbox/machine_board_<stamp>.json`. Missing/quarantined file: join **card** `blocking_by_side` only.

Wire `run_nt.py` / `nt_bridge/cli.py` `machine-board` next to `rates-prefetch`.

Tight path (KO &lt;12 min): **always run audit** (in 1a). Run 1c only if the 5s abort still leaves U write slack; abort is cheap. Do not skip audit.

`--no-rates` / prefetch fail / tennis `ok` card without `h2h_n_deduped`: print `audit_miss=`; **do not invent flags**; do **not** add this to the desk-run fail-closed list (night still completes). Operator sees the warn.

PR5 also fixes `docs/QUALITY_MODE.md` ExactSets row (stale vs code: add **n≥5** next to the numeric 3-set field) and HUB/ML row (universal bar **plus** line-side audit flags).

### 9. Worked example: Noskova vs Tauson

Live ticket (`data/state/desk_pipeline_last.json`): `Vinner: Tauson, Clara` @ **2.75**, `p0=0.363636`, `p_model=0.413636`, **EV=+0.1375**, `cat=ML`, `Tier_winner=T1`, `three_set_n=4`, form `home=WLWWW` / `away=WLLLW`. Market favorite Noskova **1.42 is not mid-band**. Pipeline did **not** overwrite tennis `p_model`. ExactSets on this event already died on `n<5`; that is a **different** market.

| Field | Dirty card (today) | After PR1–2 |
|-------|--------------------|-------------|
| H2H rows | 4× Tauson 2–0/2–1 | `n_raw=4`, `n_deduped=2` (tennis undated collapse) |
| `three_set_n` / `h2h_bo3` | 4 | 2 |
| ExactSets n≥5 | fail (already, if n=4) or pass if inflated ≥5 | still fail at 2 — **not the ML proof** |
| `ml_pair` | none | favorite=Noskova 1.42, dog=Tauson 2.75 (collection-wide) |
| `blocking_by_side.h2h_dog` | — | `["favorite_vs_h2h_dog"]` |
| `blocking_by_side.h2h_leader` | — | `["h2h_vs_form_conflict"]` (0.40 ≤ 0.80−0.40 on `WLLLW` vs `WLWWW`) |
| `blocking_by_side.favorite` | — | `[]` |
| Tauson ML @ 2.75 | seat Δ+0.05, EV=+0.1375, survived pipeline | **PR4** `no_honest_ev` unless valid `place_h2h_dog` |

**PR1 alone does not kill this ML.** After rewrite a seat can still write `p_model=0.4136` (same +0.05 cap). G9 pytest is that placeable with `h2h_n_deduped=2`, `three_set_n=2`, no `addressed_flags` → `no_honest_ev`. A second case: favorite 1.42 omitted from mid-band inventory, dog line still has `favorite_vs_h2h_dog`.

Seat places Tauson without `addressed_flags` → drop.  
Seat writes `resolution=reject` but leaves the placeable in `placeables[]` → drop.  
Seat `basis=h2h_only` or `surface` or `Tier_winner=T2` only → drop.  
Seat `basis=form` + `place_h2h_dog` but dog W% 0.40 &lt; favorite 0.80 → drop.  
Seat invents `rank_home` on the placeable → ignored.  
**Noskova ML** is not in `blocking_by_side.favorite`. ExactSets is not blocked by fav-vs-dog.

Net: the **fake-edge dog ML** dies in **PR4**. Honest favorite / specialty still compete.

---

## API / Interface Changes

### New

| Surface | Change |
|---------|--------|
| `nt_bridge/h2h_audit.py` | `dedupe_h2h_matches`, `audit_card`, `extract_two_way_ml`, `blocking_for_selection`, `form_win_rate` |
| `nt_bridge/machine_board.py` | `build_machine_board`, `main` CLI |
| `python -m nt_bridge.machine_board` | Stage 1c |
| `python run_nt.py machine-board` | CLI alias in `nt_bridge/cli.py` |
| `outbox/machine_board_<stamp>.json` | Artifact |
| Placeable fields | `h2h_n_used`, `addressed_flags`, `h2h_n_deduped`, `blocking_by_side`, resolved `blocking_flags`, `is_live` |

### Changed

| Surface | Change |
|---------|--------|
| `h2h_goals.merge_h2h` | Sport-split union; keep longer unique football gf lists |
| `flashscore.parse_hh_facts` | Keep date keys **if present**; PR1 confirms live `df_hh` |
| `fotmob._h2h_home_wins` | Copy `status.utcTime` → `matches[].date` |
| `rates_prefetch.prefetch_collection` | try/except audit before finalize_*; `extract_two_way_ml` |
| `specialty_evidence.tennis_set_rates` | Reads rewritten lists (no logic change required if audit is first) |
| `seat_pack.enrich_mid_lines` | Join machine_board columns |
| `rates_prefetch.attach_rates_to_placeable` | Copy audit keys |
| `quality_mode.evidence_floor_reason` | Flag / *n* gates |
| `research_contract.validate_placeable` | Optional hard `h2h_n_exceeds_card` |
| `.grok/skills/desk-run/SKILL.md` | Stage 1c + Stage 8 counters |
| `.grok/skills/desk-run/research-seat.md` | 5-line flag law + JSON fields |

### Unchanged

`rescore_football_placeable` Δ cap; Wave clocks; `n_wave_seats`; mutator; `PLACE_THESE`; `coverage_ledger` row state machine (rejects still `no_honest_ev`).

---

## Data Model Changes

Rates card (`schema: rates_prefetch_v1`) additive fields:

```text
h2h.n_raw / n_deduped / inflated / played
card.h2h_n_raw / h2h_n_deduped
card.audit_flags: list[str]              # diagnostics
card.blocking_by_side: {h2h_dog, h2h_leader, favorite}
card.ml_pair: {home_odds, away_odds, favorite, h2h_leader, h2h_dog, market, ok, reason}
card.is_live: bool                       # from collection event
h2h.matches[].date | unix                # only if provider sent it
```

No migration of old `outbox/rates_*.json`. Next collect rewrites. Tests use inline fixtures.

`coverage_audit` in rates file stays hole-oriented. Optionally add `n_h2h_inflated` to the prefetch print JSON (same blob `collect` already prints).

---

## Alternatives Considered

Workflow alternatives are in the operator-question section. Design alternatives for the *mechanism*:

### Alt 1 — Prompt-only “do not trust Flashscore *n*”

Already failed. Seats still pattern-match “4–0 H2H = T1.” **Rejected.**

### Alt 2 — Cap tennis H2H at *n*=2 always

Would have saved Tauson; would also kneecap real 6-meeting series. ExactSets floor is already n≥5. **Rejected** as a blunt cap. Dedupe + flags is the precise cut.

### Alt 3 — Machine applies H2H Δ to tennis ML (`p = wins/n` Jeffreys, Δ±0.05)

Looks consistent with football. But *n*=2 after dedupe and *n*=4 dirty both produce Δ that can print +EV on a 2.75 dog (Jeffreys 2.5/4 = 0.625 → EV +0.72 even after a 0.05 cap if someone uses raw *p* instead of Δ). If we **only** apply ±0.05 on *p0*, Tauson @ 2.75 becomes `p_model≤0.414` → EV≤+0.14 still placeable. **That is still the fake edge.** **Rejected** for tennis ML. Flags + `ev_machine=0` is the honest machine.

### Alt 4 — Soft haircut (0.08) instead of blocking flags

Matches football `HAIRCUT_P`. A 0.08 cut on a seat-invented `p=0.55` @ 2.75 still prints EV&gt;0. **Rejected** as the only control; blocking + structured address is required. Haircut may be added later as defense-in-depth, not v1.

### Alt 5 — Audit + flags + floors, no `machine_board` file

Football `p_model_machine` is unused for tickets (`desk-pipeline --rates` already rescored). Tennis `ev_machine=0` is unused for tickets. The file only adds diagnostics and a join that `seat_pack` can do from `card.blocking_by_side`.

**Accept as the hole-close.** v1 kill = PR1 rewrite + PR2 `blocking_by_side` + PR4 floors. Keep 1c as an **optional** trap artifact (G4/G5) so implementers do not block G1–G7 on Poisson-scoring 1.4k lines. If PR3 slips, Tauson still dies.

---

## Security & Privacy Considerations

| Topic | Handling |
|-------|----------|
| Auth | No new credentials. Flashscore sign already cached in `data/state/flashscore_sign.json`. |
| Threat: seat JSON injection | `addressed_flags` is parsed as a dict of known keys; unknown `basis` → fail closed (`no_honest_ev`). Do not `eval` notes. |
| Threat: machine_board treated as tickets | Mutator still only reads pipeline survivors. 1c does not call `append_pending`. |
| PII | Same public sports stats as prefetch. |
| Supply chain | No new hosts in v1. |

---

## Observability

**Logs / prints**

- Prefetch JSON (PR2): `n_h2h_inflated`, `n_fav_vs_h2h_dog`, `n_ml_pair_incomplete`, `audit_miss`.
- Prefetch **prints the trap table** (dog ML, n_raw→n_dedup, favorite odds) — does not wait for 1c.
- machine_board: `elapsed_ms`, `n_lines`, `n_trap_h2h_ev`, `stamp`.
- Stage 8: `n_fav_vs_h2h_dog=` `audit_miss=` `machine_board=ok|missing|aborted` `n_unaddressed_flag_rejects=`.
- `shortlist_rejects.jsonl`: `blocking_flags`, `h2h_n_used`, `h2h_n_deduped`, `addressed_flags`.

**Metrics (operator / DESK_RUN)**

| Metric | Alert-ish |
|--------|-----------|
| `n_fav_vs_h2h_dog > 0` | Trap table **from prefetch** before seats |
| `machine_board` missing / aborted / stamp mismatch / `n_lines==0` | `warn`; fail-open 1c; **card audit stands** |
| Tennis `ok` cards lack `h2h_n_deduped` | `audit_miss=` warn; **do not invent flags**; not fail-closed |

**Do not** page. This is a local desk.

---

## Rollout Plan

1. **PR1** — rewrite *n* (behavior change for ExactSets `n`, fortress `played`, football `h2h_never_cleared`). No ML kill.
2. **PR2** — `ml_pair` + `blocking_by_side` + prefetch trap table. Still non-blocking.
3. **PR3** — optional `machine_board`. May slip; kill does not wait.
4. **PR4** — floors on. **Tennis only:** `favorite_vs_h2h_dog` (dog ML/HUB) and `h2h_vs_form_conflict` (leader ML/HUB) + `h2h_n_used > n_deduped`. Football HUB dogs are not gated. PR4–PR5 window fail-closes those **tennis** dogs without `addressed_flags` — intended.
5. **PR5** — skill text + 1c CLI hook last. `QUALITY_MODE.md` n≥5 row.
6. **Rollback:** revert PR4. PR1 honest *n* remains (ExactSets). Tauson-class ML returns — acceptable emergency rollback.
7. **No staged % rollout.**

---

## Risks

| Risk | Sev | Mitigation |
|------|-----|------------|
| Tennis undated same-score collapse (two real 2–0s) | Med | Accept under-*n*; ExactSets fail-closed. ML kill is fav-vs-dog, not *n*. |
| Football same-score collapse fail-opens `h2h_never_cleared` | High if naive | **K12:** football does not collapse undated same-score. PR1 tests (a)(b). |
| Under-dedupe / 1.42 not mid-band | Med | K11 collection-wide ML. Flag still fires if *n* stays 4. |
| Seats omit `addressed_flags` | Low | Only dog/leader ML/HUB drop. Favorite + ExactSets stay eligible. |
| 1c join miss / swapped sides | Med | Quarantine file (K8). Card `blocking_by_side` wins. Never copy flat `audit_flags`. |
| 1c exceeds 5s | Low | Hard abort; no partial file; seats continue. |
| `--no-rates` / unaudited tennis | Med | `audit_miss=`; do not invent flags; Tauson class fail-**open** that night (documented). |
| Seat `resolution=reject` + still placed / `basis=live_state` / invented rank | Med | Laws 3, 6, 8. |
| Treating `ev_machine` / `naive_h2h_ev` as a ticket | High if abused | Pipeline does not read them. Alt 5. |

---

## Open Questions

1. **`h2h_n_inflated` blocking after rewrite?** **Resolved (K4):** diagnostic only. Blocks only via `h2h_n_used > h2h_n_deduped`. Does **not** block the favorite.
2. **Is last-5 W% Δ 0.40 the right form-conflict threshold?** Start 0.40 inclusive (`≤`). G9 fixture `WLLLW` vs `WLWWW` meets it. Tune later.
3. **Future cheap rank overlay** — out of v1; reserved fields.
4. **Live tennis / `live_state`?** **Resolved:** collection events have `is_live` (`collector.normalize_event`) and **do not** carry a typed set score. Audit writes `card["is_live"]`; attach copies it. v1 `basis=live_state` is legal **iff** `pl.get("is_live") is True`. Missing field → illegal (fail-closed for the basis, not for the night). Prematch Tauson + `live_state` → `no_honest_ev`.

---

## References

- `.grok/skills/desk-run/SKILL.md` — clocks, canonical path, anti-patterns
- `.grok/skills/desk-run/research-seat.md` — card-first, floors, reject table
- `.grok/skills/desk-run/evidence-rep.md` — tennis T1 vs T2
- `nt_bridge/rates_prefetch.py` — `prefetch_collection`, `merge` at Flashscore enrich, `apply_card_haircuts`
- `nt_bridge/flashscore.py` — `parse_hh_facts`
- `nt_bridge/h2h_goals.py` — `merge_h2h`, `team_h2h_gf`
- `nt_bridge/specialty_evidence.py` — `tennis_set_rates`, `finalize_specialty_cards`
- `nt_bridge/line_score.py` — `score_selection`, `rescore_football_placeable`
- `nt_bridge/quality_mode.py` — `evidence_floor_reason`, tennis `n≥5`
- `nt_bridge/desk/shortlist_pipeline.py` — `run_shortlist_pipeline`
- `nt_bridge/research_contract.py` — `validate_placeable`
- `nt_bridge/seat_pack.py` — `enrich_mid_lines`, `pack_event_for_seat`
- `nt_bridge/rates_needed.py` — hole audit only
- `nt_bridge/commands/collect.py` — auto rates-prefetch
- `docs/superpowers/specs/2026-08-14-match-facts-prefetch-design.md`
- `docs/QUALITY_MODE.md`
- `tests/test_flashscore.py` — duplicate 2:0 counted as *n*=4 (the bug class)

---

## PR Plan

### PR 1 — Deduplicate H2H on the card SSOT

- **Title:** Deduplicate Flashscore/FotMob H2H and stop preferring the longer list
- **Files / components:** `nt_bridge/h2h_audit.py` (new), `nt_bridge/h2h_goals.py` (`merge_h2h`), `nt_bridge/flashscore.py` (`parse_hh_facts` date keys if present), `nt_bridge/fotmob.py` (`status.utcTime` → `matches[].date`), `nt_bridge/rates_prefetch.py` (try/except `audit_card` before `finalize_*`, re-`derive_flags`), `tests/test_h2h_and_needed.py`, `tests/test_flashscore.py`, `tests/test_h2h_audit.py`, `tests/test_line_score.py` if never-cleared fixtures change
- **Depends on:** none
- **Changes:** Sport-split unique-meeting rewrite. **Behavior change (document it):** ExactSets `n`, fortress `played>=4`, football `h2h_never_cleared`. **Does not kill tennis ML.**
- **Required tests:** (a) two dated football 1-1s → `n_deduped=2`; (b) FotMob `home_gf=[0,1,0]` + FS matches still `h2h_never_cleared`; (c) Shang–Sonego / tennis undated 2:1 + 1:2 + two 2:0 → `raw=4`, `deduped=2`. Confirm or record `dates_on_hh` from one real `df_hh_1_*` dump.

### PR 2 — Line-side flags + collection-wide ML pair + trap table

- **Title:** Flag favorite-vs-H2H-dog from collection-wide two-way ML
- **Files / components:** `nt_bridge/h2h_audit.py` (`extract_two_way_ml`, `blocking_by_side`, `form_win_rate`), `nt_bridge/rates_prefetch.py` (pass `events`; print trap table + `n_fav_vs_h2h_dog` / `audit_miss`), `nt_bridge/specialty_evidence.py` / `attach_rates_to_placeable` (copy `blocking_by_side` + `ml_pair`, **not** a flat blocking list), `nt_bridge/seat_pack.py` (join `blocking_flags` from card side map), `tests/test_h2h_audit.py`
- **Depends on:** PR 1
- **Changes:** Still **non-blocking**. Line-specific resolution lives here so PR4 is a one-file floor. Trap table prints **without** 1c.
- **Required tests:** favorite=1.42 **absent from mid-band**, dog @ 2.75 still gets `blocking_by_side.h2h_dog=["favorite_vs_h2h_dog"]`; HUB draw skipped; `ml_pair_incomplete` sets no flag; H2H tie sets no flag; `form_win_rate("WWDLD")==0.5`; G9 form `WLLLW` vs `WLWWW` puts `h2h_vs_form_conflict` on **leader only**; football HUB dog stores `ml_pair` but **`blocking_by_side` empty** (or flags diagnostic-only); two ML markets (`Vinner` + set-winner) → stored pair is the match-winner `Vinner`.

### PR 3 — Optional Stage 1c machine_board (trap artifact)

- **Title:** Emit optional machine_board with p0/λ EV and H2H trap diagnostics
- **Files / components:** `nt_bridge/machine_board.py` (new; 5s abort; cache λ matrix; stamp check), `nt_bridge/cli.py` / `run_nt.py` (`machine-board`; default paths from stamp), `nt_bridge/seat_pack.py` (`--machine-board` default `outbox/machine_board_<stamp>.json`; quarantine miss), `tests/test_machine_board.py`
- **Depends on:** PR 2. **Not required for the Tauson kill.**
- **Changes:** Read-only artifact. `ev_machine` is never seat `p_model`. Parent/skill CLI hook can wait for PR5.

### PR 4 — Enforce line-side flags and invented *n* (behavior change / rollback target)

- **Title:** Reject unaddressed fav-vs-H2H-dog and invented H2H *n*
- **Files / components:** `nt_bridge/quality_mode.py` (`evidence_floor_reason` only — keep `(pl)` signature), `nt_bridge/research_contract.py` (optional `h2h_n_exceeds_card`), `nt_bridge/desk/shortlist_pipeline.py` (reject rows include `blocking_flags` / `h2h_n_used` / `addressed_flags`), `tests/test_audit_floors.py`
- **Depends on:** PR 2 (PR 3 optional)
- **Changes:** Gate **only tennis** (1) `favorite_vs_h2h_dog` on the dog ML/HUB, (2) `h2h_vs_form_conflict` on the leader ML/HUB, (3) `h2h_n_used > h2h_n_deduped`. Football λ-backed HUB 2 is **not** dropped.
- **Required tests (G9):** placeable `cat=ML`, `odds=2.75`, `p_model=0.4136`, `h2h_n_deduped=2`, `three_set_n=2`, no `addressed_flags` → `no_honest_ev`; `resolution=reject` on a placeable → drop; `basis=form` against `WLLLW` vs `WLWWW` → drop; **`h2h_vs_form_conflict` + `resolution=place_leader` + `basis=form` → drop**; `basis=surface` → drop; invented `rank_home` on placeable → drop; **prematch + `basis=live_state` (`is_live` missing/False) → drop**; **`is_live=true` + `place_h2h_dog` + `live_state` allowed for fav-vs-dog (form-conflict still needs a non-form basis)**; Noskova favorite not blocked; ExactSets not blocked; **football HUB dog with card λ and EV>0 not dropped**; `h2h_n_used=4` > 2 → drop.

### PR 5 — Desk-run / research-seat wiring (text last)

- **Title:** Stage 1c optional row in desk-run; seats must address line-side flags
- **Files / components:** `.grok/skills/desk-run/SKILL.md` (1c **2s/5s** table row; Stage 8 counters; do **not** expand 45/90 collect+INIT), `.grok/skills/desk-run/research-seat.md` (five-line law + `addressed_flags.resolution=place_*`), `docs/QUALITY_MODE.md` (ExactSets **n≥5**; HUB/ML + line-side audit flags), copy of this design under `docs/superpowers/specs/` once accepted
- **Depends on:** PR 4 (PR 3 if the CLI hook is included)
- **Changes:** Orchestrator prints prefetch trap table (already from PR2). Optional `machine-board` after INIT. No new yes-gate. No clock steal.

Each PR is independently reviewable: PR1 is sport-split parser/merge (with documented ExactSets/fortress/never-cleared behavior); PR2 is additive line-side metadata + trap table; PR3 is an optional read-only artifact; PR4 is the gate / rollback target; PR5 is skill alignment after the code exists.
