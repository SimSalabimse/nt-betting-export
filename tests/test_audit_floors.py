"""G9: unaddressed fav-vs-H2H-dog and invented H2H n are no_honest_ev."""
from __future__ import annotations

from nt_bridge.desk.shortlist_pipeline import _score_placeables
from nt_bridge.quality_mode import evidence_floor_reason
from nt_bridge.research_contract import validate_placeable, validate_seat_payload


def _tauson_placeable(**kw):
    p0 = 1.0 / 2.75
    pm = 0.4136
    pl = {
        "match": "Noskova L. - Tauson C.",
        "selection": "Vinner: Tauson, Clara",
        "odds": 2.75,
        "stake": 10,
        "p0": p0,
        "p_model": pm,
        "EV": pm * 2.75 - 1.0,
        "cat": "ML",
        "sport": "Tennis",
        "home": "Noskova, Linda",
        "away": "Tauson, Clara",
        "h2h_n_deduped": 2,
        "three_set_n": 2,
        "notes": "sources=https://www.flashscore.com/match/tauson/",
        "form_last_5": {"home": "WLWWW", "away": "WLLLW"},
        "form_home": {"last": "WLWWW"},
        "form_away": {"last": "WLLLW"},
        "blocking_by_side": {
            "h2h_dog": ["favorite_vs_h2h_dog"],
            "h2h_leader": ["h2h_vs_form_conflict"],
            "favorite": [],
        },
        "ml_pair": {
            "ok": True,
            "favorite": "Noskova, Linda",
            "h2h_leader": "Tauson, Clara",
            "h2h_dog": "Tauson, Clara",
            "home_odds": 1.42,
            "away_odds": 2.75,
            "market": "Vinner",
        },
    }
    pl.update(kw)
    return pl


def test_g9_tauson_unaddressed_is_no_honest_ev():
    pl = _tauson_placeable()
    assert "addressed_flags" not in pl
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_resolution_reject_on_placeable_drops():
    pl = _tauson_placeable(
        addressed_flags={
            "favorite_vs_h2h_dog": {"resolution": "reject", "basis": "form"},
            "h2h_vs_form_conflict": {"resolution": "reject", "basis": "form"},
        }
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_basis_form_dog_weaker_than_favorite_drops():
    pl = _tauson_placeable(
        blocking_by_side={
            "h2h_dog": ["favorite_vs_h2h_dog"],
            "h2h_leader": [],
            "favorite": [],
        },
        addressed_flags={
            "favorite_vs_h2h_dog": {"resolution": "place_h2h_dog", "basis": "form"},
        },
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_form_conflict_place_leader_basis_form_drops():
    pl = _tauson_placeable(
        addressed_flags={
            "favorite_vs_h2h_dog": {
                "resolution": "place_h2h_dog",
                "basis": "injury",
            },
            "h2h_vs_form_conflict": {"resolution": "place_leader", "basis": "form"},
        },
        injury_conf="dual",
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_basis_surface_drops():
    pl = _tauson_placeable(
        blocking_by_side={
            "h2h_dog": ["favorite_vs_h2h_dog"],
            "h2h_leader": [],
            "favorite": [],
        },
        addressed_flags={
            "favorite_vs_h2h_dog": {
                "resolution": "place_h2h_dog",
                "basis": "surface",
            },
        },
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_invented_rank_home_on_placeable_drops():
    pl = _tauson_placeable(
        rank_home=42,
        rank_away=8,
        blocking_by_side={
            "h2h_dog": ["favorite_vs_h2h_dog"],
            "h2h_leader": [],
            "favorite": [],
        },
        addressed_flags={
            "favorite_vs_h2h_dog": {"resolution": "place_h2h_dog", "basis": "rank"},
        },
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_prematch_live_state_drops():
    pl = _tauson_placeable(
        blocking_by_side={
            "h2h_dog": ["favorite_vs_h2h_dog"],
            "h2h_leader": [],
            "favorite": [],
        },
        addressed_flags={
            "favorite_vs_h2h_dog": {
                "resolution": "place_h2h_dog",
                "basis": "live_state",
            },
        },
    )
    assert "is_live" not in pl
    assert evidence_floor_reason(pl) == "no_honest_ev"
    pl["is_live"] = False
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_live_state_ok_for_fav_vs_dog_not_form_conflict():
    fav_only = _tauson_placeable(
        is_live=True,
        blocking_by_side={
            "h2h_dog": ["favorite_vs_h2h_dog"],
            "h2h_leader": [],
            "favorite": [],
        },
        addressed_flags={
            "favorite_vs_h2h_dog": {
                "resolution": "place_h2h_dog",
                "basis": "live_state",
            },
        },
    )
    assert evidence_floor_reason(fav_only) == ""

    dual = _tauson_placeable(
        is_live=True,
        addressed_flags={
            "favorite_vs_h2h_dog": {
                "resolution": "place_h2h_dog",
                "basis": "live_state",
            },
            "h2h_vs_form_conflict": {"resolution": "place_leader", "basis": "form"},
        },
    )
    assert evidence_floor_reason(dual) == "no_honest_ev"

    dual_ok = _tauson_placeable(
        is_live=True,
        addressed_flags={
            "favorite_vs_h2h_dog": {
                "resolution": "place_h2h_dog",
                "basis": "live_state",
            },
            "h2h_vs_form_conflict": {
                "resolution": "place_leader",
                "basis": "live_state",
            },
        },
    )
    assert evidence_floor_reason(dual_ok) == ""


def test_noskova_favorite_not_blocked():
    pl = _tauson_placeable(
        selection="Vinner: Noskova, Linda",
        odds=1.42,
        p0=1.0 / 1.42,
        p_model=0.7546,
        EV=0.7546 * 1.42 - 1.0,
    )
    assert evidence_floor_reason(pl) == ""


def test_exactsets_not_blocked_by_fav_vs_dog():
    pl = _tauson_placeable(
        selection="Eksakt antall sett (best av 3): 3",
        cat="ExactSets",
        three_set_n=6,
        three_set_rate=0.5,
        h2h_bo3=6,
        p_model=0.45,
        EV=0.45 * 2.75 - 1.0,
    )
    assert evidence_floor_reason(pl) == ""


def test_football_hub_dog_lambda_not_dropped():
    pl = {
        "match": "Lommel - Charleroi",
        "selection": "HUB: Charleroi",
        "odds": 2.75,
        "stake": 10,
        "p0": 1.0 / 2.75,
        "p_model": 0.4136,
        "EV": 0.4136 * 2.75 - 1.0,
        "cat": "HUB",
        "sport": "Football",
        "home": "Lommel",
        "away": "Charleroi",
        "lambda_home": 1.4,
        "lambda_away": 1.2,
        "notes": "sources=https://www.fotmob.com/matches/x",
        "h2h_n_deduped": 2,
        "blocking_by_side": {},
        "ml_pair": {
            "ok": True,
            "favorite": "Lommel",
            "h2h_dog": "Charleroi",
            "h2h_leader": "Charleroi",
            "home_odds": 1.42,
            "away_odds": 2.75,
        },
        "audit_flags": ["favorite_vs_h2h_dog"],
    }
    assert evidence_floor_reason(pl) == ""


def test_h2h_n_used_exceeds_deduped_drops():
    pl = _tauson_placeable(
        h2h_n_used=4,
        h2h_n_deduped=2,
        blocking_by_side={"h2h_dog": [], "h2h_leader": [], "favorite": []},
    )
    assert evidence_floor_reason(pl) == "no_honest_ev"


def test_ev_machine_zero_is_not_no_honest_ev():
    pl = _tauson_placeable(
        ev_machine=0,
        blocking_by_side={"h2h_dog": [], "h2h_leader": [], "favorite": []},
    )
    assert evidence_floor_reason(pl) == ""


def test_contract_h2h_n_exceeds_is_hard_when_both_ints():
    pl = _tauson_placeable(h2h_n_used=4, h2h_n_deduped=2)
    errs = validate_placeable(pl, sport="Tennis")
    assert "h2h_n_exceeds_card" in errs
    r = validate_seat_payload({"placeables": [pl]}, quality_mode=True)
    assert r.placeables_dropped
    assert any("h2h_n_exceeds_card" in str(d.get("contract_errors")) for d in r.placeables_dropped)


def test_contract_unaddressed_flag_is_warning_not_hard():
    pl = _tauson_placeable(
        form_last_5="WLWWW",
        injury_lineup=[],
        injury_conf="none",
        data_quality="partial",
        sources_ranked=[{"url": "https://www.flashscore.com/match/x", "rank": 1}],
    )
    errs = validate_placeable(pl, sport="Tennis")
    assert "unaddressed_blocking_flag" in errs
    r = validate_seat_payload({"placeables": [pl]}, quality_mode=True)
    assert any(p.get("selection") == pl["selection"] for p in r.placeables_kept)
    assert "unaddressed_blocking_flag" in r.warnings


def test_contract_without_card_fields_still_passes():
    pl = {
        "match": "A vs B",
        "selection": "Vinner: A",
        "odds": 2.0,
        "stake": 10,
        "p0": 0.5,
        "p_model": 0.55,
        "EV": 0.1,
        "cat": "ML",
        "sport": "Tennis",
        "data_quality": "partial",
        "sources_ranked": [{"url": "https://www.flashscore.com/match/x", "rank": 1}],
        "form_last_5": "WWDLW",
        "injury_lineup": [],
        "injury_conf": "none",
    }
    errs = validate_placeable(pl, sport="Tennis")
    assert "h2h_n_exceeds_card" not in errs
    assert "unaddressed_blocking_flag" not in errs
    r = validate_seat_payload({"placeables": [pl]}, quality_mode=True)
    assert r.placeables_kept


def test_score_placeables_reject_includes_audit_fields():
    pl = _tauson_placeable()
    _scored, rejects = _score_placeables([pl])
    assert rejects
    row = rejects[0]
    assert row["reason"] == "no_honest_ev"
    assert "favorite_vs_h2h_dog" in (row.get("blocking_flags") or [])
    assert row.get("h2h_n_deduped") == 2
    assert "h2h_n_used" in row
    assert "addressed_flags" in row
