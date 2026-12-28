"""P519: a dry run of translate-candidates makes no model call and leaves the review file
alone. Temp directory; no network, no key."""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    'translate_candidates_dry', os.path.join(HERE, '..', 'translate-candidates.py'))
tc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tc)


def _boom(*a, **k):
    raise AssertionError('the paid model was called in a dry run')


def test_dry_run_calls_no_model_and_keeps_the_review_file(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)
    os.makedirs('out')
    with open(tc.OUT_PATH, 'w', encoding='utf-8') as fh:
        fh.write('reviewed')
    env = {tc.URL_KEYS[0]: 'u', tc.SERVICE_KEYS[0]: 'k'}
    monkeypatch.setattr(tc, 'load_env', lambda: env)
    monkeypatch.setattr(tc, 'sb_get', lambda *a, **k: [
        {'collection': 'C', 'hadith_number': '1', 'text_arabic': 'x'}])
    monkeypatch.setattr(tc, 'translate', _boom)
    monkeypatch.setattr(sys, 'argv', ['translate-candidates.py', '--row', '1'])
    assert tc.main() == 0
    assert 'DRY RUN - no model calls' in capsys.readouterr().out
    with open(tc.OUT_PATH, encoding='utf-8') as fh:
        assert fh.read() == 'reviewed'
