#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
list-library.py - what is in hadith_library, and what has not shipped yet.

  python scripts/list-library.py              # unused rows only
  python scripts/list-library.py --all        # used and unused
  python scripts/list-library.py --tag parents
  python scripts/list-library.py --notes       # + what the docs already say per row (P372)

"Used" means collection + number appears in reel-tracker.md, in the Active
reels table or in a change-log row "R402-R405 - <collection> #N" (P502).

Read-only. It reuses audit-library.py's load_env and fetch_rows rather than
re-implementing credential handling, so there is one place that knows how to
reach Supabase.
"""

import argparse
import importlib.util
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# audit-library.py has a hyphen, so it cannot be imported by name.
_spec = importlib.util.spec_from_file_location(
    'audit_library', os.path.join(HERE, 'audit-library.py'))
_al = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_al)


# P502: a set is recorded in the Active reels table (up to R401) or only as a
# change-log row "| date | R402-R405 - <collection> #N ..." (from R402).
LOG_ROW = re.compile(r'^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*R(\d{3})-R\d{3}\s*-\s*'
                     r'([^#|]+?)\s*#(\d+)')


def shipped_keys(text):
    """{(collection, number)} that already have reels. Keyed by both: the same
    number exists in two collections (Muslim #15 and Bukhari #15). Pure."""
    used = set()
    for line in text.splitlines():
        if re.match(r'^\|\s*R\d{3}\s*\|', line):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) > 2:
                m = re.match(r'([^#]+?)\s*#(\d+)', cells[2])
                if m:
                    used.add((m.group(1), m.group(2)))
        else:
            m = LOG_ROW.match(line)
            if m:
                used.add((m.group(3), m.group(4)))
    return used


def used_hadiths():
    path = os.path.join(ROOT, 'reel-tracker.md')
    try:
        t = io.open(path, encoding='utf-8-sig').read()
    except (IOError, OSError):
        print('WARN: no reel-tracker.md — treating every row as unused')
        return set()
    return shipped_keys(t)


# P372: the docs to search for what is already known about a hadith number. A
# pairing rule ("#6675 must not follow #2654"), a translation defect, a narrator
# question - each lived in one of these files and was missed at selection time.
NOTE_FILES = ('reel-tracker.md', 'OPEN_ITEMS.md', 'OPEN_ITEMS_ARCHIVE.md')
NOTE_CAP = 6


def notes_for(number, texts, cap=NOTE_CAP):
    """Lines in the docs that mention '#<number>' (not '#<number>0'). Pure.

    texts: {file name: file text}. Returns [(file, line number, snippet)],
    at most `cap` per file, plus a ('file', 0, '... N more') marker when cut."""
    pat = re.compile(r'#%s(?!\d)' % re.escape(str(number)))
    out = []
    for name, text in texts.items():
        hits = [(i, l) for i, l in enumerate(text.splitlines(), 1) if pat.search(l)]
        for i, l in hits[:cap]:
            m = pat.search(l)
            start = max(0, m.start() - 60)
            snippet = re.sub(r'\s+', ' ', l[start:start + 170]).strip()
            out.append((name, i, ('…' if start else '') + snippet))
        if len(hits) > cap:
            out.append((name, 0, '... %d more' % (len(hits) - cap)))
    return out


def load_note_texts():
    texts = {}
    for name in NOTE_FILES:
        try:
            texts[name] = io.open(os.path.join(ROOT, name), encoding='utf-8-sig').read()
        except (IOError, OSError):
            print('WARN: no %s - its notes are not shown' % name)
    return texts


def first(row, *names):
    for n in names:
        v = row.get(n)
        if v:
            return v
    return ''


def main():
    ap = argparse.ArgumentParser(description='List hadith_library rows.')
    ap.add_argument('--all', action='store_true', help='include used rows')
    ap.add_argument('--tag', help='only rows carrying this tag')
    ap.add_argument('--chars', type=int, default=220,
                    help='how much English text to print (default 220)')
    ap.add_argument('--row', help='dump ONE hadith number in every language, '
                                  'in full - the read every reel starts with')
    ap.add_argument('--min-en', type=int, default=0,
                    help='only rows whose English matn is at least this long')
    ap.add_argument('--sort', choices=['collection', 'length'],
                    default='collection', help='ordering (default collection)')
    ap.add_argument('--notes', action='store_true',
                    help='P372: under each row, every line of reel-tracker.md and '
                         'OPEN_ITEMS.md that mentions its number - read them before '
                         'choosing it')
    # P235: the same read, one stage earlier. P233 (an addition in all four
    # languages) and P234 (an interpolation sitting in the one language nobody
    # had checked) were both found by reading four languages of one row side by
    # side, and by nothing else - no gate produced either. This read already
    # existed for hadith_library, which is AFTER promotion, which is after the
    # point where a defect is still cheap to fix.
    ap.add_argument('--candidates', action='store_true',
                    help='read hadith_candidates instead of hadith_library '
                         '(pre-promotion). Requires --row.')
    args = ap.parse_args()

    env = _al.load_env()
    base = next((env[k] for k in _al.URL_KEYS if env.get(k)), None)
    key = next((env[k] for k in _al.SERVICE_KEYS if env.get(k)), None)
    if not base or not key:
        print('FAILED: need a Supabase URL and service-role key in .env.local')
        return 2

    if args.candidates and not args.row:
        print('--candidates is for the single-row read: pass --row NUMBER too.')
        return 2
    table = 'hadith_candidates' if args.candidates else 'hadith_library'
    rows = _al.fetch_rows(base, key, table)
    if not rows:
        print('FAILED: %s returned no rows' % table)
        return 2

    # --row: the full read. Printed in full and never truncated, because the
    # generation is checked AGAINST this text and a truncated matn is how a
    # model ends up reaching for the missing continuation (see an-Nasai #463,
    # where the row held only the opening clause and three separate blocks
    # tried to finish it).
    if args.row:
        hits = [r for r in rows
                if str(first(r, 'hadith_number', 'number')) == str(args.row)]
        if not hits:
            print('no row with hadith_number %s' % args.row)
            return 1
        if len(hits) > 1:
            print('⚠ %d rows share #%s — P147: the number is not unique. '
                  'Match the WORDING, not the number.\n' % (len(hits), args.row))
        for r in hits:
            print('=' * 72)
            print('%s #%s — %s · %s'
                  % (first(r, 'collection') or '?',
                     first(r, 'hadith_number', 'number'),
                     first(r, 'narrator') or 'narrator?',
                     first(r, 'grade', 'authenticity', 'grading') or 'grade?'))
            tags = r.get('tags') or []
            if tags:
                print('tags: %s' % ', '.join(str(x) for x in tags))
            print('=' * 72)
            for col in ('text_arabic', 'text_english', 'text_russian',
                        'text_uzbek_cyrillic', 'text_uzbek_latin', 'text_tajik'):
                if col not in r:
                    continue
                v = (r.get(col) or '').strip()
                print('\n--- %s ---' % col)
                print(v if v else '(EMPTY)')
            for col in ('source_url', 'grade_source', 'matn_verified_at',
                        'status', 'verify_agreement', 'review_reason'):
                if r.get(col):
                    print('\n%s: %s' % (col, r[col]))
            print()
        return 0

    used = used_hadiths()
    note_texts = load_note_texts() if args.notes else {}
    out = []
    for r in rows:
        num = str(first(r, 'hadith_number', 'number'))
        is_used = (first(r, 'collection'), num) in used
        if is_used and not args.all:
            continue
        tags = r.get('tags') or []
        if args.tag and args.tag.lower() not in [str(t).lower() for t in tags]:
            continue
        if args.min_en and len((r.get('text_english') or '').strip()) < args.min_en:
            continue
        out.append((r, num, is_used, tags))

    if args.sort == 'length':
        out.sort(key=lambda x: -len((x[0].get('text_english') or '').strip()))
    else:
        out.sort(key=lambda x: (first(x[0], 'collection'),
                                int(x[1]) if x[1].isdigit() else 0))

    print('%d rows total · %d used · %d unused%s\n'
          % (len(rows), len(used), len(rows) - len(used),
             ('  ·  showing %d' % len(out)) if args.tag or args.all else ''))

    for r, num, is_used, tags in out:
        mark = '[shipped] ' if is_used else ''
        # Matn length is a SELECTION criterion, not a discovery. A four-word
        # matn cannot carry a 45s adults reel, and length pressure on the
        # generator is fabrication pressure (P116). ar = Arabic chars,
        # en = English chars. Rough guide from shipped reels: under ~120 en
        # is a short reel (~25-30s), 150-400 is the adults sweet spot.
        ar_len = len((r.get('text_arabic') or '').strip())
        en_len = len((r.get('text_english') or '').strip())
        print('%s%s #%s — %s · %s   [ar %d · en %d]'
              % (mark,
                 first(r, 'collection') or '?', num,
                 first(r, 'narrator') or 'narrator?',
                 first(r, 'grade', 'authenticity', 'grading') or 'grade?',
                 ar_len, en_len))
        if tags:
            print('   tags: %s' % ', '.join(str(t) for t in tags))
        en = re.sub(r'\s+', ' ', str(first(r, 'text_english', 'text_en'))).strip()
        if en:
            print('   %s' % (en[:args.chars] + ('…' if len(en) > args.chars else '')))
        missing = [c for c in ('text_english', 'text_russian', 'text_uzbek_cyrillic',
                               'text_tajik', 'text_arabic')
                   if c in r and not r.get(c)]
        if missing:
            print('   ⚠ empty: %s' % ', '.join(missing))
        if args.notes:
            notes = notes_for(num, note_texts)
            if not notes:
                print('   docs: nothing recorded for #%s' % num)
            for name, line, snip in notes:
                where = '%s:%d' % (name, line) if line else name
                print('   docs %s  %s' % (where, snip))
        print()

    return 0


if __name__ == '__main__':
    sys.exit(main())
