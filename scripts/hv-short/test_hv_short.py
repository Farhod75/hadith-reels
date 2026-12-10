import importlib.util, json, os, pytest
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('hv_short', os.path.join(HERE, 'hv_short.py'))
hv = importlib.util.module_from_spec(spec); spec.loader.exec_module(hv)
L = {k: 'x' for k in hv.LABELS}

def cfg(tmp_path, **over):
    c = {'slug': 's', 'claim_ar': 'ع', 'grade_ar': 'موضوع', 'bed': 'b.mp3',
         'langs': {'en': {'text': 'Going around. Fake. Authentic. Check.', 'marks': ['Fake', 'Authentic', 'Check'], 'L': dict(L)}}}
    c.update(over); p = tmp_path / 'c.json'; p.write_text(json.dumps(c, ensure_ascii=False), encoding='utf-8'); return str(p)

def test_phases_order_and_lead():
    P = hv.phases('aaaa bbbb cccc dddd', ['bbbb', 'cccc', 'dddd'], 10.0)
    assert P == sorted(P) and P[0] == round(5 / 19 * 10 + 0.4, 2)

def test_load_ok(tmp_path):
    assert hv.load(cfg(tmp_path))['slug'] == 's'

def test_mark_not_in_text(tmp_path):
    p = cfg(tmp_path, langs={'en': {'text': 'a b c', 'marks': ['a', 'b', 'zzz'], 'L': dict(L)}})
    with pytest.raises(SystemExit): hv.load(p)

def test_missing_label(tmp_path):
    l2 = dict(L); del l2['src']
    p = cfg(tmp_path, langs={'en': {'text': 'a b c', 'marks': ['a', 'b', 'c'], 'L': l2}})
    with pytest.raises(SystemExit): hv.load(p)

def test_shipped_configs_load():
    d = os.path.join(HERE, 'shorts')
    for f in os.listdir(d):
        c = hv.load(os.path.join(d, f)); assert set(c['langs']) == {'en', 'ru', 'uz', 'tj'}
