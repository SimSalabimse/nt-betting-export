"""``status`` — bankroll / phase / risk snapshot (read-only)."""
from __future__ import annotations

from nt_bridge import state


def run() -> int:
    br = state.bankroll()
    ph = state.phase()
    rk = state.risk()

    equity = br.get("equity_nok")
    pending = br.get("pending_at_risk_nok")
    liquid = br.get("liquid_nok")
    phase_id = ph.get("phase_id") or rk.get("phase_id") or "?"
    label = ph.get("label") or ""
    daily_cap = rk.get("daily_risk_cap_nok")
    remaining = rk.get("remaining_risk_nok")
    can_bet = rk.get("can_bet")

    def _f(v, default="?"):
        if v is None:
            return default
        try:
            return f"{float(v):.2f}"
        except (TypeError, ValueError):
            return str(v)

    print(f"Equity:     {_f(equity)} NOK")
    print(f"Pending:    {_f(pending)} NOK")
    print(f"Liquid:     {_f(liquid)} NOK")
    print(f"Phase:      {phase_id} ({label})")
    print(f"Daily cap:  {_f(daily_cap)} NOK (remaining {_f(remaining)})")
    print(f"Can bet:    {can_bet}")
    print(f"Mode:       classic_skills_bridge")
    blurb = state.status_md_blurb(max_lines=1)
    if blurb:
        print(f"Status:     {blurb}")
    return 0
