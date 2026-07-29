"""Dual-ledger paths and helpers (classic SSOT + luminant projection)."""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CLASSIC_LOG = ROOT / "nt-betting-tracker" / "bet_log.csv"
CLASSIC_BANKROLL_MD = ROOT / "nt-betting-tracker" / "current_bankroll.md"
DATA = ROOT / "data"
BETS_CSV = DATA / "bets.csv"

CLASSIC_HEADER = [
    "Date",
    "Match",
    "Selection",
    "Decimal_Odds",
    "Stake_NOK",
    "Result",
    "P_L_NOK",
]
# Optional 8th column for Stage 2 evidence tokens (sources= / NO_WEB=)
CLASSIC_HEADER_WITH_NOTES = CLASSIC_HEADER + ["Notes"]

# Open-risk set (PR2): Pending + ConfirmedPlaced.
OPEN_RESULTS = frozenset({"pending", "confirmedplaced"})
TERMINAL_RESULTS = frozenset(
    {"win", "loss", "void", "refunded", "halfwin", "halfloss"}
)


def bet_id(date: str, match: str, selection: str, odds: str) -> str:
    """Same id scheme as ``scripts/sync_to_luminant.bet_id``."""
    raw = f"{date}|{match}|{selection}|{odds}".encode("utf-8")
    return hashlib.sha1(raw).hexdigest()[:12]


def read_classic_rows(path: Path | None = None) -> list[dict[str, str]]:
    log = path or CLASSIC_LOG
    if not log.exists():
        return []
    rows: list[dict[str, str]] = []
    with log.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({k: (v if v is not None else "") for k, v in row.items()})
    return rows


def read_luminant_rows(path: Path | None = None) -> list[dict[str, str]]:
    p = path or BETS_CSV
    if not p.exists():
        return []
    rows: list[dict[str, str]] = []
    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({k: (v if v is not None else "") for k, v in row.items()})
    return rows


def classic_header_ok(path: Path | None = None) -> tuple[bool, str]:
    log = path or CLASSIC_LOG
    if not log.exists():
        return False, f"missing classic log: {log}"
    with log.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        try:
            header = next(reader)
        except StopIteration:
            return False, "classic log empty"
    # Allow BOM / whitespace; Notes column optional (8th)
    cleaned = [h.strip().lstrip("\ufeff") for h in header]
    if cleaned not in (CLASSIC_HEADER, CLASSIC_HEADER_WITH_NOTES):
        return (
            False,
            f"classic header mismatch: got {cleaned}, "
            f"want {CLASSIC_HEADER} or {CLASSIC_HEADER_WITH_NOTES}",
        )
    return True, "ok"


def dual_ledger_counts() -> dict[str, Any]:
    classic = read_classic_rows()
    luminant = read_luminant_rows()
    return {
        "classic_n": len(classic),
        "luminant_n": len(luminant),
        "classic_path": str(CLASSIC_LOG),
        "luminant_path": str(BETS_CSV),
    }


def classic_row_bet_id(row: dict[str, str]) -> str:
    """Compute bridge bet_id for a classic 7-col row."""
    return bet_id(
        (row.get("Date") or "").strip(),
        (row.get("Match") or "").strip(),
        (row.get("Selection") or "").strip(),
        (row.get("Decimal_Odds") or "").strip(),
    )


def classic_bet_id_map(
    rows: list[dict[str, str]] | None = None,
) -> dict[str, dict[str, str]]:
    """Map bet_id → classic row (first occurrence wins)."""
    out: dict[str, dict[str, str]] = {}
    for row in rows if rows is not None else read_classic_rows():
        bid = classic_row_bet_id(row)
        if bid and bid not in out:
            out[bid] = row
    return out


def luminant_bet_id_map(
    rows: list[dict[str, str]] | None = None,
) -> dict[str, dict[str, str]]:
    """Map bet_id → luminant (data/bets.csv) row."""
    out: dict[str, dict[str, str]] = {}
    for row in rows if rows is not None else read_luminant_rows():
        bid = (row.get("bet_id") or "").strip()
        if bid and bid not in out:
            out[bid] = row
    return out


def parse_ids_arg(ids: str | None) -> list[str]:
    """Parse comma-separated --ids into a de-duplicated ordered list."""
    if not ids:
        return []
    seen: set[str] = set()
    out: list[str] = []
    for part in ids.split(","):
        bid = part.strip()
        if not bid or bid in seen:
            continue
        seen.add(bid)
        out.append(bid)
    return out


def resolve_bet_ids(
    ids: list[str],
    *,
    classic_rows: list[dict[str, str]] | None = None,
    luminant_rows: list[dict[str, str]] | None = None,
) -> tuple[list[dict[str, Any]], list[str], list[str]]:
    """Resolve bet_ids → classic rows via classic SSOT + luminant map.

    Returns (resolved, missing, desync) where each resolved item is::

        {
          "bet_id": str,
          "date": str,
          "match": str,
          "selection": str,
          "odds": str,
          "result": str,   # classic Result
          "stake": str,
          "classic": dict, # full classic row
        }

    * missing — id not in classic or luminant
    * desync — id in luminant (data/bets.csv) but no classic row with same key
      (operator should run refresh/sync)
    """
    classic = classic_rows if classic_rows is not None else read_classic_rows()
    luminant = luminant_rows if luminant_rows is not None else read_luminant_rows()
    by_classic = classic_bet_id_map(classic)
    by_luminant = luminant_bet_id_map(luminant)

    # Also index classic by (date, match, selection, odds) for luminant→classic
    classic_by_key: dict[tuple[str, str, str, str], dict[str, str]] = {}
    for row in classic:
        key = (
            (row.get("Date") or "").strip(),
            (row.get("Match") or "").strip(),
            (row.get("Selection") or "").strip(),
            (row.get("Decimal_Odds") or "").strip(),
        )
        if key not in classic_by_key:
            classic_by_key[key] = row

    resolved: list[dict[str, Any]] = []
    missing: list[str] = []
    desync: list[str] = []

    for bid in ids:
        crow = by_classic.get(bid)
        if crow is None and bid in by_luminant:
            # UI ids come from data/bets.csv — map fields back to classic row
            lrow = by_luminant[bid]
            key = (
                (lrow.get("date") or "").strip(),
                (lrow.get("match") or "").strip(),
                (lrow.get("selection") or "").strip(),
                (lrow.get("decimal_odds") or "").strip(),
            )
            crow = classic_by_key.get(key)
            if crow is None:
                desync.append(bid)
                continue
        if crow is None:
            missing.append(bid)
            continue
        resolved.append(
            {
                "bet_id": bid,
                "date": (crow.get("Date") or "").strip(),
                "match": (crow.get("Match") or "").strip(),
                "selection": (crow.get("Selection") or "").strip(),
                "odds": (crow.get("Decimal_Odds") or "").strip(),
                "result": (crow.get("Result") or "").strip(),
                "stake": (crow.get("Stake_NOK") or "").strip(),
                "classic": crow,
            }
        )
    return resolved, missing, desync
