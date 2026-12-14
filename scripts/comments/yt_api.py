"""yt_api.py - agent #15 step 2: YouTube comments through the YouTube Data API v3 (READ ONLY).

Replaces the YouTube Studio part of collect.js when YOUTUBE_API_KEY is set in .env.local
(an API key is enough for public comments; replying would need OAuth - not done here).

  python scripts/comments/yt_api.py                 # prints JSON {collected_at, errors, items}
  python scripts/comments/yt_api.py --days 3 --out out/yt-comments.json

Item shape matches collect.js: platform, author, creator, when, text, video, answered (+ id, video_id).
Quota: commentThreads.list and videos.list cost 1 unit per call.
"""
import argparse, datetime, io, json, os, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHANNEL = 'UCr4Y-G_66R1ju97R9eZbe3w'
API = 'https://www.googleapis.com/youtube/v3/'


def env_key(name='YOUTUBE_API_KEY'):
    if os.environ.get(name):
        return os.environ[name]
    p = os.path.join(ROOT, '.env.local')
    if os.path.exists(p):
        for line in io.open(p, encoding='utf-8'):
            if line.strip().startswith(name + '='):
                return line.split('=', 1)[1].strip().strip('"\'')
    return None


def get(endpoint, params, opener=urllib.request.urlopen):
    url = API + endpoint + '?' + urllib.parse.urlencode(params)
    with opener(url, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def to_items(threads, titles, channel=CHANNEL):
    out = []
    for t in threads:
        top = t['snippet']['topLevelComment']['snippet']
        if top.get('authorChannelId', {}).get('value') == channel:
            continue  # our own top-level comments
        replies = (t.get('replies') or {}).get('comments', [])
        answered = any(r['snippet'].get('authorChannelId', {}).get('value') == channel for r in replies)
        vid = t['snippet'].get('videoId') or top.get('videoId', '')
        out.append({'platform': 'youtube', 'id': t['id'], 'author': top.get('authorDisplayName', ''),
                    'creator': False, 'when': top.get('publishedAt', ''), 'text': top.get('textOriginal', top.get('textDisplay', '')),
                    'video_id': vid, 'video': titles.get(vid, ''), 'answered': answered})
    return out


def collect(key, days=3, max_pages=5, opener=urllib.request.urlopen, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    since = now - datetime.timedelta(days=days)
    threads, token, errors = [], None, []
    for _ in range(max_pages):
        params = {'part': 'snippet,replies', 'allThreadsRelatedToChannelId': CHANNEL, 'maxResults': 100,
                  'order': 'time', 'textFormat': 'plainText', 'key': key}
        if token:
            params['pageToken'] = token
        d = get('commentThreads', params, opener)
        page = d.get('items', [])
        threads += [t for t in page if t['snippet']['topLevelComment']['snippet'].get('publishedAt', '') >= since.strftime('%Y-%m-%dT%H:%M:%S')]
        token = d.get('nextPageToken')
        oldest = page[-1]['snippet']['topLevelComment']['snippet'].get('publishedAt', '') if page else ''
        if not token or (oldest and oldest < since.strftime('%Y-%m-%dT%H:%M:%S')):
            break
    ids = sorted({t['snippet'].get('videoId') for t in threads if t['snippet'].get('videoId')})
    titles = {}
    for i in range(0, len(ids), 50):
        v = get('videos', {'part': 'snippet', 'id': ','.join(ids[i:i + 50]), 'key': key}, opener)
        titles.update({x['id']: x['snippet']['title'] for x in v.get('items', [])})
    return {'collected_at': now.isoformat(), 'errors': errors, 'items': to_items(threads, titles)}


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')  # Windows cp1252 console/redirect
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', type=int, default=3)
    ap.add_argument('--out', default='')
    a = ap.parse_args(argv)
    key = env_key()
    if not key:
        print(json.dumps({'errors': ['YOUTUBE_API_KEY not set in .env.local - use collect.js (browser) for YouTube'], 'items': []}))
        return 2
    res = collect(key, a.days)
    s = json.dumps(res, ensure_ascii=False, indent=1)
    if a.out:
        io.open(a.out, 'w', encoding='utf-8').write(s)
    print(s)
    return 0


if __name__ == '__main__':
    sys.exit(main())
