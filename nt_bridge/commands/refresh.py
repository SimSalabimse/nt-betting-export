"""``refresh`` — rebuild luminant projection via sync_to_luminant (+ odds K12).

Stdout is a single JSON document (sync/odds progress goes to stderr).
"""
from __future__ import annotations

import json

from nt_bridge import state


def run() -> int:
    odds_note = "skipped (structured up to date or no raw odds)"
    if state.odds_needs_rebuild():
        try:
            state.run_odds_structured(quiet=True)
            odds_note = "rebuilt (raw mtime > structured)"
        except Exception as exc:  # noqa: BLE001 — surface soft, still sync
            odds_note = f"odds rebuild failed: {exc}"

    figs = state.run_sync(quiet=True)
    br = state.bankroll()
    ph = state.phase()
    rk = state.risk()

    payload = {
        "bridge": "classic_skills_bridge",
        "bankroll": br or figs,
        "phase": {
            "phase_id": ph.get("phase_id"),
            "label": ph.get("label"),
            "equity_nok": ph.get("equity_nok"),
        },
        "risk": {
            "daily_risk_cap_nok": rk.get("daily_risk_cap_nok"),
            "remaining_risk_nok": rk.get("remaining_risk_nok"),
            "open_pending_risk_nok": rk.get("open_pending_risk_nok"),
            "can_bet": rk.get("can_bet"),
        },
        "odds_structured": odds_note,
    }
    print(json.dumps(payload, indent=2, default=str))
    return 0
