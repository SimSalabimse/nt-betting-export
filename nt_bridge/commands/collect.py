"""``collect`` — fetch Oddsen board into classic dump + structured odds.

CLI::

    python run_nt.py collect --from 14:00 --to 23:00 --live yes|no [--date YYYY-MM-DD]

Exit codes:
  0 — success (ok and n_events > 0)
  1 — collect failed (ok=False) or empty board (n_events==0)
  2 — missing/invalid required CLI args
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Sequence

from nt_bridge.collector import ROOT, collect_all


def load_config(path: Path | None = None) -> dict[str, Any]:
    """Load tracker-root ``config.yaml`` (PyYAML safe_load)."""
    cfg_path = path or (ROOT / "config.yaml")
    if not cfg_path.is_file():
        return {}
    try:
        import yaml  # type: ignore[import-untyped]
    except ImportError:
        print("collect: PyYAML required to load config.yaml", file=sys.stderr)
        return {}
    text = cfg_path.read_text(encoding="utf-8")
    data = yaml.safe_load(text)
    return data if isinstance(data, dict) else {}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="run_nt.py collect",
        description=(
            "Collect NT Oddsen odds for an explicit kickoff window. "
            "--from, --to, and --live are always required (no silent defaults)."
        ),
    )
    p.add_argument(
        "--from",
        dest="window_from",
        required=True,
        metavar="HH:MM",
        help="Kickoff window start (Europe/Oslo HH:MM or YYYY-MM-DD HH:MM)",
    )
    p.add_argument(
        "--to",
        dest="window_to",
        required=True,
        metavar="HH:MM",
        help="Kickoff window end (Europe/Oslo HH:MM or YYYY-MM-DD HH:MM)",
    )
    p.add_argument(
        "--live",
        required=True,
        choices=("yes", "no"),
        help="Include in-play markets (yes|no) — always required",
    )
    p.add_argument(
        "--date",
        dest="day",
        default=None,
        metavar="YYYY-MM-DD",
        help="Calendar day for HH:MM window (default: today Europe/Oslo)",
    )
    return p


def run(argv: Sequence[str] | None = None) -> int:
    """Parse collect flags, run collector.collect_all, print summary."""
    parser = build_parser()
    try:
        args = parser.parse_args(list(argv) if argv is not None else None)
    except SystemExit as e:
        code = e.code
        if code is None:
            return 0
        return int(code) if isinstance(code, int) else 1

    live = args.live == "yes"
    cfg = load_config()

    try:
        meta = collect_all(
            cfg,
            window_from=args.window_from,
            window_to=args.window_to,
            live=live,
            day=args.day,
            mode_network=True,
        )
    except Exception as exc:  # noqa: BLE001 — surface soft to CLI
        print(f"collect failed: {exc}", file=sys.stderr)
        return 1

    n_events = int(meta.get("n_events") or 0)
    dump_path = meta.get("dump_path") or ""
    ok = bool(meta.get("ok"))

    print(f"ok={ok}")
    print(f"n_events={n_events}")
    if dump_path:
        print(f"dump_path={dump_path}")
    if meta.get("odds_latest"):
        print(f"odds_latest={meta['odds_latest']}")
    if meta.get("collection_path"):
        print(f"collection_path={meta['collection_path']}")
    if meta.get("error"):
        print(f"error={meta['error']}", file=sys.stderr)
    if meta.get("by_sport"):
        print(f"by_sport={meta['by_sport']}")

    if not ok or n_events == 0:
        return 1
    return 0
