# scripts/lib/test_source_candidates.py
# Tests the runner's offline glue (parse_ref + dedup→queue_status).
# Run:  python scripts/lib/test_source_candidates.py   (no pytest needed)
import os, sys, importlib.util

_lib = os.path.dirname(__file__)
_scripts = os.path.dirname(_lib)
sys.path.insert(0, _lib)
sys.path.insert(0, _scripts)

# import the runner module by path (filename has a hyphen)
_path = os.path.join(_scripts, "source-candidates.py")
_spec = importlib.util.spec_from_file_location("source_candidates", _path)
sc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sc)

LIB = [
    {"id": "a", "collection": "Sahih al-Bukhari", "hadith_number": "1",
     "text_arabic": "إنما الأعمال بالنيات"},
    {"id": "b", "collection": "Sahih Muslim", "hadith_number": "223",
     "text_arabic": "الطهور شطر الإيمان"},
]


def test_parse_ref():
    assert sc.parse_ref("bukhari:1") == ("bukhari", "1")
    assert sc.parse_ref("Muslim:223") == ("muslim", "223")

def test_parse_ref_bad():
    try:
        sc.parse_ref("bukhari1")
        assert False, "should have raised"
    except ValueError:
        pass

def test_queue_status_duplicate():
    cand = {"collection": "Bukhari", "hadith_number": "1",
            "text_arabic": "إنّما الأعمالُ بالنيّاتِ"}
    out = sc.annotate_candidate(cand, LIB)
    assert out["queue_status"] == "duplicate"
    assert out["dedup"]["hard_hit"] is True

def test_queue_status_fuzzy():
    cand = {"collection": "Bukhari", "hadith_number": "9999",  # same text, new citation
            "text_arabic": "إنما الأعمال بالنيات"}
    out = sc.annotate_candidate(cand, LIB)
    assert out["queue_status"] == "review_fuzzy"
    assert out["dedup"]["hard_hit"] is False

def test_queue_status_new():
    cand = {"collection": "Abu Dawud", "hadith_number": "5",
            "text_arabic": "من حسن إسلام المرء تركه ما لا يعنيه"}
    out = sc.annotate_candidate(cand, LIB)
    assert out["queue_status"] == "new"


# ---- P527: refs and the Dorar query ----
def test_p527_refs_given_directly_or_refused():
    assert sc.load_refs("bukhari:6000, muslim:2752a", source="live") == ["bukhari:6000", "muslim:2752a"]
    assert sc.load_refs("66511", provider="hadeethenc") == ["66511"]
    for bad in ("out/no-such-file.txt", "6000"):
        try:
            sc.load_refs(bad, source="live")
            assert False, "should have raised"
        except ValueError:
            pass

def test_p527_dorar_is_asked_for_the_matn_without_the_isnad():
    full = 'حدثنا الحكم بن نافع سمعت رسول الله يقول \u200f"\u200f جعل الله الرحمة مائة جزء \u200f"\u200f.'
    assert sc.quoted_matn(full) == "جعل الله الرحمة مائة جزء"
    two = 'قال "جعل الله الرحمة" ثم قال "مائة جزء عنده"'
    assert sc.quoted_matn(two) == two
    assert sc.quoted_matn("بلا علامات") == "بلا علامات"

def test_p527_the_card_with_the_same_citation_comes_first():
    cards = [{"source": "صحيح الجامع", "number": "3095"}, {"source": "صحيح البخاري", "number": "6000"}]
    cand = {"collection": "bukhari", "hadith_number": "6000"}
    assert sc.same_citation(cand, cards) == [cards[1]]
    assert sc.same_citation({"collection": "", "hadith_number": ""}, cards) == []


# ---- P532: the isnad does not enter the matn ----
def test_p532_isnad_is_marked_and_trimmed_only_on_request():
    full = 'حَدَّثَنَا مُسَدَّدٌ، عَنْ نَافِعٍ أن رسول الله قال \u200f"\u200f كلكم راع فمسئول عن رعيته \u200f"\u200f.'
    c = {"text_arabic": full, "text_english": "Narrated"}
    sc.settle_matn(c, False)
    assert c["matn_intro_stripped"] is False and c["text_arabic"] == full
    assert "text_english" not in c and c["source_english"] == "Narrated"
    c = {"text_arabic": full}
    sc.settle_matn(c, True)
    assert c["text_arabic"] == "كلكم راع فمسئول عن رعيته." and c["matn_intro_stripped"] is True
    assert c["text_arabic_source"] == full
    cand = {"collection": "bukhari", "hadith_number": "2554"}
    card = {"source": "صحيح البخاري", "number": "2554", "rawi": "عبد الله بن عمر"}
    assert sc.card_narrator(cand, [card]) == "Ibn Umar"
    assert sc.card_narrator(cand, [card, dict(card, rawi="أبو هريرة")]) is None
    clean = {"text_arabic": "كلكم راع"}
    sc.settle_matn(clean, False)
    assert "matn_intro_stripped" not in clean


# ---- Dorar authority verdict (pure) ----
def test_dorar_daif_overrides_and_drops():
    cand = {"grade": "sahih", "text_arabic": "..."}  # Sunnah said sahih
    reason = sc.apply_dorar_verdict(cand, {"matched": True, "grade_bucket": "daif", "grade_raw": "ضعيف"})
    assert reason and "daif" in reason  # dropped on authority

def test_dorar_confirms_sahih():
    cand = {"grade": "hasan", "text_arabic": "..."}
    reason = sc.apply_dorar_verdict(
        cand, {"matched": True, "grade_bucket": "sahih", "muhaddith": "البخاري", "score": 0.99})
    assert reason is None
    assert cand["grade"] == "sahih"
    assert cand["grade_confirmed"] is True
    assert "dorar.net (authority" in cand["grading_source"]

def test_dorar_no_match_leaves_unconfirmed():
    cand = {"grade": "sahih", "text_arabic": "..."}
    reason = sc.apply_dorar_verdict(cand, {"matched": False, "score": 0.2})
    assert reason is None                    # not dropped
    assert cand["grade_confirmed"] is False  # but flagged — can't auto-promote


if __name__ == "__main__":
    fns = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    passed = failed = 0
    for n, f in fns:
        try:
            f(); passed += 1; print(f"✔ {n}")
        except AssertionError as e:
            failed += 1; print(f"✘ {n}: {e}")
        except Exception as e:      # an AttributeError is a failed test, not a
            failed += 1             # reason to abandon the remaining ones
            print(f"✘ {n}: {type(e).__name__}: {e}")
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
