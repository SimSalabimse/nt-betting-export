"""Copy non-football card facts onto the keys the evidence floor reads.

Seats put H2H / pace / pitchers in notes. Pipeline only sees typed fields
(starter, pace, three_set_rate). Derive those from the rates card so
tennis / MLB / WNBA do not die as missing_evidence when the card already
has the number.
"""
from __future__ import annotations

from typing import Any

from nt_bridge.h2h_goals import team_h2h_gf

# Keys attach_rates copies onto every placeable when present on the card.
SPECIALTY_COPY_KEYS = (
    "sport",
    "starter",
    "starter_name",
    "starter_home",
    "starter_away",
    "starter_era",
    "pace",
    "pace_number",
    "implied_total",
    "team_total",
    "season_total",
    "three_set_rate",
    "three_set_n",
    "h2h_bo3",
    "exact_sets_rate",
    "hold_serve",
    "hold_serve_n",
    "lambda_1h_home",
    "lambda_1h_away",
    "h2h_n_raw",
    "h2h_n_deduped",
    "audit_flags",
    "blocking_by_side",
    "ml_pair",
    "is_live",
)


def _as_float(v: Any) -> float | None:
    if v is None or v == "" or isinstance(v, bool):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def starter_from_mlb(card: dict[str, Any] | None) -> dict[str, Any]:
    """Normalize statsapi names onto floor keys + mlb.home_sp aliases."""
    if not card:
        return {}
    mlb = dict(card.get("mlb") or {}) if isinstance(card.get("mlb"), dict) else {}
    hp = (
        mlb.get("home_pitcher")
        or mlb.get("home_sp")
        or card.get("starter_home")
        or card.get("home_pitcher")
    )
    ap = (
        mlb.get("away_pitcher")
        or mlb.get("away_sp")
        or card.get("starter_away")
        or card.get("away_pitcher")
    )
    if isinstance(hp, str):
        hp = hp.strip() or None
    if isinstance(ap, str):
        ap = ap.strip() or None
    if not hp and not ap:
        return {}
    if hp:
        mlb["home_pitcher"] = hp
        mlb["home_sp"] = hp
    if ap:
        mlb["away_pitcher"] = ap
        mlb["away_sp"] = ap
    mlb["probable"] = True
    name = hp or ap
    out: dict[str, Any] = {
        "mlb": mlb,
        "starter": name,
        "starter_name": name,
        "starter_home": hp,
        "starter_away": ap,
    }
    eras = [_as_float(mlb.get("home_era")), _as_float(mlb.get("away_era"))]
    eras = [e for e in eras if e is not None]
    if eras:
        out["starter_era"] = round(sum(eras) / len(eras), 3)
    return out


def implied_total_from_card(card: dict[str, Any] | None) -> float | None:
    """Season GF/pg sum, else mean H2H combined score."""
    if not card:
        return None
    fh = card.get("form_home") if isinstance(card.get("form_home"), dict) else {}
    fa = card.get("form_away") if isinstance(card.get("form_away"), dict) else {}
    hg = _as_float(fh.get("gf_pg"))
    ag = _as_float(fa.get("gf_pg"))
    if hg is not None and ag is not None:
        return round(hg + ag, 3)
    home_g = team_h2h_gf(card, home=True)
    away_g = team_h2h_gf(card, home=False)
    n = min(len(home_g), len(away_g))
    if n < 3:
        return None
    tot = sum(home_g[i] + away_g[i] for i in range(n))
    return round(tot / n, 3)


def tennis_set_rates(card: dict[str, Any] | None) -> dict[str, Any]:
    """BO3 3-set rate from Flashscore set counts on the H2H card."""
    if not card:
        return {}
    h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
    hg = h2h.get("home_gf") if isinstance(h2h.get("home_gf"), list) else []
    ag = h2h.get("away_gf") if isinstance(h2h.get("away_gf"), list) else []
    pairs: list[tuple[int, int]] = []
    for a, b in zip(hg, ag):
        ha, aa = _as_float(a), _as_float(b)
        if ha is None or aa is None:
            continue
        # Tennis sets are 0–3; skip basketball/football leaks.
        if ha > 3.5 or aa > 3.5:
            return {}
        pairs.append((int(ha), int(aa)))
    if len(pairs) < 2:
        return {}
    three = sum(1 for a, b in pairs if a + b >= 3)
    rate = round(three / len(pairs), 4)
    n = len(pairs)
    return {
        "three_set_rate": rate,
        "exact_sets_rate": rate,
        "h2h_bo3": n,
        "three_set_n": n,
    }


def finalize_specialty_cards(cards: list[dict[str, Any]]) -> None:
    """Write floor keys onto each non-football card (mutates in place)."""
    for c in cards:
        if not isinstance(c, dict):
            continue
        sport = str(c.get("sport") or "").lower()
        starter = starter_from_mlb(c)
        if starter:
            mlb = starter.pop("mlb", None)
            c.update(starter)
            if mlb:
                c["mlb"] = mlb
        if "tennis" in sport:
            c.update(tennis_set_rates(c))
            continue
        implied = implied_total_from_card(c)
        if implied is not None:
            c["implied_total"] = implied
            if any(t in sport for t in ("basket", "nba", "wnba")):
                c.setdefault("pace", implied)
                c.setdefault("pace_number", implied)


def copy_specialty_onto_placeable(
    placeable: dict[str, Any], card: dict[str, Any] | None
) -> dict[str, Any]:
    pl = dict(placeable)
    if not card:
        return pl
    if not pl.get("sport") and card.get("sport"):
        pl["sport"] = card.get("sport")
    for k in SPECIALTY_COPY_KEYS:
        if k == "sport":
            continue
        if k == "is_live":
            if "is_live" not in pl and "is_live" in card:
                pl["is_live"] = bool(card.get("is_live"))
            continue
        if k in {"blocking_by_side", "ml_pair", "audit_flags"}:
            if pl.get(k) is None and card.get(k) is not None:
                pl[k] = card.get(k)
            continue
        if pl.get(k) in (None, "", []) and card.get(k) not in (None, "", []):
            pl[k] = card.get(k)
    return pl
