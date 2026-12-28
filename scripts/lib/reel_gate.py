#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
reel_gate.py - P522: nothing publishes a reel shorter than its narration.

A render killed by a call timeout left a cut TJ reel that looked like any other file.
tg-post-set.py and publish-js.py (so also publish-run.mjs) call problem() before anything is
posted. Before a TikTok hand-off:  python scripts/lib/reel_gate.py --slug bukhari-6015
"""
import argparse
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LANGS = ('en', 'ru', 'uz', 'tj')
TOLERANCE = 0.05   # seconds of container rounding


def _probe(path):
    spec = importlib.util.spec_from_file_location('mix_gap', os.path.join(os.path.dirname(HERE), 'mix-gap.py'))
    mg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mg)
    return mg.duration(mg.ffmpeg_bin(), path)


def problem(reel, probe=_probe):
    """None when the reel may be published, else the reason. The narration is the
    ...-narration.mp3 beside the reel; anything that cannot be measured is refused."""
    if not reel.endswith('-reel.mp4'):
        return 'not a reel path: %s' % reel
    stem = reel[:-len('-reel.mp4')]
    narration = stem + '-narration.mp3'
    for p in (reel, narration):
        if not os.path.exists(p):
            return 'P522: missing %s' % os.path.basename(p)
    newer = [s for s in ('story', 'moral')
             if os.path.exists('%s-%s.mp3' % (stem, s))
             and os.path.getmtime('%s-%s.mp3' % (stem, s)) > os.path.getmtime(reel)]
    if newer:
        return 'P522: %s narrated again after the render - render again' % ' and '.join(newer)
    try:
        r, n = probe(reel), probe(narration)
    except (Exception, SystemExit) as e:   # a cut mp4 has no duration at all
        return 'P522: cannot measure %s (%s)' % (os.path.basename(reel), e)
    if r < n - TOLERANCE:
        return 'P522: reel %.2fs is shorter than its narration %.2fs - render again' % (r, n)
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description='P522: is every reel at least as long as its narration?')
    ap.add_argument('--slug', required=True)
    ap.add_argument('--langs', nargs='*', choices=LANGS, default=list(LANGS))
    args = ap.parse_args(argv)
    bad = 0
    for l in args.langs:
        reel = os.path.join(REPO, 'out', 'work', 'adults', args.slug, l, 'adults-%s-%s-reel.mp4' % (l, args.slug))
        why = problem(reel)
        bad += bool(why)
        print('%s  %s' % (l, why or 'OK'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
