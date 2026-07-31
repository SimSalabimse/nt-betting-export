# Current guidelines overview (PC reset era)

**As of:** 2026-07-28 · **Source of truth:** `config.yaml`, playbook, skills, live bankroll/risk state.

---

## Bankroll & era

| Item | Value |
|------|--------|
| Baseline equity | **500 NOK** (locked PC reset 2026-07-28) |
| Equity formula | `500 + sum(settled P/L in live log)` |
| Liquid | Equity − pending stakes |
| Pre-reset history | Archives only — **not** in Equity |

---

## Current phase plan: **1A — Protect**

| Gate | Rule |
|------|------|
| Phase now | **1A Protect** (equity 500, settled count low) |
| Next unlock | **1B Stabilize** at equity ≥ **580** and settled ≥ **60** |
| Then | 2 Build (750 / 90) → 3 Expand (1200 / 130) → 4 Mature (2500 / 180) → 5 Scale (5000 / 250) |

### Stake band (1A)

| | |
|--|--|
| **Min stake** | **10 NOK** (NT floor; never below) |
| **Max stake per bet (phase)** | **12 NOK** in pure 1A config |
| **Practical note** | First portfolio used 10–15 NOK; keep new 1A tickets in **10–12** unless you explicitly raise phase |

### Round construction (1A)

| | |
|--|--|
| Max bets per round | **5** (config) |
| Max doubles per round | **0** (no doubles until Phase 2) |
| Diversification | Max **2 per category**; ≥ **2** sports or bet types |
| Combo | Max 1 double only from Phase 2+; no same-match legs |

---

## Risk caps (active numbers at 500 equity / 1A)

| Cap | Formula / rule | ~Now (500 equity) |
|-----|----------------|-------------------|
| **Daily risk cap** | `clamp(equity × 8%, 30, 42)` | **40 NOK** |
| **Remaining daily** | daily cap − open pending | **0 if pending ≥ 40** |
| **Open portfolio risk** | ≤ **18% of liquid** | ~80 NOK at liquid 443; room shrinks as pending rises |
| **Exploration open-risk cap** | Soft regime cap | **50 NOK** until settled ≥ 40 or equity ≥ 650 |
| **Daily loss stop** | ~4% equity-ish bridge / config stop | **~20 NOK** hard-stop style |
| **Weekly loss stop** | ~2× daily | **~40 NOK** |
| **can_bet** | False when remaining daily &lt; min stake or freezes | **Currently false** while pending 57 &gt; daily 40 |

**Interpretation:** With **57 NOK pending**, you are **over the 40 NOK daily phase cap**. Do not add new risk until settlements free capacity (or you consciously override).

### Totalgrense (NT operator mirror)

- Buffer: **5000 NOK** residual headroom rule in config  
- Daily/monthly NT limits: **null** (not set) — fill in `config.yaml` if you use real NT totalgrense

---

## Selection / EV rules

| Rule | Value |
|------|--------|
| Positive EV required | Yes after calculator (`p_model × odds − 1 &gt; 0`) — **this is the place bar** |
| Standard min EV | **0.0 hard** (`standard_min_ev: 0.0`); soft ranking prefer ~3% is optional, **not** a hard reject |
| Web / other books | Evidence for `sources=` only — **not** a sharp-book veto on NT prices |
| Probability haircut | **5%** before EV when modeling uncertainty (do not use to invent a +4% floor) |
| High odds (&gt; 2.5) | Prefer grade **A**, higher EV target **8%**, stake × **0.6**, max **2** per round |
| Research sources | Best-effort `sources=` or `NO_WEB=` — **not** a hard 6–12 URL gate |
| Volume | Aim **2–6** quality seats when risk allows; empty slip only when no honest +EV |
| Empty slip | Allowed (`empty_slip_ok: true`) — no force-bet when nothing is +EV |

---

## Process rules (skills)

1. **Results first** — `inbox/results.txt` → settle  
2. **Then odds** — `inbox/odds/current_odds_*.txt` → Stage 1 + 2  
3. Log only via `safe_bet_log_edit.py`  
4. Short notes in CSV; detail in `rounds/`  
5. Learning: additive only to `sport_edges_and_filters.md`  
6. LuminaNT: `data/bets.csv` synced automatically; odds board needs structured JSON  

---

## Live snapshot (when last synced)

Check live files for truth:

- `nt-betting-tracker/current_bankroll.md`
- `data/state/bankroll.json` / `risk.json` / `phase.json`

Typical after 5 pending (57 NOK):

- Equity **500** · Pending **57** · Liquid **443** · Phase **1A** · Daily remaining **0** · **can_bet: false** until settles
