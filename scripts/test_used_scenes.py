import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('used_scenes', os.path.join(HERE, 'used-scenes.py'))
us = importlib.util.module_from_spec(spec); spec.loader.exec_module(us)

T = """| b1-old, x | 1 set | 2026-01-01 (R1) | . |
| m2699-tent, debt, masjid | 1 set | 2026-12-06 (R330-R333) | . |
| b1145-tianshan, window, clock | 1 set | 2026-12-08 (R358-R361) | . |
"""

def test_rows_sorted_newest_first():
    s = us.sets_from_tracker(T)
    assert [x['set'] for x in s] == ['b1145', 'm2699', 'b1']
    assert s[0]['scenes'] == ['b1145-tianshan', 'b1145-window', 'b1145-clock']

def test_keys_from_names():
    assert set(us.keys_in('tianshan window clock')) >= {'window', 'clock'}
    assert 'tent' in us.keys_in('tent')
    assert 'mountain' in us.keys_in('Tian Shan peaks')

def test_no_false_hits():
    assert 'mat' not in us.keys_in('matn on the wall')
    assert 'sea' not in us.keys_in('season')

def test_check_flags_clash(tmp_path, capsys):
    p = tmp_path / 'reel-tracker.md'; p.write_text(T, encoding='utf-8')
    rc = us.main(['--tracker', str(p), '--prompts', str(tmp_path), '--sets', '2', '--check', 'Bedouin tent, harbour'])
    out = capsys.readouterr().out
    assert rc == 1 and 'tent' in out and 'm2699' in out

def test_check_ok(tmp_path, capsys):
    p = tmp_path / 'reel-tracker.md'; p.write_text(T, encoding='utf-8')
    rc = us.main(['--tracker', str(p), '--prompts', str(tmp_path), '--sets', '2', '--check', 'harbour, olive grove'])
    assert rc == 0

def test_sets_missing_from_scene_table_come_from_still_prompts(tmp_path):
    (tmp_path / 'b5641-thorn-still.json').write_text('{}', encoding='utf-8')
    log = '| 2026-12-22 | R434-R437 - Sahih al-Bukhari #5641 (5641-5642) EN |'
    s = us.sets_from_log(log, str(tmp_path), set())
    assert s[0]['set'] == 'b5641' and s[0]['scenes'] == ['b5641-thorn']
