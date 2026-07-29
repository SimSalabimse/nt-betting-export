"""``research board`` / ``research ready`` — D14 soft stubs (not engine shortlist).

Board: verify odds path exists, optional structured rebuild, stamp mtime sticky;
  print structured odds path + event count when present (desk-run/collect parity).
Ready: soft gate on odds presence + remaining risk vs min stake; open ticket
  sources= / NO_WEB inventory from classic notes.
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge import ledger, state
from nt_bridge.ledger import ROOT

# D14 sticky stamp written after successful board (UI also stamps client-side).
BOARD_STICKY_PATH = state.STATE / "board_sticky.json"
STRUCTURED_ODDS_PATHS = (
    ROOT / "data" / "odds" / "latest.json",
    ROOT / "artifacts" / "odds_structured.json",
)
PLACE_THESE = ROOT / "outbox" / "PLACE_THESE.md"

# Min stake fallback when risk/phase JSON missing
_DEFAULT_MIN_STAKE = 10.0


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def resolve_odds_path(odds_arg: str | None) -> Path | None:
    """Resolve ``--odds`` under export root; fallback to newest current_odds_*.txt.

    Search order when arg missing or not found:
      1. Explicit path (cwd-relative or under ROOT / nt-betting-tracker)
      2. Newest ``current_odds_*.txt`` in resolve_odds_dir()
    """
    candidates: list[Path] = []
    if odds_arg:
        raw = Path(odds_arg)
        if raw.is_absolute():
            candidates.append(raw)
        else:
            candidates.extend(
                [
                    Path.cwd() / raw,
                    ROOT / raw,
                    ROOT / "nt-betting-tracker" / raw,
                    # Lumina often passes inbox/... even when files live under tracker
                    ROOT / "nt-betting-tracker" / Path(*raw.parts),
                ]
            )
            # If arg is just a filename, try odds dirs
            if len(raw.parts) == 1:
                for d in state.inbox_odds_candidates():
                    candidates.append(d / raw.name)

    for p in candidates:
        try:
            if p.is_file():
                return p.resolve()
        except OSError:
            continue

    # Fallback: newest current_odds_*.txt (not props) under resolved odds dir
    odds_dir = state.resolve_odds_dir()
    if odds_dir.is_dir():
        files = [
            f
            for f in odds_dir.glob("current_odds*.txt")
            if f.is_file() and "_props" not in f.name
        ]
        if not files:
            files = [f for f in odds_dir.glob("current_odds*.txt") if f.is_file()]
        if files:
            return max(files, key=lambda f: f.stat().st_mtime).resolve()
    return None


def _rel_display(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(path)


def _odds_mtime_ms(path: Path) -> int | None:
    try:
        return int(path.stat().st_mtime * 1000)
    except OSError:
        return None


def write_board_sticky(odds_path: Path) -> dict[str, Any]:
    """Write D14 mtime stamp file under data/state/board_sticky.json."""
    at_ms = int(time.time() * 1000)
    mtime_ms = _odds_mtime_ms(odds_path)
    payload: dict[str, Any] = {
        "source": "board",
        "oddsPath": _rel_display(odds_path),
        "oddsMtimeMs": mtime_ms,
        "at": at_ms,
        "bridge": "classic_skills_bridge",
        "updated_at": _utc_now_iso(),
    }
    BOARD_STICKY_PATH.parent.mkdir(parents=True, exist_ok=True)
    BOARD_STICKY_PATH.write_text(
        json.dumps(payload, indent=2) + "\n",
        encoding="utf-8",
    )
    return payload


def _touch_coverage_health() -> None:
    """Minimal --write-scaffolds side effect: refresh coverage_health.updated_at."""
    path = state.STATE / "coverage_health.json"
    data = state.load_json(path, {}) or {}
    if not isinstance(data, dict):
        data = {}
    data.setdefault("schema_version", 1)
    data.setdefault("source", "classic_bridge")
    data["updated_at"] = _utc_now_iso()
    data.setdefault("level", "ok")
    data.setdefault(
        "reasons",
        ["classic skills mode — board soft stub (no engine shortlist)"],
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def _count_structured_events(data: Any) -> int | None:
    """Return event count from structured odds JSON (list or {events: [...]})."""
    if isinstance(data, list):
        return len(data)
    if isinstance(data, dict):
        ev = data.get("events")
        if isinstance(ev, list):
            return len(ev)
        # meta-style snapshot
        for key in ("n_events", "n_events_board", "event_count"):
            if key in data:
                try:
                    return int(data[key])
                except (TypeError, ValueError):
                    pass
    return None


def structured_odds_summary() -> tuple[Path | None, int | None]:
    """First existing structured odds file + event count (if parseable)."""
    for p in STRUCTURED_ODDS_PATHS:
        if not p.is_file():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return p, None
        return p, _count_structured_events(data)
    return None, None


def _open_notes_inventory() -> dict[str, int]:
    """Count open classic tickets by sources= / NO_WEB= / neither in Notes."""
    open_n = 0
    with_sources = 0
    with_no_web = 0
    neither = 0
    sources_re = re.compile(r"sources\s*=", re.I)
    no_web_re = re.compile(r"NO_WEB\s*=", re.I)
    for row in ledger.read_classic_rows():
        res = (row.get("Result") or "").strip().lower().replace(" ", "").replace("_", "")
        if res not in ledger.OPEN_RESULTS:
            continue
        open_n += 1
        notes = row.get("Notes") or row.get("notes") or ""
        has_src = bool(sources_re.search(notes))
        has_nw = bool(no_web_re.search(notes))
        if has_src:
            with_sources += 1
        elif has_nw:
            with_no_web += 1
        else:
            neither += 1
    return {
        "open_n": open_n,
        "with_sources": with_sources,
        "with_no_web": with_no_web,
        "neither": neither,
    }


def run_board(odds: str | None = None, write_scaffolds: bool = False) -> int:
    """Soft board: odds exists → BOARD_OK + sticky stamp. Exit 0 on success."""
    path = resolve_odds_path(odds)
    if path is None or not path.is_file():
        print(f"BOARD_FAIL odds not found: {odds or '(none)'}")
        print(
            "Remediation: run desk-run (Stage 1 collect) or:\n"
            "  python run_nt.py collect --from HH:MM --to HH:MM --live yes|no\n"
            "Or provide --odds path under inbox/odds/ "
            "(nt-betting-tracker/inbox/odds/current_odds_*.txt).",
            file=sys.stderr,
        )
        return 1

    # Optional structured rebuild when raw is newer (same K12 helper as refresh)
    odds_note = "structured up to date or skipped"
    if state.odds_needs_rebuild():
        try:
            state.run_odds_structured(quiet=True)
            odds_note = "structured rebuilt"
        except Exception as exc:  # noqa: BLE001 — soft
            odds_note = f"structured rebuild failed: {exc}"

    if write_scaffolds:
        try:
            _touch_coverage_health()
            scaffold_note = "coverage_health touched"
        except Exception as exc:  # noqa: BLE001
            scaffold_note = f"coverage_health touch failed: {exc}"
    else:
        scaffold_note = "scaffolds skipped (bridge soft stub)"

    sticky = write_board_sticky(path)
    display = sticky["oddsPath"]
    mtime_ms = sticky.get("oddsMtimeMs")

    struct_path, n_events = structured_odds_summary()

    print(f"BOARD_OK path={display}")
    print("bridge: classic_skills_bridge (soft stub — not engine shortlist)")
    print(f"odds_mtime_ms: {mtime_ms}")
    print(f"sticky: {BOARD_STICKY_PATH.relative_to(ROOT).as_posix()}")
    print(f"structured: {odds_note}")
    if struct_path is not None:
        rel = _rel_display(struct_path)
        if n_events is not None:
            print(f"structured_odds: path={rel} n_events={n_events}")
        else:
            print(f"structured_odds: path={rel} n_events=? (unparsed)")
    else:
        print(
            "structured_odds: missing — run collect / desk-run or "
            "python run_nt.py refresh (when raw odds present)"
        )
    print(f"scaffolds: {scaffold_note}")
    if PLACE_THESE.is_file():
        print(f"PLACE_THESE: {PLACE_THESE.relative_to(ROOT).as_posix()} (skills sheet)")
    else:
        print("PLACE_THESE: (none yet — skills Stage 2 / desk-run writes outbox/PLACE_THESE.md)")
    print(
        "Next: Grok skills /desk-run Stage 1-2 for picks (sole recommend brain); "
        "then research ready / recommend guidance. Ops never invents Pending rows."
    )
    return 0


def _min_stake_and_remaining() -> tuple[float, float]:
    rk = state.risk()
    ph = state.phase()
    try:
        remaining = float(rk.get("remaining_risk_nok", 0) or 0)
    except (TypeError, ValueError):
        remaining = 0.0
    min_stake = _DEFAULT_MIN_STAKE
    for src, key in (
        (rk, "min_stake_nok"),
        (ph, "stake_min"),
        (rk, "unit_size_nok"),
    ):
        try:
            v = float(src.get(key))  # type: ignore[arg-type]
            if v > 0:
                min_stake = v
                break
        except (TypeError, ValueError, AttributeError):
            continue
    return min_stake, remaining


def run_ready(odds: str | None = None) -> int:
    """Soft ready gate: odds + risk room. Exit 0 when odds exist (sticky-usable)."""
    path = resolve_odds_path(odds)
    reasons: list[str] = []
    odds_ok = path is not None and path.is_file()
    if not odds_ok:
        reasons.append(f"odds missing: {odds or '(none)'}")

    min_stake, remaining = _min_stake_and_remaining()
    risk_ok = remaining + 1e-9 >= min_stake
    if not risk_ok:
        reasons.append(
            f"remaining_risk {remaining:.2f} NOK < min_stake {min_stake:.2f} NOK"
        )

    display = _rel_display(path) if path and odds_ok else (odds or "?")
    inv = _open_notes_inventory()
    struct_path, n_events = structured_odds_summary()

    if odds_ok and risk_ok:
        print("READY")
    else:
        print("NOT_READY")

    print(f"odds: {display}")
    print(f"remaining_risk_nok: {remaining:.2f}")
    print(f"min_stake_nok: {min_stake:.2f}")
    print(
        f"open_pending: {inv['open_n']} "
        f"(sources={inv['with_sources']} NO_WEB={inv['with_no_web']} "
        f"neither={inv['neither']})"
    )
    if struct_path is not None and n_events is not None:
        print(f"structured_odds: {_rel_display(struct_path)} n_events={n_events}")
    elif struct_path is not None:
        print(f"structured_odds: {_rel_display(struct_path)} n_events=?")
    else:
        print("structured_odds: missing (run collect / desk-run)")
    if PLACE_THESE.is_file():
        print(f"PLACE_THESE: {PLACE_THESE.relative_to(ROOT).as_posix()}")
    else:
        print("PLACE_THESE: (none — skills write outbox/PLACE_THESE.md)")
    print("bridge: classic_skills_bridge soft gate (skills remain pick brain)")

    if not (odds_ok and risk_ok):
        for r in reasons:
            print(f"reason: {r}")
        print(
            "Remediation: run desk-run collect (or collect CLI) for odds; "
            "free daily risk room (settle open tickets) or wait for new day cap; "
            "picks still via Grok skills /desk-run — never Ops Recommend."
        )
    # Structurally usable for sticky flow when odds exist (even if risk-blocked).
    return 0 if odds_ok else 1
