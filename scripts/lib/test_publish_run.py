# -*- coding: utf-8 -*-
"""publish-run.mjs: what it would post, and when it stops. No browser, no network."""
import json
import os
import shutil
import subprocess

import pytest

_RUN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'publish-run.mjs'))
pytestmark = pytest.mark.skipif(not shutil.which('node'), reason='node is not installed')


def js(expression):
    code = 'const m = await import(%s); console.log(JSON.stringify(%s))' % (
        json.dumps('file:///' + _RUN.replace('\\', '/').lstrip('/')), expression)
    out = subprocess.run(['node', '--input-type=module', '-e', code], capture_output=True, text=True,
                         encoding='utf-8', check=True)
    return json.loads(out.stdout)


def test_done_is_skipped_and_unknown_is_never_repeated():
    state = {'meta-en': {'status': 'done'}, 'yt-en': {'status': 'unknown'}}
    got = js('m.plan(["meta","yt"], ["en","ru"], %s)' % json.dumps(state))
    assert got == {'todo': [['meta', 'ru'], ['yt', 'ru']], 'unknown': ['yt-en']}


@pytest.mark.parametrize('result, want', [
    ('"https://youtube.com/shorts/x"', None),
    ('{shared: "u"}', None),
    ('{wait: "thumbnails"}', 'wait'),
    ('{stop: "no cover"}', 'no cover'),
    ('{blocked: "upload running"}', 'upload running'),
    ('{len: 10, want: 20}', 'caption is 10 of 20 characters'),
    ('{len: 20, want: 20}', None),
])
def test_verdict(result, want):
    assert js('m.verdict(%s)' % result) == want


def test_the_texts_file_is_written_before_the_steps_are_generated():
    with open(_RUN, encoding='utf-8') as f:
        src = f.read()
    assert src.index("'scripts/parse-platform.py'") < src.index("'scripts/publish-js.py'")


def test_p531_the_record_of_a_tidied_set_is_found(tmp_path):
    import pathlib, subprocess
    mjs = pathlib.Path(__file__).resolve().parents[1] / 'publish-run.mjs'
    files = tmp_path / 'published' / 'adults' / 'bukhari-2072' / '_files'
    files.mkdir(parents=True)
    (files / 'publish-2072.json').write_text('{}')

    def ask():
        code = "import(%r).then(m => console.log(m.findState(%r, '2072')))" % (mjs.as_uri(), str(tmp_path))
        return pathlib.Path(subprocess.check_output(['node', '-e', code], text=True, encoding='utf-8').strip())
    assert ask() == files / 'publish-2072.json'
    (tmp_path / 'set-2072.json').write_text('{}')            # the same number in work again: its own record
    assert ask() == tmp_path / 'publish-2072.json'
