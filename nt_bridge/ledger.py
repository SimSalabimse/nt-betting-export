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

# Open-risk set (PR2 will use ConfirmedPlaced fully). Documented early for shared use.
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
    # Allow BOM / whitespace
    cleaned = [h.strip().lstrip("\ufeff") for h in header]
    if cleaned != CLASSIC_HEADER:
        return False, f"classic header mismatch: got {cleaned}, want {CLASSIC_HEADER}"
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
