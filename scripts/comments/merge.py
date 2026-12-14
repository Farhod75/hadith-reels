"""Merge YouTube API + browser collector results, keep only new comments (agent #15).

  python scripts/comments/merge.py --yt out/yt-comments.json --browser out/browser-comments.json

Writes out/comments-<YYYY-MM-DD>.json (all items) and prints JSON {counts, new:[...]}:
new = not in the previous out/comments-*.json (key platform+author+text), answered=false,
not by the channel. YouTube items from the browser are dropped when --yt has items.
"""
import argparse, datetime, glob, io, json, os, sys

OWN = ('sahihhadithreels', '@sahihhadithreels')


def load(p):
    if not p or not os.path.exists(p):
        return {'errors': [], 'items': []}
    d = json.load(io.open(p, encoding='utf-8'))
    return d if isinstance(d, dict) else {'errors': [], 'items': d}


def key(i):
    t = (i.get('text') or '').replace('...Read more', '')
    return (i.get('platform'), i.get('author'), ' '.join(t.split()))


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--yt', default='')
    ap.add_argument('--browser', default='')
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    a = ap.parse_args(argv)
    yt, br = load(a.yt), load(a.browser)
    bitems = br['items']
    if yt['items']:
        bitems = [i for i in bitems if i.get('platform') != 'youtube']
    items, seen = [], set()
    for i in yt['items'] + bitems:
        if key(i) not in seen:
            seen.add(key(i)); items.append(i)
    out_path = 'out/comments-%s.json' % a.date
    prev = sorted(p for p in glob.glob('out/comments-*.json') if os.path.normpath(p) != os.path.normpath(out_path))
    old = {key(i) for i in load(prev[-1])['items']} if prev else set()
    json.dump({'collected_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'errors': yt.get('errors', []) + br.get('errors', []), 'items': items},
              io.open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    new = [i for i in items if key(i) not in old and not i.get('answered')
           and not i.get('creator') and (i.get('author') or '').lower() not in OWN]
    counts = {}
    for i in new:
        counts[i['platform']] = counts.get(i['platform'], 0) + 1
    print(json.dumps({'saved': out_path, 'previous': prev[-1] if prev else None,
                      'errors': yt.get('errors', []) + br.get('errors', []),
                      'counts': counts, 'new': new}, ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
