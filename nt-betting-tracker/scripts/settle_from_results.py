#!/usr/bin/env python3
"""
Process inbox/results.txt → settle open-risk rows via safe_bet_log_edit.

Open set (settle-eligible): Pending + ConfirmedPlaced.
Abandoned is excluded from open risk and is not settled here.

Run BEFORE scanning new odds (daily order).

Usage:
  python nt-betting-tracker/scripts/settle_from_results.py
  python nt-betting-tracker/scripts/settle_from_results.py --dry-run
  python nt-betting-tracker/scripts/settle_from_results.py --archive
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
INBOX = BASE / "inbox"
RESULTS = INBOX / "results.txt"
LOG = BASE / "bet_log.csv"
EDIT = BASE / "scripts" / "safe_bet_log_edit.py"
ARCHIVE_DIR = INBOX / "results_archive"

# Shared taxonomy SSOT (same OPEN_RESULTS as safe_bet_log_edit / sync)
_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
from result_taxonomy import OPEN_RESULTS, norm_result_token  # noqa: E402


def load_open() -> list[dict]:
    """Load settle-eligible rows: Pending and ConfirmedPlaced."""
    rows = []
    with LOG.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if norm_result_token(r.get("Result")) in OPEN_RESULTS:
                rows.append(r)
    return rows


def load_pending() -> list[dict]:
    """Legacy name — same open set as load_open()."""
    return load_open()


def parse_line(line: str) -> dict | None:
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    # pipe format
    if "|" in s:
        parts = [p.strip() for p in s.split("|")]
    else:
        # CSV with possible quoted fields
        parts = next(csv.reader([s]))
        parts = [p.strip() for p in parts]

    if len(parts) == 5:
        date, match, selection, result, pl = parts
    elif len(parts) == 4:
        # match, selection, result, pl (no date)
        date, match, selection, result, pl = "", parts[0], parts[1], parts[2], parts[3]
    else:
        raise ValueError(f"Need 4 or 5 fields, got {len(parts)}: {s}")

    return {
        "date": date,
        "match": match,
        "selection": selection,
        "result": result,
        "p_l_nok": pl,
    }


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def find_open(open_rows: list[dict], item: dict) -> dict | None:
    """Match a results line to an open (Pending|ConfirmedPlaced) log row."""
    m, sel = norm(item["match"]), norm(item["selection"])
    d = norm(item["date"])
    candidates = []
    for row in open_rows:
        if norm(row.get("Match")) == m and norm(row.get("Selection")) == sel:
            if d and norm(row.get("Date")) != d:
                continue
            candidates.append(row)
    if len(candidates) == 1:
        return candidates[0]
    if len(candidates) > 1:
        # prefer exact date if provided
        if d:
            for c in candidates:
                if norm(c.get("Date")) == d:
                    return c
        return candidates[0]
    # fuzzy: selection contains or match contains
    for row in open_rows:
        if m and m in norm(row.get("Match")) and sel and sel in norm(row.get("Selection")):
            return row
    return None


def find_pending(pending: list[dict], item: dict) -> dict | None:
    """Legacy alias for find_open."""
    return find_open(pending, item)


def settle_one(row: dict, item: dict, dry_run: bool) -> None:
    date = row["Date"]
    match = row["Match"]
    selection = row["Selection"]
    result = item["result"]
    pl = item["p_l_nok"]
    cmd = [
        sys.executable,
        str(EDIT),
        "settle_bet",
        date,
        match,
        selection,
        result,
        str(pl),
    ]
    print("→", " ".join(cmd[2:]))
    if dry_run:
        return
    subprocess.check_call(cmd, cwd=str(BASE))


def archive_results() -> None:
    if not RESULTS.exists() or RESULTS.stat().st_size == 0:
        return
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = ARCHIVE_DIR / f"results_{ts}.txt"
    shutil.copy2(RESULTS, dest)
    # keep header comments only
    lines = RESULTS.read_text(encoding="utf-8").splitlines()
    header = [ln for ln in lines if ln.strip().startswith("#") or not ln.strip()]
    if not header:
        header = ["# RESULTS — processed; add new lines below", ""]
    RESULTS.write_text("\n".join(header).rstrip() + "\n", encoding="utf-8")
    print(f"Archived → {dest}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument(
        "--archive",
        action="store_true",
        help="After successful settles, archive results.txt and clear body",
    )
    args = ap.parse_args()

    if not RESULTS.exists():
        print(f"No results file: {RESULTS}")
        return 1

    raw_lines = RESULTS.read_text(encoding="utf-8").splitlines()
    items = []
    for ln in raw_lines:
        try:
            item = parse_line(ln)
        except ValueError as e:
            print(f"Skip bad line: {e}")
            continue
        if item:
            items.append(item)

    if not items:
        print("No result lines to process (file empty or comments only).")
        return 0

    open_rows = load_open()
    print(
        f"Open in log (Pending|ConfirmedPlaced): {len(open_rows)}; "
        f"result lines: {len(items)}"
    )

    ok, miss = 0, 0
    for item in items:
        row = find_open(open_rows, item)
        if not row:
            print(f"MISS no open match for: {item}")
            miss += 1
            continue
        try:
            settle_one(row, item, args.dry_run)
            ok += 1
            # remove from local open list so we don't double-hit
            open_rows = [
                p
                for p in open_rows
                if not (
                    norm(p.get("Match")) == norm(row.get("Match"))
                    and norm(p.get("Selection")) == norm(row.get("Selection"))
                    and norm(p.get("Date")) == norm(row.get("Date"))
                )
            ]
        except subprocess.CalledProcessError as e:
            print(f"FAIL settle: {e}")
            miss += 1

    print(f"Done. settled={ok} missed={miss} dry_run={args.dry_run}")
    if ok > 0 and not args.dry_run:
        print(
            "POST_SETTLE_LEARNING_REQUIRED: "
            "run post-settlement-learning-reviewer (+ nt-learning-reviewer if edges change) "
            "in this same operator turn before new odds Stage 1."
        )
    if args.archive and ok and not args.dry_run and miss == 0:
        archive_results()
    return 0 if miss == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
