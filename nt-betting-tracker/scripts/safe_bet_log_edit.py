#!/usr/bin/env python3
"""
safe_bet_log_edit.py - Local nt-bet-log-manager + nt-bankroll-tracker

Local-first (no GitHub). Rules:
- Append ONLY new pending bets at the bottom.
- Settlements: match Date/Match/Selection on an open row (Pending or ConfirmedPlaced);
  update ONLY Result + P_L_NOK. Abandoned is not open risk and not settleable.
- place_ack: Pending → ConfirmedPlaced (still open risk). Optional odds/stake
  rewrite Decimal_Odds / Stake_NOK on that same Pending row only (never insert).
- abandon: Pending|ConfirmedPlaced → Abandoned, P/L 0 (frees open risk).
- Always backup to bet_log_archives/ before mutation.
- Validate row counts pre/post.
- Equity (PC reset era 2026-07-28+): 500 + realized P/L from live bet_log.csv only.
  Pre-reset archives are historical and must NOT affect Equity.
- Short Notes Rule: details go in rounds/*.md, not bloated CSV cells.
"""

from __future__ import annotations

import csv
import json
import math
import shutil
import sys
from datetime import datetime
from pathlib import Path

# Sibling taxonomy SSOT (OPEN_RESULTS / TERMINAL_RESULTS / norm_result_token)
_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
from result_taxonomy import (  # noqa: E402
    OPEN_RESULTS,
    TERMINAL_RESULTS,
    norm_result_token,
)

BASE_DIR = Path(__file__).resolve().parent.parent
# Repo root (nt-betting-export) — learning.json lives under data/state/
REPO_ROOT = BASE_DIR.parent
LEARNING_JSON = REPO_ROOT / "data" / "state" / "learning.json"
# Import nt_bridge from repo root
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

BET_LOG = BASE_DIR / "bet_log.csv"
ARCHIVES = BASE_DIR / "bet_log_archives"
BANKROLL = BASE_DIR / "current_bankroll.md"
BASELINE_EQUITY = 500.0
ERA_LABEL = "2026-07-28 PC reset"
PHASE_STAKE_MIN = 10.0
PHASE_STAKE_MAX = 12.0
PHASE_ODDS_MIN = 1.01
# Core columns always present. Optional 8th: Notes (sources=/NO_WEB= tokens).
CORE_COLS = 7  # Date,Match,Selection,Decimal_Odds,Stake_NOK,Result,P_L_NOK
HEADER_7 = [
    "Date",
    "Match",
    "Selection",
    "Decimal_Odds",
    "Stake_NOK",
    "Result",
    "P_L_NOK",
]
HEADER_8 = HEADER_7 + ["Notes"]
EXPECTED_COLS = 7  # legacy name — validate accepts 7 or 8


def backup_log() -> Path:
    ARCHIVES.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = ARCHIVES / f"bet_log_{ts}.csv"
    shutil.copy2(BET_LOG, backup_path)
    print(f"Backup created: {backup_path}")
    return backup_path


def get_row_count() -> int:
    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        return sum(1 for _ in f) - 1


def read_full_log() -> str:
    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        return f.read()


def validate_csv_integrity():
    rows = []
    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        n = len(header)
        if n not in (7, 8):
            raise ValueError(
                f"Header column count mismatch: {n} not in (7, 8)"
            )
        for i, row in enumerate(reader, 1):
            if len(row) not in (7, 8):
                raise ValueError(f"Row {i} column count mismatch: {len(row)}")
            # pad short rows for uniform handling
            while len(row) < n:
                row.append("")
            rows.append(row)
    return len(rows), rows


def _ensure_notes_header() -> list[str]:
    """Return header list; migrate 7-col log to 8-col Notes on first write needing notes."""
    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    if len(header) >= 8 and (header[7] or "").lower() == "notes":
        return header
    # migrate in place to Notes column
    backup_log()
    new_header = HEADER_8
    with open(BET_LOG, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        w.writerow(new_header)
        for row in rows:
            padded = list(row) + [""] * max(0, 8 - len(row))
            w.writerow(padded[:8])
    print("Migrated bet_log.csv to 8 columns (added Notes).")
    return new_header


def _resolve_append_date(date: str, match: str) -> str:
    """Date = match Kick-off day from odds when possible (not log-session day)."""
    d = (date or "").strip()
    try:
        from match_date import resolve_match_date  # type: ignore

        resolved = resolve_match_date(match, fallback=d)
        if resolved:
            if d and resolved != d:
                print(
                    f"match_date: using Kick-off {resolved} for {match!r} "
                    f"(was {d})"
                )
            return resolved
    except Exception as exc:  # noqa: BLE001
        print(f"match_date warning: {exc}")
    return d


def compute_bankroll_figures():
    """Equity from live log only (post PC-reset era).

    Open risk = Pending + ConfirmedPlaced stakes (OPEN_RESULTS).
    Abandoned is neither open risk nor realized P/L.
    """
    live_pl = 0.0
    live_realized_n = 0
    pending_risk = 0.0
    pending_count = 0
    data_rows = 0

    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # header
        for row in reader:
            data_rows += 1
            try:
                stake = float(row[4]) if row[4] else 0.0
                result = norm_result_token(row[5] if len(row) > 5 else "")
                pl = float(row[6]) if row[6] else 0.0
            except (ValueError, IndexError):
                continue
            if result in OPEN_RESULTS:
                pending_risk += stake
                pending_count += 1
            elif result == "abandoned":
                # Not open risk; not realized sample (P/L stays 0)
                continue
            elif result in TERMINAL_RESULTS:
                live_pl += pl
                live_realized_n += 1
            # Unknown tokens: neither open risk nor realized

    equity = BASELINE_EQUITY + live_pl
    liquid = equity - pending_risk

    return {
        "equity": equity,
        "liquid": liquid,
        "realized_pl": live_pl,
        "pending_risk": pending_risk,
        "pending_count": pending_count,
        "data_rows": data_rows,
        "live_realized_n": live_realized_n,
    }


def recalc_bankroll():
    """Update current_bankroll.md from live bet_log.csv only."""
    figs = compute_bankroll_figures()
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    content = f"""# Current Bankroll (Local Grok Build - {ERA_LABEL})

**Baseline**: {BASELINE_EQUITY:.2f} NOK ({ERA_LABEL} - locked in)

**Equity rule**: Equity = {BASELINE_EQUITY:.0f} + SUM(realized P_L_NOK in live `bet_log.csv`).
Pre-reset files under `bet_log_archives/` are historical only and do not affect Equity.

**Current Equity**: {figs['equity']:.2f} NOK
**Total Realized P/L**: {figs['realized_pl']:.2f} NOK ({figs['live_realized_n']} settled rows)

**Pending at Risk**: {figs['pending_risk']:.2f} NOK ({figs['pending_count']} open bets: Pending + ConfirmedPlaced)

**Liquid Available**: {figs['liquid']:.2f} NOK (Equity - open risk)

**Last Updated**: {ts} via `scripts/safe_bet_log_edit.py`

## Verification Checklist
- [x] bet_log.csv row count: {figs['data_rows']} data rows
- [x] Equity from live log only (post-reset era)
- [x] Open risk from Pending + ConfirmedPlaced stakes (Abandoned excluded)
- [x] Backup policy: timestamped copy in bet_log_archives/ before mutations
- [x] Mutations only via this script (append_pending / settle_bet / place_ack / abandon)

**Single source of bet truth**: `bet_log.csv`
**Derived view**: `current_bankroll.md`
**Round detail**: `rounds/*.md` (Short Notes Rule)
"""
    with open(BANKROLL, "w", encoding="utf-8") as f:
        f.write(content)
    print(
        f"Bankroll updated. Equity={figs['equity']:.2f}, "
        f"Liquid={figs['liquid']:.2f}, Pending={figs['pending_risk']:.2f}"
    )
    _sync_luminant()
    return figs


def _sync_luminant() -> None:
    """Push classic ledger into LuminaNT data/ layout (best-effort)."""
    try:
        import importlib.util

        sync_path = BASE_DIR.parent / "scripts" / "sync_to_luminant.py"
        if not sync_path.is_file():
            print(f"LuminaNT sync skipped (missing {sync_path})")
            return
        spec = importlib.util.spec_from_file_location("sync_to_luminant", sync_path)
        if spec is None or spec.loader is None:
            return
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sync()
    except Exception as exc:  # noqa: BLE001 — never block classic mutations
        print(f"LuminaNT sync warning: {exc}")


def _norm_key_part(s: str) -> str:
    return " ".join((s or "").strip().lower().split())


def load_learning_state(path: Path | None = None) -> dict | None:
    """Load data/state/learning.json; None if missing/invalid."""
    p = path or LEARNING_JSON
    try:
        if not p.is_file():
            return None
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError, TypeError):
        return None


def _strip_learn_stake_tags(note: str) -> str:
    """Remove prior learn_stake / learn_mult_* / learn_market_key tokens for refresh."""
    if not note:
        return ""
    parts = [p.strip() for p in note.split(";") if p.strip()]
    keep = []
    drop_prefix = (
        "learn_stake=",
        "learn_mult_sport=",
        "learn_mult_market=",
        "learn_mult_band=",
        "learn_market_key=",
        "learn_path=",
        "learn_sport=",
    )
    for p in parts:
        low = p.lower()
        if any(low.startswith(d) for d in drop_prefix):
            continue
        keep.append(p)
    return "; ".join(keep)


def apply_learning_mults(
    match: str,
    selection: str,
    decimal_odds: str | float,
    stake_nok: str | float | None = None,
    short_note: str = "",
    *,
    learning: dict | None = None,
    sport: str | None = None,
    unit: float = PHASE_STAKE_MIN,
    phase_min: float = PHASE_STAKE_MIN,
    phase_max: float = PHASE_STAKE_MAX,
) -> tuple[str, str, dict]:
    """Resolve stake + Notes tags from learning.json (sport×market tree).

    Always preferred path for auto-log. Thin leaves stay ×1.0; stake clamped
    to phase band. Returns (stake_str, notes, resolve_dict).
    """
    from nt_bridge.learning_mults import resolve_mults

    try:
        from nt_bridge.sport_label import guess_sport
    except ImportError:
        def guess_sport(m: str, s: str = "") -> str:  # type: ignore
            return "unknown"

    state = learning if learning is not None else load_learning_state()
    sport_key = (sport or "").strip().lower()
    if not sport_key or sport_key in ("(empty)", "unknown"):
        sport_key = (guess_sport(match or "", selection or "") or "unknown").lower()

    try:
        odds_f = float(str(decimal_odds).replace(",", "."))
    except (TypeError, ValueError):
        odds_f = 0.0

    # unit: if caller passed a phase-valid stake, treat as unit base when mults
    # are neutral; resolve_mults uses unit=10 by default then geo-mean mults.
    try:
        caller_stake = float(str(stake_nok).replace(",", ".")) if stake_nok not in (None, "") else unit
    except (TypeError, ValueError):
        caller_stake = unit
    base_unit = unit
    if phase_min <= caller_stake <= phase_max:
        # Use configured unit (10) so mults scale from phase unit, not already-scaled stake
        base_unit = unit

    if state is None:
        # No learning file — keep phase-min stake, no mult tags required
        stake_final = max(phase_min, min(phase_max, round(caller_stake or unit)))
        note = (short_note or "").strip()
        if "learn_stake=" not in note.lower():
            tag = f"learn_stake={stake_final:g}; learn_mult_sport=1.0; learn_mult_market=1.0; learn_mult_band=1.0; learn_sport={sport_key}"
            note = f"{note}; {tag}".strip("; ").strip() if note else tag
        meta = {
            "sport": sport_key,
            "sport_mult": 1.0,
            "market_mult": 1.0,
            "band_mult": 1.0,
            "stake_nok": float(stake_final),
            "source": "no_learning_json",
        }
        return str(int(stake_final) if float(stake_final).is_integer() else stake_final), note, meta

    r = resolve_mults(
        state,
        sport_key,
        selection or "",
        odds_f,
        unit=base_unit,
        phase_min=phase_min,
        phase_max=phase_max,
    )
    stake_final = float(r.get("stake_nok") or unit)
    stake_final = max(phase_min, min(phase_max, stake_final))
    # Integer NOK for NT
    if abs(stake_final - round(stake_final)) < 1e-9:
        stake_s = str(int(round(stake_final)))
    else:
        stake_s = f"{stake_final:g}"

    note_core = _strip_learn_stake_tags(short_note or "")
    tags = (
        f"learn_stake={stake_s}; "
        f"learn_mult_sport={float(r.get('sport_mult') or 1):g}; "
        f"learn_mult_market={float(r.get('market_mult') or 1):g}; "
        f"learn_mult_band={float(r.get('band_mult') or 1):g}; "
        f"learn_market_key={r.get('market_key') or ''}; "
        f"learn_path={r.get('path') or ''}; "
        f"learn_sport={r.get('sport') or sport_key}"
    )
    note = f"{note_core}; {tags}".strip("; ").strip() if note_core else tags
    r = dict(r)
    r["source"] = "learning_json"
    r["stake_nok"] = float(stake_final)
    return stake_s, note, r


def find_open_duplicate(
    match: str,
    selection: str,
    decimal_odds: str,
    date: str | None = None,
) -> list[str] | None:
    """Return open row (as list) if Pending/ConfirmedPlaced already has same seat.

    Match key: match + selection + odds (and date when provided).
    Abandoned / settled rows do not block re-log.
    """
    want_m = _norm_key_part(match)
    want_s = _norm_key_part(selection)
    want_o = _norm_key_part(str(decimal_odds))
    want_d = _norm_key_part(date) if date else None
    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if len(row) < 6:
                continue
            res = norm_result_token(row[5])
            if res not in OPEN_RESULTS:
                continue
            if want_d is not None and _norm_key_part(row[0]) != want_d:
                continue
            if (
                _norm_key_part(row[1]) == want_m
                and _norm_key_part(row[2]) == want_s
                and _norm_key_part(row[3]) == want_o
            ):
                return row
    return None


def append_pending(
    date,
    match,
    selection,
    decimal_odds,
    stake_nok,
    short_note="",
    *,
    apply_learning_mults_flag: bool = True,
    sport: str | None = None,
    learning: dict | None = None,
):
    """Append Pending. Date should be match Kick-off day (auto-resolved from odds).

    short_note: keep Short Notes Rule; prefer sources=… or NO_WEB=… tokens.
    Refuses duplicate open seats (same match+selection+odds Pending/ConfirmedPlaced).

    Auto-log learning (default on): stake and learn_* tags come from
    data/state/learning.json via resolve_mults (sport×market leaf + global band).
    Pass apply_learning_mults_flag=False only for tests that need raw stake.
    """
    note = (short_note or "").strip()
    stake_out = stake_nok
    mult_meta: dict = {}

    if apply_learning_mults_flag:
        stake_out, note, mult_meta = apply_learning_mults(
            match,
            selection,
            decimal_odds,
            stake_nok,
            note,
            learning=learning,
            sport=sport,
        )
        print(
            "Learning mults: "
            f"sport={mult_meta.get('sport')} "
            f"path={mult_meta.get('path') or mult_meta.get('market_key')} "
            f"stake={stake_out} "
            f"×sport={mult_meta.get('sport_mult')} "
            f"×market={mult_meta.get('market_mult')} "
            f"×band={mult_meta.get('band_mult')} "
            f"src={mult_meta.get('source')}"
        )

    if note and len(note) > 400:
        print(
            "Warning: short_note long; put details in rounds/*.md. "
            "Truncating Notes cell to 400 chars."
        )
        note = note[:400]

    date = _resolve_append_date(date, match)
    if not date:
        raise ValueError(
            "append_pending requires a date (or resolvable Kick-off in odds dumps)"
        )

    dup = find_open_duplicate(match, selection, decimal_odds, date=date)
    if dup is not None:
        msg = (
            "DUPLICATE_OPEN_REFUSED: already open "
            f"(Result={dup[5]!r}) for match={match!r} selection={selection!r} "
            f"odds={decimal_odds!r} date={date!r}. "
            "Abandon or settle first; do not double-log."
        )
        print(msg, file=sys.stderr)
        raise ValueError(msg)

    pre_count = get_row_count()
    print(f"Pre-append row count (data): {pre_count}")
    header = _ensure_notes_header()
    backup_log()

    row = [date, match, selection, decimal_odds, stake_out, "Pending", "", note]
    # if still 7-col for some reason, drop notes cell
    if len(header) == 7:
        row = row[:7]

    with open(BET_LOG, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(row)

    post_count = get_row_count()
    print(f"Post-append row count (data): {post_count}")
    if post_count != pre_count + 1:
        raise RuntimeError("Row count validation FAILED after append!")

    last = read_full_log().splitlines()[-1]
    if "Pending" not in last:
        raise RuntimeError("Full content verification FAILED - last row not Pending")

    print(f"Append successful. Date={date} (match day). Notes in CSV + rounds/*.md.")
    recalc_bankroll()
    return True


def _canonical_settle_result(new_result: str) -> str:
    """Map settle token to stored Result (HalfWin/HalfLoss need special case)."""
    low = norm_result_token(new_result)
    special = {
        "halfwin": "HalfWin",
        "halfloss": "HalfLoss",
        "refunded": "Refunded",
    }
    if low in special:
        return special[low]
    return low.capitalize()


def settle_bet(date, match, selection, new_result, p_l_nok, additional_note=""):
    """Settle an open-risk row (Pending or ConfirmedPlaced)."""
    allowed = {"win", "loss", "void", "halfwin", "halfloss", "refunded"}
    if new_result.lower() not in allowed:
        raise ValueError(f"Invalid result. Use one of: {sorted(allowed)}")

    pre_count = get_row_count()
    print(f"Pre-settle row count (data): {pre_count}")
    backup_log()

    rows = []
    header = None
    updated = False
    target_key = (
        date.strip().lower(),
        match.strip().lower(),
        selection.strip().lower(),
    )

    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            row_key = (
                (row[0] or "").strip().lower(),
                (row[1] or "").strip().lower(),
                (row[2] or "").strip().lower(),
            )
            row_result = norm_result_token(row[5] if len(row) > 5 else "")
            if (
                row_key == target_key
                and row_result in OPEN_RESULTS
                and not updated
            ):
                row[5] = _canonical_settle_result(new_result)
                row[6] = str(p_l_nok)
                updated = True
                print(
                    f"Updated row for {date} | {match} | {selection} "
                    f"(was {row_result})"
                )
            rows.append(row)

    if not updated:
        raise ValueError(
            f"No matching open bet (Pending|ConfirmedPlaced) for: "
            f"{date} / {match} / {selection}"
        )

    with open(BET_LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(header)
        writer.writerows(rows)

    post_count = get_row_count()
    if post_count != pre_count:
        raise RuntimeError("Row count changed unexpectedly during settle!")

    print(
        "Settle successful. Details belong in rounds/*.md."
        + (f" Note: {additional_note[:80]}" if additional_note else "")
    )
    recalc_bankroll()
    return True


def _format_place_override(value) -> str:
    f = float(str(value).replace(",", "."))
    if abs(f - round(f)) < 1e-9:
        return str(int(round(f)))
    return format(f, "g")


def _require_place_override(value, *, label: str, minimum: float) -> str:
    f = float(str(value).replace(",", "."))
    if not math.isfinite(f) or f < minimum:
        raise ValueError(
            f"place_ack {label} must be a finite number >= {minimum:g} (got {value!r})"
        )
    return _format_place_override(f)


def place_ack(date, match, selection, odds=None, stake=None):
    """Pending → ConfirmedPlaced (ticket confirmed live on Norsk Tipping).

    Still open risk until Win/Loss/Void/…  Already ConfirmedPlaced is a no-op success.
    Optional odds/stake write Decimal_Odds / Stake_NOK on that Pending row only.
    """
    pre_count = get_row_count()
    print(f"Pre-place_ack row count (data): {pre_count}")
    backup_log()

    rows = []
    header = None
    updated = False
    already = False
    target_key = (
        date.strip().lower(),
        match.strip().lower(),
        selection.strip().lower(),
    )
    prev_result = ""

    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            row_key = (
                (row[0] or "").strip().lower(),
                (row[1] or "").strip().lower(),
                (row[2] or "").strip().lower(),
            )
            row_result = norm_result_token(row[5] if len(row) > 5 else "")
            if row_key == target_key and not updated and not already:
                if row_result == "confirmedplaced":
                    already = True
                    prev_result = row[5]
                    print(
                        f"Already ConfirmedPlaced: {date} | {match} | {selection}"
                    )
                elif row_result == "pending":
                    prev_result = row[5]
                    odds_s = None
                    stake_s = None
                    if stake is not None:
                        stake_s = _require_place_override(
                            stake, label="stake", minimum=PHASE_STAKE_MIN
                        )
                    if odds is not None:
                        odds_s = _require_place_override(
                            odds, label="odds", minimum=PHASE_ODDS_MIN
                        )
                    if odds_s is not None:
                        row[3] = odds_s
                    if stake_s is not None:
                        row[4] = stake_s
                    row[5] = "ConfirmedPlaced"
                    if len(row) > 6 and (row[6] is None or str(row[6]).strip() == ""):
                        row[6] = ""
                    updated = True
                    print(
                        f"place_ack: {date} | {match} | {selection} "
                        f"Pending → ConfirmedPlaced"
                    )
            rows.append(row)

    if already:
        post_count = get_row_count()
        if post_count != pre_count:
            raise RuntimeError("Row count changed unexpectedly during place_ack!")
        print("place_ack: already confirmed (no write).")
        recalc_bankroll()
        return {"ok": True, "already": True, "prev": prev_result or "ConfirmedPlaced"}

    if not updated:
        raise ValueError(
            f"No matching Pending bet for place_ack: {date} / {match} / {selection}"
        )

    with open(BET_LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(header)
        writer.writerows(rows)

    post_count = get_row_count()
    if post_count != pre_count:
        raise RuntimeError("Row count changed unexpectedly during place_ack!")

    print("place_ack successful.")
    recalc_bankroll()
    return {
        "ok": True,
        "already": False,
        "prev": "Pending",
        "result": "ConfirmedPlaced",
    }


def abandon(date, match, selection, reason=""):
    """Pending|ConfirmedPlaced → Abandoned (P/L 0; free open risk; keep audit row)."""
    pre_count = get_row_count()
    print(f"Pre-abandon row count (data): {pre_count}")
    backup_log()

    rows = []
    header = None
    updated = False
    target_key = (
        date.strip().lower(),
        match.strip().lower(),
        selection.strip().lower(),
    )
    prev_result = ""
    reason_s = (reason or "unspecified").strip()

    with open(BET_LOG, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            row_key = (
                (row[0] or "").strip().lower(),
                (row[1] or "").strip().lower(),
                (row[2] or "").strip().lower(),
            )
            row_result = norm_result_token(row[5] if len(row) > 5 else "")
            if (
                row_key == target_key
                and row_result in OPEN_RESULTS
                and not updated
            ):
                prev_result = row[5]
                row[5] = "Abandoned"
                row[6] = "0"
                updated = True
                print(
                    f"abandon: {date} | {match} | {selection} "
                    f"{prev_result} → Abandoned (reason={reason_s})"
                )
            rows.append(row)

    if not updated:
        raise ValueError(
            f"No matching open bet (Pending|ConfirmedPlaced) for abandon: "
            f"{date} / {match} / {selection}"
        )

    with open(BET_LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(header)
        writer.writerows(rows)

    post_count = get_row_count()
    if post_count != pre_count:
        raise RuntimeError("Row count changed unexpectedly during abandon!")

    print("Abandon successful. Row kept for audit; open risk freed.")
    recalc_bankroll()
    return {
        "ok": True,
        "prev": prev_result,
        "result": "Abandoned",
        "reason": reason_s,
        "p_l_nok": "0",
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python safe_bet_log_edit.py <action> [params...]")
        print(
            "  append_pending <date> <match> <selection> <odds> <stake> <short_notes>"
        )
        print(
            "  settle_bet <date> <match> <selection> <result> <p_l_nok> [additional_note]"
        )
        print("  place_ack <date> <match> <selection>")
        print("  abandon <date> <match> <selection> [reason]")
        print("  validate")
        print("  recalc_bankroll")
        sys.exit(1)

    action = sys.argv[1].lower().replace("-", "_")

    if action == "append_pending":
        if len(sys.argv) < 8:
            print("Missing params for append_pending")
            sys.exit(1)
        date, match, selection, odds, stake, notes = sys.argv[2:8]
        try:
            append_pending(date, match, selection, odds, stake, notes)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            sys.exit(1)
    elif action == "settle_bet":
        if len(sys.argv) < 7:
            print("Missing params for settle_bet")
            sys.exit(1)
        date, match, selection, result, pl = sys.argv[2:7]
        add_note = sys.argv[7] if len(sys.argv) > 7 else ""
        settle_bet(date, match, selection, result, pl, add_note)
    elif action == "place_ack":
        if len(sys.argv) < 5:
            print("Missing params for place_ack: <date> <match> <selection>")
            sys.exit(1)
        date, match, selection = sys.argv[2:5]
        place_ack(date, match, selection)
    elif action == "abandon":
        if len(sys.argv) < 5:
            print("Missing params for abandon: <date> <match> <selection> [reason]")
            sys.exit(1)
        date, match, selection = sys.argv[2:5]
        reason = sys.argv[5] if len(sys.argv) > 5 else ""
        abandon(date, match, selection, reason)
    elif action == "validate":
        count, _ = validate_csv_integrity()
        print(f"Validation OK. {count} data rows. Full integrity confirmed.")
        recalc_bankroll()
    elif action == "recalc_bankroll":
        recalc_bankroll()
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)


if __name__ == "__main__":
    main()
