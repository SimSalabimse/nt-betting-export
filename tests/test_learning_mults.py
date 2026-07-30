"""Learning mult unlock + stake suggestion + sport×market tree."""
from __future__ import annotations

from nt_bridge.learning_mults import (
    build_multiplier_moves,
    build_proposals,
    enrich_bucket,
    flatten_sport_markets,
    history_signature,
    history_sports_snapshot,
    mults_from_roi,
    resolve_mults,
    suggest_stake_nok,
)


def test_thin_sample_locked():
    assert mults_from_roi(0.5, n=5) == (1.0, 0.0)
    assert mults_from_roi(-0.5, n=9) == (1.0, 0.0)


def test_stable_roi_bands():
    assert mults_from_roi(-0.15, n=10) == (0.90, 0.0)
    assert mults_from_roi(-0.05, n=10) == (0.95, 0.0)
    assert mults_from_roi(0.02, n=10) == (1.00, 0.0)
    assert mults_from_roi(0.0491, n=11) == (1.05, 0.01)  # football-like ~+5%
    assert mults_from_roi(0.13, n=11) == (1.05, 0.01)  # 1.8-2.2-like +13%
    assert mults_from_roi(0.20, n=12) == (1.10, 0.02)


def test_enrich_bucket_stable():
    b = {"n": 11, "roi": 0.13, "status": "stable"}
    enrich_bucket(b)
    assert b["stake_mult"] == 1.05
    assert b["ev_boost"] == 0.01


def test_enrich_bucket_thin():
    b = {"n": 3, "roi": 0.5, "status": "thin"}
    enrich_bucket(b)
    assert b["stake_mult"] == 1.0
    assert b["ev_boost"] == 0.0


def test_suggest_stake_clamps_phase_band():
    # positive mults → still within 10–12
    s = suggest_stake_nok(unit=10, sport_mult=1.10, market_mult=1.05, band_mult=1.05)
    assert 10 <= s <= 12
    # negative mults → floor 10
    s2 = suggest_stake_nok(unit=10, sport_mult=0.90, market_mult=0.90, band_mult=0.90)
    assert s2 == 10.0


def test_moves_and_proposals():
    sports = {
        "football": {
            "n": 11,
            "roi": 0.13,
            "stake_mult": 1.05,
            "ev_boost": 0.01,
            "status": "stable",
            "markets": {
                "Match result (HUB)": {
                    "n": 11,
                    "roi": 0.2,
                    "stake_mult": 1.10,
                    "ev_boost": 0.02,
                    "status": "stable",
                },
                "BTTS Yes": {
                    "n": 3,
                    "roi": 0.5,
                    "stake_mult": 1.0,
                    "ev_boost": 0.0,
                    "status": "thin",
                },
            },
        },
        "tennis": {
            "n": 6,
            "roi": 0.1,
            "stake_mult": 1.0,
            "ev_boost": 0.0,
            "status": "thin",
            "markets": {
                "Match result": {
                    "n": 11,
                    "roi": -0.2,
                    "stake_mult": 0.90,
                    "ev_boost": 0.0,
                    "status": "stable",
                },
            },
        },
    }
    bands = {
        "1.8-2.2": {"n": 11, "roi": 0.13, "stake_mult": 1.05, "ev_boost": 0.01, "status": "stable"},
    }
    moves = build_multiplier_moves(sports, None, bands)
    # football sport + football|HUB + tennis|Match result + band (thin BTTS skipped)
    keys = {m["key"] for m in moves}
    assert "football" in keys
    assert "football|Match result (HUB)" in keys
    assert "tennis|Match result" in keys
    assert "1.8-2.2" in keys
    assert "football|BTTS Yes" not in keys  # thin
    props = build_proposals(sports, None, bands)
    assert len(props) == len(moves)
    assert props[0]["status"] == "applied_bridge"


def test_history_signature_changes_with_mult():
    a = {"sports": {"football": {"stake_mult": 1.0, "ev_boost": 0.0, "n": 11, "status": "stable"}}}
    b = {"sports": {"football": {"stake_mult": 1.05, "ev_boost": 0.01, "n": 11, "status": "stable"}}}
    assert history_signature(a) != history_signature(b)


def test_same_market_key_separate_sports():
    """Football HUB and tennis Match result must not share a mult bag."""
    sports = {
        "football": {
            "n": 11,
            "stake_mult": 1.05,
            "ev_boost": 0.01,
            "markets": {
                "Match result": {
                    "n": 11,
                    "roi": 0.2,
                    "stake_mult": 1.10,
                    "ev_boost": 0.02,
                    "status": "stable",
                }
            },
        },
        "tennis": {
            "n": 11,
            "stake_mult": 1.0,
            "ev_boost": 0.0,
            "markets": {
                "Match result": {
                    "n": 11,
                    "roi": -0.2,
                    "stake_mult": 0.90,
                    "ev_boost": 0.0,
                    "status": "stable",
                }
            },
        },
    }
    flat = flatten_sport_markets(sports)
    assert flat["football|Match result"]["stake_mult"] == 1.10
    assert flat["tennis|Match result"]["stake_mult"] == 0.90
    snap = history_sports_snapshot(sports)
    assert snap["football"]["markets"]["Match result"]["stake_mult"] == 1.10
    assert snap["tennis"]["markets"]["Match result"]["stake_mult"] == 0.90


def test_thin_leaf_neutral_even_if_sport_unlocked():
    learning = {
        "sports": {
            "football": {
                "n": 14,
                "stake_mult": 1.10,
                "ev_boost": 0.02,
                "markets": {
                    "BTTS Yes": {
                        "n": 2,
                        "stake_mult": 1.0,
                        "ev_boost": 0.0,
                        "status": "thin",
                    }
                },
            }
        },
        "bands": {},
    }
    r = resolve_mults(learning, "football", "Begge lag scorer: Ja", 1.90)
    assert r["sport_mult"] == 1.10
    assert r["market_mult"] == 1.0  # thin leaf
    assert r["market_key"] == "BTTS Yes"
    assert r["stake_nok"] >= 10


def test_resolve_mults_uses_sport_market_leaf():
    learning = {
        "sports": {
            "baseball": {
                "n": 3,
                "stake_mult": 1.0,
                "markets": {
                    "Totals Under 3.5": {
                        "n": 11,
                        "roi": 0.2,
                        "stake_mult": 1.10,
                        "ev_boost": 0.02,
                    }
                },
            }
        },
        "bands": {"1.5-1.8": {"n": 11, "stake_mult": 1.05, "ev_boost": 0.01}},
    }
    # BB team under may key as Totals Under 3.5 via learning_outcome_key
    r = resolve_mults(
        learning,
        "baseball",
        "New York Mets totalt 3.5 (inkludert ekstra innings): Under 3.5",
        1.78,
    )
    assert r["sport"] == "baseball"
    assert r["band_key"] == "1.5-1.8"
    assert r["band_mult"] == 1.05
    # market_key depends on learning_outcome_key — at least path set
    assert "path" in r
    assert r["stake_nok"] >= 10
