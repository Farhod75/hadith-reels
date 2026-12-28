"""scripts/lib/reel_gate.py - P522: a cut or stale reel is refused (durations injected, no ffmpeg)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reel_gate as rg  # noqa: E402


def _files(tmp_path, *names):
    for n in names:
        (tmp_path / n).write_bytes(b"x")
    return str(tmp_path / "adults-tj-x-reel.mp4")


def _probe(reel_s, narr_s):
    return lambda p: reel_s if p.endswith(".mp4") else narr_s


def test_full_reel_passes(tmp_path):
    reel = _files(tmp_path, "adults-tj-x-narration.mp3", "adults-tj-x-reel.mp4")
    assert rg.problem(reel, _probe(21.0, 20.0)) is None


def test_cut_reel_is_refused(tmp_path):
    reel = _files(tmp_path, "adults-tj-x-narration.mp3", "adults-tj-x-reel.mp4")
    assert "shorter than its narration" in rg.problem(reel, _probe(12.0, 20.0))


def test_unreadable_reel_is_refused(tmp_path):
    reel = _files(tmp_path, "adults-tj-x-narration.mp3", "adults-tj-x-reel.mp4")
    def probe(p):
        raise SystemExit("FAILED: no duration")
    assert "cannot measure" in rg.problem(reel, probe)


def test_missing_narration_is_refused(tmp_path):
    assert "missing" in rg.problem(_files(tmp_path, "adults-tj-x-reel.mp4"), _probe(21.0, 20.0))


def test_narrated_again_after_the_render_is_refused(tmp_path):
    reel = _files(tmp_path, "adults-tj-x-narration.mp3", "adults-tj-x-reel.mp4", "adults-tj-x-story.mp3")
    os.utime(reel, (1000, 1000))
    assert "narrated again" in rg.problem(reel, _probe(21.0, 20.0))
