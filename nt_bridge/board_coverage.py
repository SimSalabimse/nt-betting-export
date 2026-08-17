"""Stage 1b — full-board coverage map + dynamic research-seat sizing.

Parse ALL events/markets (not angle-hunt), extract mid-band (~1.45–2.80)
outcomes, recommend N research seats by n_events, and partition events
into seat slices (round-robin by sport then kickoff).

CLI::

    python -m nt_bridge.board_coverage --collection PATH --out outbox/board_coverage_....md
    python -m nt_bridge.board_coverage --collection PATH --json outbox/board_coverage_....json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

# Mid-band placeable odds window (inclusive)
MID_ODDS_LO = 1.45
MID_ODDS_HI = 2.80

# Dynamic N table. Aim ~12 events/seat on large boards (200 → 16).
# Last unmatched row uses HARD_MAX_SEATS.
_N_TABLE: list[tuple[int, int]] = [
    # (max_n_events inclusive, seats)
    (7, 2),
    (14, 3),
    (24, 4),
    (39, 5),
    (59, 6),
    (79, 8),
    (99, 10),
    (129, 12),
    (169, 14),
]
HARD_MAX_SEATS = 16
SEAT_LABELS = "ABCDEFGHIJKLMNOP"
# No extra wave cap — n_wave_seats == n_research_seats(n_band).
WAVE_SEAT_CAP: int | None = None
RICH_BOARD_DEFAULT = 12
STALE_AFTER_MIN = 5
# Prematch urgent = KO within this many minutes of NOW (U clock), not window-from.
URGENT_HORIZON_MIN = 7
URGENCY_STALE = "stale"
URGENCY_URGENT = "urgent"
URGENCY_LATER = "later"

# Football sport tokens (collection labels vary)
_FB_SPORT = re.compile(r"football|fotball|soccer", re.I)

_SPECIALTY_FAMILIES = frozenset(
    {
        "CORNERS",
        "CARDS",
        "1H",
        "1H_HUB",
        "1H_TOTALS",
        "2H_TOTALS",
        "TEAM_TOTALS",
        "SET",
        "ExactSets",
        "FRAMES",
        "MAP",
        "MAP_HC",
        "MAP_TOTALS",
        "GAMES",
        "PLAYER_PROP",
        "HTFT",
        "NEXT_GOAL",
        "BB_INNING",
        "BOTH_HALVES",
        "HALF_MOST",
        "CS",
    }
)


class CollectionParseError(ValueError):
    """Collection JSON has no recognizable events array."""


def n_research_seats(n_events: int) -> int:
    """Return recommended research-seat count from dynamic N table.

    | n_events | N |
    | 1–7 | 2 |
    | 8–14 | 3 |
    | 15–24 | 4 |
    | 25–39 | 5 |
    | 40–59 | 6 |
    | 60–79 | 8 |
    | 80–99 | 10 |
    | 100–129 | 12 |
    | 130–169 | 14 |
    | ≥170 | 16 (hard max) |
    """
    n = max(0, int(n_events))
    if n <= 0:
        return 0
    for upper, seats in _N_TABLE:
        if n <= upper:
            return seats
    return HARD_MAX_SEATS


def n_wave_seats(n_band_events: int, *, cap: int | None = None) -> int:
    """Seats for one urgency band. 0 when the band is empty.

    Default: same as ``n_research_seats`` — do not clip a large later
    band to 4. Pass ``cap`` only for a one-off override.
    """
    n = max(0, int(n_band_events))
    if n <= 0:
        return 0
    seats = n_research_seats(n)
    limit = HARD_MAX_SEATS if cap is None else int(cap)
    return min(seats, limit)


def rich_board(n_events: int, threshold: int = RICH_BOARD_DEFAULT) -> bool:
    """Display flag only — not a fill or wave-2 trigger."""
    return int(n_events) >= int(threshold)


def market_family(market_name: str) -> str:
    """Classify NT market into coverage family — SSOT is nt_bridge.market_family."""
    from nt_bridge.market_family import infer_family

    mk = (market_name or "").strip()
    if not mk:
        return "OTHER"
    # Coverage-only aliases that map to broader dig buckets
    mk_l = mk.lower()
    if re.search(r"pauseresultat|pause resultat", mk_l):
        return "1H"
    if re.search(r"1\.\s*omgang\b|1h\b|first half", mk_l) and not re.search(
        r"totalt|over/under|hub", mk_l
    ):
        return "1H"
    if re.search(r"\bkart\b|\bmap\b", mk_l) and not re.search(
        r"handikap|total|totalt", mk_l
    ):
        return "MAP"
    if re.search(r"frame", mk_l) and "handikap" not in mk_l and "totalt" not in mk_l:
        return "FRAMES"
    if "hub og totalt" in mk_l or "hub &" in mk_l or "hub og begge" in mk_l:
        return "HUB"
    return infer_family(mk, "")


def _outcome_odds(outcome: dict[str, Any]) -> float | None:
    raw = outcome.get("odds")
    if raw is None:
        raw = outcome.get("price") or outcome.get("decimal_odds")
    try:
        v = float(raw)
    except (TypeError, ValueError):
        return None
    if v <= 1.0:
        return None
    return v


def _in_mid_band(odds: float, lo: float = MID_ODDS_LO, hi: float = MID_ODDS_HI) -> bool:
    return lo <= odds <= hi


def _event_label(ev: dict[str, Any]) -> str:
    return str(
        ev.get("event")
        or ev.get("name")
        or ev.get("event_name")
        or ev.get("match")
        or "?"
    ).strip()


def event_key(ev: dict[str, Any]) -> str:
    """Stable this-run event identity: ``sport|kickoff|event``."""
    sport = str(ev.get("sport") or "?").strip() or "?"
    kickoff = str(ev.get("kickoff") or ev.get("start") or "")
    return f"{sport}|{kickoff}|{_event_label(ev)}"


def _oslo_tz():
    from nt_bridge.collector import OSLO_TZ

    return OSLO_TZ


def as_oslo(dt: datetime) -> datetime:
    tz = _oslo_tz()
    if dt.tzinfo is None:
        return dt.replace(tzinfo=tz)
    return dt.astimezone(tz)


def parse_kickoff_oslo(ev: dict[str, Any] | str | datetime | None) -> datetime | None:
    """Kick-off as Europe/Oslo. Accepts event dict, ISO string, or datetime."""
    from nt_bridge.collector import parse_ts

    if ev is None:
        return None
    if isinstance(ev, datetime):
        return as_oslo(ev)
    if isinstance(ev, str):
        dt = parse_ts(ev)
        return as_oslo(dt) if dt else None
    raw = ev.get("kickoff_dt") or ev.get("kickoff") or ev.get("start")
    if isinstance(raw, datetime):
        return as_oslo(raw)
    dt = parse_ts(raw)
    return as_oslo(dt) if dt else None


def resolve_coverage_clock(
    *,
    window_from: str | None = None,
    window_to: str | None = None,
    day: str | None = None,
    now: datetime | str | None = None,
) -> tuple[datetime, datetime, datetime] | None:
    """Return ``(now, window_start, window_end)`` or None if the window is missing."""
    from nt_bridge.collector import parse_oslo_window

    if not window_from or not window_to:
        return None
    start, end = parse_oslo_window(str(window_from), str(window_to), day=day)
    start, end = as_oslo(start), as_oslo(end)
    if now is None:
        now_dt = datetime.now(_oslo_tz())
    elif isinstance(now, datetime):
        now_dt = as_oslo(now)
    else:
        parsed = parse_kickoff_oslo(now)
        now_dt = parsed if parsed is not None else datetime.now(_oslo_tz())
    return now_dt, start, end


def classify_urgency(
    ev: dict[str, Any],
    *,
    now: datetime,
    window_start: datetime,
    window_end: datetime | None = None,
) -> str:
    """stale | urgent | later. Clock and window are Europe/Oslo."""
    _ = window_end
    now_o = as_oslo(now)
    _ = as_oslo(window_start)  # band is now-relative; window still used by INIT
    ko = parse_kickoff_oslo(ev)
    if ko is None:
        return URGENCY_LATER
    if ko < now_o - timedelta(minutes=STALE_AFTER_MIN):
        return URGENCY_STALE
    # Started (live or KO ≤ now) and not stale → U. Prematch U = KO within U clock of now.
    # Do NOT use window-from+30 — that put 00:00 games in U while they were still 13–36 min out.
    if ko <= now_o:
        return URGENCY_URGENT
    if ko <= now_o + timedelta(minutes=URGENT_HORIZON_MIN):
        return URGENCY_URGENT
    return URGENCY_LATER


def urgency_counts(events: list[dict[str, Any]]) -> dict[str, int]:
    counts = {URGENCY_URGENT: 0, URGENCY_LATER: 0, URGENCY_STALE: 0}
    for ev in events or []:
        u = ev.get("urgency")
        if u in counts:
            counts[u] += 1
    return {
        "n_urgent": counts[URGENCY_URGENT],
        "n_later": counts[URGENCY_LATER],
        "n_stale": counts[URGENCY_STALE],
    }


def events_in_band(events: list[dict[str, Any]], band: str) -> list[dict[str, Any]]:
    want = normalize_urgency_band(band)
    if not want:
        return list(events or [])
    return [e for e in (events or []) if e.get("urgency") == want]


def normalize_urgency_band(band: str | None) -> str | None:
    if not band:
        return None
    b = str(band).strip().lower()
    if b in {"u", "urgent"}:
        return URGENCY_URGENT
    if b in {"l", "later"}:
        return URGENCY_LATER
    if b == URGENCY_STALE:
        return URGENCY_STALE
    raise ValueError(f"band must be urgent|later, got {band!r}")


def sort_urgent_events(
    events: list[dict[str, Any]],
    *,
    now: datetime,
) -> list[dict[str, Any]]:
    """Live (already kicked off) first, then soonest prematch KO."""
    now_o = as_oslo(now)
    tz = _oslo_tz()

    def _key(ev: dict[str, Any]) -> tuple[int, datetime, str]:
        ko = parse_kickoff_oslo(ev)
        live_started = bool(ev.get("is_live")) and ko is not None and ko <= now_o
        ko_sort = ko if ko is not None else datetime.max.replace(tzinfo=tz)
        return (0 if live_started else 1, ko_sort, _event_label(ev).lower())

    return sorted(list(events or []), key=_key)


def assign_event_slices_ordered(
    events: list[dict[str, Any]],
    n_seats: int,
) -> list[list[dict[str, Any]]]:
    """Round-robin in the given order (no sport/kickoff re-sort)."""
    n = int(n_seats)
    if n <= 0:
        return []
    slices: list[list[dict[str, Any]]] = [[] for _ in range(n)]
    for i, ev in enumerate(events or []):
        slices[i % n].append(ev)
    return slices


def _export_slices(slices: list[list[dict[str, Any]]]) -> list[list[dict[str, Any]]]:
    out: list[list[dict[str, Any]]] = []
    for sl in slices or []:
        row: list[dict[str, Any]] = []
        for ev in sl:
            item = {
                "event": _event_label(ev),
                "sport": str(ev.get("sport") or "?"),
                "kickoff": _kickoff_sort_key(ev),
                "event_key": ev.get("event_key")
                or event_key(
                    {
                        "event": _event_label(ev),
                        "sport": str(ev.get("sport") or "?"),
                        "kickoff": _kickoff_sort_key(ev),
                    }
                ),
            }
            if ev.get("urgency"):
                item["urgency"] = ev.get("urgency")
            row.append(item)
        out.append(row)
    return out


def collection_window_meta(doc: dict[str, Any]) -> dict[str, Any]:
    """Pull collect window + clock from a collection JSON object."""
    meta: dict[str, Any] = {
        "window_from": doc.get("window_from"),
        "window_to": doc.get("window_to"),
        "day": doc.get("day"),
        "live": doc.get("live"),
        "now": None,
    }
    for a in doc.get("audits") or []:
        if not isinstance(a, dict):
            continue
        w = a.get("window") or {}
        if isinstance(w, dict) and w.get("now"):
            meta["now"] = w["now"]
            break
    if not meta["now"] and doc.get("collected_at"):
        meta["now"] = doc["collected_at"]
    return meta


def load_collection_payload(path: str | Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Events list plus window meta (empty meta when the file is a bare list)."""
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise CollectionParseError(f"invalid JSON: {e}") from e
    if isinstance(data, list):
        return data, {}
    if isinstance(data, dict):
        for key in ("events", "board", "items"):
            if isinstance(data.get(key), list):
                return data[key], collection_window_meta(data)
        raise CollectionParseError(
            "no events array in collection (expected key events|board|items)"
        )
    raise CollectionParseError(
        f"unrecognized collection shape: {type(data).__name__}"
    )


def _is_football(sport: str) -> bool:
    return bool(_FB_SPORT.search(sport or ""))


def _kickoff_sort_key(ev: dict[str, Any]) -> str:
    return str(ev.get("kickoff") or ev.get("start") or "")


def extract_mid_band_markets(
    event: dict[str, Any],
    *,
    lo: float = MID_ODDS_LO,
    hi: float = MID_ODDS_HI,
) -> list[dict[str, Any]]:
    """Return mid-band outcomes for one event."""
    rows: list[dict[str, Any]] = []
    for m in event.get("markets") or []:
        mname = str(m.get("market") or m.get("name") or "")
        fam = market_family(mname)
        for o in m.get("outcomes") or []:
            odds = _outcome_odds(o if isinstance(o, dict) else {})
            if odds is None or not _in_mid_band(odds, lo, hi):
                continue
            oname = str(
                (o.get("outcome") if isinstance(o, dict) else None)
                or (o.get("name") if isinstance(o, dict) else None)
                or ""
            )
            rows.append(
                {
                    "family": fam,
                    "market": mname,
                    "outcome": oname,
                    "odds": odds,
                }
            )
    return rows


def build_coverage(
    events: list[dict[str, Any]],
    *,
    lo: float = MID_ODDS_LO,
    hi: float = MID_ODDS_HI,
    now: datetime | str | None = None,
    window_from: str | None = None,
    window_to: str | None = None,
    day: str | None = None,
    live: bool | None = None,
) -> dict[str, Any]:
    """Build full-board coverage map from structured collection events.

    Returns dict with n_events, sports, per-event mid-band rows, family counts,
    recommended N, rich_board flag, football/specialty presence, seat slices.
    When a collect window is provided, each event also gets ``urgency``.
    """
    events = list(events or [])
    n = len(events)
    clock = resolve_coverage_clock(
        window_from=window_from, window_to=window_to, day=day, now=now
    )
    sports = sorted({str(e.get("sport") or "?").strip() or "?" for e in events})
    sport_counts = Counter(str(e.get("sport") or "?").strip() or "?" for e in events)

    event_rows: list[dict[str, Any]] = []
    family_counts: Counter[str] = Counter()
    n_mid = 0
    has_specialty = False
    has_football = False
    n_markets_total = 0

    for e in events:
        sport = str(e.get("sport") or "?").strip() or "?"
        if _is_football(sport):
            has_football = True
        markets = e.get("markets") or []
        n_markets_total += len(markets)
        mid = extract_mid_band_markets(e, lo=lo, hi=hi)
        fams = sorted({r["family"] for r in mid})
        for r in mid:
            family_counts[r["family"]] += 1
            if r["family"] in _SPECIALTY_FAMILIES:
                has_specialty = True
        # specialty also if market present even outside mid-band
        for m in markets:
            fam = market_family(str(m.get("market") or m.get("name") or ""))
            if fam in _SPECIALTY_FAMILIES:
                has_specialty = True
        n_mid += len(mid)
        ev_row = {
            "event": _event_label(e),
            "sport": sport,
            "kickoff": e.get("kickoff") or e.get("start") or "",
            "is_live": bool(e.get("is_live")),
            "n_markets": len(markets),
            "mid_band": mid,
            "families_present": fams,
            "n_mid_band": len(mid),
        }
        ev_row["event_key"] = event_key(ev_row)
        if clock is not None:
            ev_row["urgency"] = classify_urgency(
                {**e, **ev_row},
                now=clock[0],
                window_start=clock[1],
                window_end=clock[2],
            )
        event_rows.append(ev_row)

    n_seats = n_research_seats(n)
    slices = assign_event_slices(events, n_seats) if n_seats > 0 else []
    seat_plan = plan_seat_roles(
        events,
        n_seats,
        has_football=has_football,
        has_specialty=has_specialty,
        slices=slices,
    )

    urg = urgency_counts(event_rows)
    slices_urgent: list[list[dict[str, Any]]] = []
    slices_later: list[list[dict[str, Any]]] = []
    if clock is not None:
        urgent_rows = [e for e in event_rows if e.get("urgency") == URGENCY_URGENT]
        later_rows = [e for e in event_rows if e.get("urgency") == URGENCY_LATER]
        n_u_seats = n_wave_seats(urg["n_urgent"])
        n_l_seats = n_wave_seats(urg["n_later"])
        if n_u_seats > 0:
            slices_urgent = assign_event_slices_ordered(
                sort_urgent_events(urgent_rows, now=clock[0]), n_u_seats
            )
        if n_l_seats > 0:
            slices_later = assign_event_slices(later_rows, n_l_seats)
    return {
        "n_events": n,
        "n_markets_total": n_markets_total,
        "n_mid_band_outcomes": n_mid,
        "mid_band_lo": lo,
        "mid_band_hi": hi,
        "sports": sports,
        "sport_counts": dict(sorted(sport_counts.items())),
        "family_counts": dict(family_counts.most_common()),
        "has_football": has_football,
        "has_specialty": has_specialty,
        "rich_board": rich_board(n),
        "n_research_seats": n_seats,
        "n_urgent": urg["n_urgent"],
        "n_later": urg["n_later"],
        "n_stale": urg["n_stale"],
        "n_research_seats_urgent": n_wave_seats(urg["n_urgent"]),
        "n_research_seats_later": n_wave_seats(urg["n_later"]),
        "window_from": window_from,
        "window_to": window_to,
        "day": day,
        "live": live,
        "clock": clock[0].isoformat() if clock else None,
        "events": event_rows,
        "event_slices": _export_slices(slices),
        "event_slices_urgent": _export_slices(slices_urgent),
        "event_slices_later": _export_slices(slices_later),
        "seat_plan": seat_plan,
        "require_football_seat": has_football,
        "require_structure_seat": n > 0,
        "require_specialty_seat": has_specialty,
    }


def assign_event_slices(
    events: list[dict[str, Any]],
    n_seats: int,
) -> list[list[dict[str, Any]]]:
    """Partition events across seats: sort by sport then kickoff, round-robin.

    Returns list of length n_seats; empty seats possible only if n_events < n_seats
    (still returns n_seats lists). If n_seats <= 0, returns [].
    """
    n = int(n_seats)
    if n <= 0:
        return []
    ordered = sorted(
        list(events or []),
        key=lambda e: (
            str(e.get("sport") or "zzz").lower(),
            _kickoff_sort_key(e),
            _event_label(e).lower(),
        ),
    )
    slices: list[list[dict[str, Any]]] = [[] for _ in range(n)]
    for i, ev in enumerate(ordered):
        slices[i % n].append(ev)
    return slices


def plan_seat_roles(
    events: list[dict[str, Any]],
    n_seats: int,
    *,
    has_football: bool | None = None,
    has_specialty: bool | None = None,
    slices: list[list[dict[str, Any]]] | None = None,
) -> list[dict[str, Any]]:
    """Assign role labels to N seats (structure / specialty / football / general).

    Hard preferences:
    - ≥1 structure_balance when n_seats ≥ 1
    - ≥1 specialty when specialty markets exist and n_seats ≥ 2
    - ≥1 football when FB on board (dedicated seat when possible)
    - When n_seats ≥ 3, football role prefers the seat with the most FB events
      (pure ``football`` over dual with structure when a non-structure seat ties)
    - Non-football seats still own any FB on their slice (reject-table duty)
    """
    n = max(0, int(n_seats))
    if n <= 0:
        return []
    if has_football is None:
        has_football = any(_is_football(str(e.get("sport") or "")) for e in (events or []))
    if has_specialty is None:
        has_specialty = False
        for e in events or []:
            for m in e.get("markets") or []:
                if market_family(str(m.get("market") or m.get("name") or "")) in _SPECIALTY_FAMILIES:
                    has_specialty = True
                    break
            if has_specialty:
                break

    if slices is None:
        slices = assign_event_slices(events, n)

    roles: list[str] = ["general"] * n
    if n >= 1:
        roles[0] = "structure_balance"

    fb_idx: int | None = None
    if has_football:
        fb_counts = [
            sum(1 for e in sl if _is_football(str(e.get("sport") or "")))
            for sl in slices
        ]
        max_fb = max(fb_counts) if fb_counts else 0
        if max_fb <= 0:
            fb_idx = min(1, n - 1) if n > 1 else 0
        elif n >= 3:
            # Prefer seat with most FB; break ties toward non-structure (dedicated dig)
            candidates = [i for i, c in enumerate(fb_counts) if c == max_fb]
            non_struct = [i for i in candidates if i != 0]
            fb_idx = non_struct[0] if non_struct else candidates[0]
        else:
            # n=1 or 2: first slice that has FB (structure dual-tag if seat 0)
            fb_idx = next((i for i, c in enumerate(fb_counts) if c > 0), 0)

        if "structure" in roles[fb_idx]:
            # Keep structure duty even when n==1 (never bare football over structure)
            roles[fb_idx] = "structure_balance+football"
        elif roles[fb_idx] == "general":
            roles[fb_idx] = "football"
        elif "football" not in roles[fb_idx]:
            roles[fb_idx] = roles[fb_idx] + "+football"

    if has_specialty and n >= 2:
        for i in range(n):
            if roles[i] == "general":
                roles[i] = "specialty_explore"
                break
        else:
            # all slots taken — append specialty duty to last non-structure if needed
            joined = " ".join(roles)
            if "specialty_explore" not in joined:
                for i in range(n - 1, -1, -1):
                    if "structure" not in roles[i]:
                        roles[i] = roles[i] + "+specialty_explore"
                        break
                else:
                    # only structure seats — dual-tag structure
                    roles[0] = roles[0] + "+specialty_explore"

    plan: list[dict[str, Any]] = []
    labels = SEAT_LABELS
    for i in range(n):
        sl = slices[i] if i < len(slices) else []
        plan.append(
            {
                "id": labels[i] if i < len(labels) else str(i + 1),
                "role": roles[i],
                "n_events": len(sl),
                "n_football": sum(
                    1 for e in sl if _is_football(str(e.get("sport") or ""))
                ),
                "events": [_event_label(e) for e in sl],
                "sports": sorted(
                    {str(e.get("sport") or "?") for e in sl}
                ),
                "must": _role_must(roles[i]),
            }
        )
    return plan


def _role_must(role: str) -> str:
    parts: list[str] = []
    r = role.lower()
    if "structure" in r:
        parts.append("fav/mid HUB-ML / totals / BTTS / DNB on slice")
    if "football" in r:
        parts.append("all FB on slice: HUB/BTTS/O-U/DNB/CORNERS/1H/team goals")
    if "specialty" in r:
        parts.append("CORNERS/1H/TEAM_TOTALS/CARDS/SET/MAP/Games when on slice")
    if "general" in r and not parts:
        parts.append("full mid-band dig on assigned events; reject table required")
    parts.append("reject table: one row per assigned event; place bar EV>0 only")
    return " · ".join(parts)


def write_coverage_markdown(coverage: dict[str, Any], path: str | Path) -> Path:
    """Write human-readable board coverage map to path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    lines.append("# Board Coverage Map (Stage 1b)")
    lines.append("")
    lines.append(f"- **n_events:** {coverage.get('n_events')}")
    lines.append(f"- **n_markets_total:** {coverage.get('n_markets_total')}")
    lines.append(
        f"- **n_mid_band_outcomes:** {coverage.get('n_mid_band_outcomes')} "
        f"(odds {coverage.get('mid_band_lo')}–{coverage.get('mid_band_hi')})"
    )
    lines.append(f"- **rich_board:** {coverage.get('rich_board')}")
    lines.append(f"- **n_research_seats (N):** {coverage.get('n_research_seats')}")
    lines.append(
        f"- **urgency:** urgent={coverage.get('n_urgent', 0)} "
        f"later={coverage.get('n_later', 0)} stale={coverage.get('n_stale', 0)}"
    )
    if coverage.get("window_from"):
        lines.append(
            f"- **window:** {coverage.get('window_from')}–{coverage.get('window_to')} "
            f"day={coverage.get('day')} clock={coverage.get('clock')}"
        )
        lines.append(
            f"- **n_research_seats urgent/later:** "
            f"{coverage.get('n_research_seats_urgent')}/"
            f"{coverage.get('n_research_seats_later')}"
        )
    lines.append(f"- **has_football:** {coverage.get('has_football')}")
    lines.append(f"- **has_specialty:** {coverage.get('has_specialty')}")
    lines.append(f"- **sports:** {coverage.get('sport_counts')}")
    lines.append(f"- **mid-band families:** {coverage.get('family_counts')}")
    lines.append("")
    lines.append("## Seat plan")
    lines.append("")
    for seat in coverage.get("seat_plan") or []:
        lines.append(
            f"- **Seat {seat.get('id')}** `{seat.get('role')}` — "
            f"{seat.get('n_events')} events — sports={seat.get('sports')}"
        )
        lines.append(f"  - must: {seat.get('must')}")
        evs = seat.get("events") or []
        if evs:
            preview = ", ".join(evs[:8])
            if len(evs) > 8:
                preview += f" … (+{len(evs) - 8})"
            lines.append(f"  - events: {preview}")
    lines.append("")
    lines.append("## Events (mid-band)")
    lines.append("")
    for er in coverage.get("events") or []:
        live = "LIVE" if er.get("is_live") else "pre"
        urg = f" {er.get('urgency')}" if er.get("urgency") else ""
        lines.append(
            f"### [{live}{urg}] {er.get('sport')} — {er.get('event')}"
        )
        lines.append(
            f"- kickoff: `{er.get('kickoff')}` · markets={er.get('n_markets')} · "
            f"mid-band={er.get('n_mid_band')} · families={er.get('families_present')}"
        )
        mid = er.get("mid_band") or []
        if not mid:
            lines.append("- _(no mid-band outcomes in window)_")
        else:
            # Cap display per event for readability
            for r in mid[:40]:
                lines.append(
                    f"- `{r.get('family')}` | {r.get('market')}: "
                    f"**{r.get('outcome')}** @ {r.get('odds')}"
                )
            if len(mid) > 40:
                lines.append(f"- … +{len(mid) - 40} more mid-band lines")
        lines.append("")

    lines.append("## Coverage machine")
    lines.append("")
    lines.append(
        "Every event gets a place-or-reject row (`coverage_ledger`). "
        "`rich_board` is display only — not a fill or wave-2 trigger."
    )
    lines.append(
        "Urgency at INIT: stale (KO >5 min ago) auto-closes `untradable`; "
        "Wave U researches urgent only; Wave L researches later only. "
        "Wave-2 only if the **current band** is unfinished. "
        "2–6 is a Stage 8 report, not a ticket quota."
    )
    lines.append("")
    lines.append(
        "**Place bar:** EV > 0 for every family after evidence floors. "
        "**Forbidden:** post-loss TODAY DISCIPLINE EV floor bumps; family parks."
    )
    lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def write_coverage_json(coverage: dict[str, Any], path: str | Path) -> Path:
    """Write coverage dict as JSON (UTF-8)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(coverage, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    return path


def load_events_from_collection(path: str | Path) -> list[dict[str, Any]]:
    """Load events list from collection JSON or structured odds list.

    Raises:
        CollectionParseError: top-level is a dict without events/board/items list,
            or JSON is neither list nor dict. Empty ``{"events": []}`` is valid.
    """
    events, _meta = load_collection_payload(path)
    return events


def _default_out_path(stem: str = "board_coverage") -> Path:
    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    return Path("outbox") / f"{stem}_{stamp}.md"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m nt_bridge.board_coverage",
        description="Stage 1b full-board coverage map + dynamic research seats",
    )
    parser.add_argument(
        "--collection",
        "-c",
        required=True,
        help="Path to collection_*.json or structured events JSON",
    )
    parser.add_argument(
        "--out",
        "-o",
        default=None,
        help="Markdown output path (default outbox/board_coverage_YYYYMMDD_HHMM.md)",
    )
    parser.add_argument(
        "--json",
        dest="json_out",
        default=None,
        help="Optional JSON output path",
    )
    parser.add_argument(
        "--mid-lo",
        type=float,
        default=MID_ODDS_LO,
        dest="mid_lo",
    )
    parser.add_argument(
        "--mid-hi",
        type=float,
        default=MID_ODDS_HI,
        dest="mid_hi",
    )
    args = parser.parse_args(argv)

    coll = Path(args.collection)
    if not coll.is_file():
        print(f"error: collection not found: {coll}", file=sys.stderr)
        return 1

    try:
        events, meta = load_collection_payload(coll)
    except CollectionParseError as e:
        print(f"error: no events array in collection: {e}", file=sys.stderr)
        return 2

    coverage = build_coverage(
        events,
        lo=args.mid_lo,
        hi=args.mid_hi,
        now=meta.get("now"),
        window_from=meta.get("window_from"),
        window_to=meta.get("window_to"),
        day=meta.get("day"),
        live=meta.get("live"),
    )
    coverage["collection_path"] = str(coll.resolve())

    out_md = Path(args.out) if args.out else _default_out_path()
    write_coverage_markdown(coverage, out_md)

    if args.json_out:
        write_coverage_json(coverage, args.json_out)
        print(f"json_path={Path(args.json_out).resolve()}")

    print("ok=true")
    print(f"collection_path={coll.resolve()}")
    print(f"out_path={out_md.resolve()}")
    print(f"n_events={coverage['n_events']}")
    print(f"n_mid_band_outcomes={coverage['n_mid_band_outcomes']}")
    print(f"n_research_seats={coverage['n_research_seats']}")
    print(
        f"n_urgent={coverage.get('n_urgent', 0)} "
        f"n_later={coverage.get('n_later', 0)} "
        f"n_stale={coverage.get('n_stale', 0)}"
    )
    print(
        f"n_research_seats_urgent={coverage.get('n_research_seats_urgent', 0)} "
        f"n_research_seats_later={coverage.get('n_research_seats_later', 0)}"
    )
    print(f"rich_board={coverage['rich_board']}")
    print(f"has_football={coverage['has_football']}")
    print(f"has_specialty={coverage['has_specialty']}")
    print(f"sports={json.dumps(coverage['sport_counts'], ensure_ascii=False)}")
    print(f"family_counts={json.dumps(coverage['family_counts'], ensure_ascii=False)}")
    for seat in coverage.get("seat_plan") or []:
        print(
            f"seat_{seat['id']}={seat['role']} n_events={seat['n_events']} "
            f"sports={','.join(seat.get('sports') or [])}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
