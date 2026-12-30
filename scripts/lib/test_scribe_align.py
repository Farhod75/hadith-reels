# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scribe_align as sa


def W(*items):
    return [{'text': t, 'start': s, 'end': e} for t, s, e in items]


def test_skeleton_matches_across_scripts():
    assert sa.skeleton('Ҳузайфа') == sa.skeleton('Huzayfa')
    assert sa.skeleton('ташувчи') == sa.skeleton('tashuvchi')
    assert sa.skeleton('Ҳузайфа') == sa.skeleton('حذیفه')


def test_uzbek_latin_merge_takes_the_timings():
    src = 'Расулуллоҳ соллаллоҳу алайҳи ва саллам: «Гап ташувчи'.split()
    hyp = W(('Rasululloh', 11.16, 11.8), ('sallallohu', 11.9, 12.58), ('alayhi', 12.64, 12.98),
            ('vasallam', 13.02, 13.62), ('gap', 14.28, 14.5), ('tashuvchi', 14.54, 15.02))
    t, cost, ms, mh = sa.align(src, hyp)
    assert (ms, mh) == (0, 0) and cost < 0.2
    assert t[0] == (11.16, 11.8)
    assert abs(t[3][0] - 13.02) < 1e-9 and abs(t[4][1] - 13.62) < 1e-9   # 'ва саллам' share 'vasallam'
    assert t[5] == (14.28, 14.5)


def test_tajik_persian_split_spans_the_words():
    src = 'Расули Аллоҳ Салаллоҳу алайҳи васаллам мегуфт:'.split()
    hyp = W(('رسول', 8.64, 9.02), ('الله', 9.08, 9.6), ('صلی', 9.66, 9.9), ('الله', 9.94, 10.3),
            ('علیه', 10.36, 10.66), ('و', 10.7, 10.8), ('سلم', 10.86, 11.26), ('می‌گفت', 11.34, 11.82))
    t, cost, ms, mh = sa.align(src, hyp)
    assert ms == 0 and t[-1] == (11.34, 11.82) and t[0][0] == 8.64
    assert all(t[i][0] <= t[i + 1][0] for i in range(len(t) - 1))


def test_cues_keep_our_words_and_fold_a_lone_word():
    words = 'Ривоят қилинади: Унга бир кишининг гап'.split()
    times = [(i, i + 0.5) for i in range(len(words))]
    c = sa.cues(words, times)
    assert ' '.join(x[2] for x in c) == ' '.join(words)
    assert all(len(x[2].split()) > 1 for x in c)
    assert '00:00:01,500' in sa.to_srt(c) or c[0][1] >= 1.5


def test_a_clause_ending_one_word_later_is_not_split():
    words = 'Ҳузайфа ибн Яман розияллоҳу анҳудан ривоят қилинади: Унга бир кишининг'.split()
    c = sa.cues(words, [(i, i + 0.5) for i in range(len(words))])
    assert c[1][2].endswith('қилинади:') and len(c[1][2].split()) > 1


def test_parenthesis_stays_on_one_cue():
    words = 'Abu Hurairah (may Allah be pleased with him) narrated that the Prophet said:'.split()
    c = sa.cues(words, [(i, i + 0.5) for i in range(len(words))])
    assert any('(may Allah be pleased with him)' in x[2] for x in c)

def test_spoken_salawat_is_shown_as_the_sign():
    w = 'Пайғамбар соллаллоҳу алайҳи ва саллам айтдилар:'.split()
    words, times = sa.collapse_salawat(w, [(i, i + 0.5) for i in range(len(w))])
    assert words == ['Пайғамбар', '\ufdfa', 'айтдилар:']
    assert times[1] == (1, 4.5)


def test_tajik_one_l_salawat_keeps_punctuation_and_suffix():
    w = 'расул Салаллоҳу алайҳи васаллам -ро дид.'.split()
    words, _ = sa.collapse_salawat(w, [(i, i + 0.5) for i in range(len(w))])
    assert words == ['расул', '\ufdfa-ро', 'дид.']


def test_p528_a_line_starts_at_the_first_word_of_a_scene():
    # Bukhari #6000 UZ: a two-word clause before a comma let one line run into the next scene
    words = "раҳм қилади, ҳатто бия туёғини кўтаради.".split()
    times = [(i * 0.5, i * 0.5 + 0.4) for i in range(len(words))]
    b = sa.find_phrase(words, "ҳатто бия")
    assert sa.cues(words, times)[0][2] != "раҳм қилади,"
    lines = [t for _, _, t in sa.cues(words, times, breaks={b})]
    assert lines[0] == "раҳм қилади," and lines[1].startswith("ҳатто бия")
    # a one-word scene start is neither folded back nor rebalanced
    w = "one two three four five six seven.".split()
    lines = [t for _, _, t in sa.cues(w, [(i, i + 0.5) for i in range(7)], breaks={6})]
    assert lines[-1] == "seven." and ' '.join(lines) == ' '.join(w)


def test_p528_scene_phrases_come_from_the_set_file():
    s = {'scenes': [{'name': 'a'}, {'name': 'b', 'at': {'uz': 'ҳатто бия'}}, {'name': 'c', 'at': 'moral:0.5'}]}
    assert sa.scene_phrases(s, 'uz') == ['ҳатто бия'] and sa.scene_phrases(s, 'en') == []


def test_p529_generate_image_asks_for_four_at_most():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'generate-image.ps1')
    assert '[ValidateRange(1,4)][int]$Count' in open(p, encoding='utf-8-sig').read()


def test_p526_a_line_ends_at_a_semicolon():
    # Bukhari #33 TJ: one line ran from 'he lies;' into the next scene's 'when he promises'
    words = "дурӯғ мегӯяд; чун ваъда диҳад, хилоф мекунад;".split()
    times = [(i * 0.5, i * 0.5 + 0.4) for i in range(len(words))]
    lines = [text for _, _, text in sa.cues(words, times)]
    assert lines == ["дурӯғ мегӯяд;", "чун ваъда диҳад,", "хилоф мекунад;"]


def test_p530_uzbek_latin_is_written_one_row_at_a_time():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'derive-uzbek-latin.ts')
    assert 'if (commit && !number)' in open(p, encoding='utf-8').read()
