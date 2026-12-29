"""scripts/make-drafts.py - quoting and the draft shape, offline."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("make_drafts", os.path.join(os.path.dirname(HERE), "make-drafts.py"))
md = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(md)

RU_MATN = u"Клянусь Тем, и Он прощал бы им."
BLOCK = {"title": "T", "moral": "M.", "h": "H."}


def test_en_matn_in_straight_quotes():
    assert md.quote_matn("By Him ... forgive them.", "en") == '"By Him ... forgive them."'


def test_ru_matn_in_guillemets_with_the_period_outside():
    assert md.quote_matn(RU_MATN, "ru") == u"«" + RU_MATN[:-1] + u"»."


def test_inner_quotes_are_dropped_words_kept():
    # #2747: the man's words were quoted inside the matn (P342)
    assert md.quote_matn(u'he said: «O Allah» in joy.', "uz") == u"«he said: O Allah in joy»."


def test_draft_has_the_four_blocks_in_order():
    lines = md.build_draft("Abu Hurairah (may Allah be pleased with him) narrated that the Prophet ﷺ said:",
                           "If you did not sin.", BLOCK, "en")
    assert [l[:2] for l in lines] == ["S:", "M:", "H:", "C:"]
    assert lines[0].endswith('said: "If you did not sin."')


def test_empty_block_is_refused():
    try:
        md.build_draft("x", "y.", dict(BLOCK, h=" "), "tj")
    except ValueError as e:
        assert '"h"' in str(e)
    else:
        raise AssertionError("an empty H block was accepted")


def test_caption_blocks_carry_title_and_moral_only():
    s = {"number": "2749", "library_id": "a7", "langs": {"en": BLOCK}}
    assert md.caption_blocks(s) == {"hadith_number": "2749", "id": "a7", "style": "adults",
                                    "langs": {"en": {"title": "T", "moral": "M."}}}


# --- P414: a dialogue matn - only the spoken parts are quoted -----------------------
EN91 = ("He who has an atom's weight of pride in his heart will not enter Paradise. A man said: A man loves "
        "that his garment be good and his sandal be good. He said: Allah is beautiful and loves beauty. "
        "Pride is rejecting the truth and belittling people.")
EN91_PARTS = [["q", "He who has an atom's weight of pride in his heart will not enter Paradise."],
              ["t", "A man said:"],
              ["q", "A man loves that his garment be good and his sandal be good."],
              ["t", "He said:"],
              ["q", "Allah is beautiful and loves beauty. Pride is rejecting the truth and belittling people."]]


def test_dialogue_quotes_each_speaker_separately_en():
    out = md.quote_dialogue(EN91_PARTS, EN91, "en")
    assert out == ('"He who has an atom\'s weight of pride in his heart will not enter Paradise." A man said: '
                   '"A man loves that his garment be good and his sandal be good." He said: '
                   '"Allah is beautiful and loves beauty. Pride is rejecting the truth and belittling people."')


def test_dialogue_uzbek_comma_after_the_quote():
    matn = u'Кирмайди. Бир киши: "Хуш кўради", деди.'
    parts = [["q", u"Кирмайди."], ["t", u"Бир киши:"], ["q", u"Хуш кўради"], ["t", u", деди."]]
    assert md.quote_dialogue(parts, matn, "uz") == u"«Кирмайди». Бир киши: «Хуш кўради», деди."


def test_p525_a_lost_period_or_comma_comes_back_from_the_matn():
    # Bukhari #6465: TJ went out without its periods, UZ without its commas
    tj = u"Фармуд: «Давомдортаринаш, ҳарчанд кам бошад». Ва фармуд: «Он чиро ба ӯҳда гиред»."
    parts = [["t", u"Фармуд:"], ["q", u"Давомдортаринаш, ҳарчанд кам бошад"], ["t", u"Ва фармуд:"], ["q", u"Он чиро ба ӯҳда гиред"]]
    assert md.quote_dialogue(parts, tj, "tj", caption=True) == tj
    uz = u'У зот: "Кам бўлса ҳам, давомли бўлгани", дедилар.'
    parts = [["t", u"У зот:"], ["q", u"Кам бўлса ҳам давомли бўлгани"], ["t", u"дедилар"]]
    assert md.quote_dialogue(parts, uz, "uz") == u"У зот: «Кам бўлса ҳам, давомли бўлгани», дедилар."


def test_p525_a_mark_changed_on_purpose_or_moved_stays():
    matn = u"I said, What is this? He said, Go."
    parts = [["t", "I said:"], ["q", "What is this?"], ["t", "He said:"], ["q", "Go."]]
    assert md.quote_dialogue(parts, matn, "en") == 'I said: "What is this?" He said: "Go."'
    matn = u"Бир киши: Хуш кўради, деди."
    parts = [["t", u"Бир киши:"], ["q", u"Хуш кўради"], ["t", u", деди."]]
    assert md.quote_dialogue(parts, matn, "uz") == u"Бир киши: «Хуш кўради», деди."


def test_dialogue_that_changes_a_word_is_refused():
    bad = [list(p) for p in EN91_PARTS]
    bad[4][1] = bad[4][1].replace("belittling", "despising")
    try:
        md.quote_dialogue(bad, EN91, "en")
    except ValueError as e:
        assert "letter for letter" in str(e)
    else:
        raise AssertionError("a changed word was accepted")


def test_dialogue_reaches_the_s_block():
    lines = md.build_draft("X narrated that the Prophet ﷺ said:", EN91, dict(BLOCK, dialogue=EN91_PARTS), "en")
    assert lines[0].startswith('S: X narrated that the Prophet ﷺ said: "He who has')
    assert ' A man said: "A man loves' in lines[0]


def test_caption_quotes_each_speaker_in_guillemets_p415():
    out = md.quote_dialogue(EN91_PARTS, EN91, "en", caption=True)
    assert out.startswith(u"\u00abHe who has") and u'Paradise.\u00bb A man said: \u00abA man loves' in out
    blocks = md.caption_blocks({"number": "91", "library_id": "x",
                                "langs": {"en": dict(BLOCK, dialogue=EN91_PARTS)}}, {"text_english": EN91})
    assert blocks["langs"]["en"]["matn_quoted"] == out
    assert "matn_quoted" not in md.caption_blocks({"number": "1", "library_id": "x",
                                                   "langs": {"en": BLOCK}}, {"text_english": "x."})["langs"]["en"]


def test_p468_suffix_glued_to_the_salawat_is_caught():
    drafts = {"uz": ["S: Мен Аллоҳнинг Расули ﷺни кўрмадим.", "M: m", "H: h", "C: c"],
              "tj": ["S: Ман Расули Аллоҳ ﷺ-ро надидам.", "M: m", "H: h", "C: c"]}
    words = [(l, w) for l, w, _ in md.mixed_in_drafts(drafts)]
    assert ("uz", "ﷺни") in words and ("tj", "ﷺ-ро") in words


def test_p468_salawat_after_the_noun_passes():
    drafts = {"uz": ["S: Мен Аллоҳнинг Расулини ﷺ кўрмадим.", "M: Пайғамбарни ﷺ", "H: h", "C: c"],
              "tj": ["S: Ман Расули Аллоҳро ﷺ надидам.", "M: m", "H: h", "C: c"]}
    assert md.mixed_in_drafts(drafts) == []


def test_p517_paragraph_breaks_in_the_matn_stay_on_one_line():
    q = md.quote_matn(u"first part?\n\nsecond part.", "ru")
    assert "\n" not in q and u"first part? second part" in q
