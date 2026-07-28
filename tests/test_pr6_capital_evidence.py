"""PR6: soft-refuse exit 1, capital display, calibrate, evidence from rounds (K18)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RUN_NT = ROOT / "run_nt.py"
CAPITAL_SEGMENTS = ROOT / "data" / "state" / "capital_segments.json"
CONTROL_SIGNALS = ROOT / "data" / "state" / "control_signals.jsonl"


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(RUN_NT), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


# ---------------------------------------------------------------------------
# Soft-refuse (K15)
# ---------------------------------------------------------------------------


def test_soft_refuse_exit_1_capital_unfreeze():
    before = CAPITAL_SEGMENTS.read_bytes() if CAPITAL_SEGMENTS.exists() else b""
    r = _run(
        "capital",
        "unfreeze",
        "--confirm",
        "--actor",
        "ops",
        "--reason",
        "test",
    )
    assert r.returncode == 1, r.stdout + r.stderr
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert first == "BRIDGE_UNSUPPORTED capital unfreeze", r.stdout
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined
    after = CAPITAL_SEGMENTS.read_bytes() if CAPITAL_SEGMENTS.exists() else b""
    assert after == before, "capital unfreeze must not mutate capital_segments.json"


def test_soft_refuse_exit_1_control_signals_emit():
    before = CONTROL_SIGNALS.read_bytes() if CONTROL_SIGNALS.exists() else b""
    r = _run("control-signals", "emit", "--kind", "temp_gate_raise", "--reason", "x")
    assert r.returncode == 1, r.stdout + r.stderr
    first = (r.stdout or "").splitlines()[0] if r.stdout else ""
    assert first == "BRIDGE_UNSUPPORTED control-signals emit", r.stdout
    combined = (r.stdout or "") + (r.stderr or "")
    assert "Traceback" not in combined
    after = CONTROL_SIGNALS.read_bytes() if CONTROL_SIGNALS.exists() else b""
    assert after == before, "emit must not append control_signals.jsonl"


def test_soft_refuse_exit_1():
    """Combined K15 check expected by design checklist name."""
    r1 = _run("capital", "unfreeze", "--confirm")
    r2 = _run("control-signals", "emit")
    assert r1.returncode == 1
    assert r2.returncode == 1
    assert (r1.stdout or "").splitlines()[0] == "BRIDGE_UNSUPPORTED capital unfreeze"
    assert (r2.stdout or "").splitlines()[0] == "BRIDGE_UNSUPPORTED control-signals emit"


def test_control_signals_list_exit_0():
    r = _run("control-signals", "list")
    assert r.returncode == 0, r.stderr + r.stdout
    payload = json.loads(r.stdout)
    assert payload.get("bridge") == "classic_skills_bridge"
    assert "signals" in payload


def test_capital_status_exit_0():
    r = _run("capital", "status")
    assert r.returncode == 0, r.stderr + r.stdout
    payload = json.loads(r.stdout)
    assert payload.get("secure_variant") == "A"
    assert "secure_nok" in payload
    assert payload.get("display_only") is True


def test_calibrate_rebuild_and_report():
    r = _run("calibrate", "rebuild")
    assert r.returncode == 0, r.stderr + r.stdout
    payload = json.loads(r.stdout)
    assert payload.get("action") == "rebuild"
    assert payload.get("n_records", 0) >= 1  # live desk has settled with p_model

    r2 = _run("calibrate", "report")
    assert r2.returncode == 0, r2.stderr + r2.stdout
    rep = json.loads(r2.stdout)
    assert rep.get("n_records", 0) >= 1
    assert "bins" in rep


# ---------------------------------------------------------------------------
# Variant A math unit
# ---------------------------------------------------------------------------


def test_variant_a_secure_examples():
    sys.path.insert(0, str(ROOT))
    from nt_bridge.capital_math import variant_a_secure

    # design table: pending=0, floor=30, ref=500
    assert variant_a_secure(516, 0, ref=500, daily_risk_floor=30)["secure_nok"] == 0.0
    soft = variant_a_secure(700, 0, ref=500, daily_risk_floor=30)
    assert soft["band"] == "soft"
    assert soft["secure_nok"] == 11.25
    hard = variant_a_secure(1000, 0, ref=500, daily_risk_floor=30)
    assert hard["band"] == "hard"
    assert hard["secure_nok"] == 75.0


# ---------------------------------------------------------------------------
# Evidence from rounds (K18)
# ---------------------------------------------------------------------------


def test_evidence_from_rounds(tmp_path: Path):
    """Fixture round md + bet → non-empty summary/sources with round path."""
    sys.path.insert(0, str(ROOT))
    from nt_bridge.evidence_from_rounds import (
        build_evidence_payload,
        load_round_files,
        match_round_for_bet,
        write_evidence_from_rounds,
        write_evidence_links,
    )

    rounds = tmp_path / "nt-betting-tracker" / "rounds"
    rounds.mkdir(parents=True)
    round_md = rounds / "2026-07-28_Hearts_Sturm_O25.md"
    round_md.write_text(
        """# Placed — Hearts vs Sturm Graz O2.5 (2026-07-28)

| Field | Value |
|-------|--------|
| Match | Hearts vs Sturm Graz (UCL Q2 L2) |
| Selection | Totalt antall mål - Over/Under 2.5: Over 2.5 |
| Thesis | Agg 0–4 Sturm; Hearts must chase → elevated goal expectation |
| Est. EV (base) | ~+6–7% |

## Notes
Deep research supports Over 2.5 on second leg chase dynamics.
""",
        encoding="utf-8",
    )

    rows = [
        {
            "bet_id": "abc123fixture",
            "match": "Hearts vs Sturm Graz",
            "selection": "Totalt antall mål - Over/Under 2.5: Over 2.5",
            "notes": "p_model=0.7200; EV=+0.066; grade=B",
            "result": "Pending",
        }
    ]
    loaded = load_round_files(rounds)
    assert loaded, "fixture round should load"
    hit = match_round_for_bet(
        "Hearts vs Sturm Graz",
        "Totalt antall mål - Over/Under 2.5: Over 2.5",
        loaded,
    )
    assert hit is not None, "round should fuzzy-match Hearts"

    payload = build_evidence_payload(rows[0], rounds=loaded)
    assert payload["bet_id"] == "abc123fixture"
    assert payload["match"]
    assert payload["selection"]
    assert payload.get("p_model") == 0.72
    assert payload.get("ev") == 0.066
    assert payload.get("summary"), "summary must be non-empty"
    assert payload.get("sources"), "sources must be non-empty"
    assert payload.get("round_path") or any(
        ".md" in (s.get("url") or "") for s in payload["sources"]
    )

    ev_dir = tmp_path / "evidence"
    written = write_evidence_from_rounds(
        rows,
        root=tmp_path,
        rounds_dir=rounds,
        evidence_dir=ev_dir,
    )
    assert len(written) == 1
    out_path = ev_dir / "abc123fixture.json"
    assert out_path.exists()
    disk = json.loads(out_path.read_text(encoding="utf-8"))
    assert disk["summary"]
    assert disk["sources"]

    state_dir = tmp_path / "data" / "state"
    links_path = write_evidence_links(written, state_dir=state_dir)
    assert links_path.exists()
    link_lines = [ln for ln in links_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(link_lines) == 1
    link = json.loads(link_lines[0])
    assert link["bet_id"] == "abc123fixture"
    assert link["path"] == "evidence/abc123fixture.json"


def test_evidence_notes_only_no_round(tmp_path: Path):
    """Bets without rounds still get note-based stub (no crash)."""
    sys.path.insert(0, str(ROOT))
    from nt_bridge.evidence_from_rounds import build_evidence_payload

    payload = build_evidence_payload(
        {
            "bet_id": "orphan99",
            "match": "Unknown FC vs Nowhere United",
            "selection": "HUB: Nowhere United",
            "notes": "p_model=0.55; EV=+0.10; grade=B; researched offline",
        },
        rounds=[],
    )
    assert payload["bet_id"] == "orphan99"
    assert payload.get("p_model") == 0.55
    assert payload.get("summary")
    assert payload.get("sources")
    assert not payload.get("round_path")


def test_live_hearts_evidence_has_round_after_sync():
    """Smoke: live Hearts bet evidence should pick up rounds/*.md when present."""
    sys.path.insert(0, str(ROOT))
    from nt_bridge.evidence_from_rounds import (
        build_evidence_payload,
        load_round_files,
    )

    bets = ROOT / "data" / "bets.csv"
    if not bets.exists():
        pytest.skip("no live bets.csv")
    import csv

    rows = list(csv.DictReader(bets.open(encoding="utf-8")))
    hearts = [r for r in rows if "hearts" in (r.get("match") or "").lower()]
    if not hearts:
        pytest.skip("no Hearts row in live ledger")
    rounds = load_round_files()
    if not rounds:
        pytest.skip("no rounds/*.md")
    payload = build_evidence_payload(hearts[0], rounds=rounds)
    assert payload.get("summary")
    assert payload.get("sources")
    assert payload.get("round_path") or any(
        "round" in (s.get("url") or "").lower() or s.get("url", "").endswith(".md")
        for s in payload["sources"]
    )
