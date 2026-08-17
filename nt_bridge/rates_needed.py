"""Plan required match facts from the *collection*, then audit cards.

Collect odds first → know which events exist → require fields per sport →
prefetch those → report holes. Scoring must not pretend a hole is evidence.
"""
from __future__ import annotations

from typing import Any

from nt_bridge.board_coverage import _is_football, event_key
from nt_bridge.h2h_goals import team_h2h_gf


def needed_fields(event: dict[str, Any]) -> list[str]:
    sport = str(event.get("sport") or "").lower()
    if _is_football(str(event.get("sport") or "")):
        return ["lambda_or_xg", "form", "h2h_scores"]
    if "tennis" in sport:
        return ["h2h_or_form"]
    if "baseball" in sport:
        return ["starter"]
    if any(t in sport for t in ("lol", "league of legends", "counter-strike", "cs2", "dota")):
        return ["match_page"]
    if "basket" in sport:
        return ["record"]
    return ["identity"]


def _has_lambda_or_xg(card: dict[str, Any]) -> bool:
    try:
        lh, la = float(card.get("lambda_home")), float(card.get("lambda_away"))
        if 0.2 <= lh <= 4.5 and 0.2 <= la <= 4.5:
            return True
    except (TypeError, ValueError):
        pass
    us = card.get("understat") if isinstance(card.get("understat"), dict) else {}
    return bool(us.get("home") or us.get("away"))


def _has_form(card: dict[str, Any]) -> bool:
    for k in ("form_home", "form_away"):
        f = card.get(k)
        if isinstance(f, dict) and (f.get("last") or f.get("gf_pg") is not None):
            return True
        if isinstance(f, str) and f.strip():
            return True
    return False


def _has_h2h_scores(card: dict[str, Any]) -> bool:
    return len(team_h2h_gf(card, home=True)) >= 2 or len(team_h2h_gf(card, home=False)) >= 2


def field_present(card: dict[str, Any] | None, field: str) -> bool:
    if not card:
        return False
    if field == "lambda_or_xg":
        return _has_lambda_or_xg(card)
    if field == "form":
        return _has_form(card)
    if field == "h2h_scores":
        return _has_h2h_scores(card)
    if field == "h2h_or_form":
        h2h = card.get("h2h") if isinstance(card.get("h2h"), dict) else {}
        return _has_form(card) or int(h2h.get("played") or h2h.get("h2h_n") or 0) >= 2
    if field == "starter":
        mlb = card.get("mlb") if isinstance(card.get("mlb"), dict) else {}
        return bool(
            card.get("starter")
            or card.get("starter_name")
            or card.get("starter_home")
            or mlb.get("home_sp")
            or mlb.get("away_sp")
            or mlb.get("home_pitcher")
            or mlb.get("away_pitcher")
            or mlb.get("probable")
        )
    if field == "match_page":
        liq = card.get("liquipedia") if isinstance(card.get("liquipedia"), dict) else {}
        if liq.get("url"):
            return True
        for s in card.get("sources") or []:
            u = str(s.get("url") if isinstance(s, dict) else s or "").lower()
            if "liquipedia" in u or "hltv.org/matches" in u:
                return True
        return False
    if field == "record":
        espn = card.get("espn") if isinstance(card.get("espn"), dict) else {}
        return bool(espn.get("home_record") or espn.get("away_record") or _has_form(card))
    if field == "identity":
        return bool(card.get("event_key") or card.get("match"))
    return False


def plan_needed(events: list[dict[str, Any]]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for ev in events:
        out[event_key(ev)] = needed_fields(ev)
    return out


def audit_cards(
    events: list[dict[str, Any]],
    cards: list[dict[str, Any]],
) -> dict[str, Any]:
    by_key = {c.get("event_key"): c for c in cards if c.get("event_key")}
    missing: list[dict[str, Any]] = []
    n_need = 0
    n_got = 0
    for ev in events:
        key = event_key(ev)
        need = needed_fields(ev)
        n_need += len(need)
        card = by_key.get(key)
        holes = [f for f in need if not field_present(card, f)]
        n_got += len(need) - len(holes)
        if holes:
            missing.append(
                {
                    "event_key": key,
                    "sport": ev.get("sport"),
                    "match": ev.get("event") or ev.get("name"),
                    "missing": holes,
                    "ok": bool(card and card.get("ok")),
                    "provider": (card or {}).get("provider"),
                }
            )
    return {
        "n_events": len(events),
        "n_fields_needed": n_need,
        "n_fields_got": n_got,
        "n_events_with_holes": len(missing),
        "missing": missing,
    }


def main(argv: list[str] | None = None) -> int:
    import argparse
    import json
    from pathlib import Path

    from nt_bridge.board_coverage import load_collection_payload

    p = argparse.ArgumentParser(description="Plan required match facts, then audit a rates file.")
    p.add_argument("--collection", required=True)
    p.add_argument("--rates", default=None, help="Existing rates JSON to audit (optional)")
    args = p.parse_args(argv)
    events, _meta = load_collection_payload(args.collection)
    plan = plan_needed(events)
    out: dict[str, Any] = {"n_events": len(events), "plan_n": len(plan)}
    if args.rates:
        payload = json.loads(Path(args.rates).read_text(encoding="utf-8"))
        out["audit"] = audit_cards(events, payload.get("cards") or [])
    else:
        out["plan_sample"] = {k: plan[k] for k in list(plan)[:8]}
    print(json.dumps(out, indent=2, ensure_ascii=False)[:20000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
