# NT Betting Tracker — Grok Build + LuminaNT bridge

Always follow this AGENTS.md by the letter.

## Daily order (mandatory)

1. **Results first** — `inbox/results.txt` (junction from repo root `inbox/`)
   ```bash
   python nt-betting-tracker/scripts/settle_from_results.py
   # or: python run_nt.py settle --results inbox/results.txt
   ```
2. **Then odds** — `inbox/odds/current_odds_*.txt` only after settlements
3. Stage 1 + Stage 2 → portfolio → confirm → log
4. After log / place live on NT: `python run_nt.py refresh` (or rely on auto-sync), then place-ack when confirmed live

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

1. Stage 0 results first if any
2. Bankroll verify
3. Stage 1 full odds scan
4. Stage 2: attempt live web per pick
5. Logged Notes: `sources=` **or** `NO_WEB=` (`timeout` \| `no_results` \| `offline` \| `user_skip`); if both, prefer `sources=`
6. Diversify + min stake 10
7. Log only on confirm / auto-confirm
8. After every settle batch **same turn**: post-settlement-learning-reviewer (+ nt-learning-reviewer if edges change)

**Auto-confirm does not skip** the Stage 2 web attempt or the requirement to append `sources=` / `NO_WEB=` before log.

## Guidelines summary

See **`docs/GUIDELINES_OVERVIEW.md`** for max risk, stake bands, phase ladder, and live interpretation.  
Bridge limits: **`docs/LUMINANT_LIMITATIONS.md`**.

## Skills

| Skill | When |
|-------|------|
| `nt-betting-workflow` | Full day: Stage 0 results → odds → portfolio |
| `betting-value-calculator` | EV / stakes |
| `nt-bet-log-manager` | Append / settle |
| `nt-bankroll-tracker` | After log changes |
| `post-settlement-learning-reviewer` | After Stage 0 batch |
| `nt-learning-reviewer` | Patterns / edges |
