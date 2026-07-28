"""``validate`` — classic + luminant integrity checks."""
from __future__ import annotations

from nt_bridge import ledger, state
from nt_bridge.ledger import ROOT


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

    br = state.bankroll()
    equity = br.get("equity_nok", "?")
    baseline = br.get("baseline_nok", "?")
    pl = br.get("realized_pl_nok", "?")

    print(f"Classic rows:  {counts['classic_n']}  ({counts['classic_path']})")
    print(f"Luminant rows: {counts['luminant_n']}  ({counts['luminant_path']})")
    print(f"Errors:        {len(errors)}")
    print(f"Equity:        {equity} (baseline {baseline} + PL {pl})")
    for e in errors[:20]:
        print(f" ERROR: {e}")
    if len(errors) > 20:
        print(f" … {len(errors) - 20} more")

    return 1 if errors else 0
