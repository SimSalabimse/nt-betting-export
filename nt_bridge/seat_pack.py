"""Research-seat packer — full mid-band inventory per assigned event.

Hard upgrade (data-first desk):
- Dump **every** mid-band line (1.45–2.80) per event into seat packs
- Scan quota: min(4, n_mid) lines must be dig-eligible; print n_mid_band
- Soft-dig family order (non-hot specialty first)
- BE = p0 = 1/odds on every line for seat BE-first p_model work
- Write JSON + markdown under outbox for each seat

CLI::

    python -m nt_bridge.seat_pack --collection PATH [--n-seats N] [--out-dir DIR]
    python -m nt_bridge.seat_pack --collection PATH --dry-run-summary
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge.board_coverage import (
    MID_ODDS_HI,
    MID_ODDS_LO,
    _SPECIALTY_FAMILIES,
    assign_event_slices,
    assign_event_slices_ordered,
    build_coverage,
    classify_urgency,
    event_key,
    extract_mid_band_markets,
    load_collection_payload,
    market_family,
    SEAT_LABELS,
    n_research_seats,
    n_wave_seats,
    normalize_urgency_band,
    plan_seat_roles,
    resolve_coverage_clock,
    sort_urgent_events,
)

# Soft dig order: specialty / non-hot first, then structure, then hot totals last
_SOFT_DIG_FAMILY_ORDER: list[str] = [
    "CORNERS",
    "CARDS",
    "1H",
    "1H_HUB",
    "1H_TOTALS",
    "2H_TOTALS",
    "BOTH_HALVES",
    "TEAM_TOTALS",
    "BB_INNING",
    "ExactSets",
    "SET",
    "FRAMES",
    "GAMES",
    "MAP_TOTALS",
    "MAP_HC",
    "MAP",
    "DNB",
    "DC",
    "NEXT_GOAL",
    "HTFT",
    "HALF_MOST",
    "CS",
    "BTTS",
    "HUB",
    "ML",
    "TOTALS",
    "HC",
    "OTHER",
]

# Hot families often over-used — still dig after specialty (soft cycle prompt)
DEFAULT_HOT_HINT = ("TOTALS", "HUB", "TEAM_TOTALS", "BTTS", "ML", "ExactSets")


def scan_quota(n_mid: int, *, min_quota: int = 4) -> int:
    """How many mid-band lines a seat must evaluate on an event."""
    n = max(0, int(n_mid))
    if n == 0:
        return 0
    return min(min_quota, n)


def p0_from_odds(odds: float) -> float:
    """Market-implied probability (BE anchor)."""
    o = float(odds)
    if o <= 1.0:
        return 0.0
    return round(1.0 / o, 4)


def selection_string(market: str, outcome: str) -> str:
    m = (market or "").strip()
    o = (outcome or "").strip()
    if not m:
        return o
    if not o:
        return m
    # Avoid double HUB: HUB
    if m.upper() == "HUB" or m.upper().startswith("HUB"):
        return f"HUB: {o}" if not o.upper().startswith("HUB") else o
    return f"{m}: {o}"


def _family_sort_key(family: str) -> tuple[int, str]:
    fam = family or "OTHER"
    try:
        idx = _SOFT_DIG_FAMILY_ORDER.index(fam)
    except ValueError:
        idx = len(_SOFT_DIG_FAMILY_ORDER)
    return (idx, fam)


def enrich_mid_lines(
    mid: list[dict[str, Any]],
    *,
    event: dict[str, Any] | None = None,
    card: dict[str, Any] | None = None,
    machine_index: dict[tuple[Any, ...], dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Add p0, selection, dig_order_rank; sort by soft dig order then odds."""
    from nt_bridge.h2h_audit import blocking_for_selection

    ek = ""
    if event:
        ek = str(event.get("event_key") or event_key(event))
    out: list[dict[str, Any]] = []
    for r in mid:
        odds = float(r.get("odds") or 0)
        fam = str(r.get("family") or market_family(str(r.get("market") or "")))
        row = {
            **r,
            "family": fam,
            "p0": p0_from_odds(odds) if odds > 1.0 else None,
            "be": p0_from_odds(odds) if odds > 1.0 else None,
            "selection": selection_string(str(r.get("market") or ""), str(r.get("outcome") or "")),
            "dig_order_rank": _family_sort_key(fam)[0],
        }
        if card:
            pl = {
                "sport": (event or {}).get("sport") or card.get("sport"),
                "selection": row["selection"],
                "home": card.get("home") or (event or {}).get("home"),
                "away": card.get("away") or (event or {}).get("away"),
                "ml_pair": card.get("ml_pair"),
                "blocking_by_side": card.get("blocking_by_side"),
            }
            # Card side map + honest n — never machine_board, never audit_flags.
            row["blocking_flags"] = blocking_for_selection(pl, card)
            if card.get("h2h_n_deduped") is not None:
                row["h2h_n_deduped"] = card["h2h_n_deduped"]
            if card.get("h2h_n_raw") is not None:
                row["h2h_n_raw"] = card["h2h_n_raw"]
        if machine_index and ek:
            from nt_bridge.machine_board import join_machine_line, lookup_machine_line

            rec = lookup_machine_line(
                machine_index,
                event_key_s=ek,
                selection=str(row["selection"]),
                family=fam,
                odds=odds if odds else None,
            )
            join_machine_line(row, rec)
        out.append(row)
    out.sort(key=lambda x: (_family_sort_key(str(x.get("family"))), float(x.get("odds") or 99)))
    return out


def _rates_cards_for_collection(
    collection_path: str | Path, rates_path: str | Path | None = None
) -> dict[str, dict[str, Any]]:
    from nt_bridge.rates_prefetch import cards_by_event_key, load_rates_file

    if rates_path:
        p = Path(rates_path)
    else:
        stem = Path(collection_path).stem
        stamp = stem.replace("collection_", "", 1) if stem.startswith("collection_") else ""
        p = Path("outbox") / f"rates_{stamp or 'latest'}.json"
    if not p.is_file():
        return {}
    try:
        return cards_by_event_key(load_rates_file(p))
    except (OSError, json.JSONDecodeError, TypeError):
        return {}


def pack_event_for_seat(
    ev: dict[str, Any],
    card: dict[str, Any] | None = None,
    machine_index: dict[tuple[Any, ...], dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """One event inventory block for a research seat."""
    mid_raw = extract_mid_band_markets(ev)
    mid = enrich_mid_lines(
        mid_raw, event=ev, card=card, machine_index=machine_index
    )
    n_mid = len(mid)
    quota = scan_quota(n_mid)
    fam_counts = Counter(str(r.get("family")) for r in mid)
    block: dict[str, Any] = {
        "event": str(ev.get("event") or ev.get("name") or ""),
        "event_key": ev.get("event_key") or event_key(ev),
        "urgency": ev.get("urgency"),
        "home": ev.get("home"),
        "away": ev.get("away"),
        "sport": str(ev.get("sport") or "?"),
        "kickoff": ev.get("kickoff") or ev.get("start") or "",
        "is_live": bool(ev.get("is_live")),
        "idfoevent": ev.get("idfoevent"),
        "tournament": ev.get("tournament"),
        "n_markets": len(ev.get("markets") or []),
        "n_mid_band": n_mid,
        "scan_quota": quota,
        "scan_rule": f"evaluate ≥{quota} mid-band lines (all if n_mid<{8})",
        "family_counts_mid": dict(fam_counts.most_common()),
        "mid_band_lines": mid,
        "must_report": {
            "reject_row": True,
            "n_mid_scanned": "set to count of lines actually evaluated (≥ scan_quota when n_mid>0)",
            "place_notes_required": [
                "p_model=",
                "p0=",
                "EV=",
                "Tier_winner=",
                "cycle_pressure=",
                "structure=",
                "cat=",
                "n_mid_scanned=",
                "sources= or NO_WEB=",
            ],
        },
    }
    if card:
        if card.get("h2h_n_deduped") is not None:
            block["h2h_n_deduped"] = card["h2h_n_deduped"]
        if card.get("h2h_n_raw") is not None:
            block["h2h_n_raw"] = card["h2h_n_raw"]
    return block


def filter_events_for_band(
    events: list[dict[str, Any]],
    band: str | None,
    *,
    now=None,
    window_from: str | None = None,
    window_to: str | None = None,
    day: str | None = None,
    urgency_by_key: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Keep events in ``urgent`` or ``later``. Prefer INIT/coverage urgency; no wall-clock reclassify."""
    want = normalize_urgency_band(band)
    if not want:
        return list(events or [])
    resolved = None
    if now is not None and window_from and window_to:
        resolved = resolve_coverage_clock(
            window_from=window_from, window_to=window_to, day=day, now=now
        )
    out: list[dict[str, Any]] = []
    for ev in events or []:
        row = dict(ev)
        key = str(row.get("event_key") or event_key(row))
        urg = None
        if urgency_by_key and key in urgency_by_key:
            urg = urgency_by_key[key]
        elif row.get("urgency") in {"stale", "urgent", "later"}:
            urg = row.get("urgency")
        elif resolved is not None:
            urg = classify_urgency(
                row, now=resolved[0], window_start=resolved[1], window_end=resolved[2]
            )
        if urg is None:
            continue
        row["urgency"] = urg
        if urg == want:
            out.append(row)
    if want == "urgent":
        sort_now = resolved[0] if resolved is not None else now
        if sort_now is not None:
            out = sort_urgent_events(out, now=sort_now)
    return out


def build_seat_packs(
    collection_path: str | Path,
    *,
    n_seats: int | None = None,
    hot_families: list[str] | None = None,
    band: str | None = None,
    now=None,
    window_from: str | None = None,
    window_to: str | None = None,
    day: str | None = None,
    ledger_path: str | Path | None = None,
    rates_path: str | Path | None = None,
    machine_board_path: str | Path | None = None,
) -> dict[str, Any]:
    """Build full seat packs from a collection JSON."""
    path = Path(collection_path)
    events, meta = load_collection_payload(path)
    rates_cards = _rates_cards_for_collection(path, rates_path)
    stem = path.stem
    stamp = stem.replace("collection_", "", 1) if stem.startswith("collection_") else ""
    mb_path = machine_board_path
    if mb_path is None:
        mb_path = Path("outbox") / f"machine_board_{stamp or 'latest'}.json"
    machine_index: dict[tuple[Any, ...], dict[str, Any]] = {}
    if mb_path:
        from nt_bridge.machine_board import (
            index_machine_board,
            load_machine_board_for_join,
        )

        payload = load_machine_board_for_join(mb_path, stamp or None)
        machine_index = index_machine_board(payload)
    wf = window_from if window_from is not None else meta.get("window_from")
    wt = window_to if window_to is not None else meta.get("window_to")
    dy = day if day is not None else meta.get("day")
    clock = now if now is not None else meta.get("now")
    urg_index: dict[str, str] = {}
    if ledger_path:
        try:
            led = json.loads(Path(ledger_path).read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            led = {}
        if isinstance(led, dict):
            if clock is None:
                clock = led.get("clock")
            for e in led.get("events") or []:
                if e.get("event_key") and e.get("urgency"):
                    urg_index[str(e["event_key"])] = str(e["urgency"])
    coverage = build_coverage(
        events,
        now=clock,
        window_from=wf,
        window_to=wt,
        day=dy,
        live=meta.get("live"),
    )
    if not urg_index:
        urg_index = {
            str(e["event_key"]): str(e["urgency"])
            for e in coverage.get("events") or []
            if e.get("event_key") and e.get("urgency")
        }
        if clock is None:
            clock = coverage.get("clock")
    band_n = normalize_urgency_band(band) if band else None
    work = events
    if band_n:
        work = filter_events_for_band(
            events,
            band_n,
            now=clock,
            window_from=wf,
            window_to=wt,
            day=dy,
            urgency_by_key=urg_index,
        )
    if n_seats is not None:
        n = int(n_seats)
    elif band_n:
        n = n_wave_seats(len(work))
    else:
        n = int(coverage["n_research_seats"])
    if n <= 0 and work and not band_n:
        n = n_research_seats(len(work))
    if band_n == "urgent":
        slices = assign_event_slices_ordered(work, n) if n > 0 else []
    else:
        slices = assign_event_slices(work, n) if n > 0 else []
    roles = plan_seat_roles(
        work,
        n,
        has_football=coverage.get("has_football") if not band_n else None,
        has_specialty=coverage.get("has_specialty") if not band_n else None,
        slices=slices,
    )
    hot = list(hot_families) if hot_families else list(DEFAULT_HOT_HINT)

    packs: list[dict[str, Any]] = []
    labels = SEAT_LABELS
    total_mid = 0
    for i in range(n):
        sl = slices[i] if i < len(slices) else []
        role_info = roles[i] if i < len(roles) else {"role": "general", "must": ""}
        event_blocks = [
            pack_event_for_seat(
                ev,
                card=rates_cards.get(str(ev.get("event_key") or event_key(ev))),
                machine_index=machine_index or None,
            )
            for ev in sl
        ]
        n_mid_slice = sum(int(b["n_mid_band"]) for b in event_blocks)
        total_mid += n_mid_slice
        packs.append(
            {
                "seat_id": labels[i] if i < len(labels) else str(i + 1),
                "role": role_info.get("role") or "general",
                "must": role_info.get("must") or "",
                "n_events": len(event_blocks),
                "n_mid_band_slice": n_mid_slice,
                "sports": sorted({b["sport"] for b in event_blocks}),
                "events": event_blocks,
                "rules": {
                    "place_bar": "EV>0 after evidence floors (every family)",
                    "p_model": "BE-first: p0=1/odds; T1 moves p; T3 cannot outweigh T1 Against",
                    "soft_dig_order": _SOFT_DIG_FAMILY_ORDER,
                    "hot_families_hint": hot,
                    "scan": "For each event: evaluate ≥scan_quota mid_band_lines in dig_order; report n_mid_scanned",
                    "volume": "May return multiple placeables; empty only after full scan + reject table",
                    "forbidden": [
                        "skip events without reject row",
                        "tip-only T3 places",
                        "homepage-only sources",
                        "invent odds not in mid_band_lines",
                        "p_model invent without p0 anchor",
                    ],
                },
            }
        )

    return {
        "schema": "seat_pack_v1",
        "collection_path": str(path.resolve()),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "band": band_n,
        "n_events": len(work) if band_n else len(events),
        "n_events_board": len(events),
        "n_urgent": coverage.get("n_urgent"),
        "n_later": coverage.get("n_later"),
        "n_stale": coverage.get("n_stale"),
        "n_research_seats": n,
        "n_research_seats_dynamic": coverage.get("n_research_seats"),
        "n_mid_band_outcomes": coverage.get("n_mid_band_outcomes"),
        "n_mid_band_packed": total_mid,
        "rich_board": coverage.get("rich_board"),
        "has_football": coverage.get("has_football"),
        "has_specialty": coverage.get("has_specialty"),
        "sport_counts": coverage.get("sport_counts"),
        "family_counts": coverage.get("family_counts"),
        "mid_band": {"lo": MID_ODDS_LO, "hi": MID_ODDS_HI},
        "hot_families_hint": hot,
        "packs": packs,
        "coverage_summary": {
            "n_events": coverage.get("n_events"),
            "n_mid_band_outcomes": coverage.get("n_mid_band_outcomes"),
            "n_research_seats": coverage.get("n_research_seats"),
        },
    }


def write_seat_pack_files(
    pack_root: dict[str, Any],
    out_dir: str | Path,
) -> dict[str, Any]:
    """Write index + per-seat JSON and markdown. Returns paths dict."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    index_path = out / "seat_packs_index.json"
    index_path.write_text(
        json.dumps(pack_root, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    paths: dict[str, Any] = {"index": str(index_path), "seats": {}}
    for pack in pack_root.get("packs") or []:
        sid = pack.get("seat_id") or "?"
        jpath = out / f"seat_{sid}.json"
        mpath = out / f"seat_{sid}.md"
        jpath.write_text(
            json.dumps(pack, ensure_ascii=False, indent=2, default=str) + "\n",
            encoding="utf-8",
        )
        mpath.write_text(_seat_markdown(pack, pack_root), encoding="utf-8")
        paths["seats"][sid] = {"json": str(jpath), "md": str(mpath)}
    return paths


def _seat_markdown(pack: dict[str, Any], root: dict[str, Any]) -> str:
    lines: list[str] = []
    sid = pack.get("seat_id")
    lines.append(f"# Research seat {sid} — inventory pack")
    lines.append("")
    lines.append(f"- **role:** `{pack.get('role')}`")
    lines.append(f"- **must:** {pack.get('must')}")
    lines.append(f"- **collection:** `{root.get('collection_path')}`")
    lines.append(f"- **n_events:** {pack.get('n_events')} · **n_mid_band_slice:** {pack.get('n_mid_band_slice')}")
    lines.append(f"- **sports:** {pack.get('sports')}")
    lines.append(f"- **hot_families_hint:** {root.get('hot_families_hint')}")
    lines.append("")
    lines.append("## Hard rules (data-first)")
    lines.append("")
    rules = pack.get("rules") or {}
    lines.append(f"- **Place bar:** {rules.get('place_bar')}")
    lines.append(f"- **p_model:** {rules.get('p_model')}")
    lines.append(f"- **Scan:** {rules.get('scan')}")
    lines.append(f"- **Volume:** {rules.get('volume')}")
    lines.append("- **Forbidden:** " + "; ".join(rules.get("forbidden") or []))
    lines.append("")
    lines.append("## Soft dig family order")
    lines.append("")
    lines.append(" → ".join((rules.get("soft_dig_order") or [])[:16]) + " → …")
    lines.append("")
    lines.append("## Assigned events (FULL mid-band inventory)")
    lines.append("")
    for eb in pack.get("events") or []:
        live = "LIVE" if eb.get("is_live") else "PM"
        lines.append(
            f"### [{live}] {eb.get('sport')} — {eb.get('event')}"
        )
        lines.append(
            f"- kickoff `{eb.get('kickoff')}` · markets={eb.get('n_markets')} · "
            f"**n_mid_band={eb.get('n_mid_band')}** · **scan_quota={eb.get('scan_quota')}**"
        )
        lines.append(f"- family mid counts: `{eb.get('family_counts_mid')}`")
        lines.append(f"- **{eb.get('scan_rule')}**")
        lines.append("")
        lines.append("| dig# | family | selection (exact) | odds | p0=1/odds |")
        lines.append("|------|--------|-------------------|------|-----------|")
        for i, row in enumerate(eb.get("mid_band_lines") or [], 1):
            lines.append(
                f"| {i} | {row.get('family')} | "
                f"`{row.get('selection')}` | **{row.get('odds')}** | {row.get('p0')} |"
            )
        if not eb.get("mid_band_lines"):
            lines.append("| — | — | _(no mid-band lines)_ | — | — |")
        lines.append("")
        lines.append(
            "After dig: emit reject row + for PLACE set Notes with "
            "`p0=…; p_model=…; EV=…; Tier_winner=…; cycle_pressure=…; "
            "structure=…; cat=…; n_mid_scanned=…; sources=…`"
        )
        lines.append("")
    lines.append("## Output checklist")
    lines.append("")
    lines.append("- [ ] One reject/place row per assigned event")
    lines.append("- [ ] n_mid_scanned ≥ scan_quota when n_mid_band > 0")
    lines.append("- [ ] Soft dig tried specialty before hot TOTALS/HUB when present")
    lines.append("- [ ] Every PLACE has T1/T2 For + Against + Tier_winner + match-path sources")
    lines.append("- [ ] Multiple placeables OK when honest +EV")
    lines.append("")
    return "\n".join(lines)


def dry_run_summary(pack_root: dict[str, Any]) -> dict[str, Any]:
    """Summary stats for dry-run validation of packs (no research claims)."""
    packs = pack_root.get("packs") or []
    n_events = 0
    n_mid = 0
    n_zero_mid = 0
    n_quota_ge_8 = 0
    family_union: Counter[str] = Counter()
    per_seat: list[dict[str, Any]] = []
    for p in packs:
        n_ev = int(p.get("n_events") or 0)
        n_m = int(p.get("n_mid_band_slice") or 0)
        n_events += n_ev
        n_mid += n_m
        zero = 0
        q8 = 0
        for eb in p.get("events") or []:
            nm = int(eb.get("n_mid_band") or 0)
            if nm == 0:
                zero += 1
            if int(eb.get("scan_quota") or 0) >= 4:
                q8 += 1
            for fam, c in (eb.get("family_counts_mid") or {}).items():
                family_union[str(fam)] += int(c)
        n_zero_mid += zero
        n_quota_ge_8 += q8
        per_seat.append(
            {
                "seat_id": p.get("seat_id"),
                "role": p.get("role"),
                "n_events": n_ev,
                "n_mid_band_slice": n_m,
                "n_events_zero_mid": zero,
                "n_events_scan_quota_ge_8": q8,
                "sports": p.get("sports"),
            }
        )
    # Process-miss style check: rich board with lots of mid lines should not claim empty naturally
    rich = bool(pack_root.get("rich_board"))
    mid_total = int(pack_root.get("n_mid_band_outcomes") or n_mid)
    return {
        "ok": True,
        "collection_path": pack_root.get("collection_path"),
        "n_events": pack_root.get("n_events"),
        "n_research_seats": pack_root.get("n_research_seats"),
        "n_mid_band_outcomes": mid_total,
        "n_mid_band_packed": pack_root.get("n_mid_band_packed"),
        "rich_board": rich,
        "has_football": pack_root.get("has_football"),
        "has_specialty": pack_root.get("has_specialty"),
        "family_counts_top": dict(Counter(family_union).most_common(15)),
        "per_seat": per_seat,
        "volume_process_note": (
            f"Board has {mid_total} mid-band lines across {pack_root.get('n_events')} events. "
            "Empty slip after full seat dig is process miss only if every event has "
            "reject rows + n_mid_scanned ≥ scan_quota with no honest EV>0. "
            "Under-scan (skipping inventory) = process miss — not 'no edge'."
        ),
        "gates_enabled": {
            "seat_pack_v1": True,
            "scan_quota": True,
            "p0_on_every_line": True,
            "soft_dig_order": True,
            "evidence_notes_for_mutator": "portfolio-check --strict-evidence",
        },
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Pack research seats with full mid-band inventory")
    p.add_argument("--collection", required=True, help="collection_*.json path")
    p.add_argument("--n-seats", type=int, default=None, help="Override dynamic N")
    p.add_argument(
        "--out-dir",
        default=None,
        help="Output directory (default outbox/seat_packs_YYYYMMDD_HHMM)",
    )
    p.add_argument(
        "--dry-run-summary",
        action="store_true",
        help="Print JSON summary only (still writes packs if --out-dir set)",
    )
    p.add_argument(
        "--hot-families",
        default="",
        help="Comma-separated hot family hints for seat prompts",
    )
    p.add_argument(
        "--band",
        choices=["urgent", "later", "U", "L"],
        default=None,
        help="Pack only urgent or later events (Wave U / Wave L)",
    )
    p.add_argument("--now", default=None, help="Urgency clock ISO (default: ledger clock / collection audit now)")
    p.add_argument("--window-from", dest="window_from", default=None)
    p.add_argument("--window-to", dest="window_to", default=None)
    p.add_argument("--day", dest="day", default=None)
    p.add_argument(
        "--ledger",
        dest="ledger",
        default=None,
        help="Coverage ledger — use INIT urgency + clock (no wall-clock reclassify)",
    )
    p.add_argument(
        "--rates",
        dest="rates",
        default=None,
        help="Rates cards JSON (default outbox/rates_<stamp>.json)",
    )
    p.add_argument(
        "--machine-board",
        dest="machine_board",
        default=None,
        help="machine_board JSON (default outbox/machine_board_<stamp>.json)",
    )
    args = p.parse_args(argv)

    hot = [x.strip() for x in (args.hot_families or "").split(",") if x.strip()] or None
    root = build_seat_packs(
        args.collection,
        n_seats=args.n_seats,
        hot_families=hot,
        band=args.band,
        now=args.now,
        window_from=args.window_from,
        window_to=args.window_to,
        day=args.day,
        ledger_path=args.ledger,
        rates_path=args.rates,
        machine_board_path=args.machine_board,
    )

    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    out_dir = args.out_dir or f"outbox/seat_packs_{stamp}"
    paths = write_seat_pack_files(root, out_dir)
    summary = dry_run_summary(root)
    summary["out_dir"] = str(Path(out_dir).resolve())
    summary["paths"] = paths

    print(json.dumps(summary, indent=2, ensure_ascii=False, default=str))
    if args.dry_run_summary:
        return 0
    # also print short human banner
    print(
        f"\nok=true n_events={root.get('n_events')} N={root.get('n_research_seats')} "
        f"n_mid={root.get('n_mid_band_outcomes')} out={out_dir}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
