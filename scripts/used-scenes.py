"""used-scenes.py - what places/objects the last N scene sets used, so the next set does not repeat them.

Operator rule (soft): keep places and objects distinct across the last 5-6 hadiths.
Source: the scene table in reel-tracker.md (rows "| <id>-a, b, c | 1 set | YYYY-MM-DD ...")
plus each scene's still prompt in assets/still-prompts/ when there is one.

  python scripts/used-scenes.py                     # last 6 sets, newest first, + AVOID list
  python scripts/used-scenes.py --sets 5
  python scripts/used-scenes.py --check "tent, harbour, clock tower"   # exit 1 on a clash
"""
import argparse, glob, io, json, os, re, sys

# Places/objects worth keeping apart. Plural/variant forms map to one key.
VOCAB = {
    'tent': ['tent', 'beit al-shaar'], 'masjid': ['masjid', 'mosque', 'minaret', 'nabawi', 'haram'],
    'door': ['door', 'doorway', 'gate'], 'window': ['window', 'lattice', 'mashrabiya'],
    'lamp': ['lamp', 'lantern', 'candle'], 'dawn': ['dawn', 'sunrise', 'fajr', 'first light'],
    'dusk': ['dusk', 'sunset', 'maghrib'], 'night sky': ['stars', 'starry', 'night sky', 'milky way', 'sky'],
    'sea': ['sea', 'ocean', 'wave', 'foam', 'beach', 'shore', 'red sea', 'harbour', 'harbor', 'redsea'],
    'desert': ['desert', 'dune', 'sand'], 'oasis': ['oasis'], 'palm': ['palm', 'date palm', 'dates'],
    'mountain': ['mountain', 'peak', 'highland', 'cliff', 'tian shan', 'tianshan', 'simien', 'taif'],
    'garden': ['garden', 'orchard'], 'well': ['well'], 'river': ['river', 'stream', 'wadi'],
    'mat': ['mat', 'prayer rug', 'rug'], 'book/ink': ['book', 'ink', 'qalam', 'pen', 'manuscript', 'scroll'],
    'clock': ['clock', 'hourglass'], 'tree': ['tree', 'acacia'], 'rain': ['rain', 'cloud'],
    'bread/food': ['bread', 'meal', 'food', 'suhoor', 'iftar', 'dish'], 'coins': ['coin', 'dirham', 'dinar', 'silver', 'gold'],
    'palace': ['palace', 'courtyard'], 'cell/prison': ['cell', 'prison', 'fetters', 'chains'],
    'airport/modern': ['airport', 'departure', 'depart', 'phone', 'screen', 'today'], 'tower houses': ['shibam', 'tower house', 'mud-brick tower'],
    'kaaba/mecca': ['kaaba', 'makkah', 'mecca', 'mina', 'arafat'], 'medina': ['medina', 'madinah'],
    'crescent/moon': ['crescent', 'moon', 'hilal'], 'scale': ['scale', 'balance'], 'cradle': ['cradle'],
}
ROW = re.compile(r'^\| ([a-z]+\d+)-([^|]+?) \| \d+ sets? \| (\d{4}-\d{2}-\d{2})', re.M)


def sets_from_tracker(text):
    out = []
    for m in ROW.finditer(text):
        prefix, rest, date = m.group(1), m.group(2), m.group(3)
        names = [n.strip() for n in rest.split(',') if n.strip()]
        out.append({'set': prefix, 'date': date, 'scenes': ['%s-%s' % (prefix, n) for n in names]})
    out.sort(key=lambda s: s['date'], reverse=True)
    return out


LOG_ROW = re.compile(r'^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*R(\d{3})-R\d{3}\s*-\s*([^#|]+?)\s*#(\d+)', re.M)
PREFIX = (('Bukhari', 'b'), ('Muslim', 'm'), ('Tirmidhi', 't'), ('Ahmad', 'ah'))


def sets_from_log(text, prompts_dir, have):
    """P502: sets with a change-log row but no scene-table row: scenes come from their still prompts."""
    out = []
    for date, first_r, coll, num in LOG_ROW.findall(text):
        prefix = next((p for k, p in PREFIX if k in coll), None)
        if not prefix or prefix + num in have:
            continue
        files = glob.glob(os.path.join(prompts_dir, prefix + num + '-*-still.json'))
        scenes = sorted(os.path.basename(f)[:-len('-still.json')] for f in files)
        if scenes:
            out.append({'set': prefix + num, 'date': date, 'reel': int(first_r), 'scenes': scenes})
    return out


def prompt_for(scene, prompts_dir):
    """Newest still prompt for a scene (b1145-tent also matches b1145-tent2), first sentence only."""
    files = sorted(glob.glob(os.path.join(prompts_dir, scene + '*-still.json')), key=os.path.getmtime)
    if not files:
        return ''
    try:
        p = json.load(io.open(files[-1], encoding='utf-8-sig')).get('prompt', '')
    except Exception:
        return ''
    # main subject only: up to the first comma / dash / full stop (background words stay out)
    return re.split(r',| - |\. ', p, 1)[0]


def keys_in(text):
    t = ' ' + text.lower().replace('-', ' ') + ' '
    found = []
    for key, words in VOCAB.items():
        if any(re.search(r'(?<![a-z])' + re.escape(w.strip().replace('-', ' ')) + r's?(?![a-z])', t) for w in words):
            found.append(key)
    return found


def analyse(sets, prompts_dir, n):
    recent = sets[:n]
    for s in recent:
        keys = []
        for sc in s['scenes']:
            for k in keys_in(sc.split('-', 1)[1] + ' ' + prompt_for(sc, prompts_dir)):
                if k not in keys:
                    keys.append(k)
        s['keys'] = keys
    return recent


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--sets', type=int, default=6)
    ap.add_argument('--check', default='', help='comma-separated places/objects planned for the next set')
    ap.add_argument('--tracker', default='reel-tracker.md')
    ap.add_argument('--prompts', default=os.path.join('assets', 'still-prompts'))
    a = ap.parse_args(argv)
    text = io.open(a.tracker, encoding='utf-8').read()
    sets = sets_from_tracker(text)
    sets += sets_from_log(text, a.prompts, {s['set'] for s in sets})
    sets.sort(key=lambda s: (s['date'], s.get('reel', 0)), reverse=True)
    recent = analyse(sets, a.prompts, a.sets)
    print('Last %d scene sets (newest first):' % len(recent))
    for s in recent:
        print('  %s  %-7s %s' % (s['date'], s['set'], ', '.join(x.split('-', 1)[1] for x in s['scenes'])))
        print('                   -> %s' % (', '.join(s['keys']) or '-'))
    avoid = []
    for s in recent:
        for k in s['keys']:
            if k not in avoid:
                avoid.append(k)
    print('AVOID in the next set: ' + ', '.join(avoid))
    if a.check:
        clash = []
        for item in [x.strip() for x in a.check.split(',') if x.strip()]:
            for k in keys_in(item):
                if k in avoid:
                    where = [s['set'] for s in recent if k in s['keys']]
                    clash.append('%s -> %s (used in %s)' % (item, k, ', '.join(where)))
        if clash:
            print('CLASH:'); [print('  ' + c) for c in clash]
            return 1
        print('check ok: nothing planned repeats the last %d sets' % len(recent))
    return 0


if __name__ == '__main__':
    sys.exit(main())
