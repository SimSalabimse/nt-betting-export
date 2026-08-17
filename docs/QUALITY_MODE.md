# Quality mode — coverage ledger + evidence floors (2026-08-12)

**Status:** ON by default (`data/state/quality_mode.json` `enabled`).  
**Meaning:** coverage ledger + these floors are ON. It does **not** mean ExactSets (or any family) is illegal.

**Code:** `nt_bridge/coverage_ledger.py` · `nt_bridge/quality_mode.py` · `nt_bridge/research_contract.py` · **canonical path** `nt_bridge/desk/shortlist_pipeline.py`

Spec: `docs/superpowers/specs/2026-08-12-coverage-machine-pipeline-design.md` · audit floors: `docs/superpowers/specs/2026-08-17-desk-run-audit-before-seats-design.md`

## Canonical path

```
board_coverage → coverage_ledger INIT → seats → APPLY
  → wave-2 IFF unfinished
  → python run_nt.py desk-pipeline --seats-dir outbox --run-id <stamp>
  → re-scan IFF complete && 0 survivors
  → pack → mutator
```

Order in `desk-pipeline`:

1. Research-contract validate (pure; no input mutation)
2. Evidence floors (`evidence_floor_reason`) — fail → `missing_evidence` / `no_honest_ev`
3. Rank by honest `EV = p_model × odds − 1`
4. Reject log → `data/state/shortlist_rejects.jsonl`
5. Match-sim fail-closed on `prior_only` football goals
6. Survivors only → packing / mutator

Empty survivors after a **finished file + re-scan** is `full_coverage_empty` — legal, not celebrated. Ad-hoc `outbox/_finalize_*.py` scripts are demoted.

## Laws

| ID | Law |
|----|-----|
| A | Every family stays eligible. Thin products need more evidence, not a park. |
| B | Place bar is **EV > 0** after floors for every family. |
| C | Rank by honest EV. `data_quality` is a **gate**, not a kill multiplier. |
| D | Learning `action=ban` is **not** applied on the desk path. |
| E | 2–6 is a Stage 8 **report**. Wave-2 is unfinished events only. |

Deleted from this path: `SUSPENDED_FAMILIES` as a hard zero · `enforce_core_share` as a reject · `EV × data_quality × maturity × (1 − repetition)` as a kill · `repetition_penalty` as a reject.

## Floors

| Who | Must have |
|-----|-----------|
| Every placeable | match, selection, odds, `p0`, `p_model`, `EV`, `cat` · match-path `sources=` or `NO_WEB=` · EV > 0 |
| Football goals | λ or xG; `cannot_estimate` / `prior_only` → not placeable |
| ExactSets | ≥1 numeric 3-set / hold-serve / H2H-BO3 field **and n≥5**. Blog-only = `missing_evidence` |
| Corners / cards / 1H totals | team rate or period-goal numbers |
| MLB / WNBA totals | starter or pace/total number |
| HUB / ML | universal bar **plus** tennis line-side audit flags (`favorite_vs_h2h_dog` / `h2h_vs_form_conflict`; football HUB is not this gate) |

## Toggle

```python
from nt_bridge.quality_mode import set_quality_mode, quality_mode_active
set_quality_mode(True, "coverage ledger + floors")
set_quality_mode(False, "operator")
```

## Scoring

```python
from nt_bridge.quality_mode import score_candidate, evidence_floor_reason

sc = score_candidate(family="ExactSets", odds=2.4, p_model=0.50, data_quality="partial")
# sc.score == honest EV; never suspended_family_quality_mode
```

## match-sim fail-closed

- `placeable=false` when `data_quality=prior_only` (football goals)
- `diagnostics.why_lambdas` printed every run
- Advisory only — never mutates the log

## Learning filters

`append_enforceable_rule` may still write `data/state/enforceable_filters.json` for the diary. Those bans are **not** a desk-pipeline gate. Recent ROI does not raise, lower, or freeze a family.
