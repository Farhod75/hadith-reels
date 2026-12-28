"""P518: the narration's words are checked against Scribe, not only its alignment score."""
import heard_words as hw

RULES = hw.load('tj')
TEXT = u'ту Маро сероб накардӣ. Туро Сероб кунам.'


def test_another_word_is_reported():
    found = hw.problems(TEXT, u'تو مرا سراب نکردی. تو را سراب کنم', RULES)
    assert len(found) == 1 and found[0].startswith(u'сероб: 2 in the text, heard right 0, heard wrong 2')


def test_the_right_word_passes():
    assert hw.problems(TEXT, u'تو مرا سیراب نکردی. تو را سیراب کنم', RULES) == []


def test_one_of_two_missing_is_reported():
    assert hw.problems(TEXT, u'تو مرا سیراب نکردی. تو را کنم', RULES)


def test_a_text_without_the_word_is_not_judged():
    assert hw.problems(u'гуруснаро сер кунед', u'سراب', RULES) == []


def test_every_rule_is_complete():
    for r in RULES:
        assert r['word'] and r['good'] and r['bad'] and r['note'] and r['bad'] not in r['good']
