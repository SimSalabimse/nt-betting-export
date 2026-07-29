"""``desk-event`` — append or tail desk_run_events.jsonl.

CLI::

    python run_nt.py desk-event --stage collect --status ok [--run-id RID] [--detail JSON]
    python run_nt.py desk-event --tail 20
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from nt_bridge.desk_run_events import (
    DEFAULT_PATH,
    append_event,
    new_run_id,
    read_last_run,
)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="run_nt.py desk-event")
    p.add_argument("--stage", default=None, help="Event stage (start, collect, …)")
    p.add_argument(
        "--status",
        default="ok",
        choices=("ok", "warn", "error", "skipped"),
        help="Event status",
    )
    p.add_argument("--run-id", default=None, dest="run_id")
    p.add_argument(
        "--detail",
        default=None,
        help='JSON object string for detail, e.g. {"n_events":19}',
    )
    p.add_argument("--halt", action="store_true", help="Mark halt=true")
    p.add_argument(
        "--tail",
        type=int,
        default=None,
        metavar="N",
        help="Print last run events (up to N lines of file scan) and exit",
    )
    return p


def run(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.tail is not None:
        events = read_last_run(max_lines=max(args.tail, 50))
        for e in events[-args.tail :]:
            print(json.dumps(e, ensure_ascii=False))
        print(f"path={DEFAULT_PATH} n={len(events)}")
        return 0

    if not args.stage:
        print("desk-event: --stage required unless --tail", file=sys.stderr)
        return 2

    detail = {}
    if args.detail:
        try:
            detail = json.loads(args.detail)
        except json.JSONDecodeError as e:
            print(f"desk-event: invalid --detail JSON: {e}", file=sys.stderr)
            return 2
        if not isinstance(detail, dict):
            print("desk-event: --detail must be a JSON object", file=sys.stderr)
            return 2

    rid = args.run_id or new_run_id()
    try:
        ev = append_event(
            stage=args.stage,
            status=args.status,
            detail=detail,
            halt=bool(args.halt),
            run_id=rid,
        )
    except ValueError as e:
        print(f"desk-event: {e}", file=sys.stderr)
        return 2

    print(json.dumps(ev, ensure_ascii=False))
    print(f"ok=True path={DEFAULT_PATH}")
    return 0
