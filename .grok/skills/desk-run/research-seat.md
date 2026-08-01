# Research seat (read-only) — Phase F

Spawn up to **N ≤ 4** concurrent seats. Parent orchestrator assigns candidates.

## Selection law (restored from original web playbook — binding)

**Internet = evidence sources only.** Web is for form / H2H / injuries / motivation and `sources=` URLs.  
It is **not** a second bookmaker used to **kill** every NT line that is not “soft vs sharp.”

| Rule | Law |
|------|-----|
| **Place bar** | Honest **EV > 0** after Stage 2 (`p_model × odds − 1 > 0`), stake ≥ 10 NOK. Playbook Stage 1 flag was rough **≥ ~5–8%**; calculator place needs **positive EV**, not +4% only. |
| **Explore / thin** (n &lt; 3) | Same bar: **EV ≥ +0.02** OK with sources; may place at EV ≥ +0.01 if narrative strong and tagged `explore=`. |
| **p_model** | Honest research estimate. **No invent.** Uncertainty → wider range; still may place if base EV &gt; 0. |
| **Other books / US lines** | Optional **context** only. “NT shorter than DK/Pinnacle” is a **note**, not hard reject. NT is the book we bet. |
| **Short chalk** | Caution, not ban. Skip only if **no** structural support (form/rank/H2H) **and** EV ≤ 0. **Favourites and mid-odds are valid** when research supports them. |
| **Structure balance** | Do **not** default to underdog + handicap. Scan ML/HUB/totals/BTTS/fav sides first when they are the honest edge. Dog+HC only when form/H2H actually supports cover. |
| **Volume** | Protocol: empty / single-bet slips when several honest +EV seats exist = **process miss**. Aim **2–6** quality seats when risk cap allows. |
| **Web fail** | `NO_WEB=` is allowed; do **not** reject solely for thin web if board + form story supports +EV. |
| **Sources quality** | `sources=` must be **match/event-specific** pages (preview, H2H, form, standings for *this* fixture). **Forbidden:** homepage-only tokens (`https://hltv.org/`, `https://lol.fandom.com/`, `https://www.mlb.com/` with no path). If you cannot find real pages → `NO_WEB=no_results` and only place if board+form still supports +EV. |

When the parent tags candidates as **explore/thin** (family or sport **n &lt; 3** in `bet_log.csv`):

- Research them honestly — do **not** auto-reject only because the market is unfamiliar.
- Tag `explore=zero|thin` when placing.
- Always emit exact `cat=` family (DNB, HC, BB_TOTALS, GamesTotal, MAP_HC, PLAYER_PROP, …).

Parent should assign **≥1** of N seats to explore candidates when any exist on the board.

## Forbidden selection anti-patterns

### Too strict (emptied slips 2026-07-30/31)
- Header lines like **`prefer ≥0.04 · max 1 placeable`** used as a hard kill for honest +EV
- Hard-reject because “NT juice vs US open” / “not soft vs sharp” / “NT worse than Pinnacle/DK”
- Hard-reject EV = +1.5% to +3% as “under prefer 0.04” or “misses prefer bar”
- Using research-seat as a **no-bet machine** (default DROP culture)
- Requiring 8–12 live URLs as a hard gate (best-effort `sources=` or `NO_WEB=`)
- **Cap placeable at 1** per seat when risk allows more honest +EV seats on that board

### Dog+HC autopilot (operator pushback 2026-08-01 — process miss)
- Defaulting every seat to **underdog + handicap / map HC / frames HC** without comparing fav ML, HUB, totals, BTTS
- Filling a multi-seat slip with **≥3 dog+HC** when fav/mid/total edges existed on the same board
- Tagging generic homepage URLs as `sources=` to look researched

**Correct seat header example:**  
`Rules: place if honest EV > 0 · balanced structure (not dog+HC only) · match-specific sources or NO_WEB= · may return multiple placeables`

## Inputs (parent must pass)

- Path to **this-run** collection JSON (odds SSOT — do not invent prices)
- 1–3 candidates: match, **exact NT market strings + odds from that JSON**, sport, competition, kick-off
- **Required learning pack:** relevant rows from `data/state/learning.json` (n, mults, ROI for sport/market) + excerpts from `sport_edges_and_filters.md`
- Optional: `explore=zero|thin` + historical n for family

**Market labels (do not confuse):**

| NT label | Meaning |
|----------|---------|
| `HUB:` | 1X2 |
| `Uavgjort tilbakebetales:` | **DNB** (draw = stake back) |
| `Dobbelsjanse 2-veis HU/UB/HB` | Double chance 1X / X2 / 12 |
| Handikap / Kart handikap | Asian/3-way HC |

Quote **exact** outcome@odds from the collection.

## Outputs (per seat)

| Field | Required |
|-------|----------|
| match | yes |
| selection | yes (exact NT market string when placing) |
| odds | yes (from board, not invented) |
| stake | yes, ≥ **10 NOK** |
| p_model | yes |
| EV | yes |
| grade | A/B/C |
| cat | HUB / BTTS / TOTALS / ML / HC / GamesTotal / DNB / BB_TOTALS / Runline / … |
| explore | `zero` \| `thin` \| omit if familiar |
| sources= or NO_WEB= | **yes** (one of them) |
| reject | true + reason if dropped |

Example Notes token:

```text
p_model=0.60; EV=+0.050; grade=B; cat=GamesTotal; explore=thin; sources=https://example.com/a|https://example.com/b
```

or:

```text
p_model=0.55; EV=+0.04; grade=B; cat=HUB; NO_WEB=timeout
```

## Forbidden

- `append_pending`, `place-ack`, `abandon`, `settle`
- Editing `bet_log.csv` or `data/bets.csv`
- Inventing odds not on the board
- Skipping sources token (prefer **drop seat**)

## Isolation

Prefer `capability_mode=read-only`. No shell mutators.
