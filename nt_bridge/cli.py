"""Argparse router for LuminaNT Ops bridge commands (PR1 + PR3–PR5 surface)."""
from __future__ import annotations

import argparse
import sys
from typing import Sequence

# Known bridge commands. Unknown → BRIDGE_UNSUPPORTED exit 1.
KNOWN_COMMANDS = frozenset(
    {
        "status",
        "validate",
        "refresh",
        "learn",
        "place-ack",
        "place_ack",
        "abandon",
        "settle",
        "research",
        "recommend",
    }
)

_CMD_ALIASES = {
    "place_ack": "place-ack",
}


def _unsupported(cmd: str) -> int:
    """First line must be BRIDGE_UNSUPPORTED <cmd>; exit 1; no traceback."""
    print(f"BRIDGE_UNSUPPORTED {cmd}")
    print(
        "classic_skills_bridge supports: status, validate, refresh, learn, "
        "place-ack, abandon, settle, research board/ready, recommend (guidance) "
        "(capital/calibrate land in later PRs).",
        file=sys.stderr,
    )
    return 1


def _unsupported_label(raw: Sequence[str]) -> str:
    """Join leading non-flag tokens (up to 2) for K15-friendly phrases."""
    words: list[str] = []
    for tok in raw:
        if tok.startswith("-"):
            break
        words.append(tok)
        if len(words) >= 2:
            break
    return " ".join(words) if words else "(no command)"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="run_nt.py",
        description="LuminaNT Ops bridge (classic skills desk) — not full engine nt",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show equity, phase, daily risk")
    sub.add_parser("validate", help="Validate classic + luminant ledgers")
    sub.add_parser("refresh", help="Rebuild luminant state via sync_to_luminant")

    p_learn = sub.add_parser(
        "learn",
        help="Rebuild learning buckets (mults locked until min_sample)",
    )
    p_learn.add_argument(
        "--proposals",
        action="store_true",
        help="Show pending learning proposals (usually empty in bridge)",
    )
    p_learn.add_argument("--accept", default=None, help="Accept proposal id (bridge no-op)")
    p_learn.add_argument("--reject", default=None, help="Reject proposal id (bridge no-op)")

    p_ack = sub.add_parser(
        "place-ack",
        help="Confirm open Pending tickets as ConfirmedPlaced (live on NT)",
    )
    p_ack.add_argument(
        "--ids",
        default="",
        help="Comma-separated bet_id list (from data/bets.csv)",
    )

    p_ab = sub.add_parser(
        "abandon",
        help="Abandon open Pending/ConfirmedPlaced (P/L 0; free open risk)",
    )
    p_ab.add_argument(
        "--ids",
        default="",
        help="Comma-separated bet_id list (from data/bets.csv)",
    )
    p_ab.add_argument(
        "--reason",
        default="not_placed",
        help="Why abandoned (audit; default not_placed)",
    )

    p_settle = sub.add_parser(
        "settle",
        help="SettleDesk E2E: --draft | --items-json | --results",
    )
    p_settle.add_argument(
        "--draft",
        action="store_true",
        help="Print pure JSON draft of open bets (Pending + ConfirmedPlaced)",
    )
    p_settle.add_argument(
        "--no-fetch",
        action="store_true",
        help="With --draft: skip auto result fetch (accepted; bridge has no fetchers)",
    )
    p_settle.add_argument(
        "--items-json",
        default=None,
        metavar="PATH",
        help="Settle from JSON {results:[...]} by bet_id (SettleDesk primary apply)",
    )
    p_settle.add_argument(
        "--results",
        default=None,
        metavar="PATH",
        help="Classic results.txt path (YAML template falls back to inbox/results.txt)",
    )

    p_rs = sub.add_parser(
        "research",
        help="Research soft stubs: board (D14 sticky) / ready gate",
    )
    rs = p_rs.add_subparsers(dest="research_cmd", required=True)

    rs_board = rs.add_parser(
        "board",
        help="Soft board: verify odds, stamp D14 sticky mtime file",
    )
    rs_board.add_argument(
        "--odds",
        default=None,
        help="Odds dump path (inbox/odds/…); falls back to newest current_odds_*.txt",
    )
    rs_board.add_argument(
        "--write-scaffolds",
        action="store_true",
        help="Bridge: touch coverage_health only (no engine evidence scaffolds)",
    )

    rs_ready = rs.add_parser(
        "ready",
        help="Soft ready: odds present + remaining risk >= min stake",
    )
    rs_ready.add_argument(
        "--odds",
        default=None,
        help="Odds dump path (same resolution as board)",
    )

    p_rec = sub.add_parser(
        "recommend",
        help="Guidance only — NO_ENGINE_RECOMMEND; never appends bets",
    )
    p_rec.add_argument(
        "--odds",
        default=None,
        help="Odds path (accepted; not used for pick generation)",
    )
    p_rec.add_argument(
        "--dry-run",
        action="store_true",
        help="Accepted for Lumina parity (bridge never mutates either way)",
    )
    p_rec.add_argument(
        "--allow-low-coverage",
        action="store_true",
        help="Accepted no-op (bridge has no coverage soft-gate mutator)",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    raw = list(sys.argv[1:] if argv is None else argv)

    if not raw:
        return _unsupported("(no command)")

    cmd = raw[0]
    if cmd in ("-h", "--help"):
        build_parser().print_help()
        return 0

    if cmd.startswith("-"):
        return _unsupported(cmd)

    if cmd not in KNOWN_COMMANDS:
        return _unsupported(_unsupported_label(raw))

    if cmd in _CMD_ALIASES:
        raw = list(raw)
        raw[0] = _CMD_ALIASES[cmd]

    parser = build_parser()
    try:
        args = parser.parse_args(raw)
    except SystemExit as e:
        code = e.code
        if code is None:
            return 0
        return int(code) if isinstance(code, int) else 1

    if args.cmd == "status":
        from nt_bridge.commands.status import run

        return run()
    if args.cmd == "validate":
        from nt_bridge.commands.validate import run

        return run()
    if args.cmd == "refresh":
        from nt_bridge.commands.refresh import run

        return run()
    if args.cmd == "learn":
        from nt_bridge.commands.learn import run

        return run(
            accept=getattr(args, "accept", None),
            reject=getattr(args, "reject", None),
            proposals=bool(getattr(args, "proposals", False)),
        )
    if args.cmd == "place-ack":
        from nt_bridge.commands.place_ack import run

        return run(ids=getattr(args, "ids", "") or "")
    if args.cmd == "abandon":
        from nt_bridge.commands.abandon import run

        return run(
            ids=getattr(args, "ids", "") or "",
            reason=getattr(args, "reason", None),
        )
    if args.cmd == "settle":
        from nt_bridge.commands.settle import run as settle_run

        return settle_run(
            draft=bool(getattr(args, "draft", False)),
            no_fetch=bool(getattr(args, "no_fetch", False)),
            items_json=getattr(args, "items_json", None),
            results=getattr(args, "results", None),
        )
    if args.cmd == "research":
        from nt_bridge.commands.research import run_board, run_ready

        subc = getattr(args, "research_cmd", None)
        if subc == "board":
            return run_board(
                odds=getattr(args, "odds", None),
                write_scaffolds=bool(getattr(args, "write_scaffolds", False)),
            )
        if subc == "ready":
            return run_ready(odds=getattr(args, "odds", None))
        return _unsupported(f"research {subc or ''}".strip())
    if args.cmd == "recommend":
        from nt_bridge.commands.recommend import run

        return run(
            odds=getattr(args, "odds", None),
            dry_run=bool(getattr(args, "dry_run", False)),
            allow_low_coverage=bool(getattr(args, "allow_low_coverage", False)),
        )

    return _unsupported(str(args.cmd))
