#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
archive-open-items.py - keep OPEN_ITEMS.md about what is open.

    python scripts/archive-open-items.py            # what would move
    python scripts/archive-open-items.py --write    # move it to OPEN_ITEMS_ARCHIVE.md
    python scripts/archive-open-items.py --check    # exit 1 when something should move

Moves, word for word: top-level bullets whose headline says PUBLISHED, DONE, CLOSED or is struck
through, and the "Recently closed" section. A bullet that still mentions OPEN, TODO or "not built"
stays. The newest PUBLISHED bullet stays - it carries the next reel number. Prose and tables are
never touched. Nothing is deleted: every moved line is in the archive.
"""
import argparse
import io
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OPEN, ARCHIVE = 'OPEN_ITEMS.md', 'OPEN_ITEMS_ARCHIVE.md'
CLOSED = re.compile(r'^- (~~|\*\*(DONE|CLOSED)\b|\*\*[^*]*?\b(PUBLISHED|CLOSED) 20\d\d-)')
STILL = re.compile(r'\bOPEN\b|\bTODO\b|[Ss]till open|[Nn]ot built')
HEAD = ('# Open items - archive\n\nClosed entries moved out of OPEN_ITEMS.md by scripts/archive-open-items.py, '
        'word for word.\n\n')


def split(text):
    """(kept, moved). PURE. A bullet runs over its indented lines and the blank lines between them."""
    lines = text.split('\n')
    kept, moved, i, published, closed_section = [], [], 0, 0, False
    while i < len(lines):
        line = lines[i]
        if line.startswith('## '):
            closed_section = line.strip() == '## Recently closed'
        if not line.startswith('- '):
            kept.append(line)
            i += 1
            continue
        j = i + 1
        while j < len(lines) and (lines[j].startswith('  ') or
                                  (not lines[j] and j + 1 < len(lines) and lines[j + 1].startswith('  '))):
            j += 1
        block = lines[i:j]
        newest = False
        if 'PUBLISHED' in line:
            newest = published == 0
            published += 1
        if not newest and (closed_section or CLOSED.match(line)) and not STILL.search('\n'.join(block)):
            moved.extend(block)
        else:
            kept.extend(block)
        i = j
    return '\n'.join(kept), '\n'.join(moved)


def read(path):
    raw = io.open(path, encoding='utf-8', newline='').read()
    return raw.replace('\r\n', '\n'), '\r\n' if '\r\n' in raw else '\n'


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    path, arch = os.path.join(REPO, OPEN), os.path.join(REPO, ARCHIVE)
    text, nl = read(path)
    kept, moved = split(text)
    n = len([l for l in moved.split('\n') if l.startswith('- ')])
    print('%s: %d lines, %d closed entries to move' % (OPEN, text.count('\n'), n))
    if a.check:
        return 1 if moved else 0
    if not a.write or not moved:
        return 0
    old = read(arch)[0] if os.path.exists(arch) else HEAD
    io.open(arch, 'w', encoding='utf-8', newline='').write((old.rstrip('\n') + '\n' + moved + '\n').replace('\n', nl))
    io.open(path, 'w', encoding='utf-8', newline='').write(kept.replace('\n', nl))
    print('moved to %s; %s now %d lines' % (ARCHIVE, OPEN, kept.count('\n')))
    return 0


if __name__ == '__main__':
    sys.exit(main())
