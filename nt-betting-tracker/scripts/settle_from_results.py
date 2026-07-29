#!/usr/bin/env python3
"""
Process inbox/results.txt → settle open-risk rows via safe_bet_log_edit.

Open set (settle-eligible): Pending + ConfirmedPlaced.
Abandoned is excluded from open risk and is not settled here.

Supports:
  A) Pipe/CSV lines: date|match|selection|result|p_l  (or 4-field without date)
  B) **Freeform blocks** (user default) — multi-line, no pipes:

       Fortaleza EC CE
       HUB
       Win
       19.50 nok payout

       San Diego Padres
       -1.5
       loss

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

_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))
from result_taxonomy import OPEN_RESULTS, norm_result_token  # noqa: E402

RESULT_WORDS = {
    "win": "Win",
    "loss": "Loss",
    "lose": "Loss",
    "lost": "Loss",
    "void": "Void",
    "refund": "Refunded",
    "refunded": "Refunded",
    "push": "Void",
    "halfwin": "HalfWin",
    "half-win": "HalfWin",
    "half loss": "HalfLoss",
    "halfloss": "HalfLoss",
    "half-loss": "HalfLoss",
}


def load_open() -> list[dict]:
    """Load settle-eligible rows: Pending and ConfirmedPlaced."""
    rows = []
    with LOG.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if norm_result_token(r.get("Result")) in OPEN_RESULTS:
                rows.append(r)
    return rows


def load_pending() -> list[dict]:
    return load_open()


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def _fold_result_token(s: str) -> str | None:
    t = norm(s)
    t = t.replace(".", "")
    if t in RESULT_WORDS:
        return RESULT_WORDS[t]
    # "win 19.50" etc
    for key, val in RESULT_WORDS.items():
        if t == key or t.startswith(key + " "):
            return val
    return None


def _parse_pl_fragment(s: str, stake: float | None, result: str) -> str | None:
    """Extract P/L from freeform line; payout NOK → profit = payout - stake."""
    raw = (s or "").strip()
    if not raw:
        return None
    low = raw.lower()
    # explicit signed number
    m = re.search(r"([+-]?\d+(?:[.,]\d+)?)\s*(?:nok)?\s*$", low)
    if "payout" in low or "utbetaling" in low:
        m2 = re.search(r"(\d+(?:[.,]\d+)?)", low)
        if m2 and stake is not None:
            payout = float(m2.group(1).replace(",", "."))
            return f"{round(payout - stake, 2):g}"
    if m and ("p/l" in low or "pl" in low or low[0] in "+-" or re.fullmatch(r"[+-]?\d+(?:[.,]\d+)?", low)):
        return m.group(1).replace(",", ".")
    # bare number after result already known
    m3 = re.fullmatch(r"([+-]?\d+(?:[.,]\d+)?)\s*(?:nok)?", low)
    if m3:
        return m3.group(1).replace(",", ".")
    # default from result + stake
    if stake is not None and result:
        rl = result.lower()
        if rl == "loss":
            return f"{-abs(stake):g}"
        if rl == "void" or rl == "refunded":
            return "0"
    return None


def parse_line(line: str) -> dict | None:
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    if "|" in s:
        parts = [p.strip() for p in s.split("|")]
    else:
        parts = next(csv.reader([s]))
        parts = [p.strip() for p in parts]

    if len(parts) == 5:
        date, match, selection, result, pl = parts
    elif len(parts) == 4:
        date, match, selection, result, pl = "", parts[0], parts[1], parts[2], parts[3]
    else:
        raise ValueError(f"Need 4 or 5 fields, got {len(parts)}: {s}")

    return {
        "date": date,
        "match": match,
        "selection": selection,
        "result": result,
        "p_l_nok": pl,
        "format": "structured",
    }


def parse_freeform_blocks(raw_lines: list[str]) -> list[dict]:
    """Parse blank-line-separated freeform result blocks.

    Typical block:
      match hint (team/player name)
      selection hint (HUB / Winner / -1.5 / Under 2.5)
      result word (win/loss/…)
      optional: 19.50 nok payout  |  -10  |  +4.70
    """
    # strip pure comments for body, keep structure via blanks
    body: list[str] = []
    for ln in raw_lines:
        if ln.strip().startswith("#"):
            continue
        body.append(ln)

    # split into blocks on blank lines
    blocks: list[list[str]] = []
    cur: list[str] = []
    for ln in body:
        if not ln.strip():
            if cur:
                blocks.append(cur)
                cur = []
            continue
        cur.append(ln.strip())
    if cur:
        blocks.append(cur)

    items: list[dict] = []
    for block in blocks:
        if not block:
            continue
        # find result line index
        res_i = None
        result = None
        for i, line in enumerate(block):
            r = _fold_result_token(line)
            if r:
                res_i = i
                result = r
                break
        if res_i is None or result is None:
            # single-line freeform fail — skip (structured path may catch)
            continue
        before = block[:res_i]
        after = block[res_i + 1 :]
        if not before:
            continue
        match_hint = before[0]
        sel_hint = " ".join(before[1:]) if len(before) > 1 else before[0]
        # if only one line before result, use it for both match+selection fuzzy
        if len(before) == 1:
            sel_hint = before[0]
        pl_raw = after[0] if after else ""
        items.append(
            {
                "date": "",
                "match": match_hint,
                "selection": sel_hint,
                "result": result,
                "p_l_nok": pl_raw,  # resolved after match with stake
                "format": "freeform",
                "_pl_raw": pl_raw,
            }
        )
    return items


def parse_results_file(raw_lines: list[str]) -> list[dict]:
    """Structured lines first; freeform blocks for the rest of the body."""
    items: list[dict] = []
    structured_line_idxs: set[int] = set()

    for i, ln in enumerate(raw_lines):
        try:
            item = parse_line(ln)
        except ValueError:
            continue
        if item:
            items.append(item)
            structured_line_idxs.add(i)

    # Freeform: only if no structured lines, OR always merge freeform from non-structured
    # Prefer always running freeform on non-comment body excluding lines already parsed
    free_src = [
        ("" if i in structured_line_idxs else ln) for i, ln in enumerate(raw_lines)
    ]
    free_items = parse_freeform_blocks(free_src)

    # If we already have structured, still add freeform (user may mix)
    # Dedup by (match,selection,result) roughly
    seen = {(norm(x["match"]), norm(x["selection"]), norm(x["result"])) for x in items}
    for fi in free_items:
        key = (norm(fi["match"]), norm(fi["selection"]), norm(fi["result"]))
        if key in seen:
            continue
        items.append(fi)
        seen.add(key)

    return items


def _token_set(s: str) -> set[str]:
    stop = {
        "vs",
        "v",
        "fc",
        "the",
        "and",
        "of",
        "at",
        "de",
        "la",
        "vinner",
        "winner",
        "hub",
        "totalt",
        "antall",
        "mal",
        "mål",
        "over",
        "under",
        "handikap",
        "handicap",
        "inkludert",
        "ekstra",
        "innings",
        "2-veis",
        "3-veis",
    }
    toks = re.findall(r"[a-z0-9]+", norm(s))
    return {t for t in toks if len(t) > 1 and t not in stop}


def find_open(open_rows: list[dict], item: dict) -> dict | None:
    """Match a results line/block to an open (Pending|ConfirmedPlaced) log row."""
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
        if d:
            for c in candidates:
                if norm(c.get("Date")) == d:
                    return c
        return candidates[0]
    # substring fuzzy
    for row in open_rows:
        if m and m in norm(row.get("Match")) and sel and sel in norm(row.get("Selection")):
            return row
    # freeform: token overlap on match + selection
    mt, st = _token_set(item["match"]), _token_set(item["selection"])
    if not mt:
        return None
    best = None
    best_score = 0
    for row in open_rows:
        rm, rs = _token_set(row.get("Match") or ""), _token_set(row.get("Selection") or "")
        score = 2 * len(mt & rm) + len(st & rs) + len(st & rm)
        # require some match identity
        if len(mt & rm) < 1:
            continue
        if score > best_score:
            best_score = score
            best = row
    # threshold: at least one match token + (selection signal or freeform match-only)
    if best is not None and best_score >= 2:
        return best
    return None


def find_pending(pending: list[dict], item: dict) -> dict | None:
    return find_open(pending, item)


def resolve_pl(item: dict, row: dict) -> str:
    """Compute p_l_nok string from freeform/structured item + matched row."""
    stake = None
    try:
        stake = float(row.get("Stake_NOK") or 0)
    except ValueError:
        stake = None
    odds = None
    try:
        odds = float(row.get("Decimal_Odds") or 0)
    except ValueError:
        odds = None

    raw = (item.get("p_l_nok") or item.get("_pl_raw") or "").strip()
    result = item["result"]

    if item.get("format") == "freeform" or (
        raw and not re.fullmatch(r"[+-]?\d+(?:[.,]\d+)?", raw.replace(" ", ""))
    ):
        pl = _parse_pl_fragment(raw, stake, result)
        if pl is not None:
            return pl
        # Win without payout → stake * (odds-1)
        if result.lower() == "win" and stake is not None and odds:
            return f"{round(stake * (odds - 1), 2):g}"
        if result.lower() == "loss" and stake is not None:
            return f"{-abs(stake):g}"
        if result.lower() in ("void", "refunded"):
            return "0"

    # structured numeric
    if raw:
        cleaned = raw.replace(",", ".").replace("nok", "").strip()
        try:
            return f"{float(cleaned):g}"
        except ValueError:
            pass
    if result.lower() == "loss" and stake is not None:
        return f"{-abs(stake):g}"
    if result.lower() == "win" and stake is not None and odds:
        return f"{round(stake * (odds - 1), 2):g}"
    return raw or "0"


def settle_one(row: dict, item: dict, dry_run: bool) -> None:
    date = row["Date"]
    match = row["Match"]
    selection = row["Selection"]
    result = item["result"]
    pl = resolve_pl(item, row)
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
    lines = RESULTS.read_text(encoding="utf-8").splitlines()
    header = [ln for ln in lines if ln.strip().startswith("#") or not ln.strip()]
    if not header:
        header = ["# RESULTS — processed; add new lines below", ""]
    # Keep freeform format instructions in header comments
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
    items = parse_results_file(raw_lines)

    if not items:
        print("No result lines to process (file empty or comments only).")
        return 0

    open_rows = load_open()
    print(
        f"Open in log (Pending|ConfirmedPlaced): {len(open_rows)}; "
        f"result items: {len(items)} "
        f"(freeform={sum(1 for i in items if i.get('format')=='freeform')}, "
        f"structured={sum(1 for i in items if i.get('format')=='structured')})"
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
