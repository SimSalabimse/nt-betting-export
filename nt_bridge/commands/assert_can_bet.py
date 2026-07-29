"""``assert-can-bet`` — exit 0/1 from risk.json can_bet (desk-run halt gate)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent.parent
RISK_PATH = ROOT / "data" / "state" / "risk.json"


def _load_risk(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}
    return data if isinstance(data, dict) else {}


def run() -> int:
    """Print can_bet snapshot; return 0 only when can_bet is true."""
    rk = _load_risk(RISK_PATH)
    can_bet = rk.get("can_bet") is True
    remaining = rk.get("remaining_risk_nok")
    daily_cap = rk.get("daily_risk_cap_nok")
    print(
        f"can_bet={can_bet} "
        f"remaining_risk_nok={remaining} "
        f"daily_risk_cap_nok={daily_cap}"
    )
    return 0 if can_bet else 1
