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

    # Honesty banner: window filter vs broken collector (Phase F enforcement)
    _print_collect_honesty(meta, window_from=args.window_from, window_to=args.window_to)

    if not ok or n_events == 0:
        return 1
    return 0


def _print_collect_honesty(
    meta: dict,
    *,
    window_from: str,
    window_to: str,
) -> None:
    """Print explicit window-limited vs board-size lines for operators."""
    audits = meta.get("audits") or []
    pre = next((a for a in audits if a.get("mode") == "prematch"), None) or {}
    live_a = next(
        (a for a in audits if a.get("mode") in ("live", "live_window")), None
    ) or {}

    raw_in = pre.get("n_events_raw_in_window")
    if raw_in is None:
        raw_in = pre.get("n_events")
    pre_by = pre.get("by_sport") or {}
    live_by = live_a.get("by_sport") or {}
    live_n = int(live_a.get("n_events") or 0)
    depth1 = pre.get("depth1_by_sport") or {}
    depth2 = pre.get("depth2_by_sport") or {}
    # Sports seen at nav depth but not in final window board
    board_sports = set((meta.get("by_sport") or {}).keys()) | set(pre_by.keys()) | set(
        live_by.keys()
    )
    depth_sports = set(depth2.keys()) | {
        k for k, n in depth1.items() if isinstance(n, int) and n > 0
    }
    # Map common Norwegian names lightly for message
    outside_hint = sorted(
        s for s in depth_sports if s not in board_sports and s not in ("Populære", "Popul�re")
    )[:12]

    print("--- collect honesty ---")
    print(f"window={window_from}→{window_to} live={meta.get('live')}")
    if raw_in is not None:
        print(f"n_events_raw_in_window_prematch={raw_in}")
    print(f"n_events_prematch_board={pre.get('n_events', pre_by and sum(pre_by.values()) or 0)}")
    print(f"n_events_live={live_n}")
    print(f"n_events_board_total={meta.get('n_events')}")
    if pre_by:
        print(f"by_sport_prematch={pre_by}")
    if live_by:
        print(f"by_sport_live={live_by}")
    if outside_hint:
        print(
            "sports_seen_on_site_not_in_window_board="
            f"{outside_hint} "
            "(kick-offs outside window or not enriched — not necessarily a collect bug)"
        )
    print(
        "note=Board is WINDOW-FILTERED. Thin board means few kick-offs in range "
        "and/or live set; re-run with wider from/to if you expected more sports."
    )
    print("--- end collect honesty ---")
