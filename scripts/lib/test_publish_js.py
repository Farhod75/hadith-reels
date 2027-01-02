"""scripts/publish-js.py - P439: the Meta/TikTok/YouTube scripts come from one tracked generator."""
import importlib.util
import json
import os
import shutil
import subprocess

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("publish_js", os.path.join(os.path.dirname(HERE), "publish-js.py"))
pj = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pj)

TEXTS = {"en": {"meta": 'Line "one"\nﷺ', "tt": "tt text #x", "yt_title": "T | Sahih",
                "yt_desc": "desc", "yt_tags": "a,b"}}


def test_meta_text_is_a_json_literal():
    js = pj.meta_js(TEXTS, "en")
    assert "const TXT=" + json.dumps(TEXTS["en"]["meta"], ensure_ascii=False) + ";" in js


def test_yt_waits_90s_and_does_not_throw_on_a_slow_check():
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    assert "waitFor({timeout:90000}).catch(()=>{})" in js
    assert "{name:'Create', exact:true}" in js   # 'Create' alone also matched 'Create playlist'


def test_yt_points_at_the_reel_and_the_cover_of_its_language():
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    assert json.dumps(os.path.join("R", "out", "work", "adults", "bukhari-7536", "en", "adults-en-bukhari-7536-reel.mp4")) in js
    assert json.dumps(os.path.join("R", "out", "work", "adults", "bukhari-7536", "en", "cover-7536-en.jpg")) in js


def test_a_missing_text_stops():
    with pytest.raises(SystemExit):
        pj.tt_js({"en": {"tt": "  "}}, "en")
    with pytest.raises(SystemExit):
        pj.yt_js({"en": {"yt_title": "t"}}, "en", "1", "s")


def test_newest_app_folder_wins(tmp_path):
    for n, t in (("app-6.6395.0", 1000), ("app-6.28899.6", 2000)):
        d = tmp_path / n / ".playwright-mcp"
        d.mkdir(parents=True)
        os.utime(str(d), (t, t))
    assert pj.playwright_dir(str(tmp_path)).endswith(os.path.join("app-6.28899.6", ".playwright-mcp"))


def test_no_app_folder_stops(tmp_path):
    with pytest.raises(SystemExit):
        pj.playwright_dir(str(tmp_path))

def test_yt_dismisses_leave_site_and_never_navigates_away_from_a_running_upload():
    # P445: #2589 RU hung on the "leave site?" prompt while EN was still uploading
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    assert "d.dismiss()" in js and "d.accept" not in js
    assert "return {blocked:" in js
    assert js.index("page.off('dialog'") < js.index("Upload videos")


def test_meta_share_refuses_without_a_cover_and_checks_the_audience():
    js = pj.meta_share_js()
    assert "if (!cov) return {stop:" in js
    assert js.index("if (!cov)") < js.index("Поделиться")
    assert '"[false,false,true,true,false]"' in js and '"[false,true,false,false,false]"' in js


def test_the_record_turns_unknown_only_at_the_publish_click():
    # P524: a copyright-check timeout, before the button, was recorded as "may already be posted"
    js = pj.meta_share_js()
    assert js.count("pressing();") == 1 and pj.YT_FINISH.count("pressing();") == 1
    assert js.index("audience not as expected") < js.index("pressing();") < js.index("{name:'Поделиться'}).last().click()")
    assert pj.YT_FINISH.index("checks not complete") < pj.YT_FINISH.index("pressing();") < pj.YT_FINISH.index("#done-button")


@pytest.mark.skipif(not shutil.which("node"), reason="node is not installed")
def test_a_copyright_check_that_never_ends_stops_before_the_button():
    code = """const fn = (0, eval)('(' + %s + ')'); let pressed = false;
const page = {getByText: () => ({count: async () => 1, first: () => ({waitFor: async () => { throw new Error('Timeout'); }})})};
console.log(JSON.stringify([await fn(page, () => { pressed = true; }), pressed]));""" % json.dumps(pj.meta_share_js())
    out = subprocess.run(["node", "--input-type=module", "-e", code], capture_output=True, text=True,
                         encoding="utf-8", check=True)
    result, pressed = json.loads(out.stdout)
    assert "nothing shared" in result["stop"] and pressed is False


def test_meta_upload_and_cover_point_at_the_given_files():
    assert json.dumps("U/adults-en-x-reel.mp4") in pj.meta_up_js("U/adults-en-x-reel.mp4")
    assert json.dumps("U/cover-1-en.jpg") in pj.meta_cover_js("U/cover-1-en.jpg")


def test_meta_up_stops_before_the_chooser_when_logged_out():
    js = pj.meta_up_js("V.mp4")
    assert "logged out or checkpoint" in js
    assert js.index("/login|checkpoint/i") < js.index("waitForEvent('filechooser'")


def test_yt_file_never_presses_done_and_the_finish_file_does():
    # P485: the generated yt file published EN on #233 without the operator's word
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    assert "done-button" not in js and "NOT published" in js
    assert "#done-button" in pj.YT_FINISH


def test_default_folder_falls_back_to_temp_playwright_mcp(tmp_path, monkeypatch):
    d = tmp_path / "Temp" / ".playwright-mcp"
    d.mkdir(parents=True)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    assert pj.playwright_dir() == str(d)



def test_yt_closes_the_hashtag_dropdown_without_clicking_the_title():
    # P489: on #5066 a real click on the title was intercepted by the hashtag dropdown and the upload stalled
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    assert "tb.nth(0).evaluate(e => e.focus())" in js
    assert "tb.nth(0).click(); await page.waitForTimeout(500)" not in js


def test_yt_stops_on_googles_identity_check_before_typing():
    # P508: the dialog covered the title field; only the operator may answer it
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    assert js.index("/Verify it.s you/") < js.index("tb.nth(0).click()")


def test_meta_upload_waits_for_the_composer_before_calling_it_logged_out():
    # P515: on a slow link the composer took over 6 s and a signed-in session was reported as a checkpoint
    assert pj.META_UP.index("waitFor({timeout:90000})") < pj.META_UP.index("logged out or checkpoint")


def test_p542_yt_declares_ai_content_and_stops_if_the_answer_did_not_stick():
    # #6488: the question was left unanswered and YouTube put its own AI label on all four Shorts
    js = pj.yt_js(TEXTS, "en", "7536", "bukhari-7536", repo="R")
    yes = js.index("[name=VIDEO_HAS_ALTERED_CONTENT_YES]")
    assert js.index("#toggle-button") < yes < js.index("#next-button")
    assert "VIDEO_HAS_ALTERED_CONTENT_NO" not in js
    assert js.index("the AI question was not answered") < js.index("#next-button")
