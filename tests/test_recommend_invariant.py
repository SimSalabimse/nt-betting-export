"""PR5: recommend never mutates ledgers; board/ready soft stubs smoke."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN_NT = ROOT / "run_nt.py"
CLASSIC_LOG = ROOT / "nt-betting-tracker" / "bet_log.csv"
LUMINANT_BETS = ROOT / "data" / "bets.csv"
BOARD_STICKY = ROOT / "data" / "state" / "board_sticky.json"


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(RUN_NT), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def _row_fingerprint(path: Path) -> tuple[int, bytes]:
    if not path.exists():
        return 0, b""
    data = path.read_bytes()
    # Count data lines (exclude trailing empties noise); bytes equality is SSOT
    n = sum(1 for ln in data.splitlines() if ln.strip())
    return n, data


def test_recommend_dry_run_no_ledger_mutation():
    before_c = _row_fingerprint(CLASSIC_LOG)
    before_l = _row_fingerprint(LUMINANT_BETS)
    r = _run("recommend", "--odds", "inbox/odds/current_odds_2026-07-28_1941.txt", "--dry-run")
    assert r.returncode == 0, r.stderr + r.stdout
    first = (r.stdout or "").splitlines()[0]
    assert first == "NO_ENGINE_RECOMMEND", r.stdout
    assert "BRIDGE_GUIDANCE" in (r.stdout or "")
    assert "Traceback" not in (r.stdout or "") + (r.stderr or "")
    assert _row_fingerprint(CLASSIC_LOG) == before_c
    assert _row_fingerprint(LUMINANT_BETS) == before_l


def test_recommend_live_no_ledger_mutation():
    """K11: live recommend also zero mutations (does not invent bets)."""
    before_c = _row_fingerprint(CLASSIC_LOG)
    before_l = _row_fingerprint(LUMINANT_BETS)
    r = _run(
        "recommend",
        "--odds",
        "inbox/odds/current_odds_2026-07-28_1941.txt",
        "--allow-low-coverage",
    )
    assert r.returncode == 0, r.stderr + r.stdout
    first = (r.stdout or "").splitlines()[0]
    assert first == "NO_ENGINE_RECOMMEND", r.stdout
    assert "zero ledger mutations" in (r.stdout or "")
    assert "allow-low-coverage" in (r.stdout or "")
    assert _row_fingerprint(CLASSIC_LOG) == before_c, "classic bet_log must not grow"
    assert _row_fingerprint(LUMINANT_BETS) == before_l, "luminant bets.csv must not grow"
    # Stronger: exact bytes (no in-place rewrite either)
    if CLASSIC_LOG.exists():
        assert CLASSIC_LOG.read_bytes() == before_c[1]


def test_recommend_row_count_invariant_both_modes():
    """Design acceptance: dry-run + live → no new rows."""
    n0, raw0 = _row_fingerprint(CLASSIC_LOG)
    for args in (
        ["recommend", "--dry-run"],
        ["recommend"],
        ["recommend", "--odds", "no/such/file.txt", "--allow-low-coverage"],
    ):
        r = _run(*args)
        assert r.returncode == 0, (args, r.stderr, r.stdout)
        assert (r.stdout or "").splitlines()[0] == "NO_ENGINE_RECOMMEND"
        n1, raw1 = _row_fingerprint(CLASSIC_LOG)
        assert n1 == n0
        assert raw1 == raw0


def test_research_board_stamps_sticky():
    odds = "nt-betting-tracker/inbox/odds/current_odds_2026-07-28_1941.txt"
    if not (ROOT / odds).is_file():
        # fallback any current_odds
        odds_dir = ROOT / "nt-betting-tracker" / "inbox" / "odds"
        files = list(odds_dir.glob("current_odds*.txt"))
        assert files, "need odds fixtures for board test"
        odds = str(files[0].relative_to(ROOT).as_posix())

    r = _run("research", "board", "--odds", odds)
    assert r.returncode == 0, r.stderr + r.stdout
    assert (r.stdout or "").splitlines()[0].startswith("BOARD_OK"), r.stdout
    assert BOARD_STICKY.is_file(), "D14 sticky stamp file missing"
    sticky = json.loads(BOARD_STICKY.read_text(encoding="utf-8"))
    assert sticky.get("source") == "board"
    assert sticky.get("oddsPath")
    assert sticky.get("oddsMtimeMs") is not None
    assert sticky.get("bridge") == "classic_skills_bridge"


def test_research_board_write_scaffolds_accepted():
    r = _run("research", "board", "--write-scaffolds")
    # May succeed via newest odds fallback
    assert r.returncode == 0, r.stderr + r.stdout
    assert "BOARD_OK" in (r.stdout or "")
    assert "scaffolds" in (r.stdout or "").lower() or "coverage" in (r.stdout or "")


def test_research_ready_soft_gate():
    r = _run("research", "ready")
    # Odds exist in this export → exit 0 even if NOT_READY for risk room
    assert r.returncode == 0, r.stderr + r.stdout
    out = r.stdout or ""
    assert out.startswith("READY") or out.startswith("NOT_READY"), out
    assert "remaining_risk_nok" in out
    assert "min_stake_nok" in out
