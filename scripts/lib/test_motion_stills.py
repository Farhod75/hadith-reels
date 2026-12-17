"""scripts/motion-stills.py - the motion filters and the plan check, offline."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("motion_stills", os.path.join(os.path.dirname(HERE), "motion-stills.py"))
ms = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ms)


def test_push_in_default_eases_from_1_0_to_1_12():
    # P490: the old linear 1.0+0.12*on/600 is now eased (half linear, half smoothstep); start and end stay 1.0 and 1.12
    z = ms.zoompan('in')
    assert "z='1.0+0.12*(0.5*(on/600)+0.5*(on/600)*(on/600)*(3-2*(on/600)))'" in z
    assert z.endswith(":d=600:s=1080x1920:fps=30")
    e = lambda p: 0.5 * p + 0.5 * p * p * (3 - 2 * p)
    assert e(0) == 0 and abs(e(1) - 1) < 1e-9


def test_push_in_with_focus_keeps_the_edge_out():
    z = ms.zoompan('in', (1.18, 0.10), 0.46)
    assert "z='1.18+0.1*(" in z and "y='ih*0.46-(ih/zoom/2)+" in z


def test_hand_held_drift_is_per_clip_and_repeatable():
    assert ms.zoompan('in', seed='a') == ms.zoompan('in', seed='a')
    assert ms.zoompan('in', seed='a') != ms.zoompan('in', seed='b')
    assert 'sin(2*PI*on/600' in ms.zoompan('left', seed='a')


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
