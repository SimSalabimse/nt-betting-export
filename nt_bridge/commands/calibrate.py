"""``calibrate`` — rebuild/report calibration from notes p_model (bridge)."""
from __future__ import annotations

import csv
import json
import math
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge.evidence_from_rounds import parse_notes_meta

ROOT = Path(__file__).resolve().parent.parent.parent
BETS = ROOT / "data" / "bets.csv"
STATE = ROOT / "data" / "state"
CAL_PATH = STATE / "calibration.jsonl"

_CAL_RESULTS = frozenset({"win", "loss", "halfwin", "halfloss"})


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _norm_result(raw: str | None) -> str:
    return (raw or "").strip().lower().replace(" ", "").replace("_", "")


def _outcome_from_result(res: str) -> float | None:
    if res == "win":
        return 1.0
    if res == "loss":
        return 0.0
    if res in ("halfwin", "halfloss"):
        return 0.5
    return None


def _bin_label(p: float, width: float = 0.1) -> str:
    lo = math.floor(p / width) * width
    hi = lo + width
    return f"{lo:.1f}-{hi:.1f}"


def load_bet_rows() -> list[dict[str, str]]:
    if not BETS.exists():
        return []
    with BETS.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build_calibration_records(
    rows: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Settled Win/Loss (etc.) with p_model in notes → calibration records."""
    rows = rows if rows is not None else load_bet_rows()
    out: list[dict[str, Any]] = []
    ts = _now_iso()
    for r in rows:
        res = _norm_result(r.get("result"))
        if res not in _CAL_RESULTS:
            continue
        notes = r.get("notes") or ""
        meta = parse_notes_meta(notes)
        p = meta.get("p_model")
        if p is None:
            m = re.search(r"p_model[^\d]*([0-9]*\.?[0-9]+)", notes, re.I)
            if m:
                try:
                    p = float(m.group(1))
                except ValueError:
                    p = None
        if p is None:
            continue
        outcome = _outcome_from_result(res)
        if outcome is None:
            continue
        try:
            p_f = float(p)
        except (TypeError, ValueError):
            continue
        if not (0.0 <= p_f <= 1.0):
            continue
        out.append(
            {
                "bet_id": r.get("bet_id") or "",
                "date": r.get("date") or "",
                "match": r.get("match") or "",
                "selection": r.get("selection") or "",
                "result": r.get("result") or "",
                "p_model": round(p_f, 4),
                "outcome": outcome,
                "ev": meta.get("ev"),
                "bin": _bin_label(p_f),
                "sport": r.get("sport") or "",
                "source": "classic_bridge_notes",
                "ts": ts,
            }
        )
    return out


def write_calibration(
    records: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    records = records if records is not None else build_calibration_records()
    STATE.mkdir(parents=True, exist_ok=True)
    body = "\n".join(json.dumps(r, ensure_ascii=False) for r in records)
    CAL_PATH.write_text(body + ("\n" if body else ""), encoding="utf-8")
    return records


def _bin_report(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    buckets: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in records:
        buckets[r.get("bin") or "?"].append(r)
    report: list[dict[str, Any]] = []
    for key in sorted(buckets.keys()):
        items = buckets[key]
        n = len(items)
        mean_p = sum(float(i["p_model"]) for i in items) / n
        mean_o = sum(float(i["outcome"]) for i in items) / n
        report.append(
            {
                "bin": key,
                "n": n,
                "mean_p_model": round(mean_p, 4),
                "mean_outcome": round(mean_o, 4),
                "calibration_gap": round(mean_o - mean_p, 4),
            }
        )
    return report


def run_rebuild() -> int:
    records = write_calibration()
    print(
        json.dumps(
            {
                "bridge": "classic_skills_bridge",
                "action": "rebuild",
                "n_records": len(records),
                "path": str(CAL_PATH.relative_to(ROOT).as_posix()),
                "message": (
                    "Calibration rebuilt from settled bets with p_model in notes. "
                    "No force-review / control-signal side effects."
                ),
            },
            indent=2,
        )
    )
    return 0


def run_report() -> int:
    if CAL_PATH.exists() and CAL_PATH.stat().st_size > 0:
        records: list[dict[str, Any]] = []
        for ln in CAL_PATH.read_text(encoding="utf-8").splitlines():
            s = ln.strip()
            if not s:
                continue
            try:
                records.append(json.loads(s))
            except json.JSONDecodeError:
                continue
    else:
        records = build_calibration_records()
    bins = _bin_report(records)
    print(
        json.dumps(
            {
                "bridge": "classic_skills_bridge",
                "action": "report",
                "n_records": len(records),
                "bins": bins,
                "records": records,
                "message": (
                    "Bridge calibration is notes-based (p_model vs settled outcome). "
                    "Sample too small for force-review gates."
                    if len(records) < 10
                    else "Bridge calibration report from notes p_model."
                ),
            },
            indent=2,
            default=str,
        )
    )
    return 0


def run(action: str = "report", **_kwargs: Any) -> int:
    act = (action or "report").strip().lower()
    if act == "rebuild":
        return run_rebuild()
    if act in ("report", "status", ""):
        return run_report()
    print(f"BRIDGE_UNSUPPORTED calibrate {act}")
    return 1
