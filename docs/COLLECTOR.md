# Odds collector — Norsk Tipping Oddsen

## Purpose

First-class path so the operator **does not paste** dumps. Pulls **prematch events in an explicit kickoff window** and optional **live** markets into the same pipeline as classic inbox odds files.

Part of the hybrid desk on `nt-betting-export` (skills brain + classic SSOT + bridge projection).

## Required window (always)

There is **no silent default window**. Every collect invocation must pass:

| Flag | Required | Meaning |
|------|----------|---------|
| `--from` | yes | Kickoff window start (`HH:MM` or `YYYY-MM-DD HH:MM`, Europe/Oslo) |
| `--to` | yes | Kickoff window end (same formats) |
| `--live` | yes | `yes` or `no` — include in-play markets |
| `--date` | no | Calendar day for bare `HH:MM` (default: today Europe/Oslo) |

Prematch events are kept only when kickoff is in the inclusive `[from, to]` interval. Live markets are included only when `--live yes` (not window-filtered — kickoff is typically already past).

## CLI

```powershell
# Prematch only, evening board
python run_nt.py collect --from 14:00 --to 23:00 --live no

# With live + fixed calendar day
python run_nt.py collect --from 14:00 --to 23:00 --live yes --date 2026-07-29
```

### Exit codes

| Code | Meaning |
|------|---------|
| 0 | Success: `ok` and `n_events > 0` |
| 1 | Collect failed (`ok=false`) or empty board (`n_events==0`) |
| 2 | Missing / invalid required args |

Stdout prints `ok=`, `n_events=`, `dump_path=` (and related paths).

## Technical method

- **Endpoint:** public sportsbook content API used by the Oddsen web app  
  `https://www-opr1.sport2.norsk-tipping.no/services/content/get`
- **Headers:** browser-like + `poseidon: oddsen` (as the site’s own client)
- **Prematch:** `boNavigationTree` → nav nodes → `eventGroup` market groups; then **explicit** kickoff filter via `filter_events_by_kickoff`
- **Live:** `inplaySportListBySportType` → `liveDataSummaryAdvancedListBySportType` → `eventFullMarkets` (only if `--live yes`)
- **Rate limit / caps:** `config.yaml` → `collector:` (`rate_limit_seconds`, `max_prematch_events`, `max_live_events`, `max_workers`)
- **Implementation:** `nt_bridge/collector.py` (self-contained port; no `ntdesk` import)

## Outputs (export paths)

| Artifact | Path |
|----------|------|
| Classic dump (parser SSOT) | `nt-betting-tracker/inbox/odds/current_odds_{day}_{HHMM}.txt` |
| Junction mirror (if present) | `inbox/odds/current_odds_{day}_{HHMM}.txt` |
| Structured board (Lumina) | `data/odds/latest.json` |
| Artifacts copy | `artifacts/odds_structured.json` |
| Collection audit | `data/odds/collections/collection_{stamp}.json` |
| Last meta | `data/odds/latest_meta.json` |

Dump text uses classic fields (`Sport:`, `Event:`, `Kick-off:`, markets). Structured JSON is rebuilt via `scripts/inbox_odds_to_structured.py` so the board shape matches manual paste.

## Config

```yaml
# config.yaml
collector:
  enabled: true
  api_url: "https://www-opr1.sport2.norsk-tipping.no/services/content/get"
  rate_limit_seconds: 0.15
  max_workers: 8
  max_prematch_events: 200
  max_live_events: 80
  region: "1355"
  include_live_default: false  # CLI/skill still must pass --live explicitly
```

If `collector.enabled` is false, collect returns `ok=false` / exit 1.

## Fallback

Manual paste into `nt-betting-tracker/inbox/odds/current_odds_*.txt` (or root `inbox/odds/` junction) always works. Empty collect does **not** invent a board — exit 1 so the desk skill can stop or fall back deliberately.

## Residual legal / ToS risk

- **Personal research/use only**; no redistribution of NT odds feeds.
- Not an official NT partner API — **structure may change** without notice.
- Rate-limit and event caps reduce load; do not hammer.
- Residual process risk is accepted for personal desk use; keep caps conservative.

## Related

- Module: `nt_bridge/collector.py`, command: `nt_bridge/commands/collect.py`
- Desk skill: `/desk-run` (collect stage after settle + can_bet)
- Spec: `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md`
