"""``place-ack`` / ``place_ack`` — Pending → ConfirmedPlaced on classic SSOT.

Lumina Ops / Shortlist: ``run_nt.py place-ack --ids id1[,id2] [--odds 1.35] [--stake 20]``
Resolves bet_id via classic log (+ data/bets.csv map), mutates via
``safe_bet_log_edit.place_ack`` (backup + bankroll + sync_to_luminant).
Optional ``odds`` / ``stake`` rewrite cols 3/4 on the same Pending row only
and require exactly one ``--ids`` value.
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
    spec = importlib.util.spec_from_file_location("safe_bet_log_edit_place_ack", EDIT_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {EDIT_PATH}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def _norm_result(raw: str) -> str:
    return (raw or "").strip().lower().replace(" ", "").replace("_", "")


def run(
    *,
    ids: str | None = None,
    odds: float | None = None,
    stake: float | None = None,
) -> int:
    id_list = ledger.parse_ids_arg(ids)
    if not id_list:
        print(
            "Provide --ids bet_id[,bet_id...] (comma-separated luminant/classic bet ids)",
            file=sys.stderr,
        )
        return 2

    if (odds is not None or stake is not None) and len(id_list) != 1:
        payload = {
            "ok": False,
            "action": "place-ack",
            "bridge": "classic_skills_bridge",
            "updated": [],
            "errors": [
                "--odds/--stake require exactly one --ids value "
                f"(got {len(id_list)}); omit flags for multi-id Result-only ack"
            ],
            "n": 0,
        }
        print(json.dumps(payload, indent=2, default=str))
        return 1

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
            "action": "place-ack",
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
        if res_tok == "confirmedplaced":
            updated.append(
                {
                    "bet_id": bid,
                    "result": "ConfirmedPlaced",
                    "note": "already confirmed",
                    "prev": item["result"],
                }
            )
            continue
        if res_tok != "pending":
            errors.append(
                f"{bid}: place-ack requires Pending (got {item['result'] or '(empty)'})"
            )
            continue
        try:
            edit.place_ack(
                item["date"],
                item["match"],
                item["selection"],
                odds=odds,
                stake=stake,
            )
            updated.append(
                {
                    "bet_id": bid,
                    "result": "ConfirmedPlaced",
                    "prev": "Pending",
                    "match": item["match"],
                    "selection": item["selection"],
                }
            )
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{bid}: {exc}")

    ok = bool(updated) and not errors

    payload = {
        "ok": ok,
        "action": "place-ack",
        "bridge": "classic_skills_bridge",
        "updated": updated,
        "errors": errors,
        "n": len(updated),
    }
    print(json.dumps(payload, indent=2, default=str))
    return 0 if ok else 1
