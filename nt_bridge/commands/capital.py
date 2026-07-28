"""``capital`` — display status/segments + soft-refuse unfreeze (K15)."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from nt_bridge import state
from nt_bridge.capital_math import variant_a_secure

ROOT = Path(__file__).resolve().parent.parent.parent
STATE = ROOT / "data" / "state"
BASELINE = 500.0


def _load_capital() -> dict[str, Any]:
    return state.load_json(STATE / "capital_segments.json", {}) or {}


def _display_skim(cap: dict[str, Any] | None = None) -> dict[str, Any]:
    """Recompute Variant A display fields from live bankroll/phase."""
    br = state.bankroll()
    ph = state.phase()
    rk = state.risk()
    cap = cap if cap is not None else _load_capital()

    equity = float(br.get("equity_nok") or rk.get("equity_nok") or 0.0)
    pending = float(
        br.get("pending_at_risk_nok") or rk.get("open_pending_risk_nok") or 0.0
    )
    ref = float(cap.get("unit_hwm_reset_equity_nok") or BASELINE)
    floor = float(ph.get("daily_risk_floor") or 30.0)
    skim = variant_a_secure(equity, pending, ref=ref, daily_risk_floor=floor)
    freeze = (cap.get("freeze") or {}) if isinstance(cap, dict) else {}
    return {
        "bridge": "classic_skills_bridge",
        "secure_variant": "A",
        "equity_nok": equity,
        "pending_at_risk_nok": pending,
        "unit_hwm_reset_equity_nok": ref,
        "daily_risk_floor_nok": floor,
        "secure_nok": skim["secure_nok"],
        "secure_raw_nok": skim["secure_raw_nok"],
        "secure_band": skim["band"],
        "working_equity_nok": skim["working_equity_nok"],
        "riskable_liquid_nok": skim["riskable_liquid_nok"],
        "liquid_nok": skim["liquid_nok"],
        "freeze": freeze,
        "secure_variant_note": (cap or {}).get(
            "secure_variant_note",
            "Variant A display only — no capital_v2 engine apply in classic_bridge.",
        ),
        "display_only": True,
    }


def run_status() -> int:
    payload = _display_skim()
    print(json.dumps(payload, indent=2, default=str))
    return 0


def run_segments() -> int:
    """Dump capital_segments.json with display skim fields overlaid."""
    cap = dict(_load_capital())
    skim = _display_skim(cap)
    cap["secure_nok"] = skim["secure_nok"]
    cap["secure_variant"] = "A"
    cap["display_skim"] = {
        "secure_raw_nok": skim["secure_raw_nok"],
        "secure_band": skim["secure_band"],
        "working_equity_nok": skim["working_equity_nok"],
        "riskable_liquid_nok": skim["riskable_liquid_nok"],
        "liquid_nok": skim["liquid_nok"],
        "daily_risk_floor_nok": skim["daily_risk_floor_nok"],
    }
    cap["bridge"] = "classic_skills_bridge"
    cap["display_only"] = True
    print(json.dumps(cap, indent=2, default=str))
    return 0


def run_unfreeze(**_kwargs: Any) -> int:
    """K15 soft-refuse: exit 1, first line BRIDGE_UNSUPPORTED capital unfreeze.

    Must not mutate freeze state / capital_segments.json.
    """
    print("BRIDGE_UNSUPPORTED capital unfreeze")
    print(
        "classic_skills_bridge: freeze inactive / no capital_v2 unfreeze engine "
        "(display Variant A only). No mutation applied.",
        file=sys.stderr,
    )
    return 1


def run(action: str = "status", **kwargs: Any) -> int:
    act = (action or "status").strip().lower()
    if act in ("status", ""):
        return run_status()
    if act in ("segments", "segment"):
        return run_segments()
    if act == "unfreeze":
        return run_unfreeze(**kwargs)
    print(f"BRIDGE_UNSUPPORTED capital {act}")
    print(
        "classic_skills_bridge capital supports: status, segments; "
        "unfreeze soft-refuses (K15).",
        file=sys.stderr,
    )
    return 1
