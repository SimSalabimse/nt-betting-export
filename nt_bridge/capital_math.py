"""Secure Variant A display skim (pure math; no capital_v2 engine apply)."""
from __future__ import annotations

from typing import Any


def variant_a_secure(
    equity: float,
    pending_open_risk: float,
    *,
    ref: float = 500.0,
    daily_risk_floor: float = 30.0,
    soft_mult: float = 1.25,
    soft_skim: float = 0.15,
    hard_mult: float = 1.50,
    hard_skim: float = 0.30,
) -> dict[str, Any]:
    """Display-only Variant A secure skim with liquid-floor clamp.

    Spec (DESIGN_LUMINANT_FULL_INTEGRATION)::

        if equity >= 1.50 * ref:   secure_raw = 0.30 * (equity - 1.50 * ref)  # hard
        elif equity >= 1.25 * ref: secure_raw = 0.15 * (equity - 1.25 * ref)  # soft
        else:                      secure_raw = 0

        liquid = equity - pending_open_risk
        secure = min(secure_raw, max(0, liquid - floor))
        working_equity = equity - secure
        riskable_liquid = liquid - secure
    """
    eq = float(equity)
    pend = float(pending_open_risk)
    ref_f = float(ref) if ref else 500.0
    floor = float(daily_risk_floor)

    if ref_f <= 0:
        ref_f = 500.0

    if eq >= hard_mult * ref_f:
        secure_raw = hard_skim * (eq - hard_mult * ref_f)
        band = "hard"
    elif eq >= soft_mult * ref_f:
        secure_raw = soft_skim * (eq - soft_mult * ref_f)
        band = "soft"
    else:
        secure_raw = 0.0
        band = "below"

    liquid = eq - pend
    # Never reduce display liquid below daily_risk_floor via skim
    secure = min(secure_raw, max(0.0, liquid - floor))

    return {
        "secure_raw_nok": round(secure_raw, 2),
        "secure_nok": round(secure, 2),
        "band": band,
        "ref_nok": round(ref_f, 2),
        "daily_risk_floor_nok": round(floor, 2),
        "liquid_nok": round(liquid, 2),
        "working_equity_nok": round(eq - secure, 2),
        "riskable_liquid_nok": round(liquid - secure, 2),
    }
