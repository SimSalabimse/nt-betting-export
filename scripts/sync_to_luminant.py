#!/usr/bin/env python3
"""
Bridge classic nt-betting-export ledger → LuminaNT layout.

Canonical classic (skills / Grok workflow):
  nt-betting-tracker/bet_log.csv
  nt-betting-tracker/current_bankroll.md

LuminaNT expects tracker root = this project root:
  config.yaml
  data/bets.csv
  data/state/{bankroll,phase,risk,status,...}.json|md
  inbox/ outbox/ evidence/

Run after every classic mutation (safe_bet_log_edit does this automatically):
  python scripts/sync_to_luminant.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Repo root must be on path so `nt_bridge.*` imports work when this file is run as
# `python scripts/sync_to_luminant.py` (sys.path[0] is otherwise scripts/).
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
# Classic ledger taxonomy SSOT (OPEN_RESULTS / TERMINAL_RESULTS / fold)
_TAX_DIR = ROOT / "nt-betting-tracker" / "scripts"
if str(_TAX_DIR) not in sys.path:
    sys.path.insert(0, str(_TAX_DIR))
from result_taxonomy import (  # noqa: E402
    OPEN_RESULTS,
    TERMINAL_RESULTS,
    norm_result_token,
)

CLASSIC_LOG = ROOT / "nt-betting-tracker" / "bet_log.csv"
CLASSIC_BANKROLL_MD = ROOT / "nt-betting-tracker" / "current_bankroll.md"
DATA = ROOT / "data"
STATE = DATA / "state"
BETS_OUT = DATA / "bets.csv"
BASELINE = 500.0
ERA_START = "2026-07-28"

LUMINA_HEADER = [
    "bet_id",
    "date",
    "match",
    "selection",
    "decimal_odds",
    "stake_nok",
    "result",
    "p_l_nok",
    "payout_nok",
    "sport",
    "market_type",
    "odds_band",
    "research_grade",
    "phase",
    "notes",
    "source",
    "created_at",
    "updated_at",
]


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _oslo_day() -> str:
    # Approximate local calendar day (machine local)
    return datetime.now().strftime("%Y-%m-%d")


def _week_id() -> str:
    return datetime.now().strftime("%G-W%V")


def bet_id(date: str, match: str, selection: str, odds: str) -> str:
    raw = f"{date}|{match}|{selection}|{odds}".encode("utf-8")
    return hashlib.sha1(raw).hexdigest()[:12]


def odds_band(odds: float) -> str:
    if odds < 1.5:
        return "<1.5"
    if odds < 1.8:
        return "1.5-1.8"
    if odds < 2.2:
        return "1.8-2.2"
    if odds < 2.5:
        return "2.2-2.5"
    if odds < 3.0:
        return "2.5-3.0"
    return ">=3.0"


def _looks_like_tennis_match(match: str) -> bool:
    """Detect Last, First vs Last, First player fixtures (NT tennis board style)."""
    m = (match or "").strip()
    if not m:
        return False
    if " vs " in m.lower():
        parts = re.split(r"\s+vs\s+", m, maxsplit=1, flags=re.I)
    elif " - " in m:
        parts = m.split(" - ", 1)
    else:
        return False
    if len(parts) != 2:
        return False
    a, b = parts[0].strip(), parts[1].strip()
    name_pat = re.compile(
        r"^[A-Za-z\u00C0-\u024F'\u2019.\- ]+,\s*[A-Za-z\u00C0-\u024F'\u2019.\- ]+$"
    )
    if name_pat.match(a) and name_pat.match(b):
        return True
    club_markers = (
        " fc", "fc ", " if", " bk", " sk",
        "united", "city", "club", "imps", "bois",
    )
    low = m.lower()
    if any(x in low for x in club_markers):
        return False
    if "," in a and "," in b:
        return True
    return False


def guess_sport(match: str, selection: str) -> str:
    """Odds collection Sport: first, then heuristics (nt_bridge.sport_label)."""
    from nt_bridge.sport_label import guess_sport as _gs

    return _gs(match, selection)


def normalize_result(raw: str) -> str:
    """Canonical Result labels for Lumina / classic taxonomy."""
    r = (raw or "").strip()
    if not r:
        return "Pending"
    low = norm_result_token(r)
    mapping = {
        "pending": "Pending",
        "confirmedplaced": "ConfirmedPlaced",
        "abandoned": "Abandoned",
        "win": "Win",
        "loss": "Loss",
        "void": "Void",
        "refunded": "Refunded",
        "halfwin": "HalfWin",
        "halfloss": "HalfLoss",
    }
    if low in mapping:
        return mapping[low]
    # Title-case fallback is wrong for multi-word tokens; prefer exact known only
    return r[:1].upper() + r[1:] if r else "Pending"


def read_classic_rows() -> list[dict]:
    if not CLASSIC_LOG.exists():
        return []
    rows: list[dict] = []
    with CLASSIC_LOG.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows



# Research metadata for known tickets (classic skills bridge).
# Used so LuminaNT charts/shortlist can show EV / p_model without the full engine.
RESEARCH_META = {
    # key: lower match substring | selection substring
    ("eala", "eala"): {"p_model": 0.60, "ev": 0.23, "grade": "B", "market": "Vinner"},
    ("sabah", "sabah"): {"p_model": 0.50, "ev": 0.15, "grade": "B", "market": "HUB"},
    ("norrk", "norrk"): {"p_model": 0.52, "ev": 0.066, "grade": "B", "market": "HUB"},
    ("mjallby", "under 2.5"): {"p_model": 0.55, "ev": 0.10, "grade": "B", "market": "Totalt antall mål - Over/Under 2.5"},
    ("lincoln", "under 2.5"): {"p_model": 0.55, "ev": 0.10, "grade": "B", "market": "Totalt antall mål - Over/Under 2.5"},
    ("paul", "paul"): {"p_model": 0.86, "ev": 0.049, "grade": "C", "market": "Vinner"},
    ("majchrzak", "paul"): {"p_model": 0.86, "ev": 0.049, "grade": "C", "market": "Vinner"},
    ("hearts", "over 2.5"): {"p_model": 0.72, "ev": 0.066, "grade": "B", "market": "Totalt antall mål - Over/Under 2.5"},
    ("sturm", "over 2.5"): {"p_model": 0.72, "ev": 0.066, "grade": "B", "market": "Totalt antall mål - Over/Under 2.5"},
}

MIN_LEARNING_SAMPLE = 10  # mults unlock at n >= 10 per bucket (learning_mults)


def lookup_research(match: str, selection: str) -> dict:
    m = f"{match} {selection}".lower()
    for (a, b), meta in RESEARCH_META.items():
        if a in m and b in m:
            return dict(meta)
    # fallback: implied-prob as p_model with 0 EV (unknown)
    return {}


def guess_market_type(selection: str, meta_market: str = "") -> str:
    """Fine-grained learning key: Totals Over 2.5, BTTS Yes, Handicap +, …

    Always derive from selection (meta_market is only a hint). Never return a
    single coarse "Over/Under" bag that merges Over and Under.
    """
    from nt_bridge.learning_markets import learning_outcome_key

    return learning_outcome_key(selection, meta_market or "")


def build_notes(meta: dict, stake: float, odds: float, extra: str = "") -> str:
    parts = []
    if meta.get("p_model") is not None:
        parts.append(f"p_model={meta['p_model']:.4f}")
    if meta.get("ev") is not None:
        parts.append(f"EV={meta['ev']:+.3f}")
    if meta.get("grade"):
        parts.append(f"grade={meta['grade']}")
    parts.append("rules=br_v2.0.0;size_mode=NORMAL;unit=10.0")
    parts.append("source=classic_skills_bridge")
    if extra:
        parts.append(extra)
    return "; ".join(parts)


def classic_to_luminant_rows(classic: list[dict]) -> list[dict]:
    # Bust odds→sport index so new inbox Sport: lines apply this sync
    try:
        from nt_bridge.sport_label import clear_odds_sport_index_cache

        clear_odds_sport_index_cache()
    except Exception:
        pass
    out = []
    ts = _now_iso()
    for row in classic:
        date = (row.get("Date") or row.get("date") or "").strip()
        match = (row.get("Match") or row.get("match") or "").strip()
        selection = (row.get("Selection") or row.get("selection") or "").strip()
        odds_s = (row.get("Decimal_Odds") or row.get("decimal_odds") or "").strip()
        stake_s = (row.get("Stake_NOK") or row.get("stake_nok") or "").strip()
        result = normalize_result(row.get("Result") or row.get("result") or "")
        pl_s = (row.get("P_L_NOK") or row.get("p_l_nok") or "").strip()
        try:
            odds = float(odds_s) if odds_s else 0.0
        except ValueError:
            odds = 0.0
        try:
            stake = float(stake_s) if stake_s else 0.0
        except ValueError:
            stake = 0.0
        try:
            pl = float(pl_s) if pl_s not in ("", None) else 0.0
        except ValueError:
            pl = 0.0

        is_open = norm_result_token(result) in OPEN_RESULTS

        if result == "Win" and odds > 0 and stake > 0 and not pl_s:
            pl = round(stake * (odds - 1), 2)
        if result == "Loss" and not pl_s:
            pl = -stake
        if result == "Abandoned" and not pl_s:
            pl = 0.0

        if result == "Win":
            payout = round(stake * odds, 2) if odds and stake else 0.0
        elif result in ("Void", "Refunded"):
            payout = stake
        else:
            payout = 0.0

        raw_notes = (row.get("Notes") or row.get("notes") or "").strip()
        meta = lookup_research(match, selection)
        mtype = guess_market_type(selection, meta.get("market", ""))
        grade = meta.get("grade") or ""
        notes = raw_notes
        if "p_model=" not in notes.lower():
            notes = build_notes(meta, stake, odds, raw_notes)
        # Chart axis = match played day (classic Date / Kick-off), NEVER sync clock.
        # Previously settled rows got updated_at=now and Lumina plotted everything on settle day.
        day_iso = f"{date}T12:00:00Z" if date else ts
        out.append(
            {
                "bet_id": bet_id(date, match, selection, odds_s),
                "date": date,
                "match": match,
                "selection": selection,
                "decimal_odds": f"{odds:.2f}" if odds else odds_s,
                "stake_nok": f"{stake:.0f}" if stake == int(stake) else f"{stake}",
                "result": result,
                "p_l_nok": f"{pl:g}" if not is_open else (pl_s or ""),
                "payout_nok": f"{payout:g}" if not is_open else "",
                "sport": guess_sport(match, selection),
                "market_type": mtype,
                "odds_band": odds_band(odds) if odds else "",
                "research_grade": grade,
                "phase": "1A",
                "notes": notes,
                "source": "classic_skills",
                "created_at": day_iso,
                "updated_at": day_iso,
            }
        )
    return out


def write_bets_csv(rows: list[dict]) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    with BETS_OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LUMINA_HEADER, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in LUMINA_HEADER})


def figures_from_rows(rows: list[dict]) -> dict:
    """Bankroll figures with open-risk taxonomy (Pending + ConfirmedPlaced).

    Abandoned is excluded from open risk and from realized P/L.
    """
    realized = 0.0
    pending = 0.0
    settled_n = 0
    pending_n = 0
    abandoned_n = 0
    for r in rows:
        res = norm_result_token(r.get("result"))
        try:
            stake = float(r.get("stake_nok") or 0)
        except ValueError:
            stake = 0.0
        try:
            pl = float(r.get("p_l_nok") or 0) if r.get("p_l_nok") not in ("", None) else 0.0
        except ValueError:
            pl = 0.0
        if res in OPEN_RESULTS:
            pending += stake
            pending_n += 1
        elif res == "abandoned":
            abandoned_n += 1
        elif res in TERMINAL_RESULTS:
            realized += pl
            settled_n += 1
        # Unknown tokens: neither open risk nor realized
    equity = BASELINE + realized
    liquid = equity - pending
    total = settled_n + pending_n + abandoned_n
    return {
        "baseline_nok": BASELINE,
        "realized_pl_nok": round(realized, 2),
        "equity_nok": round(equity, 2),
        "pending_at_risk_nok": round(pending, 2),
        "liquid_nok": round(liquid, 2),
        "settled_count": settled_n,
        "pending_count": pending_n,
        "era_archive_bets": 0,
        "post_archive_bets": total,
        "total_bets": total,
        "era_start": ERA_START,
        "updated_at": _now_iso(),
        "formula": (
            "equity = baseline + sum(terminal P/L in data/bets.csv); "
            "open_risk = Pending + ConfirmedPlaced; Abandoned excluded; "
            "classic source nt-betting-tracker/bet_log.csv"
        ),
    }


def _open_risk_concentration(rows: list[dict] | None) -> dict:
    """Largest single-sport share of open stake (Pending + ConfirmedPlaced)."""
    from collections import defaultdict

    by_sport: dict[str, float] = defaultdict(float)
    total = 0.0
    for r in rows or []:
        res = (r.get("result") or "").strip().lower().replace(" ", "").replace("_", "")
        if res not in ("pending", "confirmedplaced"):
            continue
        try:
            st = float(r.get("stake_nok") or 0)
        except (TypeError, ValueError):
            st = 0.0
        if st <= 0:
            continue
        sp = (r.get("sport") or "(unknown)").strip().lower() or "(unknown)"
        by_sport[sp] += st
        total += st
    if total <= 0:
        return {
            "open_risk_concentration": 0.0,
            "top_open_sport": None,
            "top_open_share": 0.0,
            "open_stake_total": 0.0,
        }
    top_sp, top_st = max(by_sport.items(), key=lambda kv: kv[1])
    share = top_st / total
    return {
        "open_risk_concentration": round(share, 4),
        "top_open_sport": top_sp,
        "top_open_share": round(share, 4),
        "open_stake_total": round(total, 2),
    }


def pick_phase(
    equity: float,
    settled: int,
    *,
    rows: list[dict] | None = None,
    cal: dict | None = None,
) -> tuple[str, str, dict]:
    # Ascending by enter_equity — last match wins (equity-primary).
    ladder = [
        # pid, label, enter_eq, enter_settled, smin, smax, max_bets, max_dbl, risk_pct, floor, ceil
        ("1A", "Protect", 0, 0, 10, 12, 5, 0, 0.08, 30, 42),
        ("1B", "Stabilize", 580, 60, 10, 15, 4, 0, 0.09, 38, 52),
        ("2", "Build", 750, 90, 12, 18, 5, 1, 0.10, 50, 75),
        ("3", "Expand", 1200, 130, 15, 28, 6, 2, 0.09, 70, 140),
        ("4", "Mature", 2500, 180, 18, 45, 7, 2, 0.07, 100, 250),
        ("5", "Scale", 5000, 250, 20, 70, 8, 3, 0.06, 120, 400),
    ]
    enter_by_pid = {row[0]: float(row[2]) for row in ladder}
    chosen = ladder[0]
    for row in ladder:
        _pid, _lab, eq_need, _set_need, *_rest = row
        if equity >= eq_need:
            chosen = row
    pid, lab, _eq, _sn, smin, smax, mb, md, drp, drf, drc = chosen
    next_map = {"1A": "1B", "1B": "2", "2": "3", "3": "4", "4": "5", "5": None}
    next_pid = next_map.get(pid)
    phase_enter = enter_by_pid[pid]
    next_enter = enter_by_pid[next_pid] if next_pid else None
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from nt_bridge.skills_state import equity_progress_pct  # type: ignore

    prog = equity_progress_pct(
        equity=float(equity), enter=phase_enter, next_enter=next_enter
    )
    # LuminaNT reads 0..1 fields (progress_inside_phase, phase_state.equity_score).
    # equity_progress_pct stays 0..100 for classic docs / bankroll plan markdown.
    prog_01 = round(float(prog) / 100.0, 4)

    # Calibration health (from notes p_model vs outcome) — not a hardcoded neutral.
    if cal is None:
        try:
            from nt_bridge.commands.calibrate import summarize_calibration  # type: ignore

            cal = summarize_calibration()
        except Exception:  # noqa: BLE001
            cal = {
                "n": 0,
                "brier": None,
                "calibration_score": 0.5,
                "cal_poor": False,
                "thin_sample": True,
                "min_n": 15,
            }
    cal_n = int(cal.get("n") or 0)
    cal_score = float(cal.get("calibration_score") if cal.get("calibration_score") is not None else 0.5)
    cal_poor = bool(cal.get("cal_poor"))
    thin = bool(cal.get("thin_sample", cal_n < int(cal.get("min_n") or 15)))
    brier = cal.get("brier")

    conc = _open_risk_concentration(rows)
    conc_share = float(conc.get("open_risk_concentration") or 0.0)
    # Same block heuristic as engine: high concentration or poor calibration.
    high_odds_stress = conc_share + 1e-12 >= 0.55 or cal_poor

    reasons = [
        f"equity_phase={pid} (equity {equity:.2f})",
        f"settled_count={settled}",
        f"peak_equity={equity:.2f}",
        f"progress_inside_phase={prog_01} ({prog}% of band to {next_pid or 'top'})",
        "synced from classic skills ledger via scripts/sync_to_luminant.py",
    ]
    if thin:
        reasons.append(
            f"calibration: thin sample n={cal_n}/{cal.get('min_n', 15)} (neutral score)"
        )
    elif brier is not None:
        reasons.append(
            f"calibration: n={cal_n} brier={float(brier):.3f} score={cal_score:.2f}"
            + (" POOR" if cal_poor else "")
        )
    if conc.get("open_stake_total"):
        reasons.append(
            f"open_risk: top_sport={conc.get('top_open_sport')} "
            f"share={conc_share:.0%} stake={conc.get('open_stake_total')}"
        )
    if high_odds_stress:
        reasons.append("phase_health: high_odds_stress_block (concentration/calibration)")

    phase = {
        "phase_id": pid,
        "phase_hard_id": pid,
        "label": lab,
        "stake_min": float(smin),
        "stake_max": float(smax),
        "max_bets_per_round": mb,
        "max_doubles_per_round": md,
        "daily_risk_pct": drp,
        "daily_risk_floor": float(drf),
        "daily_risk_ceil": float(drc),
        "next": next_pid,
        "next_phase_id": next_pid,
        "next_phase_enter_equity_nok": next_enter,
        "phase_enter_equity_nok": phase_enter,
        "equity_progress_pct": prog,
        "progress_pct": prog,
        "progress_inside_phase": prog_01,
        "equity_phase": pid,
        "count_phase": pid,
        "rolling_roi": None,
        "peak_equity_nok": float(equity),
        "drawdown_from_peak_pct": 0.0,
        "reasons": reasons,
        "equity_nok": float(equity),
        "settled_count": settled,
        "phase_model": "classic_bridge_v1",
        "research_only": False,
        "high_odds_stress_block": high_odds_stress,
        # Bankroll plan radar (phaseRadar.ts) — higher score = healthier
        "phase_state": {
            "equity_score": prog_01,
            "dd_score": 1.0,
            "process_error_rate_14d": 0.0,
            "process_health_score": 1.0,
            "calibration_score": round(cal_score, 4),
            "open_risk_concentration": conc_share,
            "high_odds_stress_block": high_odds_stress,
            "force_process_health": False,
            "raw": {
                "cal_n": cal_n,
                "brier": brier,
                "cal_poor": cal_poor,
                "thin_sample": thin,
                "calibration_min_n": int(cal.get("min_n") or 15),
                "top_open_sport": conc.get("top_open_sport"),
                "top_open_share": conc.get("top_open_share"),
                "open_stake_total": conc.get("open_stake_total"),
                "n_reviews_14d": 0,
                "n_process_error_14d": 0,
            },
        },
    }
    return pid, lab, phase


def daily_cap(equity: float, phase: dict) -> float:
    raw = equity * float(phase["daily_risk_pct"])
    return round(
        max(float(phase["daily_risk_floor"]), min(float(phase["daily_risk_ceil"]), raw)),
        2,
    )



def _bucket_from_rows(label_rows: list[dict], min_sample: int = MIN_LEARNING_SAMPLE) -> dict:
    """Build learning buckets; mults unlock at n >= min_sample via learning_mults."""
    from collections import defaultdict

    from nt_bridge.learning_mults import enrich_bucket

    groups: dict[str, list] = defaultdict(list)
    for r in label_rows:
        key = r["key"] or "(empty)"
        groups[key].append(r)
    out = {}
    for key, items in groups.items():
        n = len(items)
        stake = sum(i["stake"] for i in items)
        pl = sum(i["pl"] for i in items)
        wins = sum(1 for i in items if i["win"])
        roi = (pl / stake) if stake else 0.0
        wr = (wins / n) if n else 0.0
        thin = n < min_sample
        bucket = {
            "stake_mult": 1.0,
            "ev_boost": 0.0,
            "blocked": False,
            "status": "thin" if thin else "stable",
            "confidence": min(1.0, n / float(min_sample)),
            "n": n,
            "roi": round(roi, 4),
            "roi_blended": round(roi, 4),
            "roi_recent": round(roi, 4),
            "n_recent": n,
            "pl": round(pl, 2),
            "winrate": round(wr, 4),
            "stake": round(stake, 2),
            "layers": {
                "short": {"n": n, "roi": round(roi, 4)},
                "medium": {"n": 0, "roi": 0.0},
                "long": {"n": 0, "roi": 0.0},
            },
        }
        enrich_bucket(bucket, min_sample=min_sample)
        out[key] = bucket
    return out


def build_learning_state(rows: list[dict]) -> dict:
    """LuminaNT Learnings SSOT — sport tree with nested markets + global bands.

    Version 2: markets live under sports[s].markets[outcome_key] so football
    HUB and tennis ML never share one mult. Thin leaf stays ×1.0 until n>=min_sample
    on that exact leaf (no hierarchical fallback).
    """
    from collections import defaultdict

    from nt_bridge.learning_mults import (
        EV_BOOST_MAX,
        EV_BOOST_MIN,
        STAKE_MULT_MAX,
        STAKE_MULT_MIN,
        build_multiplier_moves,
        build_proposals,
        flatten_sport_markets,
    )

    settled = []
    for r in rows:
        res = (r.get("result") or "").lower()
        if res in ("pending", "confirmedplaced", "abandoned", ""):
            continue
        try:
            stake = float(r.get("stake_nok") or 0)
        except ValueError:
            stake = 0.0
        try:
            pl = float(r.get("p_l_nok") or 0) if r.get("p_l_nok") not in ("", None) else 0.0
        except ValueError:
            pl = 0.0
        win = res == "win"
        from nt_bridge.learning_markets import learning_outcome_key

        # Always re-key markets from selection so Over/Under, BTTS Yes/No, etc.
        # stay separate even when older rows have coarse market_type.
        mkey = learning_outcome_key(
            r.get("selection") or "",
            r.get("market_type") or "",
        )
        sport = (r.get("sport") or "").strip().lower() or "unknown"
        if sport in ("(empty)", ""):
            sport = "unknown"
        settled.append({
            "sport": sport,
            "market": mkey or "(empty)",
            "band": r.get("odds_band") or "(empty)",
            "stake": stake,
            "pl": pl,
            "win": win,
        })

    # Sport-level aggregates
    sport_rows = [{"key": s["sport"], **s} for s in settled]
    band_rows = [{"key": s["band"], **s} for s in settled]
    sports = _bucket_from_rows(sport_rows)
    bands = _bucket_from_rows(band_rows)

    # Nested markets per sport
    by_sport_market: dict[str, list] = defaultdict(list)
    for s in settled:
        by_sport_market[s["sport"]].append(
            {"key": s["market"], "stake": s["stake"], "pl": s["pl"], "win": s["win"]}
        )
    for sport, items in by_sport_market.items():
        if sport not in sports:
            # Should not happen; create thin shell
            sports[sport] = _bucket_from_rows(
                [{"key": sport, "stake": 0, "pl": 0, "win": False}]
            ).get(sport) or {
                "n": 0,
                "stake_mult": 1.0,
                "ev_boost": 0.0,
                "status": "thin",
                "blocked": False,
            }
        sports[sport]["markets"] = _bucket_from_rows(items)

    # Ensure every sport node has markets dict
    for sport, sb in sports.items():
        sb.setdefault("markets", {})

    moves = build_multiplier_moves(sports, None, bands)
    proposals = build_proposals(sports, None, bands)
    n = len(settled)
    total_stake = sum(s["stake"] for s in settled) or 1.0
    era_pl = sum(s["pl"] for s in settled)
    # best/worst sports by ROI among stable
    stable_sports = [
        (k, v) for k, v in sports.items() if int(v.get("n") or 0) >= MIN_LEARNING_SAMPLE
    ]
    stable_sports.sort(key=lambda kv: float(kv[1].get("roi") or 0), reverse=True)
    best = [k for k, _ in stable_sports[:3]]
    worst = [k for k, _ in reversed(stable_sports[-3:])] if stable_sports else []
    sport_markets_flat = flatten_sport_markets(sports)
    return {
        "enabled": True,
        "updated_at": _now_iso(),
        "version": 2,
        "config_snapshot": {
            "min_sample": MIN_LEARNING_SAMPLE,
            "recent_window": 30,
            "recent_weight": 0.4,
            "weight_mode": "weighted",
            "stake_mult_min": STAKE_MULT_MIN,
            "stake_mult_max": STAKE_MULT_MAX,
            "ev_boost_min": EV_BOOST_MIN,
            "ev_boost_max": EV_BOOST_MAX,
            "block_min_sample": 20,
            "note": (
                "classic_bridge v2: markets nested under sports; "
                "leaf mult unlock at n>=min_sample only (no sport→market fallback); "
                "bands global; desk-run resolve_mults / suggest_stake_nok"
            ),
        },
        "sports": sports,
        # Intentionally omitted global markets mash — use sports[s].markets
        "bands": bands,
        "lessons": [
            {
                "level": "info",
                "title": "Learning floor",
                "detail": (
                    f"Stake× and EV boost unlock when a sport, sport×market leaf, or band has "
                    f"n>={MIN_LEARNING_SAMPLE} settled (thin stays ×1.0). "
                    f"Current settled n={n}; active mult moves={len(moves)}."
                ),
            },
            {
                "level": "info",
                "title": "Sport × market tree",
                "detail": (
                    "Market multipliers are per sport (e.g. football|Match result (HUB) "
                    "≠ tennis|Match result). Global market mash retired."
                ),
            },
            {
                "level": "info",
                "title": "Bridge mode",
                "detail": (
                    "Learnings built by scripts/sync_to_luminant.py + nt_bridge.learning_mults. "
                    "Not python -m nt learn."
                ),
            },
            {
                "level": "info",
                "title": "Outcome-level markets",
                "detail": (
                    "Within each sport, buckets are fine-grained (Totals Over/Under + line, "
                    "BTTS Yes/No, Handicap +/−, Match result, …)."
                ),
            },
            {
                "level": "info",
                "title": "Desk-run apply",
                "detail": (
                    "Mutator uses resolve_mults / suggest_stake_nok(sport, sport×market, band) "
                    "within phase 10–12 NOK; tags learn_stake= and learn_mult_* in Notes."
                ),
            },
        ],
        "recent_settlements": [
            {
                "sport": s["sport"],
                "market": s["market"],
                "band": s["band"],
                "pl": s["pl"],
                "stake": s["stake"],
            }
            for s in settled[-10:]
        ],
        "multiplier_moves": moves,
        "proposals_inline": proposals,
        "summary": {
            "n_settled": n,
            "era_roi": round(era_pl / total_stake, 4),
            "era_pl": round(era_pl, 2),
            "n_sports_active": len(sports),
            "n_sport_market_buckets": len(sport_markets_flat),
            "n_blocked_sports": 0,
            "n_moves": len(moves),
            "best_sports": best,
            "worst_sports": worst,
            "min_sample": MIN_LEARNING_SAMPLE,
            "schema": "sport_market_tree_v2",
        },
    }


def write_place_these(rows: list[dict]) -> None:
    """Engine-shaped PLACE_THESE for Shortlist cards (EV / grade / band)."""
    pending = [r for r in rows if (r.get("result") or "").lower() == "pending"]
    lines = [
        "# PLACE_THESE",
        "",
        "Classic skills bridge — place on NT manually, then: python run_nt.py place-ack --ids <bet_id>.",
        "",
        "| # | Match | Selection | Odds | Stake | EV | Grade | Band |",
        "|---|-------|-----------|------|-------|----|-------|------|",
    ]
    notes = ["", "## Notes", ""]
    for i, r in enumerate(pending, 1):
        odds = r.get("decimal_odds") or ""
        stake = r.get("stake_nok") or ""
        notes_s = r.get("notes") or ""
        ev_m = re.search(r"EV\s*=\s*([+-]?[0-9.]+)", notes_s, re.I)
        ev = ev_m.group(1) if ev_m else "0"
        grade = r.get("research_grade") or "B"
        band = r.get("odds_band") or ""
        match = r.get("match") or ""
        sel = r.get("selection") or ""
        lines.append(
            f"| {i} | {match} | {sel} | {odds} | {stake} | {ev} | {grade} | {band} |"
        )
        notes.append(f"- {match} / {sel}: {notes_s}")
    if not pending:
        lines.append("| — | NO BETS | — | — | — | — | — | — |")
    body = "\n".join(lines + notes) + "\n"
    outbox = ROOT / "outbox"
    outbox.mkdir(parents=True, exist_ok=True)
    (outbox / "PLACE_THESE.md").write_text(body, encoding="utf-8")


def write_evidence_stubs(rows: list[dict]) -> None:
    """K18: rebuild evidence/{bet_id}.json from rounds/*.md + notes (not thin-only).

    Falls back to note/meta stubs when no round matches. Also rewrites
    data/state/evidence_links.jsonl (one link per evidence file).
    """
    try:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from nt_bridge.evidence_from_rounds import (  # type: ignore
            write_evidence_from_rounds,
            write_evidence_links,
        )

        payloads = write_evidence_from_rounds(
            rows,
            root=ROOT,
            research_lookup=lookup_research,
        )
        write_evidence_links(payloads, state_dir=STATE)
        return
    except Exception as exc:  # noqa: BLE001 — never break sync on evidence
        print(f"evidence K18 helper failed ({exc}); using inline stub path", file=sys.stderr)

    # Inline fallback (same shape as classic_bridge_v1)
    ev_dir = ROOT / "evidence"
    ev_dir.mkdir(parents=True, exist_ok=True)
    links: list[dict] = []
    ts = _now_iso()
    for r in rows:
        bid = r.get("bet_id") or "unknown"
        meta = lookup_research(r.get("match", ""), r.get("selection", ""))
        path = ev_dir / f"{bid}.json"
        notes = r.get("notes") or ""
        payload = {
            "match": r.get("match"),
            "selection": r.get("selection"),
            "bet_id": bid,
            "p_model": meta.get("p_model"),
            "ev": meta.get("ev"),
            "summary": notes[:240] if notes else f"{r.get('match')} / {r.get('selection')}",
            "failure_modes": "Variance; odds movement; unaccounted injuries.",
            "sources": [
                {
                    "url": "classic_skills_bridge",
                    "takeaway": "Research captured in Grok Stage 2 notes",
                },
            ],
            "schema": "classic_bridge_v1",
        }
        path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        match = r.get("match") or ""
        links.append(
            {
                "bet_id": bid,
                "path": f"evidence/{bid}.json",
                "match": match,
                "selection": r.get("selection") or "",
                "label": payload.get("label") or match or bid,
                "has_p_model": payload.get("p_model") is not None,
                "updated_at": ts,
                "source": "classic_bridge_k18",
            }
        )
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / "evidence_links.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in links) + ("\n" if links else ""),
        encoding="utf-8",
    )


def _variant_a_secure(equity: float, pending: float, phase: dict) -> dict:
    """Display Variant A skim — pure math; see DESIGN clamp table."""
    try:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from nt_bridge.capital_math import variant_a_secure  # type: ignore

        return variant_a_secure(
            equity,
            pending,
            ref=BASELINE,
            daily_risk_floor=float(phase.get("daily_risk_floor") or 30.0),
        )
    except Exception:  # noqa: BLE001
        ref = BASELINE
        floor = float(phase.get("daily_risk_floor") or 30.0)
        if equity >= 1.50 * ref:
            secure_raw = 0.30 * (equity - 1.50 * ref)
            band = "hard"
        elif equity >= 1.25 * ref:
            secure_raw = 0.15 * (equity - 1.25 * ref)
            band = "soft"
        else:
            secure_raw = 0.0
            band = "below"
        liquid = equity - pending
        secure = min(secure_raw, max(0.0, liquid - floor))
        return {
            "secure_raw_nok": round(secure_raw, 2),
            "secure_nok": round(secure, 2),
            "band": band,
            "ref_nok": ref,
            "daily_risk_floor_nok": floor,
            "liquid_nok": round(liquid, 2),
            "working_equity_nok": round(equity - secure, 2),
            "riskable_liquid_nok": round(liquid - secure, 2),
        }


def write_bankroll_plan_doc(figs: dict, phase: dict, risk: dict) -> None:
    """Rewrite live numbers in docs/BANKROLL_PLAN.md; preserve ## Manual notes."""
    path = ROOT / "docs" / "BANKROLL_PLAN.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    manual = ""
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if "## Manual notes" in text:
            manual = text.split("## Manual notes", 1)[1]
            manual = "## Manual notes" + manual
    body = f"""# Bankroll plan

**Mode:** classic_skills_bridge  
**Baseline:** {BASELINE:.2f} NOK (era start locked)  
**Equity:** {figs['equity_nok']:.2f} NOK  
**Pending (open risk):** {figs['pending_at_risk_nok']:.2f} NOK  
**Liquid:** {figs['liquid_nok']:.2f} NOK  
**Phase:** {phase['phase_id']} ({phase.get('label', '')})  
**Daily risk cap:** {risk.get('daily_risk_cap_nok')} NOK (remaining {risk.get('remaining_risk_nok')})  
**Equity progress to next phase:** {phase.get('equity_progress_pct', 0)}% → next={phase.get('next_phase_id')} @ {phase.get('next_phase_enter_equity_nok')} NOK  

Auto-updated by `scripts/sync_to_luminant.py`. Do not hand-edit the numbers above.

"""
    if manual:
        body += "\n" + manual.strip() + "\n"
    else:
        body += "\n## Manual notes\n\n(operator notes go here; preserved across sync)\n"
    path.write_text(body, encoding="utf-8")


def write_state(figs: dict, phase: dict) -> dict:
    STATE.mkdir(parents=True, exist_ok=True)
    equity = figs["equity_nok"]
    pending = figs["pending_at_risk_nok"]
    liquid = figs["liquid_nok"]
    settled = figs["settled_count"]
    day = _oslo_day()
    week = _week_id()
    cap = daily_cap(equity, phase)
    remaining = max(0.0, round(cap - pending, 2))
    unit = float(phase["stake_min"])
    portfolio_cap = round(liquid * 0.18, 2)
    portfolio_room = max(0.0, round(portfolio_cap - pending, 2))
    daily_loss = round(max(40.0 * 0.5, equity * 0.04), 2)  # ~4% floor-ish
    skim = _variant_a_secure(equity, pending, phase)
    secure_nok = float(skim["secure_nok"])
    working_eq = float(skim["working_equity_nok"])
    riskable_liq = float(skim["riskable_liquid_nok"])

    bankroll = dict(figs)
    (STATE / "bankroll.json").write_text(
        json.dumps(bankroll, indent=2) + "\n", encoding="utf-8"
    )

    (STATE / "phase.json").write_text(
        json.dumps(phase, indent=2) + "\n", encoding="utf-8"
    )

    prog_01 = phase.get("progress_inside_phase")
    if prog_01 is None and phase.get("equity_progress_pct") is not None:
        prog_01 = round(float(phase["equity_progress_pct"]) / 100.0, 4)

    risk = {
        "date": day,
        "equity_nok": equity,
        "phase_id": phase["phase_id"],
        "phase_hard_id": phase.get("phase_hard_id") or phase["phase_id"],
        "progress_inside_phase": prog_01,
        "daily_risk_cap_nok": cap,
        "daily_risk_pct": phase["daily_risk_pct"],
        "open_pending_risk_nok": pending,
        "remaining_risk_nok": remaining,
        "today_realized_pl_nok": 0.0,
        "stop_day_loss_limit_nok": daily_loss,
        "stopped": False,
        "can_bet": remaining >= 10 and not phase.get("research_only"),
        "reasons": [
            f"classic_bridge: equity {equity:.2f}, pending {pending:.2f}, phase {phase['phase_id']}",
            f"progress_inside_phase={prog_01}",
            "REGIME note: exploration until settled>=40 or equity>=650",
            f"secure Variant A display: band={skim.get('band')} secure={secure_nok:.2f}",
        ],
        "formula": "classic_bridge: remaining=max(0, daily_cap-pending); unit=phase.stake_min",
        "capital_v2_enabled": True,
        "secure_variant": "A",
        "secure_nok": secure_nok,
        "working_equity_nok": working_eq,
        "riskable_liquid_nok": riskable_liq,
        "liquid_start_of_day_nok": liquid,
        "liquid_start_of_week_nok": liquid,
        "unit_size_nok": unit,
        "unit_size_sod_nok": unit,
        "peak_equity_nok": equity,
        "drawdown_from_peak": 0.0,
        "size_mode": "NORMAL",
        "size_mode_capital": "NORMAL",
        "research_only": bool(phase.get("research_only")),
        "high_odds_stress_block": bool(phase.get("high_odds_stress_block")),
        "phase_health": {
            "process_health_until": phase.get("process_health_until"),
            "process_health_action": phase.get("process_health_action"),
            "process_health_reason": phase.get("process_health_reason"),
            "phase_state": phase.get("phase_state") or {},
        },
        "freeze_manual": False,
        "dd_frozen": False,
        "week_id": week,
        "week_realized_pl_nok": 0.0,
        "daily_loss_limit_nok": daily_loss,
        "weekly_loss_limit_nok": round(daily_loss * 2, 2),
        "daily_hard_stopped": False,
        "weekly_hard_stopped": False,
        "portfolio_open_risk_cap_nok": portfolio_cap,
        "portfolio_open_room_nok": portfolio_room,
        "portfolio_open_max_pct": 0.18,
        "phase_remaining_before_portfolio_nok": remaining,
        "min_stake_nok": 10.0,
        "bankroll_regime": "exploration" if settled < 40 and equity < 650 else "survival",
        "bankroll_regime_label": "Exploration" if settled < 40 and equity < 650 else "Survival",
        "regime_open_risk_cap_nok": 50.0 if settled < 40 else 80.0,
        # Place bar = honest EV > 0 (playbook). Do NOT use 0.04 as a hard reject —
        # that emptied research seats ("prefer ≥0.04"). Soft prefer only in UI notes.
        "regime_min_ev": 0.0,
        "regime_prefer_mid_odds": True,
        "regime_settled_count": settled,
        "regime_week_id": week,
        "regime_weekly_explore_used": 0,
        "regime_weekly_explore_max": 2,
        "regime_explore_min_ev": 0.02,
        "regime_explore_prefer_ev": 0.04,  # soft prefer label only, not a hard max/min reject
        "totalgrense_enabled": True,
        "totalgrense_active": False,
        "totalgrense_buffer_nok": 5000.0,
        "daily_totalgrense_remaining": None,
        "monthly_totalgrense_remaining": None,
    }
    (STATE / "risk.json").write_text(
        json.dumps(risk, indent=2) + "\n", encoding="utf-8"
    )

    capital = {
        "schema_version": 1,
        "rule_bundle_version": "br_v2.0.0",
        "secure_nok": secure_nok,
        "secure_variant": "A",
        "secure_band": skim.get("band"),
        "secure_raw_nok": skim.get("secure_raw_nok"),
        "secure_variant_note": (
            "Variant A display: soft skim when equity>=1.25x ref (15% of overage); "
            "hard skim at 1.50x (30%); clamp so liquid-secure >= daily_risk_floor. "
            "No capital_v2 engine apply / unfreeze in classic_skills_bridge."
        ),
        "secure_transfers": [],
        "unit_hwm_reset_equity_nok": BASELINE,
        "secure_lock_settled_count": 0,
        "last_manual_unlock_at": None,
        "secure_unlocks": [],
        "working_equity_nok": working_eq,
        "riskable_liquid_nok": riskable_liq,
        "freeze": {
            "active": False,
            "reason": None,
            "activated_at": None,
            "unfreeze_requires": "manual",
        },
        "day_snapshot": {
            "oslo_date": day,
            "liquid_start_nok": liquid,
            "unit_size_nok": unit,
            "realized_pl_nok": 0.0,
        },
        "week_snapshot": {
            "week_id": week,
            "liquid_start_nok": liquid,
            "unit_size_nok": unit,
            "realized_pl_nok": 0.0,
        },
        "updated_at": _now_iso(),
    }
    (STATE / "capital_segments.json").write_text(
        json.dumps(capital, indent=2) + "\n", encoding="utf-8"
    )

    # Empty / minimal optional SSOT files (coverage_health + deep_queue written in sync())
    for name, content in [
        ("learning.json", {"enabled": True, "groups": {}, "updated_at": _now_iso()}),
        ("learning_proposals.json", {"proposals": []}),
    ]:
        (STATE / name).write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")

    # evidence_links + calibration rewritten later in sync(); ensure files only
    for empty_jsonl in [
        "bet_decisions.jsonl",
        "stake_decisions.jsonl",
        "learning_history.jsonl",
        "control_signals.jsonl",
        "settlement_reviews.jsonl",
        "reasoning_chains.jsonl",
    ]:
        p = STATE / empty_jsonl
        if not p.exists():
            p.write_text("", encoding="utf-8")

    edges = DATA / "edges.jsonl"
    if not edges.exists():
        edges.write_text("", encoding="utf-8")

    status = f"""# NT Status (classic skills bridge → LuminaNT)

## Bankroll
- **Equity**: {equity:.2f} NOK
- Realized P/L: {figs['realized_pl_nok']:+.2f} NOK (baseline {BASELINE:.1f})
- Pending risk: {pending:.2f} NOK
- Liquid: {liquid:.2f} NOK
- Ledger: {figs['total_bets']} bets (classic `nt-betting-tracker/bet_log.csv`)

## Phase
- **{phase['phase_id']}** — {phase['label']}
- Stake band: {phase['stake_min']:.0f}–{phase['stake_max']:.0f} NOK
- Max bets/round: {phase['max_bets_per_round']} | Max doubles: {phase['max_doubles_per_round']}

## Daily risk
- Cap: **{cap:.2f} NOK**
- Open pending: {pending:.2f}
- Remaining today: **{remaining:.2f} NOK**
- Can bet: **{str(risk['can_bet']).capitalize()}**

## Sync
- Updated: {figs['updated_at']}
- Bridge: `scripts/sync_to_luminant.py`
- Grok skills remain source of truth for append/settle via `nt-betting-tracker/scripts/safe_bet_log_edit.py`
"""
    (STATE / "status.md").write_text(status, encoding="utf-8")

    # Mirror bankroll markdown for Lumina paths + classic
    md = CLASSIC_BANKROLL_MD.read_text(encoding="utf-8") if CLASSIC_BANKROLL_MD.exists() else status
    (STATE / "current_bankroll.md").write_text(md, encoding="utf-8")

    summary = STATE / "edges_summary.md"
    if not summary.exists():
        summary.write_text(
            "# Edges summary\n\nClassic mode: see `nt-betting-tracker/sport_edges_and_filters.md`.\n",
            encoding="utf-8",
        )
    return risk


def ensure_place_these() -> None:
    outbox = ROOT / "outbox"
    outbox.mkdir(parents=True, exist_ok=True)
    p = outbox / "PLACE_THESE.md"
    if not p.exists():
        p.write_text(
            "# PLACE_THESE\n\n"
            "Classic skills workflow: confirm bets in Grok, then log via "
            "`nt-betting-tracker/scripts/safe_bet_log_edit.py`.\n"
            "Place on NT manually, then: python run_nt.py place-ack --ids <bet_id>.\n"
            "Engine `python -m nt recommend` is not wired — skills are the sole pick brain.\n",
            encoding="utf-8",
        )


def ensure_docs_stubs() -> None:
    docs = ROOT / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    for name, body in [
        (
            "PHASE_PLAN.md",
            "# Phase plan\n\nUses config.yaml phase ladder. Classic bridge does not run the full engine phase model.\n",
        ),
        # BANKROLL_PLAN.md is live-generated by write_bankroll_plan_doc(); stub only if missing
        (
            "BANKROLL_PLAN.md",
            "# Bankroll plan\n\nBaseline 500 NOK (PC reset 2026-07-28). Equity = 500 + live settled P/L.\n\n"
            "## Manual notes\n\n(operator notes go here; preserved across sync)\n",
        ),
        (
            "LUMINANT_BRIDGE.md",
            "# LuminaNT bridge\n\n"
            "Point LuminaNT **Tracker repository** at:\n\n"
            "`C:\\Users\\Sander\\Documents\\GitHub\\nt-betting-export`\n\n"
            "Requirements met: `config.yaml` + `data/bets.csv` + `data/state/*`.\n\n"
            "After classic log edits, run `python scripts/sync_to_luminant.py` "
            "(automatic from safe_bet_log_edit.py).\n\n"
            "Ops CLI: `python run_nt.py …` (bridge `nt_bridge`). Fidelity matrix: "
            "`docs/LUMINANT_LIMITATIONS.md`. Skills remain sole recommend brain.\n",
        ),
    ]:
        path = docs / name
        if not path.exists():
            path.write_text(body, encoding="utf-8")


def sync() -> dict:
    classic = read_classic_rows()
    rows = classic_to_luminant_rows(classic)
    write_bets_csv(rows)
    figs = figures_from_rows(rows)

    # Calibration first so phase radar gets a real Brier score (not hardcoded 0.5).
    cal_summary: dict | None = None
    try:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from nt_bridge.commands.calibrate import (  # type: ignore
            summarize_calibration,
            write_calibration,
        )

        cal_records = write_calibration()
        cal_summary = summarize_calibration(cal_records)
    except Exception as exc:  # noqa: BLE001
        print(f"calibration rebuild skipped: {exc}", file=sys.stderr)
        cal_path = STATE / "calibration.jsonl"
        if not cal_path.exists():
            STATE.mkdir(parents=True, exist_ok=True)
            cal_path.write_text("", encoding="utf-8")

    _pid, _lab, phase = pick_phase(
        figs["equity_nok"],
        figs["settled_count"],
        rows=rows,
        cal=cal_summary,
    )
    risk = write_state(figs, phase)
    write_bankroll_plan_doc(figs, phase, risk)

    # Learning (mults unlock at n>=min_sample) + shortlist + evidence
    from nt_bridge.learning_mults import (
        flatten_sport_markets,
        history_bucket_snapshot,
        history_signature,
        history_sports_snapshot,
    )

    learning = build_learning_state(rows)
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / "learning.json").write_text(
        json.dumps(learning, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    hist_path = STATE / "learning_history.jsonl"
    sports_tree = learning.get("sports") or {}
    hist_obj = {
        "ts": _now_iso(),
        "n_settled": learning["summary"]["n_settled"],
        "era_roi": learning["summary"]["era_roi"],
        "n_moves": learning["summary"].get("n_moves", 0),
        "sports": history_sports_snapshot(sports_tree),
        # Path-flat for charts: football|Match result (HUB)
        "sport_markets": history_bucket_snapshot(flatten_sport_markets(sports_tree)),
        "bands": history_bucket_snapshot(learning.get("bands") or {}),
    }
    hist_line = json.dumps(hist_obj, ensure_ascii=False)
    prev = hist_path.read_text(encoding="utf-8").strip() if hist_path.exists() else ""
    if not prev:
        hist_path.write_text(hist_line + "\n", encoding="utf-8")
    else:
        lines = prev.splitlines()
        try:
            last_obj = json.loads(lines[-1])
        except json.JSONDecodeError:
            last_obj = {}
        # Append when mult signature changes; else refresh last snapshot
        if history_signature(last_obj) != history_signature(hist_obj):
            lines.append(hist_line)
            lines = lines[-90:]
            hist_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        else:
            lines[-1] = hist_line
            hist_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    proposals = learning.get("proposals_inline") or []
    n_moves = learning["summary"].get("n_moves", 0)
    (STATE / "learning_proposals.json").write_text(
        json.dumps(
            {
                "updated_at": _now_iso(),
                "proposals": proposals,
                "last_batch_summary": (
                    f"n_settled={learning['summary']['n_settled']}; "
                    f"min_sample={MIN_LEARNING_SAMPLE}; n_moves={n_moves}; "
                    f"mults unlock at n>={MIN_LEARNING_SAMPLE}"
                ),
                "last_narrative": [
                    "Skills learning still updates sport_edges_and_filters.md (additive, learn= gate).",
                    (
                        f"Bridge mults unlock at n>={MIN_LEARNING_SAMPLE}: "
                        f"{n_moves} active move(s); proposals status=applied_bridge."
                    ),
                    "Desk-run may scale stake via nt_bridge.learning_mults.suggest_stake_nok (phase 10–12 NOK).",
                ],
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    # Honest skills-mode coverage_health + deep_queue from open pending
    try:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from nt_bridge.skills_state import (  # type: ignore
            build_coverage_health,
            build_deep_queue,
        )

        now = _now_iso()
        day = _oslo_day()
        coverage = build_coverage_health(rows, now_iso=now)
        deep_q = build_deep_queue(rows, day=day, now_iso=now)
        (STATE / "coverage_health.json").write_text(
            json.dumps(coverage, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        (STATE / "deep_queue.json").write_text(
            json.dumps(deep_q, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    except Exception as exc:  # noqa: BLE001
        print(f"skills coverage/deep_queue write skipped: {exc}", file=sys.stderr)

    write_place_these(rows)
    write_evidence_stubs(rows)

    # Calibration already rebuilt before write_state (phase radar needs live score).

    ensure_docs_stubs()
    (ROOT / "artifacts").mkdir(parents=True, exist_ok=True)
    print(
        f"LuminaNT sync OK: bets={len(rows)} equity={figs['equity_nok']:.2f} "
        f"liquid={figs['liquid_nok']:.2f} pending={figs['pending_at_risk_nok']:.2f} "
        f"phase={phase['phase_id']} learning_sports={list(learning.get('sports', {}))} "
        f"→ {BETS_OUT}"
    )
    return figs


if __name__ == "__main__":
    sync()
