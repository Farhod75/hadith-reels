import datetime, importlib.util, io, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('yt_api', os.path.join(HERE, 'yt_api.py'))
yt = importlib.util.module_from_spec(spec); spec.loader.exec_module(yt)
CH = yt.CHANNEL

def thread(i, when, author_ch='UCx', vid='v1', reply_by=None):
    t = {'id': 't%d' % i, 'snippet': {'videoId': vid, 'topLevelComment': {'snippet': {
        'authorDisplayName': '@u%d' % i, 'authorChannelId': {'value': author_ch}, 'publishedAt': when, 'textOriginal': 'hi %d' % i}}}}
    if reply_by:
        t['replies'] = {'comments': [{'snippet': {'authorChannelId': {'value': reply_by}}}]}
    return t

class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): pass

def opener_for(pages, videos):
    calls = []
    def op(url, timeout=30):
        calls.append(url)
        if 'commentThreads' in url:
            return Resp(json.dumps(pages.pop(0)).encode())
        return Resp(json.dumps(videos).encode())
    return op, calls

NOW = datetime.datetime(2026, 12, 9, 12, tzinfo=datetime.timezone.utc)

def test_items_and_answered_and_titles():
    pages = [{'items': [thread(1, '2026-12-09T10:00:00Z', reply_by=CH), thread(2, '2026-12-08T10:00:00Z'),
                        thread(3, '2026-12-08T09:00:00Z', author_ch=CH)]}]
    op, calls = opener_for(pages, {'items': [{'id': 'v1', 'snippet': {'title': 'T1'}}]})
    r = yt.collect('K', days=3, opener=op, now=NOW)
    assert [x['author'] for x in r['items']] == ['@u1', '@u2']   # own comment skipped
    assert r['items'][0]['answered'] and not r['items'][1]['answered']
    assert r['items'][0]['video'] == 'T1' and r['items'][0]['platform'] == 'youtube'

def test_stops_at_window():
    pages = [{'items': [thread(1, '2026-12-09T10:00:00Z'), thread(2, '2026-11-01T10:00:00Z')], 'nextPageToken': 'p2'},
             {'items': [thread(3, '2026-10-01T10:00:00Z')]}]
    op, calls = opener_for(pages, {'items': []})
    r = yt.collect('K', days=3, opener=op, now=NOW)
    assert [x['author'] for x in r['items']] == ['@u1']
    assert sum('commentThreads' in c for c in calls) == 1

def test_no_key(monkeypatch, capsys, tmp_path):
    monkeypatch.delenv('YOUTUBE_API_KEY', raising=False)
    monkeypatch.setattr(yt, 'ROOT', str(tmp_path))
    assert yt.main([]) == 2 and 'YOUTUBE_API_KEY' in capsys.readouterr().out
