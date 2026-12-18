# P494: verify-matn-number.py falls back to sunnah.com's API when tohed serves a shorter variant.
import importlib.util
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_spec = importlib.util.spec_from_file_location("vmn", os.path.join(ROOT, "scripts", "verify-matn-number.py"))
vmn = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vmn)

ROW = {"collection": "Sahih Muslim", "hadith_number": "2742"}
BODY = "<p>قال \u201d إِنَّ الدُّنْيَا حُلْوَةٌ خَضِرَةٌ فَاتَّقُوا النِّسَاءَ \u201d</p>"


def _api(body):
    return lambda seg, num, api_key=None: {"hadith": [{"lang": "ar", "body": body}]}


def test_match_when_matn_is_on_the_api_page():
    ours = vmn.norm("إن الدنيا حلوة خضرة فاتقوا النساء")
    ok, note = vmn.sunnah_api_match(ROW, ours, "k", _api(BODY))
    assert ok and "muslim:2742" in note


def test_mismatch_when_matn_differs():
    ours = vmn.norm("إن الدنيا حلوة خضرة وفي رواية")
    ok, _ = vmn.sunnah_api_match(ROW, ours, "k", _api(BODY))
    assert not ok


def test_never_true_without_key_or_mapping_or_on_error():
    ours = vmn.norm("إن الدنيا")
    assert not vmn.sunnah_api_match(ROW, ours, "", _api(BODY))[0]
    assert not vmn.sunnah_api_match({"collection": "Musnad Ahmad", "hadith_number": "1"}, ours, "k", _api(BODY))[0]

    def boom(*a, **k):
        raise OSError("down")
    assert not vmn.sunnah_api_match(ROW, ours, "k", boom)[0]
