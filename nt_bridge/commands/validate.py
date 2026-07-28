"""``validate`` — classic + luminant integrity + open-risk math checks."""
from __future__ import annotations

from nt_bridge import ledger, state
from nt_bridge.ledger import OPEN_RESULTS, ROOT

# Match sync_to_luminant / config baseline for PC-reset era
BASELINE_NOK = 500.0
# Tolerate tiny float noise when comparing recomputed vs state JSON
_EPS = 0.02


def _classic_figures(classic: list[dict[str, str]]) -> dict[str, float | int]:
    """Recompute equity / open risk from classic SSOT (PR1: Pending + ConfirmedPlaced)."""
    realized = 0.0
    pending = 0.0
    pending_n = 0
    settled_n = 0
    for row in classic:
        res = (row.get("Result") or "").strip().lower()
        try:
            stake = float(row.get("Stake_NOK") or 0)
        except ValueError:
            stake = 0.0
        try:
            pl_s = row.get("P_L_NOK")
            pl = float(pl_s) if pl_s not in ("", None) else 0.0
        except ValueError:
            pl = 0.0
        if res in OPEN_RESULTS:
            pending += stake
            pending_n += 1
        elif res == "abandoned":
            continue
        else:
            realized += pl
            settled_n += 1
    equity = BASELINE_NOK + realized
    return {
        "baseline_nok": BASELINE_NOK,
        "realized_pl_nok": round(realized, 2),
        "equity_nok": round(equity, 2),
        "pending_at_risk_nok": round(pending, 2),
        "pending_count": pending_n,
        "settled_count": settled_n,
    }


def run() -> int:
    errors: list[str] = []

    # Tracker root shape
    if not (ROOT / "config.yaml").exists():
        errors.append("missing config.yaml at tracker root")
    if not (ROOT / "data").is_dir():
        errors.append("missing data/ directory")

    ok, msg = ledger.classic_header_ok()
    if not ok:
        errors.append(msg)

    classic = ledger.read_classic_rows()
    luminant = ledger.read_luminant_rows()
    counts = ledger.dual_ledger_counts()

    if not ledger.CLASSIC_LOG.exists():
        errors.append(f"classic log missing: {ledger.CLASSIC_LOG}")
    if not ledger.BETS_CSV.exists():
        errors.append(f"luminant bets missing: {ledger.BETS_CSV} (run refresh)")

    if classic and luminant and counts["classic_n"] != counts["luminant_n"]:
        errors.append(
            f"dual-ledger row count mismatch: classic={counts['classic_n']} "
            f"luminant={counts['luminant_n']} — run refresh"
        )

    # Recompute bet_ids from classic and compare to luminant when both present
    if classic and luminant and counts["classic_n"] == counts["luminant_n"]:
        lum_ids = {(r.get("bet_id") or "").strip() for r in luminant}
        for row in classic:
            date = (row.get("Date") or "").strip()
            match = (row.get("Match") or "").strip()
            selection = (row.get("Selection") or "").strip()
            odds = (row.get("Decimal_Odds") or "").strip()
            bid = ledger.bet_id(date, match, selection, odds)
            if bid not in lum_ids:
                errors.append(
                    f"classic row missing in luminant bet_id map: {bid} "
                    f"({date}|{match}|{selection}) — run refresh"
                )
                if len(errors) > 15:
                    errors.append("… further bet_id errors truncated")
                    break

    # Basic field checks on classic rows
    for i, row in enumerate(classic, start=2):
        try:
            odds = float(row.get("Decimal_Odds") or 0)
            if odds < 1.01:
                errors.append(f"classic L{i}: odds < 1.01 ({odds})")
        except ValueError:
            errors.append(f"classic L{i}: non-numeric odds")
        try:
            stake = float(row.get("Stake_NOK") or 0)
            if stake <= 0:
                errors.append(f"classic L{i}: stake <= 0")
        except ValueError:
            errors.append(f"classic L{i}: non-numeric stake")
        res = (row.get("Result") or "").strip()
        if not res:
            errors.append(f"classic L{i}: empty Result")

    # Open-risk / equity math: classic SSOT vs data/state bankroll.json
    figs = _classic_figures(classic)
    br = state.bankroll()
    if br:
        try:
            st_eq = float(br.get("equity_nok"))
            st_pend = float(br.get("pending_at_risk_nok"))
            st_pl = float(br.get("realized_pl_nok"))
            if abs(st_eq - float(figs["equity_nok"])) > _EPS:
                errors.append(
                    f"equity mismatch: state={st_eq} classic_recompute={figs['equity_nok']} "
                    f"(baseline {BASELINE_NOK} + PL) — run refresh"
                )
            if abs(st_pl - float(figs["realized_pl_nok"])) > _EPS:
                errors.append(
                    f"realized P/L mismatch: state={st_pl} classic_recompute={figs['realized_pl_nok']} "
                    f"— run refresh"
                )
            if abs(st_pend - float(figs["pending_at_risk_nok"])) > _EPS:
                errors.append(
                    f"pending risk mismatch: state={st_pend} "
                    f"classic_recompute={figs['pending_at_risk_nok']} — run refresh"
                )
        except (TypeError, ValueError):
            errors.append("bankroll.json has non-numeric equity/pending fields — run refresh")
    elif classic:
        errors.append("missing data/state/bankroll.json — run refresh")

    # Cross-check risk.json open pending when present
    rk = state.risk()
    if rk and br:
        try:
            rk_pend = float(rk.get("open_pending_risk_nok"))
            st_pend = float(br.get("pending_at_risk_nok"))
            if abs(rk_pend - st_pend) > _EPS:
                errors.append(
                    f"risk.open_pending_risk_nok ({rk_pend}) != bankroll.pending_at_risk_nok "
                    f"({st_pend}) — run refresh"
                )
        except (TypeError, ValueError):
            pass

    equity = br.get("equity_nok", figs["equity_nok"]) if br else figs["equity_nok"]
    baseline = br.get("baseline_nok", BASELINE_NOK) if br else BASELINE_NOK
    pl = br.get("realized_pl_nok", figs["realized_pl_nok"]) if br else figs["realized_pl_nok"]

    print(f"Classic rows:  {counts['classic_n']}  ({counts['classic_path']})")
    print(f"Luminant rows: {counts['luminant_n']}  ({counts['luminant_path']})")
    print(f"Errors:        {len(errors)}")
    print(f"Equity:        {equity} (baseline {baseline} + PL {pl})")
    print(
        f"Open risk:     {figs['pending_at_risk_nok']} NOK "
        f"({figs['pending_count']} open; classic recompute)"
    )
    for e in errors[:20]:
        print(f" ERROR: {e}")
    if len(errors) > 20:
        print(f" … {len(errors) - 20} more")

    return 1 if errors else 0
