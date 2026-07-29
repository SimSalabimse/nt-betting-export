"""``recommend`` — K11 guidance only; never invents bets or mutates ledgers.

Skills (nt-betting-workflow Stage 0-2) remain the sole recommendation brain.
Live and dry-run both exit 0 with ``NO_ENGINE_RECOMMEND``; flags accepted as no-ops.
"""
from __future__ import annotations

from nt_bridge import ledger, state
from nt_bridge.commands.research import resolve_odds_path
from nt_bridge.ledger import ROOT

PLACE_THESE = ROOT / "outbox" / "PLACE_THESE.md"
CLASSIC_LOG = ledger.CLASSIC_LOG


def _pending_inventory() -> list[str]:
    lines: list[str] = []
    for row in ledger.read_classic_rows():
        res = (row.get("Result") or "").strip().lower()
        if res not in ledger.OPEN_RESULTS:
            continue
        match = (row.get("Match") or "").strip()
        sel = (row.get("Selection") or "").strip()
        odds = (row.get("Decimal_Odds") or "").strip()
        stake = (row.get("Stake_NOK") or "").strip()
        lines.append(
            f"  - {match} | {sel} @ {odds} stake={stake} result={row.get('Result')}"
        )
    return lines


def run(
    odds: str | None = None,
    dry_run: bool = False,
    allow_low_coverage: bool = False,
) -> int:
    """Print guidance; **never** append to bet_log / data/bets.csv."""
    # Accept flags so Lumina Ops does not fail on argparse; they do not change behavior.
    _ = dry_run, allow_low_coverage

    print("NO_ENGINE_RECOMMEND")
    print("BRIDGE_GUIDANCE")
    print("bridge: classic_skills_bridge")
    print(
        "Engine recommend is not implemented here — Grok skills /desk-run remain "
        "the sole pick brain. Place sheet = skills outbox/PLACE_THESE.md only."
    )
    mode = "dry-run" if dry_run else "live"
    print(f"mode: {mode} (both modes: zero ledger mutations; never append_pending)")
    if allow_low_coverage:
        print("flag: --allow-low-coverage accepted (no-op in bridge)")

    path = resolve_odds_path(odds)
    if path and path.is_file():
        try:
            rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            rel = str(path)
        print(f"odds: {rel}")
    elif odds:
        print(f"odds: {odds} (not found — optional for guidance)")
    else:
        print("odds: (not provided)")

    print("")
    print("## Skills checklist (do this instead of engine recommend)")
    print("1. Stage 0: settle + learn= table (desk-run / post-settlement-learning-reviewer)")
    print("2. assert-can-bet; halt if exit 1")
    print("3. collect --from/--to/--live (or desk-run window) then Stage 1 EV scan")
    print("4. Stage 2 deep research; sources= or NO_WEB=; min stake 10 NOK")
    print("5. Append Pending only via safe_bet_log_edit / desk-run auto-log (not this command)")
    print("6. Skills write outbox/PLACE_THESE.md — operator places on NT manually")
    print("7. python run_nt.py refresh  # dual-ledger projection")
    print("8. python run_nt.py place-ack --ids <bet_id> when live")
    print("")
    print(f"PLACE_THESE: {PLACE_THESE.relative_to(ROOT).as_posix()}")
    if PLACE_THESE.is_file():
        body = PLACE_THESE.read_text(encoding="utf-8", errors="replace").strip()
        preview = "\n".join(body.splitlines()[:24])
        print("--- PLACE_THESE preview (skills sheet; read-only) ---")
        print(preview)
        print("--- end preview ---")
    else:
        print(
            "(no PLACE_THESE.md yet — produce via /desk-run or skills research; "
            "this command never creates bets or PLACE_THESE)"
        )

    pending = _pending_inventory()
    print("")
    print(f"## Open tickets in classic log ({CLASSIC_LOG.relative_to(ROOT).as_posix()})")
    if pending:
        print(f"count: {len(pending)}")
        for line in pending:
            print(line)
    else:
        print("count: 0 (no Pending/ConfirmedPlaced rows)")

    br = state.bankroll()
    rk = state.risk()
    if br or rk:
        print("")
        print("## Risk snapshot (read-only)")
        if br:
            print(
                f"equity={br.get('equity_nok')} pending_at_risk={br.get('pending_at_risk_nok')}"
            )
        if rk:
            print(
                f"remaining_risk={rk.get('remaining_risk_nok')} "
                f"can_bet={rk.get('can_bet')} phase_cap={rk.get('daily_risk_cap_nok')}"
            )

    print("")
    print(
        "NO_ENGINE_RECOMMEND: zero mutations — never append_pending / invent seats. "
        "Skills decide; classic bet_log is SSOT; PLACE_THESE is skills-authored only."
    )
    return 0
