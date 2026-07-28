"""``abandon`` — Pending|ConfirmedPlaced → Abandoned (P/L 0, free open risk).

Lumina Ops / Shortlist: ``run_nt.py abandon --ids id1 --reason not_placed``
Resolves bet_id via classic log (+ data/bets.csv map), mutates via
``safe_bet_log_edit.abandon`` (backup + bankroll + sync_to_luminant).
"""
from __future__ import annotations

import importlib.util
import json
import sys
from typing import Any

from nt_bridge import ledger
from nt_bridge.ledger import ROOT

EDIT_PATH = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"


def _load_edit():
    spec = importlib.util.spec_from_file_location("safe_bet_log_edit_abandon", EDIT_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {EDIT_PATH}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def _norm_result(raw: str) -> str:
    return (raw or "").strip().lower().replace(" ", "").replace("_", "")


def run(*, ids: str | None = None, reason: str | None = None) -> int:
    id_list = ledger.parse_ids_arg(ids)
    if not id_list:
        print(
            "Provide --ids bet_id[,bet_id...] (comma-separated luminant/classic bet ids)",
            file=sys.stderr,
        )
        return 2

    reason_s = (reason or "not_placed").strip() or "not_placed"
    resolved, missing, desync = ledger.resolve_bet_ids(id_list)
    errors: list[str] = []
    for bid in missing:
        errors.append(f"unknown bet_id: {bid}")
    for bid in desync:
        errors.append(
            f"desync bet_id {bid}: present in data/bets.csv but not classic — run refresh"
        )

    if not resolved and errors:
        payload = {
            "ok": False,
            "action": "abandon",
            "bridge": "classic_skills_bridge",
            "updated": [],
            "errors": errors,
            "n": 0,
        }
        print(json.dumps(payload, indent=2, default=str))
        return 1

    try:
        edit = _load_edit()
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"ok": False, "error": f"load mutator failed: {exc}"}))
        return 2

    updated: list[dict[str, Any]] = []
    for item in resolved:
        bid = item["bet_id"]
        res_tok = _norm_result(item["result"])
        if res_tok not in ledger.OPEN_RESULTS:
            errors.append(
                f"{bid}: abandon requires Pending|ConfirmedPlaced "
                f"(got {item['result'] or '(empty)'})"
            )
            continue
        try:
            edit.abandon(
                item["date"], item["match"], item["selection"], reason_s
            )
            updated.append(
                {
                    "bet_id": bid,
                    "match": item["match"],
                    "selection": item["selection"],
                    "prev": item["result"],
                    "result": "Abandoned",
                    "reason": reason_s,
                    "p_l_nok": "0",
                }
            )
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{bid}: {exc}")

    ok = bool(updated) and not errors

    payload = {
        "ok": ok,
        "action": "abandon",
        "bridge": "classic_skills_bridge",
        "updated": updated,
        "errors": errors,
        "n": len(updated),
    }
    print(json.dumps(payload, indent=2, default=str))
    return 0 if ok else 1
