"""Optional Stage 1c trap artifact: p0 / λ EV + H2H diagnostics.

CPU-only. Hard abort 5s. ev_machine is never seat p_model.
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge.board_coverage import (
    _is_football,
    event_key,
    extract_mid_band_markets,
    load_collection_payload,
)
from nt_bridge.h2h_audit import (
    _count_side_wins,
    _form_str,
    _side_score,
    blocking_for_selection,
    selection_is,
)
from nt_bridge.line_score import (
    _markets_from_matrix,
    _score_matrix,
    lambda_usable,
    p0_from_odds,
    score_selection,
)
from nt_bridge.market_family import GOALS_FAMILIES
from nt_bridge.seat_pack import enrich_mid_lines

SCHEMA = "machine_board_v1"
HARD_ABORT_S = 5.0
TRAP_MASS_FRAC = 0.25
_DISPLAY_KEYS = (
    "p_model_machine",
    "ev_machine",
    "trap_h2h_ev",
    "naive_h2h_p",
    "naive_h2h_ev",
    "h2h_n_raw",
    "h2h_n_deduped",
    "three_set_rate",
    "three_set_n",
)


class MachineBoardAbort(Exception):
    """Wall-clock abort — caller must not write a partial file."""


def collection_stamp(path: str | Path) -> str:
    stem = Path(path).stem
    if stem.startswith("collection_"):
        return stem.replace("collection_", "", 1)
    return stem or "latest"


def default_artifact_path(kind: str, stamp: str) -> Path:
    return Path("outbox") / f"{kind}_{stamp or 'latest'}.json"


def _now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _as_int(raw: Any) -> int | None:
    try:
        if raw is None or raw == "":
            return None
        return int(raw)
    except (TypeError, ValueError):
        return None


def _check_deadline(started_at: float, abort_s: float) -> None:
    if time.monotonic() - started_at >= abort_s:
        raise MachineBoardAbort("deadline")


def _card_markets(
    card: dict[str, Any], cache: dict[tuple[float, float], dict[str, float]]
) -> dict[str, float] | None:
    if not lambda_usable(card.get("lambda_home"), card.get("lambda_away")):
        return None
    lh = float(card["lambda_home"])
    la = float(card["lambda_away"])
    key = (round(lh, 6), round(la, 6))
    if key not in cache:
        cache[key] = _markets_from_matrix(_score_matrix(lh, la))
    return cache[key]


def _leader_wins(card: dict[str, Any]) -> int | None:
    mp = card.get("ml_pair") if isinstance(card.get("ml_pair"), dict) else {}
    leader = mp.get("h2h_leader")
    if not leader:
        return None
    home = str(card.get("home") or "")
    away = str(card.get("away") or "")
    h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
    matches = [m for m in (h2h.get("matches") or []) if isinstance(m, dict)]
    if not matches:
        wins = _as_int(h2h.get("wins"))
        if wins is None:
            return None
        if _side_score(str(leader), home) >= _side_score(str(leader), away):
            return wins
        n = _as_int(h2h.get("n_deduped") or h2h.get("played")) or 0
        return max(0, n - wins)
    hw, aw = _count_side_wins(matches, home, away)
    if _side_score(str(leader), home) >= _side_score(str(leader), away):
        return hw
    return aw


def _naive_h2h(
    *,
    family: str,
    pl: dict[str, Any],
    card: dict[str, Any],
    odds: float,
) -> tuple[float | None, float | None]:
    if family != "ML":
        return None, None
    mp = card.get("ml_pair") if isinstance(card.get("ml_pair"), dict) else {}
    if not selection_is(pl, mp.get("h2h_dog")):
        return None, None
    n_raw = _as_int(card.get("h2h_n_raw"))
    if n_raw is None:
        h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
        n_raw = _as_int(h2h.get("n_raw"))
    if n_raw is None or n_raw < 1:
        return None, None
    n_ded = _as_int(card.get("h2h_n_deduped"))
    if n_ded is None:
        h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
        n_ded = _as_int(h2h.get("n_deduped"))
    wins = _leader_wins(card)
    if wins is None:
        return None, None
    # Dirty listing: a unique sweep looked like n_raw/n_raw to the seat.
    if n_ded and wins >= n_ded:
        naive_p = 1.0
    else:
        naive_p = wins / float(n_raw)
    naive_ev = round(naive_p * float(odds) - 1.0, 6)
    return naive_p, naive_ev


def score_mid_line(
    row: dict[str, Any],
    *,
    event: dict[str, Any],
    card: dict[str, Any] | None,
    markets: dict[str, float] | None,
) -> dict[str, Any]:
    odds = float(row.get("odds") or 0)
    p0 = p0_from_odds(odds)
    fam = str(row.get("family") or "")
    sel = str(row.get("selection") or "")
    sport = str((event or {}).get("sport") or (card or {}).get("sport") or "")
    out: dict[str, Any] = {
        "event_key": event.get("event_key") or event_key(event),
        "match": str(
            event.get("event")
            or event.get("name")
            or (card or {}).get("match")
            or ""
        ),
        "sport": sport,
        "family": fam,
        "selection": sel,
        "odds": odds,
        "p0": p0,
        "p_model_machine": p0,
        "ev_machine": 0.0,
        "h2h_n_raw": None,
        "h2h_n_deduped": None,
        "h2h_leader": None,
        "market_favorite": None,
        "naive_h2h_p": None,
        "naive_h2h_ev": None,
        "trap_h2h_ev": False,
        "flags": [],
        "blocking_flags": [],
        "form_home": None,
        "form_away": None,
    }
    if p0 is None:
        out["p_model_machine"] = None
        out["ev_machine"] = None
        return out

    fb = _is_football(sport)
    usable_l = bool(card and lambda_usable(card.get("lambda_home"), card.get("lambda_away")))
    if fb and fam in GOALS_FAMILIES and usable_l:
        scored = score_selection(sel, odds, card, cat=fam, markets=markets)
        if scored.get("p_model") is not None:
            out["p_model_machine"] = scored["p_model"]
            out["ev_machine"] = scored["EV"]
        else:
            out["p_model_machine"] = p0
            out["ev_machine"] = 0.0
    else:
        out["p_model_machine"] = p0
        out["ev_machine"] = 0.0

    if fam in {"ExactSets", "GAMES"} and card:
        if card.get("three_set_rate") is not None:
            out["three_set_rate"] = card.get("three_set_rate")
        if card.get("three_set_n") is not None:
            out["three_set_n"] = card.get("three_set_n")

    if not card:
        return out

    out["h2h_n_raw"] = card.get("h2h_n_raw")
    out["h2h_n_deduped"] = card.get("h2h_n_deduped")
    mp = card.get("ml_pair") if isinstance(card.get("ml_pair"), dict) else {}
    out["h2h_leader"] = mp.get("h2h_leader")
    out["market_favorite"] = mp.get("favorite")
    out["form_home"] = _form_str(card.get("form_home")) or None
    out["form_away"] = _form_str(card.get("form_away")) or None
    flags = list(card.get("audit_flags") or [])
    out["flags"] = flags
    pl = {
        "sport": sport,
        "selection": sel,
        "home": card.get("home") or event.get("home"),
        "away": card.get("away") or event.get("away"),
        "ml_pair": mp,
        "blocking_by_side": card.get("blocking_by_side"),
    }
    blocking = blocking_for_selection(pl, card)
    out["blocking_flags"] = blocking
    naive_p, naive_ev = _naive_h2h(family=fam, pl=pl, card=card, odds=odds)
    out["naive_h2h_p"] = naive_p
    out["naive_h2h_ev"] = naive_ev
    out["trap_h2h_ev"] = bool(
        naive_ev is not None
        and naive_ev > 0.08
        and "favorite_vs_h2h_dog" in blocking
    )
    return out


def build_machine_board(
    events: list[dict[str, Any]],
    cards_by_key: dict[str, dict[str, Any]],
    *,
    stamp: str,
    collection_path: str = "",
    rates_path: str = "",
    started_at: float | None = None,
    abort_s: float | None = None,
) -> dict[str, Any]:
    t0 = time.monotonic() if started_at is None else started_at
    limit = HARD_ABORT_S if abort_s is None else float(abort_s)
    _check_deadline(t0, limit)
    matrix_cache: dict[tuple[float, float], dict[str, float]] = {}
    lines: list[dict[str, Any]] = []
    n_events = 0
    for ev in events or []:
        _check_deadline(t0, limit)
        n_events += 1
        row_ev = dict(ev)
        if not row_ev.get("event_key"):
            row_ev["event_key"] = event_key(row_ev)
        key = str(row_ev["event_key"])
        card = cards_by_key.get(key)
        markets = _card_markets(card, matrix_cache) if card else None
        mid = enrich_mid_lines(
            extract_mid_band_markets(row_ev), event=row_ev, card=card
        )
        for row in mid:
            _check_deadline(t0, limit)
            lines.append(
                score_mid_line(row, event=row_ev, card=card, markets=markets)
            )
    n_trap = sum(1 for ln in lines if ln.get("trap_h2h_ev"))
    return {
        "schema": SCHEMA,
        "stamp": stamp,
        "collection_path": collection_path,
        "rates_path": rates_path,
        "generated_at": _now_utc(),
        "elapsed_ms": int(round((time.monotonic() - t0) * 1000)),
        "n_events": n_events,
        "n_lines": len(lines),
        "n_trap_h2h_ev": n_trap,
        "lines": lines,
    }


def _n_tennis_ml(lines: list[dict[str, Any]]) -> int:
    n = 0
    for ln in lines:
        sport = str(ln.get("sport") or "").lower()
        if "tennis" in sport and str(ln.get("family") or "") == "ML":
            n += 1
    return n


def quarantine_reason(
    payload: Any, expected_stamp: str | None = None
) -> str | None:
    if not isinstance(payload, dict):
        return "unreadable"
    if payload.get("schema") not in (None, SCHEMA):
        # Unknown schema is still usable if stamp/lines check out.
        pass
    stamp = str(payload.get("stamp") or "")
    if expected_stamp is not None and stamp != str(expected_stamp):
        return "stamp_mismatch"
    n_lines = payload.get("n_lines")
    lines = payload.get("lines") if isinstance(payload.get("lines"), list) else []
    if n_lines is None:
        n_lines = len(lines)
    try:
        n_lines_i = int(n_lines)
    except (TypeError, ValueError):
        return "unreadable"
    if n_lines_i == 0:
        return "n_lines"
    n_trap = payload.get("n_trap_h2h_ev")
    if n_trap is None:
        n_trap = sum(1 for ln in lines if isinstance(ln, dict) and ln.get("trap_h2h_ev"))
    try:
        n_trap_i = int(n_trap)
    except (TypeError, ValueError):
        n_trap_i = 0
    n_tml = _n_tennis_ml([ln for ln in lines if isinstance(ln, dict)])
    if n_tml > 0 and n_trap_i > TRAP_MASS_FRAC * n_tml:
        return "trap_mass"
    return None


def load_machine_board(path: str | Path) -> dict[str, Any] | None:
    p = Path(path)
    if not p.is_file():
        return None
    try:
        payload = json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError, UnicodeError):
        return None
    if not isinstance(payload, dict):
        return None
    return payload


def load_machine_board_for_join(
    path: str | Path | None, expected_stamp: str | None
) -> dict[str, Any] | None:
    """None if missing or quarantined. Caller uses card blocking_by_side only."""
    if not path:
        return None
    payload = load_machine_board(path)
    if payload is None:
        return None
    if quarantine_reason(payload, expected_stamp) is not None:
        return None
    return payload


def index_machine_board(
    payload: dict[str, Any] | None,
) -> dict[tuple[Any, ...], dict[str, Any]]:
    """Primary (event_key, selection); weak (event_key, family, odds)."""
    out: dict[tuple[Any, ...], dict[str, Any]] = {}
    if not payload:
        return out
    for ln in payload.get("lines") or []:
        if not isinstance(ln, dict):
            continue
        ek = ln.get("event_key")
        sel = ln.get("selection")
        if ek and sel:
            out[(str(ek), str(sel))] = ln
        fam = ln.get("family")
        odds = ln.get("odds")
        if ek and fam is not None and odds is not None:
            weak = (str(ek), str(fam), float(odds))
            out.setdefault(weak, ln)
    return out


def join_machine_line(
    row: dict[str, Any], rec: dict[str, Any] | None
) -> dict[str, Any]:
    """Copy display-only 1c columns. Never override card blocking_flags."""
    if not rec:
        return row
    blocking = row.get("blocking_flags")
    for k in _DISPLAY_KEYS:
        if rec.get(k) is not None:
            row[k] = rec[k]
        elif k in rec and k in {"trap_h2h_ev", "ev_machine"}:
            row[k] = rec[k]
    if blocking is not None:
        row["blocking_flags"] = blocking
    return row


def lookup_machine_line(
    index: dict[tuple[Any, ...], dict[str, Any]],
    *,
    event_key_s: str,
    selection: str,
    family: str | None = None,
    odds: float | None = None,
) -> dict[str, Any] | None:
    rec = index.get((event_key_s, selection))
    if rec is not None:
        return rec
    if family is not None and odds is not None:
        return index.get((event_key_s, str(family), float(odds)))
    return None


def write_machine_board(payload: dict[str, Any], path: str | Path) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    tmp.replace(p)
    return p


def _load_cards(rates_path: str | Path | None) -> dict[str, dict[str, Any]]:
    if not rates_path:
        return {}
    p = Path(rates_path)
    if not p.is_file():
        return {}
    try:
        from nt_bridge.rates_prefetch import cards_by_event_key, load_rates_file

        return cards_by_event_key(load_rates_file(p))
    except (OSError, json.JSONDecodeError, TypeError):
        return {}


def build_from_paths(
    collection: str | Path,
    *,
    rates: str | Path | None = None,
    coverage: str | Path | None = None,
    stamp: str | None = None,
    started_at: float | None = None,
    abort_s: float | None = None,
) -> dict[str, Any]:
    t0 = time.monotonic() if started_at is None else started_at
    limit = HARD_ABORT_S if abort_s is None else float(abort_s)
    _check_deadline(t0, limit)
    events, _meta = load_collection_payload(collection)
    rid = stamp or collection_stamp(collection)
    cards = _load_cards(rates)
    # Coverage is recorded only; mid-band comes from the collection (seat strings).
    _ = coverage
    return build_machine_board(
        events,
        cards,
        stamp=rid,
        collection_path=str(Path(collection).resolve()),
        rates_path=str(Path(rates).resolve()) if rates else "",
        started_at=t0,
        abort_s=limit,
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Stage 1c optional machine_board (p0/λ EV + H2H trap table)"
    )
    p.add_argument("--collection", required=True, help="collection_*.json path")
    p.add_argument("--rates", default="", help="outbox/rates_<stamp>.json")
    p.add_argument("--coverage", default="", help="outbox/board_coverage_<stamp>.json")
    p.add_argument("--out", default="", help="outbox/machine_board_<stamp>.json")
    args = p.parse_args(argv)

    t0 = time.monotonic()
    stamp = collection_stamp(args.collection)
    rates = args.rates or str(default_artifact_path("rates", stamp))
    coverage = args.coverage or str(default_artifact_path("board_coverage", stamp))
    out = Path(args.out) if args.out else default_artifact_path("machine_board", stamp)
    tmp: Path | None = None
    try:
        if not Path(args.collection).is_file():
            raise MachineBoardAbort("collection_missing")
        payload = build_from_paths(
            args.collection,
            rates=rates,
            coverage=coverage,
            stamp=stamp,
            started_at=t0,
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_name(out.name + ".tmp")
        tmp.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2, default=str) + "\n",
            encoding="utf-8",
        )
        tmp.replace(out)
        print(
            json.dumps(
                {
                    "ok": True,
                    "machine_board": "ok",
                    "path": str(out),
                    "stamp": payload.get("stamp"),
                    "elapsed_ms": payload.get("elapsed_ms"),
                    "n_events": payload.get("n_events"),
                    "n_lines": payload.get("n_lines"),
                    "n_trap_h2h_ev": payload.get("n_trap_h2h_ev"),
                },
                ensure_ascii=False,
            )
        )
        return 0
    except Exception:
        if tmp is not None and tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass
        print("machine_board=aborted")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
