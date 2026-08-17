"""Argparse router for LuminaNT Ops bridge commands (full bridge surface)."""
from __future__ import annotations

import argparse
import sys
from typing import Sequence

# Known bridge commands. Unknown → BRIDGE_UNSUPPORTED exit 1.
# place_ack is accepted as an alias of place-ack (Lumina uses hyphen form).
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
        "collect",
        "assert-can-bet",
        "assert_can_bet",
        "research",
        "recommend",
        "capital",
        "calibrate",
        "control-signals",
        "desk-event",
        "desk_event",
        "rates-prefetch",
        "rates_prefetch",
        "machine-board",
        "machine_board",
    }
)

# Normalize argv[0] so argparse subparser names stay hyphenated.
_CMD_ALIASES = {
    "place_ack": "place-ack",
    "assert_can_bet": "assert-can-bet",
    "desk_event": "desk-event",
    "rates_prefetch": "rates-prefetch",
    "machine_board": "machine-board",
}


def _unsupported(cmd: str) -> int:
    """First line must be BRIDGE_UNSUPPORTED <cmd>; exit 1; no traceback."""
    print(f"BRIDGE_UNSUPPORTED {cmd}")
    print(
        "classic_skills_bridge supports: status, validate, refresh, learn, "
        "place-ack, abandon, settle, collect --from --to --live, "
        "assert-can-bet, "
        "research board/ready, recommend (guidance), "
        "capital status|segments, calibrate rebuild|report, control-signals list "
        "(unfreeze/emit soft-refuse), desk-event, rates-prefetch, machine-board.",
        file=sys.stderr,
    )
    return 1


def _unsupported_label(raw: Sequence[str]) -> str:
    """Join leading non-flag tokens (up to 2) for K15-friendly phrases.

    Examples:
      capital unfreeze --confirm → "capital unfreeze"
      place-ack --ids x → "place-ack"
      definitely-not-a-cmd → "definitely-not-a-cmd"
    """
    words: list[str] = []
    for tok in raw:
        if tok.startswith("-"):
            break
        words.append(tok)
        if len(words) >= 2:
            break
    return " ".join(words) if words else "(no command)"


def _first_action(raw: Sequence[str], default: str) -> str:
    """Second non-flag token after the command, else default."""
    if len(raw) < 2:
        return default
    for tok in raw[1:]:
        if tok.startswith("-"):
            break
        return tok
    return default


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

    sub.add_parser(
        "assert-can-bet",
        help="Exit 0 if risk.json can_bet true; else 1 (desk-run halt gate)",
    )

    p_collect = sub.add_parser(
        "collect",
        help="Oddsen collect: required --from --to --live yes|no [--date]",
    )
    p_collect.add_argument(
        "--from",
        dest="window_from",
        required=True,
        metavar="HH:MM",
        help="Kickoff window start (Europe/Oslo)",
    )
    p_collect.add_argument(
        "--to",
        dest="window_to",
        required=True,
        metavar="HH:MM",
        help="Kickoff window end (Europe/Oslo)",
    )
    p_collect.add_argument(
        "--live",
        required=True,
        choices=("yes", "no"),
        help="Include live markets (yes|no)",
    )
    p_collect.add_argument(
        "--date",
        dest="day",
        default=None,
        metavar="YYYY-MM-DD",
        help="Calendar day for HH:MM window (default: today Europe/Oslo)",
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

    p_cap = sub.add_parser("capital", help="Capital strip status / soft-refuse unfreeze")
    cap_sub = p_cap.add_subparsers(dest="capital_action", required=False)
    cap_sub.add_parser("status", help="Display Variant A secure skim + freeze")
    cap_sub.add_parser("segments", help="Dump capital_segments with display overlay")
    p_unf = cap_sub.add_parser("unfreeze", help="Soft-refuse (K15) — no freeze engine")
    p_unf.add_argument("--confirm", action="store_true")
    p_unf.add_argument("--actor", default="")
    p_unf.add_argument("--reason", default="")

    p_cal = sub.add_parser("calibrate", help="Rebuild/report calibration from notes p_model")
    cal_sub = p_cal.add_subparsers(dest="calibrate_action", required=False)
    cal_sub.add_parser("rebuild", help="Rewrite calibration.jsonl from settled notes")
    cal_sub.add_parser("report", help="Print bin report")

    p_cs = sub.add_parser(
        "control-signals",
        help="List empty signals; emit/revoke soft-refuse (K15)",
    )
    cs_sub = p_cs.add_subparsers(dest="cs_action", required=False)
    p_emit = cs_sub.add_parser("emit", help="Soft-refuse (K15) — no engine signal")
    p_emit.add_argument("rest", nargs="*", default=[])
    p_emit.add_argument("--kind", default="")
    p_emit.add_argument("--reason", default="")
    cs_sub.add_parser("list", help="List control signals (usually empty)")
    p_rev = cs_sub.add_parser("revoke", help="Soft-refuse (K15)")
    p_rev.add_argument("rest", nargs="*", default=[])
    p_rev.add_argument("--id", default="")

    p_de = sub.add_parser(
        "desk-event",
        help="Append or tail data/state/desk_run_events.jsonl (Phase F progress)",
    )
    p_de.add_argument("--stage", default=None)
    p_de.add_argument(
        "--status",
        default="ok",
        choices=("ok", "warn", "error", "skipped"),
    )
    p_de.add_argument("--run-id", default=None, dest="run_id")
    p_de.add_argument("--detail", default=None)
    p_de.add_argument("--halt", action="store_true")
    p_de.add_argument("--tail", type=int, default=None)

    p_rates = sub.add_parser(
        "rates-prefetch",
        help="Prefetch match-facts cards (FotMob / Flashscore / …)",
    )
    p_rates.add_argument("--collection", required=True, help="collection_*.json path")
    p_rates.add_argument("--out", default="", help="outbox/rates_<stamp>.json")
    p_rates.add_argument("--max-workers", type=int, default=8)
    p_rates.add_argument("--no-network", action="store_true")
    p_rates.add_argument("--no-flashscore", action="store_true")
    p_rates.add_argument("--no-mlb", action="store_true")
    p_rates.add_argument("--no-f1", action="store_true")
    p_rates.add_argument("--no-espn", action="store_true")
    p_rates.add_argument("--no-liquipedia", action="store_true")
    p_rates.add_argument("--no-understat", action="store_true")
    p_rates.add_argument("--no-fbref", action="store_true")

    p_mb = sub.add_parser(
        "machine-board",
        help="Stage 1c optional machine_board (p0/λ EV + H2H trap table)",
    )
    p_mb.add_argument("--collection", required=True, help="collection_*.json path")
    p_mb.add_argument("--rates", default="", help="outbox/rates_<stamp>.json")
    p_mb.add_argument(
        "--coverage", default="", help="outbox/board_coverage_<stamp>.json"
    )
    p_mb.add_argument("--out", default="", help="outbox/machine_board_<stamp>.json")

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

    # Soft-refuse paths: handle before argparse so first line is always exact
    if cmd == "capital":
        action = _first_action(raw, "status")
        if action == "unfreeze":
            from nt_bridge.commands.capital import run as capital_run

            return capital_run("unfreeze")
        if action not in ("status", "segments", "segment") and not action.startswith("-"):
            return _unsupported(f"capital {action}")

    if cmd == "control-signals":
        action = _first_action(raw, "list")
        if action == "emit":
            from nt_bridge.commands.control_signals import run as cs_run

            return cs_run("emit")
        if action == "revoke":
            from nt_bridge.commands.control_signals import run as cs_run

            return cs_run("revoke")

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
    if args.cmd == "collect":
        from nt_bridge.commands.collect import run as collect_run

        # Re-parse collect flags in the command module (single source of validation).
        rest = raw[1:]
        return collect_run(rest)
    if args.cmd == "assert-can-bet":
        from nt_bridge.commands.assert_can_bet import run as assert_can_bet_run

        return assert_can_bet_run()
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
    if args.cmd == "capital":
        from nt_bridge.commands.capital import run as capital_run

        act = getattr(args, "capital_action", None) or "status"
        return capital_run(act)
    if args.cmd == "calibrate":
        from nt_bridge.commands.calibrate import run as cal_run

        act = getattr(args, "calibrate_action", None) or "report"
        return cal_run(act)
    if args.cmd == "control-signals":
        from nt_bridge.commands.control_signals import run as cs_run

        act = getattr(args, "cs_action", None) or "list"
        return cs_run(act)
    if args.cmd == "desk-event":
        from nt_bridge.commands.desk_event import run as desk_event_run

        # Re-parse in command module for consistent flags
        return desk_event_run(raw[1:])
    if args.cmd == "rates-prefetch":
        from nt_bridge.rates_prefetch import main as rates_prefetch_main

        return rates_prefetch_main(raw[1:])
    if args.cmd == "machine-board":
        from nt_bridge.machine_board import main as machine_board_main

        return machine_board_main(raw[1:])

    return _unsupported(str(args.cmd))
