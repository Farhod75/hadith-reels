"""scripts/motion-stills.py - the motion filters and the plan check, offline."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("motion_stills", os.path.join(os.path.dirname(HERE), "motion-stills.py"))
ms = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ms)


def test_push_in_default_matches_the_3197_clips():
    assert ms.zoompan('in') == "zoompan=z='1.0+0.12*on/600':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1080x1920:fps=30"


def test_push_in_with_focus_keeps_the_edge_out():
    z = ms.zoompan('in', (1.18, 0.10), 0.46)
    assert "z='1.18+0.1*on/600'" in z and "y='ih*0.46-(ih/zoom/2)'" in z


def test_unknown_mode_is_refused():
    try:
        ms.zoompan('spin')
    except ValueError:
        return
    assert False


def test_overlay_clip_maps_the_composite():
    cmd = ms.ffmpeg_cmd('x', {'still': 's.jpg', 'mode': 'up', 'overlay': {'text': 't', 'y': 700}}, 'o.png', 'out')
    assert '-filter_complex' in cmd and '[v]' in cmd and cmd[-1].endswith('x.mp4')


def test_plan_check_names_each_problem(tmp_path):
    plan = {'scenes': {'a': {'still': 'missing.jpg'}, 'b': {'still': '', 'mode': 'spin'}, 'c': {'still': 'missing.jpg', 'overlay': {}}}}
    bad = ms.check_plan(plan, str(tmp_path))
    assert any('a: still not found' in b for b in bad)
    assert any('b: no still' in b for b in bad) and any("b: mode 'spin'" in b for b in bad)
    assert any('c: overlay without text' in b for b in bad)
