"""Read data/state JSON and invoke bridge rebuild (sync_to_luminant)."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE = DATA / "state"


def inbox_odds_candidates() -> list[Path]:
    """Same candidate order as scripts/inbox_odds_to_structured.py.

    Derived from current ``ROOT`` so tests can monkeypatch ``ROOT``/``DATA``.
    """
    return [
        ROOT / "nt-betting-tracker" / "inbox" / "odds",
        ROOT / "inbox" / "odds",
        ROOT / "inbox",  # legacy fallback
    ]


# Back-compat for importers; prefer ``inbox_odds_candidates()`` when ROOT may change.
INBOX_ODDS_CANDIDATES = inbox_odds_candidates()


def load_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return default


def bankroll() -> dict[str, Any]:
    return load_json(STATE / "bankroll.json", {}) or {}


def phase() -> dict[str, Any]:
    return load_json(STATE / "phase.json", {}) or {}


def risk() -> dict[str, Any]:
    return load_json(STATE / "risk.json", {}) or {}


def learning() -> dict[str, Any]:
    return load_json(STATE / "learning.json", {}) or {}


def learning_proposals() -> dict[str, Any]:
    return load_json(STATE / "learning_proposals.json", {}) or {}


def status_md() -> str:
    p = STATE / "status.md"
    if not p.exists():
        return ""
    return p.read_text(encoding="utf-8")


def status_md_blurb(max_lines: int = 1) -> str:
    """First non-empty content line(s) from status.md (skip headings/blank)."""
    text = status_md()
    if not text:
        return ""
    lines: list[str] = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        # strip leading markdown bullets / bold markers
        if s.startswith("- "):
            s = s[2:].strip()
        s = s.replace("**", "").strip()
        if not s:
            continue
        lines.append(s)
        if len(lines) >= max_lines:
            break
    return " | ".join(lines) if lines else ""

def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    # Register so relative imports / re-import behave if needed
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


@contextlib.contextmanager
def _quiet_stdout() -> Iterator[None]:
    """Suppress stdout from sync/odds scripts so CLI JSON stays pure."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield


def run_sync(*, quiet: bool = True) -> dict[str, Any]:
    """Call ``scripts/sync_to_luminant.sync()`` and return figures dict.

    When ``quiet`` is True (default), progress prints go to stderr only
    via a one-line summary after the call — raw sync lines never hit stdout.
    """
    path = ROOT / "scripts" / "sync_to_luminant.py"
    if not path.exists():
        raise FileNotFoundError(f"missing sync script: {path}")
    mod = _load_module("sync_to_luminant", path)
    if quiet:
        with _quiet_stdout():
            figs = mod.sync()
        # Operator breadcrumb on stderr only
        try:
            eq = float(figs.get("equity_nok", 0))
            pend = float(figs.get("pending_at_risk_nok", 0))
            n = int(figs.get("total_bets", 0) or 0)
            print(
                f"sync: bets={n} equity={eq:.2f} pending={pend:.2f}",
                file=sys.stderr,
            )
        except (TypeError, ValueError):
            print("sync: ok", file=sys.stderr)
        return figs
    return mod.sync()


def run_odds_structured(*, quiet: bool = True) -> None:
    """Call ``scripts/inbox_odds_to_structured.main()`` if raw odds present."""
    path = ROOT / "scripts" / "inbox_odds_to_structured.py"
    if not path.exists():
        return
    mod = _load_module("inbox_odds_to_structured", path)
    if quiet:
        with _quiet_stdout():
            mod.main()
        print("odds: structured rebuild done", file=sys.stderr)
    else:
        mod.main()
    # Sport labels for bets use odds Sport: index — bust cache after rebuild
    try:
        from nt_bridge.sport_label import clear_odds_sport_index_cache

        clear_odds_sport_index_cache()
    except Exception:
        pass


def resolve_odds_dir() -> Path:
    """Same resolution order as ``inbox_odds_to_structured.resolve_odds_dir``."""
    candidates = inbox_odds_candidates()
    for d in candidates:
        if d.is_dir() and list(d.glob("current_odds*.txt")):
            return d
    for d in candidates:
        if d.is_dir():
            return d
    return candidates[0]


def odds_needs_rebuild() -> bool:
    """K12: rebuild structured odds only if newest raw txt is newer than structured out.

    True when newest ``current_odds*.txt`` mtime is greater than the max mtime of
    structured outputs (``data/odds/latest.json``, ``artifacts/odds_structured.json``),
    or when structured outputs are missing. Decision uses the same odds root the
    converter will scan (``resolve_odds_dir``).
    """
    odds_dir = resolve_odds_dir()
    raw_files = list(odds_dir.glob("current_odds*.txt")) if odds_dir.is_dir() else []
    if not raw_files:
        return False
    max_raw = max(f.stat().st_mtime for f in raw_files)
    structured = [
        DATA / "odds" / "latest.json",
        ROOT / "artifacts" / "odds_structured.json",
    ]
    existing = [p for p in structured if p.exists()]
    if not existing:
        return True
    max_out = max(p.stat().st_mtime for p in existing)
    return max_raw > max_out
