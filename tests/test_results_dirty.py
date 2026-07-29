"""Results dirty detector: unprocessed freeform body in results.txt."""

from pathlib import Path

from nt_bridge.results_dirty import results_body_nonempty, results_needs_processing


def test_comments_only_is_clean(tmp_path: Path):
    p = tmp_path / "results.txt"
    p.write_text(
        "# RESULTS — process before new odds\n"
        "# Freeform blocks are the DEFAULT\n"
        "#\n"
        "\n"
        "   \n"
        "# After fill: settle_from_results.py --archive\n",
        encoding="utf-8",
    )
    assert results_body_nonempty(p) is False
    assert results_needs_processing(p) is False


def test_freeform_block_is_dirty(tmp_path: Path):
    p = tmp_path / "results.txt"
    p.write_text(
        "# comment\n"
        "\n"
        "Fortaleza EC CE\n"
        "HUB\n"
        "Win\n"
        "19.50 nok payout\n"
        "\n",
        encoding="utf-8",
    )
    assert results_body_nonempty(p) is True
    assert results_needs_processing(p) is True


def test_pipe_line_is_dirty(tmp_path: Path):
    p = tmp_path / "results.txt"
    p.write_text(
        "# header\n"
        "2026-07-29 | Match A vs B | HUB | Win | 19.50\n",
        encoding="utf-8",
    )
    assert results_body_nonempty(p) is True
    assert results_needs_processing(p) is True


def test_missing_file_is_clean(tmp_path: Path):
    p = tmp_path / "nope_results.txt"
    assert results_body_nonempty(p) is False
    assert results_needs_processing(p) is False


def test_alias_matches_body(tmp_path: Path):
    p = tmp_path / "results.txt"
    p.write_text("# only\n", encoding="utf-8")
    assert results_needs_processing(p) is results_body_nonempty(p)
    p.write_text("loss\n", encoding="utf-8")
    assert results_needs_processing(p) is results_body_nonempty(p)
