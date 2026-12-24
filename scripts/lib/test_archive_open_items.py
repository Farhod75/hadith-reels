# -*- coding: utf-8 -*-
"""archive-open-items.py moves closed bullets and loses nothing; OPEN_ITEMS.md holds none."""
import importlib.util
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('arch', os.path.join(_HERE, '..', 'archive-open-items.py'))
ar = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ar)

TEXT = '''# Open items
- **X #2 - PUBLISHED 2026-12-02.** next number R9
- **X #1 - PUBLISHED 2026-12-01.** old
- **DONE 2026-11-01: thing.** text

  more of the same thing
- **DONE 2026-11-01: half.** OPEN: the other half
- ~~**old route**~~ - removed
- **a live item** not done

## Recently closed

- 2026-10-01 - shipped'''


def test_split_moves_closed_keeps_open_and_newest():
    kept, moved = ar.split(TEXT)
    for stays in ('X #2', 'DONE 2026-11-01: half', 'a live item', '## Recently closed'):
        assert stays in kept
    for goes in ('X #1', 'DONE 2026-11-01: thing', 'more of the same thing', 'old route', '2026-10-01 - shipped'):
        assert goes in moved and goes not in kept
    assert sorted(l for l in (kept + '\n' + moved).split('\n') if l) == sorted(l for l in TEXT.split('\n') if l)


def test_the_real_file_holds_nothing_closed():
    text = ar.read(os.path.join(ar.REPO, ar.OPEN))[0]
    assert ar.split(text)[1] == '', 'run: python scripts/archive-open-items.py --write'
