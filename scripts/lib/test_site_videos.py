# -*- coding: utf-8 -*-
"""site-videos.py: which hadith and language a channel video belongs to. No network."""
import importlib.util
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('site_videos', os.path.join(HERE, '..', 'site-videos.py'))
sv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sv)


def test_the_citation_is_read_in_every_language():
    for title, want in (('Еда от труда своих рук | Сахих аль-Бухари 2072', ('bukhari', '2072')),
                        ('Аллоҳ аз тавбаи ту шод мешавад | Саҳеҳи Муслим №2747 #shorts', ('muslim', '2747')),
                        ('Гуноҳлар осмонга етса ҳам | Сунан Ибн Можа №4248', ('ibnmajah', '4248')),
                        ('Эй фарзанди Одам | Ҷомеъ ат-Тирмизӣ №3540 #Shorts', ('tirmidhi', '3540')),
                        ('Дуо — ин ибодат аст | Сунани Абу Довуд №1479', ('abudawud', '1479')),
                        ('A Hundred Parts of Mercy | Sahih al-Bukhari 6000', ('bukhari', '6000'))):
        assert sv.hadith_of(title, '') == want


def test_two_different_citations_are_not_guessed():
    assert sv.hadith_of('Dua', 'Sahih al-Bukhari 1145, Sahih Muslim 758') is None


def test_the_collection_name_settles_the_language():
    assert sv.language_of('Гуноҳлар осмонга етса ҳам | Сунан Ибн Можа №4248', '') == 'uz'
    assert sv.language_of('Даже если грехи достигнут неба | Сунан Ибн Маджа №4248', '') == 'ru'
    assert sv.language_of('Ба поинтар нигаред, на ба болотар | Саҳеҳи Муслим №2963', '') == 'tj'
    assert sv.language_of('Kindness to Animals 🐑 | Sahih al-Bukhari 6009', '') == 'en'


def test_the_newest_adults_reel_wins_and_a_fabricated_report_never_shows():
    def v(i, title, day, kids=False):
        return {'id': i, 'title': title, 'description': '', 'published': day, 'public': True, 'kids': kids}
    table, left = sv.pick([v('old', 'X | Sahih Muslim 2999', '2026-08-01'), v('new', 'X | Sahih Muslim 2999', '2026-09-27'),
                           v('kid', 'X | Sahih Muslim 2999', '2026-10-01', kids=True),
                           v('hv', '"Rajab" - a fabricated hadith | Sahih al-Bukhari 3197', '2026-12-07')])
    assert table == {'muslim-2999': {'en': 'new'}}
    assert {x[0] for x in left} == {'old', 'kid', 'hv'}


def test_the_stored_table_is_well_formed():
    d = json.load(io.open(sv.OUT, encoding='utf-8'))
    assert len(d) > 100
    for slug, langs in d.items():
        assert slug.rsplit('-', 1)[0] in sv.STEMS and langs and set(langs) <= set(sv.LANGS), slug
        assert all(len(i) == 11 for i in langs.values()), slug
