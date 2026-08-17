"""Quality mode multi-factor shortlist + research contract."""
from __future__ import annotations

from nt_bridge.quality_mode import (
    CORE_FAMILIES,
    SUSPENDED_FAMILIES,
    append_enforceable_rule,
    enforce_core_share,
    evidence_floor_reason,
    family_is_banned,
    quality_mode_active,
    score_candidate,
    set_quality_mode,
)
from nt_bridge.research_contract import validate_placeable, validate_seat_payload


def test_quality_mode_default_on(tmp_path, monkeypatch):
    # default constant True
    assert quality_mode_active() is True


def test_exactsets_not_parked_by_quality_mode():
    s = score_candidate(
        family="ExactSets",
        odds=2.4,
        p_model=0.50,
        data_quality="partial",
        quality_mode=True,
    )
    # Family stays eligible; score is honest EV (0.50*2.4-1=0.20)
    assert s.reject_reason != "suspended_family_quality_mode"
    assert "suspended" not in (s.reject_reason or "")
    assert s.score > 0
    assert s.score == round(0.50 * 2.4 - 1.0, 6)
    assert abs(s.rough_ev - 0.20) < 1e-9


def test_core_hub_with_full_data_scores():
    s = score_candidate(
        family="HUB",
        odds=2.0,
        p_model=0.55,
        data_quality="full",
        quality_mode=True,
    )
    assert s.core is True
    assert s.score > 0
    assert abs(s.rough_ev - 0.1) < 1e-9  # 0.55*2-1


def test_prior_only_hub_fail_closed(tmp_path, monkeypatch):
    from nt_bridge import quality_mode as qm

    # Isolate from live data/state/enforceable_filters.json
    monkeypatch.setattr(qm, "ENFORCEABLE_RULES_PATH", tmp_path / "enf.json")
    s = score_candidate(
        family="HUB",
        odds=2.0,
        p_model=0.55,
        data_quality="prior_only",
        quality_mode=True,
        sport="football",
    )
    assert s.score == 0.0
    assert "prior_only" in s.reject_reason


def test_prior_only_non_football_ml_survives():
    s = score_candidate(
        family="ML",
        odds=2.0,
        p_model=0.55,
        data_quality="prior_only",
        quality_mode=True,
        sport="Tennis",
    )
    assert s.score == round(0.55 * 2.0 - 1.0, 6)
    assert "prior_only" not in (s.reject_reason or "")


def test_core_share_gate():
    cands = []
    for i, fam in enumerate(["HUB", "BTTS", "TOTALS", "ExactSets", "HC", "GAMES"]):
        sc = score_candidate(
            family=fam if fam != "ExactSets" else "TEAM_TOTALS",
            odds=2.0,
            p_model=0.55,
            data_quality="full",
            quality_mode=True,
        )
        sc.match = f"M{i}"
        sc.selection = fam
        sc.family = fam if fam in CORE_FAMILIES or fam == "TEAM_TOTALS" else fam
        # force TEAM as non-core-ish for share test
        if fam in ("HC", "GAMES"):
            sc.core = False
            sc.score = 0.05
            sc.suspended = False
            sc.reject_reason = ""
        cands.append(sc)
    # rebuild with known cores
    cores = []
    for i in range(5):
        sc = score_candidate(
            family="HUB",
            odds=2.0,
            p_model=0.56,
            data_quality="full",
            quality_mode=True,
        )
        sc.match = f"C{i}"
        sc.selection = "HUB"
        cores.append(sc)
    thin = score_candidate(
        family="TEAM_TOTALS",
        odds=2.0,
        p_model=0.60,
        data_quality="full",
        quality_mode=True,
    )
    thin.match = "thin"
    thin.selection = "TT"
    thin.core = False
    accepted, rejects = enforce_core_share(cores + [thin], min_core_share=0.70, max_n=6)
    # Core share is a preference, not a reject — data-backed exotic stays
    assert any(a.match == "thin" for a in accepted)
    assert not any(r.get("reason") == "core_share_gate" for r in rejects)


def test_enforce_core_share_ranks_midband_ahead_of_capped_280():
    longshot = score_candidate(
        family="HUB",
        odds=2.8,
        p_model=0.407143,
        data_quality="full",
        quality_mode=True,
        match="Belconnen",
        selection="HUB: Belconnen United",
    )
    mid = score_candidate(
        family="HUB",
        odds=2.3,
        p_model=0.484783,
        data_quality="full",
        quality_mode=True,
        match="Maitland",
        selection="HUB: Edgeworth FC",
    )
    accepted, _ = enforce_core_share([longshot, mid], max_n=1)
    assert len(accepted) == 1
    assert accepted[0].match == "Maitland"


def test_1h_dnb_with_lambda_but_no_p_sim_is_missing_evidence():
    reason = evidence_floor_reason(
        {
            "match": "Houston Dynamo - Los Angeles Galaxy",
            "selection": "1. omgang - uavgjort tilbakebetales: Los Angeles Galaxy",
            "odds": 2.8,
            "p0": 0.357143,
            "p_model": 0.407143,
            "EV": 0.14,
            "cat": "1H",
            "sport": "football",
            "lambda_home": 1.559,
            "lambda_away": 1.486,
            "p_sim": None,
            "notes": "sources=https://www.flashscore.com/match/x/",
        }
    )
    assert reason == "missing_evidence"


def test_enforceable_ban_roundtrip(tmp_path, monkeypatch):
    from nt_bridge import quality_mode as qm

    monkeypatch.setattr(qm, "ENFORCEABLE_RULES_PATH", tmp_path / "enf.json")
    append_enforceable_rule(
        family="ExactSets",
        action="ban",
        reason="negative calibration n=14",
        until_n=30,
        source_settle="2026-08-12",
    )
    banned, reason = family_is_banned("ExactSets", n_family=10)
    assert banned is True
    assert "calibration" in reason or "negative" in reason


def test_research_contract_drops_prior_only_goals():
    payload = {
        "placeables": [
            {
                "match": "A vs B",
                "selection": "HUB: A",
                "odds": 2.0,
                "stake": 10,
                "p0": 0.5,
                "p_model": 0.55,
                "EV": 0.1,
                "cat": "HUB",
                "data_quality": "prior_only",
                "cannot_estimate_rates": True,
                "sources_ranked": ["https://example.com/match"],
                "form_last_5": "WWDLW",
                "injury_lineup": [],
                "injury_conf": "none",
            }
        ],
        "rejects": [],
    }
    r = validate_seat_payload(payload, quality_mode=True)
    assert r.placeables_kept == []
    assert r.placeables_dropped


def test_research_contract_keeps_full_rates():
    pl = {
        "match": "A vs B",
        "selection": "Begge lag scorer: Ja",
        "odds": 1.9,
        "stake": 10,
        "p0": 0.526,
        "p_model": 0.55,
        "EV": 0.045,
        "cat": "BTTS",
        "data_quality": "full",
        "lambda_home": 1.5,
        "lambda_away": 1.2,
        "sources_ranked": [
            {"url": "https://fbref.com/en/matches/abc", "rank": 1},
            {"url": "https://www.transfermarkt.com/x/verletzungen", "rank": 2},
        ],
        "form_last_5": {"home": "WWDLW", "away": "LDWDL"},
        "injury_lineup": [{"player": "X", "status": "out", "source": "tm", "date": "2026-08-10"}],
        "injury_conf": "dual",
        "xg": "ok",
    }
    errs = validate_placeable(pl, sport="football")
    # may still warn missing but not hard missing rates
    assert "missing_lambda_or_xg_or_cannot_estimate" not in errs
    assert "prior_only_football_goals" not in errs


def test_require_full_data_enforceable(tmp_path, monkeypatch):
    from nt_bridge import quality_mode as qm

    monkeypatch.setattr(qm, "ENFORCEABLE_RULES_PATH", tmp_path / "enf.json")
    append_enforceable_rule(
        family="TOTALS",
        action="require_full_data",
        reason="thin calibration on O/U",
        until_n=20,
    )
    s = score_candidate(
        family="TOTALS",
        odds=1.9,
        p_model=0.55,
        data_quality="partial",
        quality_mode=True,
    )
    # Learning require_full_data is not applied on the desk path
    assert "require_full_data" not in (s.reject_reason or "")
    assert s.score > 0
    s_full = score_candidate(
        family="TOTALS",
        odds=1.9,
        p_model=0.55,
        data_quality="full",
        quality_mode=True,
    )
    assert s_full.score > 0
    from nt_bridge.quality_mode import family_requires_full_data

    req, _ = family_requires_full_data("TOTALS", 5)
    assert req is True


def test_research_contract_pure_no_mutation():
    pl = {
        "match": "A vs B",
        "selection": "HUB: A",
        "odds": 2.0,
        "stake": 10,
        "p0": 0.5,
        "p_model": 0.55,
        "ev": 0.1,  # alias only
        "cat": "HUB",
        "lambda_home": 1.6,
        "lambda_away": 1.1,
        "sources_ranked": [{"url": "https://fbref.com/en/x", "rank": 1}],
        "form_last_5": "WWDLW",
        "injury_lineup": [],
        "injury_conf": "none",
    }
    before = dict(pl)
    from nt_bridge.research_contract import normalize_placeable

    cleaned = normalize_placeable(pl)
    assert pl == before  # input untouched
    assert cleaned.get("EV") == 0.1
    assert "EV" not in pl


def test_desk_pipeline_drops_prior_only():
    from nt_bridge.desk.shortlist_pipeline import run_shortlist_pipeline

    placeables = [
        {
            "match": "Weak vs Soft",
            "selection": "HUB: Weak",
            "odds": 2.1,
            "stake": 10,
            "p0": 0.48,
            "p_model": 0.52,
            "EV": 0.09,
            "cat": "HUB",
            "data_quality": "prior_only",
            "sport": "football",
        },
        {
            "match": "Strong vs Soft",
            "selection": "Over/Under 2.5: Over 2.5",
            "odds": 1.95,
            "stake": 10,
            "p0": 0.51,
            "p_model": 0.55,
            "EV": 0.07,
            "cat": "TOTALS",
            "data_quality": "full",
            "lambda_home": 1.8,
            "lambda_away": 1.0,
            "sport": "football",
            "home": "Strong",
            "away": "Soft",
            "sources_ranked": [
                {"url": "https://fbref.com/en/matches/x", "rank": 1},
            ],
            "form_last_5": "WWDLW",
            "injury_lineup": [],
            "injury_conf": "none",
        },
    ]
    r = run_shortlist_pipeline(
        placeables=placeables,
        run_match_sim=True,
        write_sim=False,
        n_trials=500,
        seed=1,
        max_n=10,
        run_id="test_pipeline",
    )
    assert r.ok is True
    # prior_only goals must not survive
    assert not any(
        (p.get("data_quality") == "prior_only") for p in r.placeables
    )
    assert any("prior_only" in str(x.get("reason") or "") for x in r.rejects) or all(
        p.get("match") != "Weak vs Soft" for p in r.placeables
    )


def test_placeability_partial_11_uninformative():
    from nt_bridge.match_sim.placeability import assess_placeability

    p = assess_placeability(
        data_quality="partial",
        lambda_home=1.35,
        lambda_away=1.35,
        top_scorelines=[{"score": "1-1", "p": 0.12}],
    )
    assert p.placeable is False
    assert p.uninformative is True
    assert p.reasons
