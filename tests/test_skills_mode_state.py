"""Skills-mode coverage_health + deep_queue builders (Task 6 / A3) + phase progress (Task 7 / A4)."""

from __future__ import annotations

from nt_bridge.skills_state import (
    build_coverage_health,
    build_deep_queue,
    equity_progress_pct,
    open_rows,
)


NOW = "2026-07-28T12:00:00Z"
DAY = "2026-07-28"


def test_phase_progress_1a_toward_1b():
    # equity 531.85, 1A enter 0, 1B enter 580 → ~91.7%
    pct = equity_progress_pct(equity=531.85, enter=0.0, next_enter=580.0)
    assert 90.0 <= pct <= 93.0
    assert pct == round(531.85 / 580.0 * 100, 1)


def test_phase_progress_at_next_enter_is_100():
    assert equity_progress_pct(equity=580.0, enter=0.0, next_enter=580.0) == 100.0


def test_phase_progress_top_phase_no_next():
    assert equity_progress_pct(equity=6000.0, enter=5000.0, next_enter=None) == 100.0


def test_phase_progress_clamped_below_enter():
    assert equity_progress_pct(equity=-10.0, enter=0.0, next_enter=580.0) == 0.0


def test_pick_phase_emits_luminant_progress_fields():
    """Lumina Bankroll plan needs progress_inside_phase + phase_state.equity_score (0..1)."""
    import importlib.util
    from pathlib import Path

    sync_path = Path(__file__).resolve().parents[1] / "scripts" / "sync_to_luminant.py"
    spec = importlib.util.spec_from_file_location("sync_to_luminant", sync_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    _pid, _lab, phase = mod.pick_phase(equity=516.65, settled=18)
    assert phase["phase_id"] == "1A"
    assert phase["equity_progress_pct"] == round(516.65 / 580.0 * 100, 1)
    assert phase["progress_inside_phase"] == round(phase["equity_progress_pct"] / 100.0, 4)
    assert 0.89 <= phase["progress_inside_phase"] < 0.90
    assert phase["phase_state"]["equity_score"] == phase["progress_inside_phase"]
    assert phase["phase_hard_id"] == "1A"
    assert phase["next_phase_id"] == "1B"


def test_open_rows_case_insensitive_pending_confirmed():
    rows = [
        {"result": "Pending"},
        {"result": "confirmedplaced"},
        {"result": "ConfirmedPlaced"},
        {"result": "CONFIRMED_PLACED"},
        {"result": "Abandoned"},
        {"result": "Win"},
        {"result": "pending"},
    ]
    opens = open_rows(rows)
    assert len(opens) == 5  # all pending/confirmed variants; not Abandoned/Win


def test_coverage_health_empty_is_thin_classic_skills():
    ch = build_coverage_health([], now_iso=NOW)
    assert ch["schema_version"] == 1
    assert ch["source"] == "classic_skills"
    assert ch["mode"] == "classic_skills"
    assert ch["updated_at"] == NOW
    assert ch["shortlist_n"] == 0
    assert ch["shortlist_with_deep_n"] == 0
    assert ch["shortlist_deep_pct"] == 0.0
    assert ch["deep_n"] == 0
    assert ch["deep_survivable_n"] == 0
    assert ch["deep_survivable_pct"] == 0.0
    assert ch["mid_unresearched_n"] == 0
    assert ch["empty_slip_risk"] is True
    assert ch["level"] == "thin"
    assert ch["force_coverage_active"] is False
    assert ch["soft_gate"] is False
    assert any("classic skills" in r.lower() for r in ch["reasons"])
    assert any("FEH" in r or "feh" in r.lower() for r in ch["reasons"])
    assert "engine" not in ch["source"].lower()
    assert ch["source"] != "classic_bridge"


def test_coverage_health_counts_sources_and_unresearched():
    rows = [
        {
            "result": "Pending",
            "bet_id": "a",
            "match": "M1",
            "selection": "S1",
            "notes": "grade=B; sources=https://a.example/x|https://b.example/y;",
        },
        {
            "result": "ConfirmedPlaced",
            "bet_id": "b",
            "match": "M2",
            "selection": "S2",
            "notes": "grade=A; NO_WEB=timeout;",
        },
        {
            "result": "Win",
            "bet_id": "c",
            "match": "M3",
            "selection": "S3",
            "notes": "sources=https://settled.example;",
        },
        {
            "result": "Pending",
            "bet_id": "d",
            "match": "M4",
            "selection": "S4",
            "notes": "p_model=0.5;",  # neither sources nor NO_WEB
        },
    ]
    ch = build_coverage_health(rows, now_iso=NOW)
    assert ch["shortlist_n"] == 3
    assert ch["shortlist_with_deep_n"] == 1
    assert ch["mid_unresearched_n"] == 2
    assert ch["deep_n"] == 1
    assert ch["deep_survivable_n"] == 1
    assert ch["deep_survivable_pct"] == 1.0
    assert ch["shortlist_deep_pct"] == round(1 / 3, 4)
    assert ch["empty_slip_risk"] is False
    # minority sourced → thin
    assert ch["level"] == "thin"
    assert ch["source"] == "classic_skills"
    assert ch["mode"] == "classic_skills"


def test_coverage_health_ok_when_majority_have_web_sources():
    rows = [
        {
            "result": "pending",
            "notes": "sources=https://a.example;",
            "bet_id": "1",
            "match": "a",
            "selection": "x",
        },
        {
            "result": "Pending",
            "notes": "sources=http://b.example;",
            "bet_id": "2",
            "match": "b",
            "selection": "y",
        },
        {
            "result": "ConfirmedPlaced",
            "notes": "NO_WEB=offline;",
            "bet_id": "3",
            "match": "c",
            "selection": "z",
        },
    ]
    ch = build_coverage_health(rows, now_iso=NOW)
    assert ch["shortlist_n"] == 3
    assert ch["shortlist_with_deep_n"] == 2
    assert ch["mid_unresearched_n"] == 1
    assert ch["shortlist_deep_pct"] == round(2 / 3, 4)
    assert ch["level"] == "ok"
    assert ch["deep_survivable_pct"] == 1.0


def test_deep_queue_open_picks_with_grade_and_flags():
    rows = [
        {
            "result": "Pending",
            "notes": "grade=B; sources=https://a.example/x;",
            "bet_id": "id1",
            "match": "Home vs Away",
            "selection": "HUB",
        },
        {
            "result": "Win",
            "notes": "grade=A;",
            "bet_id": "id2",
            "match": "X",
            "selection": "Y",
        },
        {
            "result": "ConfirmedPlaced",
            "notes": "NO_WEB=timeout; grade=C;",
            "bet_id": "id3",
            "match": "P vs Q",
            "selection": "ML",
        },
    ]
    dq = build_deep_queue(rows, day=DAY, now_iso=NOW)
    assert dq["schema_version"] == 1
    assert dq["source"] == "classic_skills"
    assert dq["updated_at"] == NOW
    assert dq["day"] == DAY
    assert len(dq["deep_queue"]) == 2

    first = dq["deep_queue"][0]
    assert first["bet_id"] == "id1"
    assert first["match"] == "Home vs Away"
    assert first["selection"] == "HUB"
    assert first["grade"] == "B"
    assert first["has_web_sources"] is True

    second = dq["deep_queue"][1]
    assert second["bet_id"] == "id3"
    assert second["grade"] == "C"
    assert second["has_web_sources"] is False

    comp = dq["deep_queue_composition"]
    assert comp["n"] == 2
    assert comp["preferred_n"] == 2
    assert comp["short_main_n"] == 0
    assert comp["preferred_share"] == 1.0
    assert comp["short_main_share"] == 0.0
    assert comp["meets_preferred_floor"] is True
    assert comp["meets_short_main_cap"] is True
    assert dq["preferred_share"] == 1.0
    assert dq["short_main_share"] == 0.0


def test_deep_queue_empty():
    dq = build_deep_queue(
        [{"result": "Abandoned", "notes": "sources=https://x.com;", "bet_id": "z"}],
        day=DAY,
        now_iso=NOW,
    )
    assert dq["deep_queue"] == []
    assert dq["deep_queue_composition"]["n"] == 0
    assert dq["deep_queue_composition"]["preferred_share"] == 0.0
    assert dq["preferred_share"] == 0.0
    assert dq["source"] == "classic_skills"


def test_grade_fallback_research_grade_field():
    rows = [
        {
            "result": "Pending",
            "bet_id": "rg1",
            "match": "A vs B",
            "selection": "O2.5",
            "notes": "p_model=0.5;",  # no grade= in notes
            "research_grade": "A",
        }
    ]
    dq = build_deep_queue(rows, day=DAY, now_iso=NOW)
    assert dq["deep_queue"][0]["grade"] == "A"


def test_never_pretend_feh_engine():
    ch = build_coverage_health([], now_iso=NOW)
    dq = build_deep_queue([], day=DAY, now_iso=NOW)
    for blob in (ch, dq):
        assert blob["source"] == "classic_skills"
        assert "feh" not in blob["source"].lower()
    assert ch["mode"] == "classic_skills"
