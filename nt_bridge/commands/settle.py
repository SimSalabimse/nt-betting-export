"""``settle`` — SettleDesk E2E (K13/K16): --draft, --items-json, --results.

Classic SSOT: ``nt-betting-tracker/bet_log.csv`` via safe_bet_log_edit.settle_bet.
Open set: Pending + ConfirmedPlaced (PR2 OPEN_RESULTS).
UI outcome ``refund`` → settle token ``refunded`` / stored ``Refunded`` (never bare Refund).
"""
from __future__ import annotations

import contextlib
import csv
import importlib.util
import io
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from nt_bridge import ledger, state
from nt_bridge.ledger import OPEN_RESULTS, ROOT, bet_id

# ---------------------------------------------------------------------------
# Outcome map (K16) — UI emits win|loss|refund; classic settle_bet needs
# win|loss|void|halfwin|halfloss|refunded (refund capitalize → Refund fails).
# ---------------------------------------------------------------------------
_UI_OUTCOME_TO_SETTLE: dict[str, str] = {
    "win": "win",
    "w": "win",
    "won": "win",
    "loss": "loss",
    "l": "loss",
    "lost": "loss",
    "refund": "refunded",  # critical: never pass "refund" to settle_bet
    "refunded": "refunded",
    "void": "void",
    "push": "void",
    "halfwin": "halfwin",
    "halfloss": "halfloss",
}

_STORED_RESULT: dict[str, str] = {
    "win": "Win",
    "loss": "Loss",
    "void": "Void",
    "refunded": "Refunded",
    "halfwin": "HalfWin",
    "halfloss": "HalfLoss",
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _norm_result(raw: str | None) -> str:
    return (raw or "").strip().lower().replace(" ", "").replace("_", "")


def _fnum(v: Any, default: float = 0.0) -> float:
    if v is None or v == "":
        return default
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def map_outcome_to_settle_token(outcome: str) -> str:
    """Map UI / free-form outcome → settle_bet allowed token (lowercase).

    Raises ValueError if unknown. Never returns bare ``refund``.
    """
    key = _norm_result(outcome)
    if key not in _UI_OUTCOME_TO_SETTLE:
        raise ValueError(
            f"unknown outcome {outcome!r}; use win|loss|refund|void|halfwin|halfloss"
        )
    token = _UI_OUTCOME_TO_SETTLE[key]
    assert token != "refund", "K16: never pass bare refund to settle_bet"
    return token


def default_pl(stake: float, odds: float, settle_token: str) -> float:
    """Default P/L when item omits p_l_nok (design K13/K16)."""
    t = settle_token.lower()
    if t == "win":
        return round(stake * (odds - 1.0), 2)
    if t == "loss":
        return round(-stake, 2)
    if t in ("refunded", "void"):
        return 0.0
    if t == "halfwin":
        return round(stake * (odds - 1.0) / 2.0, 2)
    if t == "halfloss":
        return round(-stake / 2.0, 2)
    return 0.0


def _load_edit_module():
    path = ROOT / "nt-betting-tracker" / "scripts" / "safe_bet_log_edit.py"
    if not path.is_file():
        raise FileNotFoundError(f"missing mutator: {path}")
    scripts_dir = path.parent
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    name = "safe_bet_log_edit_bridge_settle"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _load_settle_from_results_module():
    path = ROOT / "nt-betting-tracker" / "scripts" / "settle_from_results.py"
    if not path.is_file():
        raise FileNotFoundError(f"missing settle_from_results: {path}")
    scripts_dir = path.parent
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    name = "settle_from_results_bridge"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _classic_log_path() -> Path:
    return ledger.CLASSIC_LOG


def _read_open_rows() -> list[dict[str, str]]:
    """Open-risk rows (Pending + ConfirmedPlaced) from classic SSOT."""
    log = _classic_log_path()
    if not log.exists():
        return []
    rows: list[dict[str, str]] = []
    with log.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if _norm_result(r.get("Result")) in OPEN_RESULTS:
                rows.append({k: (v if v is not None else "") for k, v in r.items()})
    return rows


def _row_bet_id(row: dict[str, str]) -> str:
    return bet_id(
        (row.get("Date") or "").strip(),
        (row.get("Match") or "").strip(),
        (row.get("Selection") or "").strip(),
        (row.get("Decimal_Odds") or "").strip(),
    )


def _open_by_bet_id() -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    for row in _read_open_rows():
        out[_row_bet_id(row)] = row
    return out


def _guess_sport(match: str, selection: str) -> str:
    """Lightweight sport label for draft rows (best-effort)."""
    blob = f"{match} {selection}".lower()
    if any(k in blob for k in ("vinner:", "vs", "set", "game")):
        # tennis-ish selection prefix used on desk
        if "vinner:" in blob or "sets" in blob:
            return "tennis"
    if any(k in blob for k in ("over/under", "hub:", "totalt antall", "mål")):
        return "football"
    return ""


def build_draft(*, no_fetch: bool = False) -> dict[str, Any]:
    """SettleDesk draft payload — open set Pending + ConfirmedPlaced."""
    open_rows = _read_open_rows()
    draft: list[dict[str, Any]] = []
    for row in open_rows:
        bid = _row_bet_id(row)
        match = row.get("Match") or ""
        selection = row.get("Selection") or ""
        draft.append(
            {
                "bet_id": bid,
                "date": row.get("Date") or "",
                "match": match,
                "selection": selection,
                "decimal_odds": _fnum(row.get("Decimal_Odds")),
                "stake_nok": _fnum(row.get("Stake_NOK")),
                "sport": _guess_sport(match, selection),
                "research_grade": "",
                "result_open": row.get("Result") or "Pending",
                "suggested_outcome": None,
                "needs_manual": True,
                "include": False,
            }
        )
    reason = (
        "Auto-fetch disabled (--no-fetch) — enter outcome manually"
        if no_fetch
        else "Bridge has no result fetchers — enter outcome manually"
    )
    for d in draft:
        d["suggested_reason"] = reason

    return {
        "n_pending": len(draft),
        "n_auto_suggested": 0,
        "n_high_confidence": 0,
        "suggestions_by_fetcher": {},
        "fetchers_available": [],
        "draft": draft,
        "generated_at": _utc_now(),
        "bridge": "classic_skills_bridge",
    }


def _item_pl(item: dict[str, Any], stake: float, odds: float, settle_token: str) -> float:
    for key in ("p_l_nok", "p_l", "pl", "profit_nok"):
        if key in item and item[key] is not None and item[key] != "":
            return round(_fnum(item[key]), 2)
    return default_pl(stake, odds, settle_token)


def apply_items(items: list[dict[str, Any]]) -> dict[str, Any]:
    """Apply SettleDesk items by bet_id against classic open set."""
    settled: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    open_map = _open_by_bet_id()
    edit = _load_edit_module()

    # Batch: suppress per-row mutator noise + defer single sync at end
    original_sync = getattr(edit, "_sync_luminant", None)

    def _noop_sync() -> None:
        return None

    if original_sync is not None:
        edit._sync_luminant = _noop_sync  # type: ignore[attr-defined]

    try:
        for item in items:
            if not isinstance(item, dict):
                errors.append({"error": f"item not an object: {item!r}"})
                continue
            bid = str(item.get("bet_id") or "").strip()
            outcome_raw = item.get("outcome") if item.get("outcome") is not None else item.get("result")
            if not bid:
                errors.append(
                    {
                        "bet_id": bid or None,
                        "error": "missing bet_id (SettleDesk must settle by bet_id)",
                    }
                )
                continue
            if outcome_raw is None or str(outcome_raw).strip() == "":
                errors.append({"bet_id": bid, "error": "need outcome or result"})
                continue

            row = open_map.get(bid)
            if row is None:
                errors.append(
                    {
                        "bet_id": bid,
                        "error": "bet_id not found in open set (Pending|ConfirmedPlaced)",
                    }
                )
                continue

            try:
                settle_token = map_outcome_to_settle_token(str(outcome_raw))
            except ValueError as exc:
                errors.append({"bet_id": bid, "error": str(exc)})
                continue

            stake = _fnum(row.get("Stake_NOK"))
            odds = _fnum(row.get("Decimal_Odds"))
            pl = _item_pl(item, stake, odds, settle_token)
            date = (row.get("Date") or "").strip()
            match = (row.get("Match") or "").strip()
            selection = (row.get("Selection") or "").strip()

            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    edit.settle_bet(date, match, selection, settle_token, pl)
            except Exception as exc:  # noqa: BLE001 — surface as item error
                errors.append({"bet_id": bid, "error": str(exc)})
                continue

            stored = _STORED_RESULT.get(settle_token, settle_token.capitalize())
            settled.append(
                {
                    "bet_id": bid,
                    "result": stored,
                    "p_l_nok": pl,
                    "match": match,
                    "selection": selection,
                }
            )
            # prevent double-settle same id in one batch
            open_map.pop(bid, None)
    finally:
        if original_sync is not None:
            edit._sync_luminant = original_sync  # type: ignore[attr-defined]

    equity: float | None = None
    phase_id = "1A"
    daily_cap: float | None = None
    try:
        figs = state.run_sync(quiet=True)
        equity = float(figs.get("equity_nok", 0))
    except Exception as exc:  # noqa: BLE001
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                figs2 = edit.compute_bankroll_figures()
            equity = float(figs2.get("equity", 0))
            errors.append({"error": f"sync warning: {exc}"})
        except Exception:
            equity = None

    try:
        ph = state.phase()
        rk = state.risk()
        phase_id = str(ph.get("phase_id") or rk.get("phase_id") or "1A")
        if rk.get("daily_risk_cap_nok") is not None:
            daily_cap = float(rk["daily_risk_cap_nok"])
    except Exception:
        pass

    return {
        "settled": settled,
        "errors": errors,
        "equity": equity,
        "phase": phase_id,
        "daily_cap": daily_cap,
        "review": {
            "summary": "bridge settle",
            "narrative": [f"Settled {len(settled)} via classic_bridge"],
            "n_proposals": 0,
        },
        "bridge": "classic_skills_bridge",
    }


def _inbox_results_candidates() -> list[Path]:
    return [
        ROOT / "inbox" / "results.txt",
        ROOT / "nt-betting-tracker" / "inbox" / "results.txt",
    ]


def _resolve_path(raw: str | Path) -> Path:
    p = Path(raw)
    if p.is_absolute():
        return p
    cand = ROOT / p
    if cand.exists():
        return cand
    cand2 = ROOT / "nt-betting-tracker" / p
    if cand2.exists():
        return cand2
    return cand  # default under repo root


def _is_empty_yaml_template(text: str) -> bool:
    """True if YAML is an empty results_template (no settle payload)."""
    body = text.strip()
    if not body:
        return True
    # Common engine template shapes with empty results list / comments only
    lines = [
        ln.strip()
        for ln in body.splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    if not lines:
        return True
    joined = "\n".join(lines).lower()
    if "results:" in joined:
        # empty list or only key
        if joined.strip() in ("results:", "results: []", "results:[]"):
            return True
        # template placeholders only
        if "todo" in joined or "example" in joined:
            # still may have real content — treat non-empty results block as content
            after = joined.split("results:", 1)[-1].strip()
            if not after or after in ("[]", "", "-"):
                return True
    return False


def resolve_results_path(path: str | Path | None) -> tuple[Path | None, str | None]:
    """Resolve classic results path.

    Returns (path, error_message). error_message set on hard refuse (engine YAML body).
    """
    fallbacks = [c for c in _inbox_results_candidates() if c.exists()]

    if path is None:
        if fallbacks:
            return fallbacks[0], None
        return None, "No results file. Provide --results PATH or write inbox/results.txt"

    p = _resolve_path(path)
    name = p.name.lower()

    # Ops defaults resultsPath to results_template.yaml — soft fallback
    if (not p.exists()) or name in (
        "results_template.yaml",
        "results_template.yml",
    ):
        if fallbacks:
            return fallbacks[0], None
        if not p.exists():
            return None, (
                f"Results not found: {p}. "
                "Write classic inbox/results.txt or use SettleDesk items-json."
            )
        # template exists but no classic fallback
        return None, (
            "results_template.yaml is empty engine template; "
            "use classic results.txt or SettleDesk items-json"
        )

    if p.suffix.lower() in (".yaml", ".yml"):
        try:
            text = p.read_text(encoding="utf-8")
        except OSError as exc:
            return None, f"Cannot read results file: {exc}"
        if not _is_empty_yaml_template(text):
            return None, (
                "Engine YAML results not supported in bridge v1 — "
                "use classic results.txt or SettleDesk items-json"
            )
        # empty YAML template → try classic fallback
        if fallbacks:
            return fallbacks[0], None
        return None, (
            "Empty YAML template and no inbox/results.txt; "
            "use classic results.txt or SettleDesk items-json"
        )

    if not p.exists():
        if fallbacks:
            return fallbacks[0], None
        return None, f"Results file not found: {p}"

    return p, None


def run_results(path: str | Path | None) -> dict[str, Any]:
    """Run classic settle_from_results against resolved results.txt path."""
    resolved, err = resolve_results_path(path)
    if err:
        return {
            "settled": [],
            "errors": [{"error": err}],
            "equity": None,
            "bridge": "classic_skills_bridge",
            "review": {
                "summary": "bridge settle --results refused",
                "narrative": [err],
                "n_proposals": 0,
            },
        }
    assert resolved is not None

    mod = _load_settle_from_results_module()
    # Point module at resolved path (may be repo-root or tracker inbox)
    mod.RESULTS = resolved

    raw_lines = resolved.read_text(encoding="utf-8").splitlines()
    items: list[dict] = []
    parse_errors: list[dict[str, Any]] = []
    for ln in raw_lines:
        try:
            item = mod.parse_line(ln)
        except ValueError as e:
            parse_errors.append({"error": f"Skip bad line: {e}"})
            continue
        if item:
            items.append(item)

    if not items:
        equity = None
        try:
            figs = state.run_sync(quiet=True)
            equity = float(figs.get("equity_nok", 0))
        except Exception:
            pass
        return {
            "settled": [],
            "errors": parse_errors,
            "equity": equity,
            "path": str(resolved),
            "bridge": "classic_skills_bridge",
            "review": {
                "summary": "bridge settle --results",
                "narrative": ["No result lines to process (empty or comments only)"],
                "n_proposals": 0,
            },
        }

    open_rows = mod.load_open()
    settled: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = list(parse_errors)

    for item in items:
        row = mod.find_open(open_rows, item)
        if not row:
            errors.append({"error": f"MISS no open match for: {item}"})
            continue
        try:
            # quiet mutator stdout; settle_one prints cmd then check_call
            with contextlib.redirect_stdout(io.StringIO()):
                mod.settle_one(row, item, dry_run=False)
            bid = bet_id(
                row["Date"],
                row["Match"],
                row["Selection"],
                row.get("Decimal_Odds") or "",
            )
            settled.append(
                {
                    "bet_id": bid,
                    "result": item.get("result"),
                    "p_l_nok": item.get("p_l_nok"),
                    "match": row.get("Match"),
                    "selection": row.get("Selection"),
                }
            )
            open_rows = [
                p
                for p in open_rows
                if not (
                    mod.norm(p.get("Match")) == mod.norm(row.get("Match"))
                    and mod.norm(p.get("Selection")) == mod.norm(row.get("Selection"))
                    and mod.norm(p.get("Date")) == mod.norm(row.get("Date"))
                )
            ]
        except Exception as exc:  # noqa: BLE001
            errors.append({"error": f"FAIL settle: {exc}", "match": row.get("Match")})

    equity = None
    try:
        figs = state.run_sync(quiet=True)
        equity = float(figs.get("equity_nok", 0))
    except Exception:
        pass

    return {
        "settled": settled,
        "errors": errors,
        "equity": equity,
        "path": str(resolved),
        "bridge": "classic_skills_bridge",
        "review": {
            "summary": "bridge settle --results",
            "narrative": [
                f"Settled {len(settled)} via settle_from_results",
                f"path={resolved}",
            ],
            "n_proposals": 0,
        },
    }


def run(
    *,
    draft: bool = False,
    no_fetch: bool = False,
    items_json: str | Path | None = None,
    results: str | Path | None = None,
) -> int:
    """CLI entry for settle modes. Returns process exit code."""
    # Priority: draft > items-json > results (matches engine flag style)
    if draft:
        payload = build_draft(no_fetch=no_fetch)
        # Pure JSON only — SettleDesk draft load uses first `{` + JSON.parse
        print(json.dumps(payload, indent=2, default=str))
        return 0

    if items_json is not None:
        path = _resolve_path(items_json)
        if not path.exists():
            print(f"Items JSON not found: {path}", file=sys.stderr)
            err = {
                "settled": [],
                "errors": [{"error": f"Items JSON not found: {path}"}],
                "equity": None,
                "bridge": "classic_skills_bridge",
            }
            print(json.dumps(err, indent=2, default=str))
            return 1
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"Invalid items JSON: {exc}", file=sys.stderr)
            err = {
                "settled": [],
                "errors": [{"error": f"Invalid items JSON: {exc}"}],
                "equity": None,
                "bridge": "classic_skills_bridge",
            }
            print(json.dumps(err, indent=2, default=str))
            return 1
        items = data if isinstance(data, list) else (
            data.get("results") or data.get("items") or []
        )
        if not isinstance(items, list):
            items = []
        result = apply_items(items)
        # Last balanced object OK for extractSettleJson — print only this object
        print(json.dumps(result, indent=2, default=str))
        return 0 if not result.get("errors") else 1

    # --results or bare settle (default results path)
    result = run_results(results)
    print(json.dumps(result, indent=2, default=str))
    return 0 if not result.get("errors") else 1
