# -*- coding: utf-8 -*-
"""site-videos.py - content/videos.json: which YouTube reel the hadith page shows, per language.

    python scripts/site-videos.py            # reads the channel, prints coverage, writes nothing
    python scripts/site-videos.py --write    # writes content/videos.json - run at every set close

Reads our own channel through the YouTube Data API (YOUTUBE_API_KEY, read only, about 25 quota units).
The hadith comes from the citation in the title, else the description; the language from the caption's own
words. A video whose hadith or language is not clear is listed and left out, never guessed. HV shorts about
fabricated reports are left out too: they are not a reel of the hadith they cite. The tracker's own links are
the check: where it names a video for a hadith and a language, the channel must agree.
"""
import argparse, io, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, 'content', 'videos.json')
LANGS = ('en', 'ru', 'uz', 'tj')
STEMS = {'bukhari': r'bukhari|бух[ао]р', 'muslim': r'muslim|муслим', 'tirmidhi': r'tirmidhi|т[еи]рм[ие]з',
         'abudawud': r'dawud|дауд|довуд', 'nasai': r"nasa.?i|наса|насо", 'ibnmajah': r'majah|маджа|можа|моҷа',
         'ahmad': r'musnad ahmad|муснади? а[хҳ]мад'}
CITE = re.compile(r'(?:%s)\w*\)?[,\s]*(?:#|№|no\.?)?\s*(\d{1,4})(?!\d)' % '|'.join('(?P<%s>%s)' % kv for kv in STEMS.items()), re.I)
# the words our captions use for "verify the hadith", then the language hashtag
LANG_MARKS = (('en', r'🔍 Verify|#english\b'), ('ru', r'Проверить хадис|#русский\b'),
              ('uz', r'Ҳадисни текшир|#ўзбекча\b'), ('tj', r'Ҳадисро санҷ|#тоҷикӣ'))
# how each language writes the collection in a title - it settles the language on its own
TITLE_MARKS = (('ru', r'Сахих|Джами|Сунан Абу Дауд|Сунан Ибн Маджа|Насаи|Муснад Ахмад'),
               ('uz', r'Саҳиҳ|Жомеъ|Сунан Абу Довуд|Сунан Ибн Можа|Насоий|Муснад Аҳмад'),
               ('tj', r'Саҳеҳи|Ҷомеъ|Сунани |Муснади '))
FABRICATED = re.compile(r'fabricated|выдуманн|тўқима|сохта', re.I)


def citations(text):
    """[(slug, number)] in order, each once. PURE."""
    out = []
    for m in CITE.finditer(text or ''):
        key = (next(k for k in STEMS if m.group(k)), str(int(re.search(r'(\d+)$', m.group(0)).group(1))))
        if key not in out:
            out.append(key)
    return out


def hadith_of(title, description):
    """The one hadith a video is about, or None when the text does not settle it. PURE."""
    for text in (title, description):
        c = citations(text)
        if len(c) == 1:
            return c[0]
        if len(c) > 1:
            return None
    return None


def language_of(title, description):
    """en, ru, uz, tj or None. PURE. The title decides first: the collection's name, then the letters."""
    hits = [l for l, pat in TITLE_MARKS if re.search(pat, title)]
    if len(hits) == 1:
        return hits[0]
    if not re.search('[\u0400-\u04ff]', title):
        return 'en'
    marks = [l for l, pat in LANG_MARKS if re.search(pat, '%s\n%s' % (title, description))]
    if len(marks) == 1:
        return marks[0]
    if re.search('[ӣӯҷ]', title, re.I):
        return 'tj'
    if re.search(r'ў|лар(?:га|нинг|ни|и)?\b', title, re.I):
        return 'uz'
    if not re.search('[ҳқғўӣӯҷ]', title, re.I) and re.search('[ыэщёь]', title, re.I):
        return 'ru'
    return None


def pick(videos):
    """{slug-number: {lang: id}} and the list of (id, title, why) left out. Newest adults reel first. PURE."""
    table, left = {}, []
    for v in sorted(videos, key=lambda v: (not v['kids'], v['published']), reverse=True):
        if FABRICATED.search(v['title']):
            left.append((v['id'], v['title'], 'HV short on a fabricated report'))
            continue
        if not v['public']:
            left.append((v['id'], v['title'], 'not public or not embeddable'))
            continue
        h, l = hadith_of(v['title'], v['description']), language_of(v['title'], v['description'])
        if not h or not l:
            left.append((v['id'], v['title'], 'hadith not clear' if not h else 'language not clear'))
            continue
        slot = table.setdefault('%s-%s' % h, {})
        if l in slot:
            left.append((v['id'], v['title'], 'another reel of %s-%s %s is used' % (h + (l,))))
        else:
            slot[l] = v['id']
    return table, left


def tracker_links(text):
    """{(slug-number, lang): {ids}} from the Active reels rows, HV shorts left out. PURE."""
    slugs = json.load(io.open(os.path.join(REPO, 'content', 'explanations', 'collections.json'), encoding='utf-8'))
    out = {}
    for line in text.splitlines():
        if not re.match(r'^\| R\d+ \|', line):
            continue
        c = [x.strip() for x in line.split('|')]
        m = re.match(r'(.+?) #(\d+)$', c[3])
        if not m or m.group(1) not in slugs or c[10].startswith('hv-') or c[6].startswith('HV short'):
            continue
        ids = set(re.findall(r'(?:youtube\.com/shorts/|youtu\.be/)([\w-]{11})(?![\w-])', ' '.join(c[19:])))
        if ids:
            out.setdefault(('%s-%s' % (slugs[m.group(1)], m.group(2)), c[8].lower()), set()).update(ids)
    return out


def channel():
    sys.path.insert(0, os.path.join(REPO, 'scripts', 'comments'))
    import yt_api as y
    key = y.env_key()
    if not key:
        raise SystemExit('YOUTUBE_API_KEY is not in .env.local')
    ids, token = [], None
    while True:
        p = {'part': 'contentDetails', 'playlistId': 'UU' + y.CHANNEL[2:], 'maxResults': 50, 'key': key}
        if token:
            p['pageToken'] = token
        d = y.get('playlistItems', p)
        ids += [i['contentDetails']['videoId'] for i in d['items']]
        token = d.get('nextPageToken')
        if not token:
            break
    out = []
    for i in range(0, len(ids), 50):
        for v in y.get('videos', {'part': 'snippet,status', 'id': ','.join(ids[i:i + 50]), 'key': key})['items']:
            s, t = v['snippet'], v['status']
            out.append({'id': v['id'], 'title': s['title'], 'description': s['description'], 'published': s['publishedAt'],
                        'public': t['privacyStatus'] == 'public' and t.get('embeddable', False), 'kids': bool(t.get('madeForKids'))})
    return out


def main():
    ap = argparse.ArgumentParser(description='YouTube reels for the hadith pages (dry run unless --write).')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    videos = channel()
    table, left = pick(videos)
    known = {v['id'] for v in videos}
    links = tracker_links(io.open(os.path.join(REPO, 'reel-tracker.md'), encoding='utf-8-sig').read())
    wrong = [(k, sorted(ids), table.get(k[0], {}).get(k[1])) for k, ids in sorted(links.items())
             if ids & known and table.get(k[0], {}).get(k[1]) not in ids]
    print('%d videos on the channel -> %d hadiths, %d reels; %d hadiths in all four languages' % (
        len(videos), len(table), sum(len(x) for x in table.values()), sum(len(x) == 4 for x in table.values())))
    print('tracker links checked: %d, disagree: %d' % (len(links), len(wrong)))
    for w in wrong:
        print('   %s %s: tracker %s, channel %s' % (w[0][0], w[0][1], ', '.join(w[1]), w[2]))
    for x in left:
        print('   left out  %s  %s  (%s)' % x)
    for k in sorted(table):
        if len(table[k]) < 4:
            print('   %s: no %s' % (k, ', '.join(l for l in LANGS if l not in table[k])))
    if not a.write:
        print('DRY RUN - nothing written. Add --write.')
        return 0
    data = {k: {l: table[k][l] for l in LANGS if l in table[k]} for k in sorted(table)}
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(data, indent=1) + '\n')
    print('wrote content/videos.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
