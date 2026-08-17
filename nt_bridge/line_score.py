"""Score a board line from odds + rates card.

Need: p0 = 1/odds, λ from the card, EV = p_model × odds − 1.
Get: collect (odds) + rates-prefetch (FotMob / Flashscore / Understat / FBref).
Use: p_model = clip(p0 + Δ_sim) with Δ_sim capped. Do not invent p.

Flashscore / FotMob last-5 GF is quality=medium (Δ_max 0.05), not dead.
λ outside 0.2–4.5 is unused (broken last-5 / wrong sport).
"""
from __future__ import annotations

import math
import re
from typing import Any

from nt_bridge.market_family import GOALS_FAMILIES, infer_family

DELTA_MAX = {"high": 0.08, "medium": 0.05, "low": 0.0, "none": 0.0}


def _poisson_pmf(k: int, lam: float) -> float:
    if lam <= 0:
        return 1.0 if k == 0 else 0.0
    return math.exp(-lam) * (lam**k) / float(math.factorial(k))


def _score_matrix(lam_h: float, lam_a: float, *, max_goals: int = 10) -> list[list[float]]:
    raw: list[list[float]] = []
    total = 0.0
    for i in range(max_goals + 1):
        row = []
        for j in range(max_goals + 1):
            p = _poisson_pmf(i, lam_h) * _poisson_pmf(j, lam_a)
            row.append(p)
            total += p
        raw.append(row)
    if total <= 0:
        return raw
    return [[p / total for p in row] for row in raw]


def _markets_from_matrix(mat: list[list[float]]) -> dict[str, float]:
    n = len(mat)
    p_home = p_draw = p_away = 0.0
    p_over = {0.5: 0.0, 1.5: 0.0, 2.5: 0.0, 3.5: 0.0}
    p_btts_y = 0.0
    for i in range(n):
        for j in range(n):
            p = mat[i][j]
            if i > j:
                p_home += p
            elif i == j:
                p_draw += p
            else:
                p_away += p
            tot = i + j
            for line in p_over:
                if tot > line:
                    p_over[line] += p
            if i >= 1 and j >= 1:
                p_btts_y += p
    p_nd = p_home + p_away
    return {
        "home_win": p_home,
        "draw": p_draw,
        "away_win": p_away,
        "over_0.5": p_over[0.5],
        "under_0.5": 1.0 - p_over[0.5],
        "over_1.5": p_over[1.5],
        "under_1.5": 1.0 - p_over[1.5],
        "over_2.5": p_over[2.5],
        "under_2.5": 1.0 - p_over[2.5],
        "over_3.5": p_over[3.5],
        "under_3.5": 1.0 - p_over[3.5],
        "btts_yes": p_btts_y,
        "btts_no": 1.0 - p_btts_y,
        "dnb_home": (p_home / p_nd) if p_nd > 1e-12 else 0.5,
        "dnb_away": (p_away / p_nd) if p_nd > 1e-12 else 0.5,
    }


def _apply_sim_delta(p0: float, p_sim: float | None, quality: str) -> dict[str, Any]:
    q = str(quality or "none").lower()
    if q not in DELTA_MAX:
        q = "none"
    dmax = DELTA_MAX[q]
    p0v = max(0.0, min(1.0, float(p0)))
    delta_sim = 0.0
    if p_sim is not None and dmax > 0:
        delta_sim = max(-dmax, min(dmax, float(p_sim) - p0v))
    p_model = max(0.0, min(1.0, p0v + delta_sim))
    return {
        "p0": round(p0v, 6),
        "p_sim": None if p_sim is None else round(float(p_sim), 6),
        "quality": q,
        "delta_max": dmax,
        "delta_sim": round(delta_sim, 6),
        "p_model": round(p_model, 6),
    }

_H1_SHARE = 0.45
_LAM_MIN = 0.2
_LAM_MAX = 4.5


def p0_from_odds(odds: float) -> float | None:
    """Market BE. None when odds are not a real price (never store 0 as p0)."""
    try:
        o = float(odds)
    except (TypeError, ValueError):
        return None
    if o <= 1.0:
        return None
    return round(1.0 / o, 6)


def fill_p0(placeable: dict[str, Any]) -> dict[str, Any]:
    """Write a real p0 from odds when missing or zero."""
    pl = dict(placeable)
    p0 = p0_from_odds(pl.get("odds") or 0)
    raw = pl.get("p0")
    try:
        raw_f = float(raw) if raw is not None and raw != "" else None
    except (TypeError, ValueError):
        raw_f = None
    if p0 is not None and (raw_f is None or raw_f <= 0):
        pl["p0"] = p0
    return pl


def lambda_usable(lh: Any, la: Any) -> bool:
    try:
        a, b = float(lh), float(la)
    except (TypeError, ValueError):
        return False
    return _LAM_MIN <= a <= _LAM_MAX and _LAM_MIN <= b <= _LAM_MAX


def rates_quality(card: dict[str, Any] | None) -> str:
    """Mechanical Δ_max bucket from what the card actually holds."""
    if not card:
        return "none"
    us = card.get("understat") if isinstance(card.get("understat"), dict) else {}
    fb = card.get("fbref") if isinstance(card.get("fbref"), dict) else {}
    xg = str(card.get("xg") or "").lower()
    if us.get("home") or us.get("away"):
        return "high" if xg == "ok" else "medium"
    if isinstance(fb.get("home"), dict) and fb["home"].get("xg_pg") is not None:
        return "medium"
    if lambda_usable(card.get("lambda_home"), card.get("lambda_away")):
        return "medium"
    return "none"


def _poisson_cdf_ge(k: int, lam: float) -> float:
    """P(X >= k) for Poisson(lam)."""
    if lam <= 0:
        return 0.0 if k > 0 else 1.0
    # P(X <= k-1)
    acc = 0.0
    term = math.exp(-lam)
    acc += term
    for i in range(1, max(0, k)):
        term *= lam / i
        acc += term
    return max(0.0, min(1.0, 1.0 - acc))


def ou_side(selection: str) -> str | None:
    """Over vs Under from the *outcome*, never from the market label 'over/under'."""
    s = (selection or "").lower()
    side = s.rsplit(":", 1)[-1].strip() if ":" in s else s
    if re.search(r"\bunder\b", side):
        return "under"
    if re.search(r"\bover\b", side):
        return "over"
    return None


def _line_number(selection: str) -> float | None:
    """Prefer the X.5 (or X,5) on the outcome side, not '1.' from '1. omgang'."""
    s = selection or ""
    side = s.rsplit(":", 1)[-1] if ":" in s else s
    for blob in (side, s):
        found = re.findall(r"(\d+[.,]\d+)", blob)
        if found:
            return float(found[-1].replace(",", "."))
    return None


def midband_rank_ev(odds: float, ev: float) -> float:
    """Shortlist/pack sort key. Place bar stays raw EV > 0.

    A +0.05 Δ on 2.80 prints EV=+0.14 and crowds mid-band (1.55–2.40).
    Scale long/short prices toward a 2.05 centre so mid-odds compete.
    """
    try:
        o = float(odds)
        e = float(ev)
    except (TypeError, ValueError):
        return 0.0
    if e <= 0 or o <= 1.0:
        return e if e > 0 else 0.0
    if 1.55 <= o <= 2.40:
        return e
    if o > 2.40:
        return e * min(1.0, 2.05 / o)
    return e * min(1.0, o / 1.55)


def rank_ev_placeable(pl: dict[str, Any]) -> float:
    try:
        odds = float(pl.get("odds") or 0)
    except (TypeError, ValueError):
        odds = 0.0
    ev = None
    try:
        pm = pl.get("p_model")
        if pm is not None and odds > 1:
            ev = float(pm) * odds - 1.0
    except (TypeError, ValueError):
        ev = None
    if ev is None:
        try:
            ev = float(pl.get("EV") or pl.get("ev") or 0)
        except (TypeError, ValueError):
            ev = 0.0
    return midband_rank_ev(odds, ev)


def p_sim_for_selection(
    selection: str,
    *,
    home: str,
    away: str,
    markets: dict[str, float],
    lambda_home: float,
    lambda_away: float,
    cat: str,
) -> float | None:
    s = (selection or "").lower()
    home_l = (home or "").lower()
    away_l = (away or "").lower()
    side = s.rsplit(":", 1)[-1].strip() if ":" in s else s
    side_ou = ou_side(selection)

    if cat in {"1H_HUB", "1H_TOTALS", "1H"} or "1. omgang" in s or "1 omgang" in s:
        mat = _score_matrix(lambda_home * _H1_SHARE, lambda_away * _H1_SHARE)
        markets = _markets_from_matrix(mat)
        if cat == "1H_HUB" or ("hub" in s and "tilbakebetales" not in s):
            cat = "HUB"
        elif "totalt" in s or cat == "1H_TOTALS":
            cat = "TOTALS"
        elif "tilbakebetales" in s:
            cat = "DNB"

    if cat == "BTTS" or "begge lag" in s:
        if "nei" in s or "no" in side:
            return markets["btts_no"]
        return markets["btts_yes"]

    if cat == "DNB" or "tilbakebetales" in s:
        if home_l and home_l.split()[0] in s:
            return markets["dnb_home"]
        if away_l and away_l.split()[0] in s:
            return markets["dnb_away"]
        if home_l and home_l in s:
            return markets["dnb_home"]
        if away_l and away_l in s:
            return markets["dnb_away"]

    if cat == "HUB" or s.startswith("hub"):
        if "uavgjort" in s or side in {"x", "draw"}:
            return markets["draw"]
        if home_l and (home_l in s or home_l.split()[0] in s):
            return markets["home_win"]
        if away_l and (away_l in s or away_l.split()[0] in s):
            return markets["away_win"]

    if cat == "TEAM_TOTALS" or (
        "totalt" in s and (home_l.split()[0] in s or away_l.split()[0] in s)
        and "mål" in s
    ):
        line = _line_number(s)
        if line is None:
            return None
        thresh = int(math.floor(line)) + 1  # Over 1.5 → P(X>=2)
        team_lam = lambda_home
        if away_l and (away_l in s or away_l.split()[0] in s) and not (
            home_l and home_l in s
        ):
            team_lam = lambda_away
        elif home_l and (home_l in s or home_l.split()[0] in s):
            team_lam = lambda_home
        p_over = _poisson_cdf_ge(thresh, team_lam)
        if side_ou == "under":
            return 1.0 - p_over
        if side_ou == "over":
            return p_over
        return None

    if cat == "TOTALS" or "over/under" in s or "over/under" in s.replace(" ", ""):
        line = _line_number(s)
        key = None
        if line is not None and side_ou:
            key = f"{side_ou}_{line:g}"
        if key and key in markets:
            return markets[key]
        if side_ou:
            for n in (2.5, 1.5, 3.5, 0.5):
                token = f"{n:g}"
                if token in s or token.replace(".", ",") in s:
                    return markets[f"{side_ou}_{token}"]
    return None


def _h2h_cap_team_total(
    p_sim: float | None,
    selection: str,
    card: dict[str, Any] | None,
    *,
    fam: str,
    home: str,
    away: str,
) -> float | None:
    """Do not let last-5 λ print +EV on Over 1.5 when H2H never cleared 2 goals."""
    if p_sim is None or not card:
        return p_sim
    if fam != "TEAM_TOTALS" and not (
        "totalt" in (selection or "").lower()
        and ou_side(selection) is not None
        and ((home or "").lower().split()[0] in (selection or "").lower()
             or (away or "").lower().split()[0] in (selection or "").lower())
    ):
        return p_sim
    if ou_side(selection) != "over":
        return p_sim
    line = _line_number(selection)
    if line is None:
        return p_sim
    thresh = int(math.floor(line)) + 1
    sel_l = (selection or "").lower()
    home_l = (home or "").lower()
    away_l = (away or "").lower()
    is_home = bool(home_l and (home_l in sel_l or home_l.split()[0] in sel_l))
    is_away = bool(away_l and (away_l in sel_l or away_l.split()[0] in sel_l))
    if is_away and not (home_l and home_l in sel_l):
        side_home = False
    elif is_home:
        side_home = True
    else:
        return p_sim
    from nt_bridge.h2h_goals import h2h_empirical_over, h2h_never_cleared

    if not h2h_never_cleared(card, home=side_home, thresh=thresh):
        return p_sim
    p_emp = h2h_empirical_over(card, home=side_home, thresh=thresh)
    if p_emp is None:
        return p_sim
    return min(float(p_sim), float(p_emp))


def score_selection(
    selection: str,
    odds: float,
    card: dict[str, Any] | None,
    *,
    cat: str = "",
    markets: dict[str, float] | None = None,
) -> dict[str, Any]:
    p0 = p0_from_odds(odds)
    if p0 is None:
        return {
            "p0": None,
            "p_sim": None,
            "p_model": None,
            "EV": None,
            "quality": "none",
            "delta_max": 0.0,
            "reason": "odds_invalid",
        }
    fam = cat or infer_family(selection)
    q = rates_quality(card)
    p_sim = None
    lh = la = None
    if card and lambda_usable(card.get("lambda_home"), card.get("lambda_away")):
        lh = float(card["lambda_home"])
        la = float(card["lambda_away"])
        if markets is None:
            markets = _markets_from_matrix(_score_matrix(lh, la))
        home = str(card.get("home") or "")
        away = str(card.get("away") or "")
        if (not home or not away) and " - " in str(card.get("match") or ""):
            home, away = [x.strip() for x in str(card["match"]).split(" - ", 1)]
        p_sim = p_sim_for_selection(
            selection,
            home=home,
            away=away,
            markets=markets,
            lambda_home=lh,
            lambda_away=la,
            cat=fam,
        )
        p_sim = _h2h_cap_team_total(
            p_sim, selection, card, fam=fam, home=home, away=away
        )
        if p_sim is None:
            q = "none"
    else:
        q = "none"
    blended = _apply_sim_delta(p0, p_sim, q)
    ev = round(blended["p_model"] * float(odds) - 1.0, 6)
    return {
        **blended,
        "odds": float(odds),
        "EV": ev,
        "cat": fam,
        "lambda_home": lh,
        "lambda_away": la,
    }


def rescore_football_placeable(
    placeable: dict[str, Any], card: dict[str, Any] | None
) -> dict[str, Any]:
    """Overwrite p0 / p_model / EV from the card. Seats cannot invent Δ."""
    pl = fill_p0(placeable)
    sport = str(pl.get("sport") or (card or {}).get("sport") or "").lower()
    if sport and not any(t in sport for t in ("football", "soccer", "fotball")):
        return pl
    sel = str(pl.get("selection") or "")
    fam = str(pl.get("cat") or "")
    inferred = infer_family(sel)
    if inferred in GOALS_FAMILIES:
        fam = inferred
    elif fam not in GOALS_FAMILIES:
        fam = inferred
    if fam not in GOALS_FAMILIES and fam != "1H":
        return pl
    if fam == "1H":
        fam = inferred if inferred in GOALS_FAMILIES else "DNB" if "tilbakebetales" in sel.lower() else fam
    scored = score_selection(
        str(pl.get("selection") or ""),
        float(pl.get("odds") or 0),
        card,
        cat=fam,
    )
    if scored.get("p0") is None or scored.get("p_model") is None:
        return pl
    pl["p0"] = scored["p0"]
    pl["p_model"] = scored["p_model"]
    pl["EV"] = scored["EV"]
    pl["p_sim"] = scored.get("p_sim")
    pl["p_model_source"] = "p0_plus_capped_sim"
    pl["blend_quality"] = scored.get("quality")
    if scored.get("lambda_home") is not None:
        pl.setdefault("lambda_home", scored["lambda_home"])
        pl.setdefault("lambda_away", scored["lambda_away"])
    notes = str(pl.get("notes") or "")
    token = (
        f"p0={scored['p0']}; p_model={scored['p_model']}; EV={scored['EV']:+.4f}; "
        f"quality={scored.get('quality')}; p_model_source=p0_plus_capped_sim"
    )
    if "p_model_source=p0_plus_capped_sim" not in notes:
        pl["notes"] = (notes + "; " + token).strip("; ").strip()
    return pl
