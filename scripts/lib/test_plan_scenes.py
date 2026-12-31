# -*- coding: utf-8 -*-
"""plan-scenes.py: scene anchors come from phrases, never from hand-counted word numbers."""
import importlib.util
import os

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('plan_scenes', os.path.join(_HERE, '..', 'plan-scenes.py'))
ps = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ps)

WORDS = u'Пророк сказал: «Правдивость ведёт в Рай, а ложь ведёт в Огонь».'.split()
TIMES = [(float(i), i + 0.5) for i in range(len(WORDS))]


def test_phrase_ignores_punctuation_case_and_yo():
    assert ps.find_phrase(WORDS, u'а ЛОЖЬ ведет') == 6


@pytest.mark.parametrize('phrase', [u'ведёт в', u'нет таких слов', u'  '])
def test_phrase_must_be_found_exactly_once(phrase):
    with pytest.raises(ValueError):
        ps.find_phrase(WORDS, phrase)


def test_anchors_story_fraction_and_moral():
    scenes = [{'name': 'a'}, {'name': 'b', 'at': {'ru': u'а ложь'}}, {'name': 'c', 'at': 'moral:0.55'}]
    assert ps.anchors(scenes, 'ru', WORDS, TIMES, 20.0) == ['start', 'story:0.296', 'moral:0.55']


@pytest.mark.parametrize('scenes', [
    [{'name': 'a', 'at': 'moral'}],
    [{'name': 'a'}, {'name': 'b'}],
    [{'name': 'a'}, {'name': 'b', 'at': {'en': 'x'}}],
    [{'name': 'a'}, {'name': 'b', 'at': 'story:0.5'}],
])
def test_anchors_refuse_a_broken_scene_list(scenes):
    with pytest.raises(ValueError):
        ps.anchors(scenes, 'ru', WORDS, TIMES, 20.0)


def test_motion_and_clips_use_the_prefix():
    s = {'prefix': 'b1', 'clips_note': 'n', 'scenes': [{'name': 'road', 'still': 2, 'note': 'x'}]}
    assert ps.motion_plan(s)['scenes']['b1-road']['still'] == 'out/refs/b1-road-2.jpg'
    assert ps.clips_spec(s)['clips'] == [{'file': 'b1-road.mp4', 'still_sidecar': 'b1-road', 'note': 'x'}]


def test_p536_a_scene_zoom_reaches_the_motion_plan_and_is_absent_otherwise():
    s = {'prefix': 'b1', 'clips_note': 'n', 'scenes': [
        {'name': 'road', 'still': 1, 'note': 'x', 'zoom': [1.0, 0.04]}, {'name': 'well', 'still': 1, 'note': 'y'}]}
    m = ps.motion_plan(s)['scenes']
    assert m['b1-road']['zoom'] == [1.0, 0.04]
    assert 'zoom' not in m['b1-well']
