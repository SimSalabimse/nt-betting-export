"""``learn`` — rebuild learning state via sync (mults locked until n>=10).

Stdout is a single JSON document (sync progress goes to stderr).
"""
from __future__ import annotations

import json
from typing import Any

from nt_bridge import state


def run(accept: str | None = None, reject: str | None = None, proposals: bool = False) -> int:
    # Accept/reject: soft no-op when bridge has no proposals
    if accept or reject:
        props = state.learning_proposals()
        pending = props.get("proposals") or []
        action = "accept" if accept else "reject"
        pid = accept or reject
        if not pending:
            print(
                json.dumps(
                    {
                        "ok": True,
                        "noop": True,
                        "action": action,
                        "id": pid,
                        "message": (
                            "No learning proposals in classic_bridge "
                            "(mults locked until n>=min_sample). No-op."
                        ),
                    },
                    indent=2,
                )
            )
            return 0
        # Proposals exist but bridge does not apply mults yet
        print(
            json.dumps(
                {
                    "ok": True,
                    "noop": True,
                    "action": action,
                    "id": pid,
                    "message": (
                        "Bridge learn does not apply proposals; mults stay 1.0. No-op."
                    ),
                    "n_proposals": len(pending),
                },
                indent=2,
            )
        )
        return 0

    if proposals:
        props = state.learning_proposals()
        print(json.dumps(props, indent=2, default=str))
        return 0

    # Rebuild learning as part of full sync (quiet → pure JSON on stdout)
    state.run_sync(quiet=True)
    learning = state.learning()
    summary = learning.get("summary") or {}
    sports = learning.get("sports") or {}
    thin: list[dict[str, Any]] = []
    for name, bucket in sports.items():
        thin.append(
            {
                "sport": name,
                "n": bucket.get("n"),
                "status": bucket.get("status"),
                "stake_mult": bucket.get("stake_mult"),
                "roi": bucket.get("roi"),
            }
        )

    print(
        json.dumps(
            {
                "bridge": "classic_skills_bridge",
                "updated_at": learning.get("updated_at"),
                "n_settled": summary.get("n_settled"),
                "era_roi": summary.get("era_roi"),
                "min_sample": (learning.get("config_snapshot") or {}).get("min_sample", 10),
                "stake_mult_locked": True,
                "sports": thin,
                "message": (
                    "Learning rebuilt from classic ledger. "
                    "Mults remain 1.0 until each bucket reaches min_sample."
                ),
            },
            indent=2,
            default=str,
        )
    )
    return 0
