# Design: Desk-run U-clock speed (vital web, deferred learn)

| Field | Value |
|-------|-------|
| **Title** | Fast urgent pulse without dumping P1 data |
| **Date** | 2026-08-13 |
| **Status** | Draft for operator review |
| **Repo** | `nt-betting-export` only |
| **Amends** | `.grok/skills/desk-run/SKILL.md`, `.grok/skills/desk-run/research-seat.md` (clocks already written; **enforce** them + add tight-path Stage 0) |
| **Does not replace** | Coverage ledger law, EV>0, λ/xG football floor, no `append_pending` from seats, Wave L 8/12 |

---

## 1. Problem (2026-08-13 19:00–21:00)

Operator started ~11 min before first KO (skill wants 15–20). Collect 18:52 (56s). U seats spawned ~18:55. Law: write **3:00**, parent APPLY **4:00**, U hard **~7 min from collect**. Seats did 8–15 min of web. **Zero U JSON at the stop.** 21 urgent closed `missing_evidence`. Late U files (3–5 placeables each) arrived after 19:00 and were illegal to apply. First PLACE_THESE ~19:15 (L only). Settle+learn before collect was ~2 min.

Failure mode: **clock miss**, not “no edge on the 19:00 board.”

---

## 2. Decisions (locked)

| Decision | Choice |
|----------|--------|
| Approach | Clock is law + **skinny U web** + **deferred learn** when tight |
| Tight trigger | First KO in the window **<12 min** away (Europe/Oslo), or operator says “tight” |
| Stage 0 tight | Settle → refresh → `assert-can-bet` only. Learn + round file **after** first `PLACE_THESE` in chat |
| Stage 0 plenty | ≥15 min to first KO: today’s full settle-learn **before** collect is allowed |
| U write / APPLY | Seats write at **T+3:00**. Parent **APPLY at T+4:00**. No waiting for a late “good” file |
| Late U JSON | **Ignore.** Do not reopen U `missing_evidence` in L |
| U web | **≤2 HTTP pulls per event**, only the **P1 pair** for that sport (`docs/data_sources.md`) |
| Scan quota | Still `min(4, n_mid)` **board lines**, not 4 websites |
| Quality that stays | EV>0 · collection odds · football λ/xG or not placeable · no homepage-only · no seat `append_pending` |
| Quality U may drop | P2/P3 sites · dual-injury hunt (`injury_conf=single` max T2 on one TM page) · 8-URL essays |
| L | Unchanged 8 / 12 from L start; current deeper dig |
| NT collect | Still one shot, ≤90s. **Do not** rebuild the NT scraper in this spec |
| Results path | Always settle **both** `inbox/results.txt` and `nt-betting-tracker/inbox/results.txt` (copy the dirty one) |

---

## 3. Tight Stage 0

When tight:

1. If either results file has non-comment body: copy dirty → tracker inbox (and root), run `settle_from_results.py --archive`, `run_nt.py refresh`, `assert-can-bet`.
2. Target **<45s**. No 4-minute settle-learn seats. No round-file novel.
3. `settle-learn-check` on this path: **`n_seats=0` is legal** (orchestrator will write `learn=` after the slip). Do not block collect.
4. `can_bet=false` → STOP (no collect), same as today.
5. After the **first** `PLACE_THESE` is printed in operator chat: write `learn=` table + `nt-betting-tracker/rounds/YYYY-MM-DD_settle_learn_<hhmm>.md`. `may_update_edges` only for `process_miss` / `mixed`. Never delay U for that.

When **not** tight (≥15 min): existing Stage 0c (learn before collect) remains valid.

---

## 4. U pulse (enforced)

```
collect (≤90s) + board_coverage + ledger INIT + seat_pack --band urgent
  → spawn N_u = min(n_research_seats(n_urgent), 4) immediately
  → T+3:00 seats must have written outbox/research_seat_<ID>_<stamp>_U.json
  → T+4:00 APPLY whatever exists; missing seat → orchestrator missing_evidence for that slice
  → desk-pipeline + pack + append (if survivors) + PRINT PLACE_THESE
  → U hard ~7 min from collect — no wave-2 / re-scan if <120s / <90s remain
```

Parent must **not** wait past 4:00 for a live subagent. Kill/ignore after APPLY.

### U seat web (vital pair only)

| Sport | Pull at most 2, match-path |
|-------|----------------------------|
| Football | FBref **or** Understat (rates/xG) **and/or** Transfermarkt (injuries) |
| Tennis | TennisExplorer + ATP/WTA |
| MLB | statsapi.mlb.com / Baseball Savant (starter + line) |
| LoL / CS | gol.gg **or** Liquipedia / HLTV **match page** (not site root) |

No Sofascore/FotMob/blog tour on U. If P1 fails: `NO_WEB=` / `missing_evidence` / `xg=na` and **still write at 3:00**.

Football goals placeable: λ or xG from those pulls + URL, or **not placeable**. Do not invent λ.

`injury_conf`: `dual` only if both U pulls are independent injury URLs (rare). One TM page → `single` (T2 max). `NO_WEB=` → `none`.

### U seat write contract

At 3:00 write even if unread events remain → those rows `missing_evidence`.  
Placeables still need: match, exact NT selection, odds, `p0`, `p_model`, EV>0, `cat`, `structure`, `sources=` or `NO_WEB=`, `cycle_pressure`, `Tier_winner`.  
Closed reject reasons only.

---

## 5. L pulse

Unchanged: start **after** U PLACE_THESE is in chat. 8 min write / 12 min hard from **L start**. Deeper dig allowed. Do not reopen U `missing_evidence`.

After L slip (if L ran): append PLACE_THESE. Then deferred learn if it was still pending from tight Stage 0.

---

## 6. Files to change (implementation hint)

| File | Change |
|------|--------|
| `.grok/skills/desk-run/SKILL.md` | Tight Stage 0; enforce T+4:00 APPLY; results dual-path; `settle-learn-check` n_seats=0 on tight path |
| `.grok/skills/desk-run/research-seat.md` | U: ≤2 P1 pulls; write-at-3:00 even if unread; injury_conf single OK |
| `nt_bridge` settle-learn-check (if it hard-fails n_seats=0) | Allow n_seats=0 when a `--tight` / env / flag is set **or** document orchestrator bypass only on tight path |
| Not this spec | NT collect scraper, LuminaNT UI, 8 U seats |

---

## 7. Verify

1. Tight dry-run: dirty results + first KO in 10 min → settle+can_bet <45s, collect starts, **no** learn file yet.  
2. U seats: at 4:00 every urgent `event_key` has a closed row **or** orchestrator `missing_evidence`.  
3. No U seat JSON applied after 4:00.  
4. First PLACE_THESE in chat before ~7 min from collect when pipeline has survivors.  
5. Learn table appears **after** that chat print.  
6. Football placeable without λ/xG URL still refused.  
7. L still 8/12 and does not see U `missing_evidence` as its slice.

No TBD.
