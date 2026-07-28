"""``research board`` / ``research ready`` — D14 soft stubs (not engine shortlist).

Board: verify odds path exists, optional structured rebuild, stamp mtime sticky.
Ready: soft gate on odds presence + remaining risk vs min stake.
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge import state
from nt_bridge.ledger import ROOT

# D14 sticky stamp written after successful board (UI also stamps client-side).
BOARD_STICKY_PATH = state.STATE / "board_sticky.json"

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


def run_board(odds: str | None = None, write_scaffolds: bool = False) -> int:
    """Soft board: odds exists → BOARD_OK + sticky stamp. Exit 0 on success."""
    path = resolve_odds_path(odds)
    if path is None or not path.is_file():
        print(f"BOARD_FAIL odds not found: {odds or '(none)'}")
        print(
            "Provide --odds path under inbox/odds/ or drop current_odds_*.txt "
            "into nt-betting-tracker/inbox/odds/.",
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

    print(f"BOARD_OK path={display}")
    print("bridge: classic_skills_bridge (soft stub — not engine shortlist)")
    print(f"odds_mtime_ms: {mtime_ms}")
    print(f"sticky: {BOARD_STICKY_PATH.relative_to(ROOT).as_posix()}")
    print(f"structured: {odds_note}")
    print(f"scaffolds: {scaffold_note}")
    print(
        "Next: run Grok skills (nt-betting-workflow Stage 1-2) for picks; "
        "then research ready / recommend guidance."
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
    if odds_ok and risk_ok:
        print("READY")
        print(f"odds: {display}")
        print(f"remaining_risk_nok: {remaining:.2f}")
        print(f"min_stake_nok: {min_stake:.2f}")
        print("bridge: classic_skills_bridge soft gate (skills remain pick brain)")
        return 0

    print("NOT_READY")
    print(f"odds: {display}")
    print(f"remaining_risk_nok: {remaining:.2f}")
    print(f"min_stake_nok: {min_stake:.2f}")
    for r in reasons:
        print(f"reason: {r}")
    print(
        "Remediation: ensure odds dump exists; free daily risk room "
        "(settle open tickets) or wait for new day cap; picks still via Grok skills."
    )
    # Structurally usable for sticky flow when odds exist (even if risk-blocked).
    return 0 if odds_ok else 1
