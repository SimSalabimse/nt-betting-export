"""Shared Result open-risk / terminal taxonomy (classic SSOT for PR2+).

Imported by safe_bet_log_edit, settle_from_results, and sync_to_luminant so
OPEN_RESULTS cannot drift across ledgers.
"""

from __future__ import annotations

# Open risk / settle-eligible (design K4/K14)
OPEN_RESULTS = frozenset({"pending", "confirmedplaced"})

# Terminal performance sample — realized P/L; excludes open risk and Abandoned
TERMINAL_RESULTS = frozenset(
    {"win", "loss", "void", "refunded", "halfwin", "halfloss"}
)


def norm_result_token(raw: str | None) -> str:
    """Fold Result tokens for set membership (spaces/underscores stripped).

    Aligns classic open-set checks with bridge normalize_result folding so
    e.g. confirmed_placed / Confirmed Placed match confirmedplaced.
    """
    return (raw or "").strip().lower().replace(" ", "").replace("_", "")
