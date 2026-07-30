"""Learning mult unlock + stake suggestion."""
from __future__ import annotations

from nt_bridge.learning_mults import (
    build_multiplier_moves,
    build_proposals,
    enrich_bucket,
    history_signature,
    mults_from_roi,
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
        "football": {"n": 11, "roi": 0.13, "stake_mult": 1.05, "ev_boost": 0.01, "status": "stable"},
        "tennis": {"n": 6, "roi": 0.1, "stake_mult": 1.0, "ev_boost": 0.0, "status": "thin"},
    }
    markets = {}
    bands = {
        "1.8-2.2": {"n": 11, "roi": 0.13, "stake_mult": 1.05, "ev_boost": 0.01, "status": "stable"},
    }
    moves = build_multiplier_moves(sports, markets, bands)
    assert len(moves) == 2
    props = build_proposals(sports, markets, bands)
    assert len(props) == 2
    assert props[0]["status"] == "applied_bridge"


def test_history_signature_changes_with_mult():
    a = {"sports": {"football": {"stake_mult": 1.0, "ev_boost": 0.0, "n": 11, "status": "stable"}}}
    b = {"sports": {"football": {"stake_mult": 1.05, "ev_boost": 0.01, "n": 11, "status": "stable"}}}
    assert history_signature(a) != history_signature(b)
