# scripts/tidy-out.py - sort out/ by the P106 layout (operator 2026-11-03 21:43 and 22:08: "the folder order we agreed").
# P106: work/ holds the CURRENT set only, published/ is the archive in the same {style}/{slug}/ shape. It drifted:
# work/ held ~50 sets. Now: every published set's work/{style}/{slug} moves to published/{style}/{slug}, test folders
# go to _legacy/, and the loose files of a set go INTO that set's published folder (_files/), so one folder is one set.
# DRY RUN by default: writes out/_tidy_plan.csv (from,to,reason) and prints counts. --apply moves, and
# writes out/_tidy_undo.ps1 that moves every file back. Nothing is deleted. Subfolders are not touched.
#
# Stays at the top of out/ (tools read these paths): the files of the sets NOT yet published -
# a work/ folder, or (P373) a set-<n>.json for a number the tracker has not published
# (2734, 223), and the global working files the scripts name (candidate/candidates JSON, reports,
# source-queries/refs, translations JSON, probe reports).
# Everything else goes under out/_archive/:
#   sets/<number>/   loose files of a set whose slug folder cannot be identified (else published/{style}/{slug}/_files/)
#   scripts/         other one-off scripts (.py .ps1 .js .sh .sql .ts .bak)
#   logs/            .log .err .out
#   commit-msgs/     commit_msg_*.txt, msg_*.txt
#   misc/            the rest that is clearly ours (txt/json/md not read by any tool)
# and out/deliverables/ for files meant for the operator (FB cover and avatar, the Sol audit zip, loose mp4/jpg).
# P531: the subfolders of out/ too. KEEP_DIRS stay (tools read them); a folder that names a published
# set (publish-js-2449, prev6015, qa528, hv5-frames-en) goes into that set's _files/; the rest goes to
# _archive/dirs/ once it is two days old. A work/ folder is published when the tracker names its slug
# (the HV shorts have no number); one with no reel and untouched for a week goes to _archive/work-old/.
# P444: out/refs/ too - a still that no scene was animated from (assets/scene-prompts/*.json "image")
# and the registry does not name goes to out/refs/_unused/ once its set is published; logs and .done
# markers in refs/ go to _archive/logs/refs/. docs-set.py runs --apply at every set close.
import csv, io, os, re, sys, shutil, time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, 'out')
UNPUBLISHED = set()   # filled in main(): numbers of work/ sets the tracker has not published yet
KEEP_EXACT = {'candidate-translations.json', 'candidate-translations.reviewed.json', 'candidate-verdicts.json',
              'candidates-dorar.json', 'candidates-dropped.json', 'candidates.json', 'matn-number-report.json',
              'matn-verify-report.json', 'diacritic-audit.json', 'he-refs.txt', 'source-queries.txt',
              'source-refs.txt', 'tajik-translations.json', 'uzbek-scripts.json', 'model-probe.json',
              'model-probe.txt', 'last-parse-failure.txt', '_tidy_plan.csv', '_tidy_undo.ps1',
              'hadeethenc-map.tsv', '_devserver.pid'}
KEEP_DIRS = {'backgrounds', 'refs', 'work', 'published', '_archive', '_legacy', 'deliverables', 'fonts',
             'library-narration', 'source-cache', 'talking', 'views'}
DIR_ALIAS = {'hv5': 'hv-five-nights', 'hvr': 'hv-rajab-fake'}   # their page frames, before the slug was used
DIR_AGE, WORK_AGE, LOOSE_AGE = 2, 7, 14                          # days
COMMENTS_FILE = re.compile(r'^comments-\d{4}-\d{2}-\d{2}\.json$')   # the daily digest's own collections
LIVE_SET_FILE = re.compile(r'^(caption-(\d+)(-[a-z]{2})?(-tg-video)?\.(txt|json)|draft-[a-z-]+?-(\d+)-[a-z]{2}\.txt|'
                           r'set-(\d+)\.json|tg-(\d+)\.(json|log)|clips-(\d+)\.json|render-[a-z-]+?-(\d+)\.(json|log)|'
                           r'platform-(\d+)\.md|cover-(\d+)-[a-z]{2}\.jpg)$')   # P374: covers + platform texts
SCRIPT = {'.py', '.ps1', '.js', '.sh', '.sql', '.ts', '.bak'}
LOG = {'.log', '.err', '.out'}


def published_numbers():
    t = io.open(os.path.join(REPO, 'reel-tracker.md'), encoding='utf-8-sig').read()
    return set(re.findall(r'^\| R\d+ \| [\d-]+ \| [^|#]*#(\d+) \|', t, re.M))


def published_slugs():
    """P531: the slug column of the tracker - the HV shorts carry no hadith number in theirs."""
    t = io.open(os.path.join(REPO, 'reel-tracker.md'), encoding='utf-8-sig').read()
    rows = [[c.strip() for c in l.split('|')] for l in t.splitlines() if re.match(r'^\| R\d+ \|', l)]
    return {c[10] for c in rows if len(c) > 10 and re.match(r'^[a-z][a-z0-9-]+$', c[10])}


def hv_slug(name, slugs):
    """hv-five-nights-en.html, hv-rajab-page.html, hv5-frames-en -> the slug of that HV short, or None. PURE."""
    for alias, slug in DIR_ALIAS.items():
        if name.startswith(alias + '-') and slug in slugs:
            return slug
    whole = [s for s in slugs if s.startswith('hv-') and re.search(r'(?<![a-z0-9])%s(?![a-z0-9])' % re.escape(s), name)]
    if whole:                                       # P543: caption-hv-rajab-27-en.txt; the 27 is not a hadith number
        return max(whole, key=len)
    hits = [s for s in slugs if s.startswith('hv-') and name.startswith('-'.join(s.split('-')[:2]) + '-')]
    return hits[0] if len(hits) == 1 else None


def classify_dir(name, known, slugs, age_days):
    """P531. PURE. (kind, value, why) for one folder at the top of out/: kind is keep, set, slug or archive."""
    if name in KEEP_DIRS:
        return 'keep', None, 'a tool reads it'
    hv = hv_slug(name, slugs)
    if hv:
        return 'slug', hv, 'published HV short'
    num = set_number(name, known | UNPUBLISHED)
    if num in UNPUBLISHED:
        return 'keep', None, 'set %s in work - stays' % num
    if num:
        return 'set', num, 'published set %s' % num
    if age_days < DIR_AGE:
        return 'keep', None, 'changed in the last %d days - stays' % DIR_AGE
    return 'archive', os.path.join('_archive', 'dirs'), 'no tool reads it'


def newest_age(path):
    """Days since the newest file under path changed (the folder itself when it is empty)."""
    if os.path.isfile(path):
        return (time.time() - os.path.getmtime(path)) / 86400.0
    t = [os.path.getmtime(os.path.join(r, f)) for r, _, fs in os.walk(path) for f in fs]
    return (time.time() - (max(t) if t else os.path.getmtime(path))) / 86400.0


def in_preparation(top_names, known):
    """P373: numbers of sets being prepared - a set-<n>.json at the top of out/ for a
    number the tracker has not published. Such a set has drafts and a caption JSON
    but no work/ folder until its narration is recorded, and P373 archived exactly
    those files as 'not read by any tool'. Pure."""
    out = set()
    for name in top_names:
        m = re.match(r'^set-(\d+)\.json$', name)
        if m and m.group(1) not in known:
            out.add(m.group(1))
    return out


def set_number(name, known):
    stem = re.sub(r'^w\d+_', '', name)                     # w47_reg2749.py -> reg2749.py
    stem = re.sub(r'\d{4}-\d{2}-\d{2}', '', stem)           # P531: a date is not a hadith number
    found = [n for n in re.findall(r'(?<!\d)(\d{2,5})(?!\d)', stem) if n in known]
    return found[0] if len(set(found)) == 1 else None


def classify(name, known, age_days=0):
    ext = os.path.splitext(name)[1].lower()
    if name in KEEP_EXACT:
        return None, 'tool input/output - stays'
    m = LIVE_SET_FILE.match(name)
    num = set_number(name, known | UNPUBLISHED)
    if num in UNPUBLISHED and m:
        return None, 'unpublished set %s - stays' % num
    if num and num not in UNPUBLISHED:
        return os.path.join('_archive', 'sets', num), 'published set %s' % num
    if num in UNPUBLISHED:
        # P378: a set in work still runs its one-offs (a Kling runner, its logs). Archiving them
        # mid-run moved #6405's runner and logs while Kling was writing. They go with the set's
        # files when the tracker publishes it.
        return None, 'unpublished set %s, in work - stays' % num
    if name.startswith(('source-queries', 'proposed-')) and age_days < LOOSE_AGE:
        return None, 'tool input, recent - stays'
    if COMMENTS_FILE.match(name) and age_days < LOOSE_AGE:
        # The daily comment digest compares the new collection with the previous
        # out/comments-<date>.json and keeps only what is new since then. On 2027-01-01 the
        # tidy moved every one of them to _archive/misc as 'not read by any tool', which
        # would have made the whole backlog look new again on the next run. The recent ones
        # stay at the top of out/, where the digest looks for them.
        return None, 'tool input, recent - stays'
    if name.startswith('fb-') or ext in ('.zip', '.mp4', '.jpg', '.png'):
        return 'deliverables', 'for the operator'
    if name.startswith('commit_msg') or name.startswith('msg_') or re.match(r'^_?commit_?msg', name):
        return os.path.join('_archive', 'commit-msgs'), 'commit message'
    if ext in LOG:
        return os.path.join('_archive', 'logs'), 'log'
    if ext in SCRIPT:
        return os.path.join('_archive', 'scripts'), 'one-off script'
    if ext in ('.txt', '.json', '.md', '.csv'):
        return os.path.join('_archive', 'misc'), 'not read by any tool'
    if age_days >= LOOSE_AGE:                                 # P531
        return os.path.join('_archive', 'misc'), 'unrecognised, untouched for two weeks'
    return None, 'unrecognised - left in place'


REF_IMAGE = {'.jpg', '.jpeg', '.png', '.webp'}


def used_refs(repo=REPO):
    """P444: lower-case file names of the stills a scene was animated from (the scene sidecar's
    "image") or that the asset registry names. These stay in out/refs/."""
    import glob, json
    used = set()
    # P531: a scene moved in code has no scene sidecar; its still is the "chosen" one of the still sidecar
    for f in glob.glob(os.path.join(repo, 'assets', 'still-prompts', '*-still.json')):
        try:
            d = json.load(io.open(f, encoding='utf-8-sig'))
        except (ValueError, OSError):
            continue
        if isinstance(d, dict) and isinstance(d.get('chosen'), int):
            used.add('%s-%d.jpg' % (os.path.basename(f)[:-len('-still.json')].lower(), d['chosen']))
    for f in glob.glob(os.path.join(repo, 'assets', 'scene-prompts', '*.json')):
        try:
            d = json.load(io.open(f, encoding='utf-8-sig'))
        except (ValueError, OSError):
            continue
        v = d.get('image') if isinstance(d, dict) else None
        if isinstance(v, str) and 'refs' in v:
            used.add(re.split(r'[\\/]', v)[-1].lower())
    reg = os.path.join(repo, 'assets', 'asset-registry.json')
    if os.path.exists(reg):
        t = io.open(reg, encoding='utf-8').read()
        used.update(m.lower() for m in re.findall(r'refs[\\/]+([A-Za-z0-9._-]+\.(?:jpg|jpeg|png|webp))', t))
    return used


def classify_ref(name, used, unpublished):
    """PURE. (destination under out/ or None, why) for one file at the top of out/refs/."""
    low, ext = name.lower(), os.path.splitext(name)[1].lower()
    if ext in LOG or ext == '.done':
        return os.path.join('_archive', 'logs', 'refs'), 'log'
    if ext not in REF_IMAGE:
        return None, 'not an image - left in place'
    if low in used:
        return None, 'a scene was animated from it'
    m = re.match(r'^[a-z]+(\d{1,5})-', low)
    if m and m.group(1) in unpublished:
        return None, 'set %s still in work - the operator may re-pick' % m.group(1)
    return os.path.join('refs', '_unused'), 'no scene uses it'


def slug_dirs():
    out = {}
    for root in ('work', 'published'):
        for style in ('adults', 'kids'):
            d = os.path.join(OUT, root, style)
            if os.path.isdir(d):
                for s in os.listdir(d):
                    out.setdefault(s, set()).add(style)
    return out


def number_to_slugdir(num, slugs):
    hits = [(st, s) for s, styles in slugs.items() for st in styles if re.search(r'(?<!\d)%s$' % num, s)]
    return hits[0] if len(hits) == 1 else None


def stale_work(style):
    """P531: names in work/<style>/ with no finished reel, no set file and nothing changed for a week."""
    d, out = os.path.join(OUT, 'work', style), set()
    for s in os.listdir(d) if os.path.isdir(d) else []:
        p = os.path.join(d, s)
        reel = any(f.endswith('-reel.mp4') for _, _, fs in os.walk(p) for f in fs)
        num = re.search(r'(\d+)$', s)
        if not reel and newest_age(p) >= WORK_AGE and not (num and os.path.exists(os.path.join(OUT, 'set-%s.json' % num.group(1)))):
            out.add(s)
    return out


def plan_work_moves(known, slugs=()):
    moves = []
    root = os.path.join(OUT, 'work')
    for name in sorted(os.listdir(root)) if os.path.isdir(root) else []:        # P531: work/audition, a stray file
        if name not in ('adults', 'kids') and newest_age(os.path.join(root, name)) >= WORK_AGE:
            moves.append((os.path.join('work', name), os.path.join('_archive', 'work-old', name), 'old test'))
    for style in ('adults', 'kids'):
        d = os.path.join(OUT, 'work', style)
        if not os.path.isdir(d):
            continue
        for s in sorted(os.listdir(d)):
            src = os.path.join('work', style, s)
            m = re.search(r'(\d+)$', s) if os.path.isdir(os.path.join(OUT, src)) else None
            if s in slugs or (m and m.group(1) in known):
                moves.append((src, os.path.join('published', style, s), 'published set'))
            elif s in stale_work(style):
                moves.append((src, os.path.join('_archive', 'work-old', style, s), 'no reel, untouched for a week'))
            elif s.startswith('nonexistent') or s.endswith('-9999'):
                moves.append((src, os.path.join('_legacy', 'work-tests', style, s), 'test folder'))
            elif m and m.group(1) in UNPUBLISHED:
                continue                                    # current, not yet published - stays in work/
    return moves


def free_name(target, src):
    """P531: push.log is already in the archive -> push-20261230.log. A skip left such files at the top for good."""
    if not os.path.exists(target):
        return target
    stem, ext = os.path.splitext(target)
    stem += time.strftime('-%Y%m%d', time.localtime(os.path.getmtime(src)))
    k, out = 1, stem + ext
    while os.path.exists(out):
        k += 1
        out = '%s-%d%s' % (stem, k, ext)
    return out


def plan_dir_moves(known, slugs, slugdirs):
    """P531: (source, destination folder, why) for the folders at the top of out/."""
    moves, kept = [], []
    for name in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, name)
        if not os.path.isdir(p):
            continue
        kind, val, why = classify_dir(name, known, slugs, newest_age(p))
        if kind == 'keep':
            kept.append((name, why))
        elif kind == 'archive':
            moves.append((name, val, why))
        else:
            sd = number_to_slugdir(val, slugdirs) if kind == 'set' else next(((st, val) for st in slugdirs.get(val, ())), None)
            moves.append((name, os.path.join('published', sd[0], sd[1], '_files') if sd else os.path.join('_archive', 'sets', val), why))
    return moves, kept


def restore_refs(used):
    """P531: chosen stills an earlier run put in refs/_unused/ go back to refs/."""
    d = os.path.join(OUT, 'refs', '_unused')
    return [(os.path.join('refs', '_unused', n), 'refs', 'chosen still') for n in (sorted(os.listdir(d)) if os.path.isdir(d) else [])
            if n.lower() in used and not os.path.exists(os.path.join(OUT, 'refs', n))]


def main():
    apply = '--apply' in sys.argv
    known = published_numbers()
    slugs = slug_dirs()
    pub = published_slugs()
    for style in ('adults', 'kids'):
        d = os.path.join(OUT, 'work', style)
        for s in (os.listdir(d) if os.path.isdir(d) else []):
            m = re.search(r'(\d+)$', s) if os.path.isdir(os.path.join(d, s)) else None
            if m and m.group(1) not in known and not s.endswith('-9999') and s not in stale_work(style):
                UNPUBLISHED.add(m.group(1))
    UNPUBLISHED.update(in_preparation(os.listdir(OUT), known))   # P373
    rows, counts = [], {}
    work_moves = plan_work_moves(known, pub)
    dir_moves, dirs_kept = plan_dir_moves(known, pub, slugs)
    for name in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, name)
        if not os.path.isfile(p):
            continue
        hv = hv_slug(name, pub)
        if hv and slugs.get(hv):
            dest, why = os.path.join('published', sorted(slugs[hv])[0], hv, '_files'), 'published HV short'
        else:
            dest, why = classify(name, known, newest_age(p))
        if dest and dest.startswith(os.path.join('_archive', 'sets')):
            num = dest.split(os.sep)[-1]
            sd = number_to_slugdir(num, slugs)
            if sd:
                dest = os.path.join('published' if num not in UNPUBLISHED else 'work', sd[0], sd[1], '_files')
                why += ' -> its set folder'
        key = dest or 'stays'
        if dest and dest.startswith(os.path.join('_archive', 'sets')):
            key = os.path.join('_archive', 'sets', '*')
        elif dest and dest.endswith('_files'):
            key = dest.split(os.sep)[0] + os.sep + '*' + os.sep + '_files'
        counts[key] = counts.get(key, 0) + 1
        rows.append((name, dest or '', why))
    ref_rows = []                                                   # P444
    refs_dir = os.path.join(OUT, 'refs')
    if os.path.isdir(refs_dir):
        used = used_refs()
        ref_rows += restore_refs(used)
        for name in sorted(os.listdir(refs_dir)):
            if not os.path.isfile(os.path.join(refs_dir, name)):
                continue
            dest, why = classify_ref(name, used, UNPUBLISHED)
            counts[dest or os.path.join('refs', 'stays')] = counts.get(dest or os.path.join('refs', 'stays'), 0) + 1
            if dest:
                ref_rows.append((os.path.join('refs', name), dest, why))
    with io.open(os.path.join(OUT, '_tidy_plan.csv'), 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh); w.writerow(['file', 'to', 'why']); w.writerows(rows); w.writerows(work_moves)
        w.writerows(ref_rows); w.writerows(dir_moves)
    print('published sets known from the tracker: %d; in work, not yet published: %s' % (len(known), ', '.join(sorted(UNPUBLISHED)) or '-'))
    print('work/ set folders to move: %d (%s)' % (len(work_moves), ', '.join(sorted(set(m[2] for m in work_moves)))))
    print('folders at the top of out/: %d to move, %d stay (%s)' % (
        len(dir_moves), len(dirs_kept), ', '.join(n for n, _ in dirs_kept)))
    if '--list' in sys.argv:
        for m in work_moves + dir_moves:
            print('   %s -> %s  (%s)' % m)
    for k in sorted(counts):
        print('  %-24s %d' % (k, counts[k]))
    left = [r for r in rows if not r[1]]
    print('stays at the top (%d):' % len(left))
    for r in left:
        print('   %s  (%s)' % (r[0], r[2]))
    if not apply:
        print('DRY RUN - plan in out/_tidy_plan.csv. --apply to move.')
        return 0
    undo = []
    for src, dst, _ in work_moves:
        s, d = os.path.join(OUT, src), os.path.join(OUT, dst)
        if os.path.exists(d):
            print('SKIP (exists): ' + d); continue
        os.makedirs(os.path.dirname(d), exist_ok=True)
        try:
            shutil.move(s, d)
        except OSError as e:
            print('COULD NOT MOVE %s: %s (a file is open? close it and re-run)' % (src, e)); continue
        undo.append("Move-Item -LiteralPath '%s' -Destination '%s'" % (d.replace("'", "''"), s.replace("'", "''")))
    for name, dest, _ in rows + ref_rows + dir_moves:
        if not dest:
            continue
        d = os.path.join(OUT, dest); os.makedirs(d, exist_ok=True)
        target = free_name(os.path.join(d, os.path.basename(name)), os.path.join(OUT, name))
        try:
            shutil.move(os.path.join(OUT, name), target)
        except OSError as e:
            print('COULD NOT MOVE %s: %s' % (name, e)); continue
        undo.append("Move-Item -LiteralPath '%s' -Destination '%s'" % (target.replace("'", "''"), os.path.join(OUT, name).replace("'", "''")))
    up = os.path.join(OUT, '_tidy_undo.ps1')
    if not undo:
        print('nothing moved; the last undo script is kept')
        return 0
    if os.path.exists(up):                                          # P531: one undo script per run
        old = os.path.join(OUT, '_archive', 'logs')
        os.makedirs(old, exist_ok=True)
        shutil.move(up, os.path.join(old, '_tidy_undo-%s.ps1' % time.strftime('%Y%m%d-%H%M%S', time.localtime(os.path.getmtime(up)))))
    io.open(os.path.join(OUT, '_tidy_undo.ps1'), 'w', encoding='utf-8-sig').write('\r\n'.join(reversed(undo)) + '\r\n')
    print('moved %d files and folders; undo: out\\_tidy_undo.ps1' % len(undo))
    return 0


if __name__ == '__main__':
    sys.exit(main())
