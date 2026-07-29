"""Board / shortlist quality gate for desk-run Stage 1 (HUB-only diversify)."""
from __future__ import annotations

from typing import Any


def market_family(market_name: str) -> str:
    """Return HUB | TOTALS | BTTS | ML | HC | GAMES | OTHER."""
    mk = (market_name or "").strip().lower()
    if not mk:
        return "OTHER"
    if mk == "hub" or mk.startswith("hub ") or "1. omgang - hub" in mk:
        return "HUB"
    if "begge lag" in mk or "btts" in mk or "both teams" in mk:
        return "BTTS"
    if "over/under" in mk or "totalt antall mål" in mk or "totalt " in mk and "mål" in mk:
        return "TOTALS"
    if "handikap" in mk or "handicap" in mk:
        return "HC"
    if "games" in mk or "sett" in mk:
        return "GAMES"
    if mk.startswith("vinner") or mk == "vinner" or "vinner (" in mk:
        return "ML"
    return "OTHER"


def _shortlist_cat(seat: dict[str, Any]) -> str:
    cat = str(seat.get("cat") or seat.get("category") or "").strip().upper()
    if cat:
        # Normalize common aliases
        if cat in ("HUB", "1X2"):
            return "HUB"
        if cat in ("BTTS", "BGS"):
            return "BTTS"
        if cat in ("O2.5", "U2.5", "TOTALS", "O/U"):
            return "TOTALS"
        if cat in ("ML", "VINNER", "MONEYLINE"):
            return "ML"
        if cat in ("RUNLINE", "HC", "HANDICAP", "FRAMESHC"):
            return "HC"
        if cat in ("GAMESTOTAL", "GAMES", "SET"):
            return "GAMES"
        return cat
    mk = str(seat.get("market") or seat.get("selection") or "")
    return market_family(mk)


def assess_board(
    events: list[dict[str, Any]],
    shortlist: list[dict[str, Any]] | None = None,
    *,
    hub_only_shortlist_threshold: float = 0.9,
) -> dict[str, Any]:
    """
    Returns gate result:

    - ok, reasons, n_events, sports, non_hub_market_count
    - shortlist_hub_fraction (or None)
    - action: pass | rebuild_shortlist | recollect_once | stop
    """
    if not events:
        return {
            "ok": False,
            "reasons": ["empty board"],
            "n_events": 0,
            "sports": [],
            "non_hub_market_count": 0,
            "shortlist_hub_fraction": None,
            "action": "stop",
        }

    sports = sorted(
        {str(e.get("sport") or "?").strip() or "?" for e in events}
    )
    non_hub = 0
    sports_with_non_hub: set[str] = set()
    for e in events:
        sp = str(e.get("sport") or "?").strip() or "?"
        for m in e.get("markets") or []:
            name = m.get("market") or m.get("name") or ""
            fam = market_family(str(name))
            if fam != "HUB":
                non_hub += 1
                sports_with_non_hub.add(sp)

    diversify_available = len(sports_with_non_hub) >= 2 or (
        len(sports) >= 2 and non_hub > 0
    )

    hub_frac: float | None = None
    if shortlist is not None and len(shortlist) > 0:
        n = len(shortlist)
        n_hub = sum(1 for s in shortlist if _shortlist_cat(s) == "HUB")
        hub_frac = n_hub / float(n)
        if hub_frac >= hub_only_shortlist_threshold and diversify_available:
            return {
                "ok": False,
                "reasons": [
                    f"shortlist hub fraction {hub_frac:.2f} >= {hub_only_shortlist_threshold}",
                    f"board has non-HUB markets across sports={sorted(sports_with_non_hub)}",
                ],
                "n_events": len(events),
                "sports": sports,
                "non_hub_market_count": non_hub,
                "shortlist_hub_fraction": hub_frac,
                "action": "rebuild_shortlist",
            }

    return {
        "ok": True,
        "reasons": [],
        "n_events": len(events),
        "sports": sports,
        "non_hub_market_count": non_hub,
        "shortlist_hub_fraction": hub_frac,
        "action": "pass",
    }
