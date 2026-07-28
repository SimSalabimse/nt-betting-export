"""``control-signals`` — list (read-only) + soft-refuse emit/revoke (K15)."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent.parent
SIGNALS = ROOT / "data" / "state" / "control_signals.jsonl"


def _read_signals() -> list[dict[str, Any]]:
    if not SIGNALS.exists():
        return []
    out: list[dict[str, Any]] = []
    try:
        text = SIGNALS.read_text(encoding="utf-8")
    except OSError:
        return []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            continue
        try:
            out.append(json.loads(s))
        except json.JSONDecodeError:
            continue
    return out


def run_list() -> int:
    signals = _read_signals()
    print(
        json.dumps(
            {
                "bridge": "classic_skills_bridge",
                "signals": signals,
                "n": len(signals),
                "message": (
                    "classic_bridge: control signals are display/empty; "
                    "emit is soft-refused (no engine temp_gate_raise)."
                ),
            },
            indent=2,
            default=str,
        )
    )
    return 0


def run_emit(**_kwargs: Any) -> int:
    """K15 soft-refuse: exit 1, first line BRIDGE_UNSUPPORTED control-signals emit.

    Must not append to control_signals.jsonl.
    """
    print("BRIDGE_UNSUPPORTED control-signals emit")
    print(
        "classic_skills_bridge: no control-signal engine "
        "(temp_gate_raise / force-review not applied). No mutation.",
        file=sys.stderr,
    )
    return 1


def run_revoke(**_kwargs: Any) -> int:
    print("BRIDGE_UNSUPPORTED control-signals revoke")
    print(
        "classic_skills_bridge: no active control signals to revoke; "
        "emit is unsupported. No mutation.",
        file=sys.stderr,
    )
    return 1


def run(action: str = "list", **kwargs: Any) -> int:
    act = (action or "list").strip().lower()
    if act in ("list", "ls", ""):
        return run_list()
    if act == "emit":
        return run_emit(**kwargs)
    if act == "revoke":
        return run_revoke(**kwargs)
    print(f"BRIDGE_UNSUPPORTED control-signals {act}")
    print(
        "classic_skills_bridge control-signals supports: list; "
        "emit/revoke soft-refuse (K15).",
        file=sys.stderr,
    )
    return 1
