#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
plan-scenes.py - one set file -> motion plan, clip registry spec and render plan.

    python scripts/plan-scenes.py --set out/set-6094.json            # dry run
    python scripts/plan-scenes.py --set out/set-6094.json --write

Replaces the per-set out/texts<n>.py + out/align<n>.py. The set file is the one make-drafts.py
reads, plus:

    "prefix": "b6094",
    "clips_note": "Bukhari 6094 ... MODE B, no faces. FLUX stills -> CODE MOTION.",
    "beds": {"en": "x.mp3", "ru": "...", "uz": "...", "tj": "..."},
    "scenes": [
      {"name": "guide",   "still": 1, "focus_y": 0.6, "note": "..."},
      {"name": "valley",  "still": 1, "focus_y": 0.5, "note": "...",
       "at": {"en": "and righteousness", "ru": "а благочестие", "uz": "яхшилик эса", "tj": "ва некӣ"}},
      {"name": "apricot", "still": 2, "focus_y": 0.5, "note": "...", "at": "moral:0.55"}
    ]

"at" is where the scene starts: none for the first; for a scene over the story, the words it
starts on, per language, as they stand in the narrated text; or "moral" / "moral:F" (P386).
The phrase times come from Scribe's word timings lined up with our own text (lib/scribe_align.py),
so no word is counted by hand. Run order: motion + clips any time after the stills are chosen;
the render plan needs narration and scribe-srt.py for every language.
"""
import argparse
import glob
import importlib.util
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'lib'))
import scribe_align as sa  # noqa: E402

LANGS = ('en', 'ru', 'uz', 'tj')
LEAD = 0.08  # the picture changes this long before its first word


def norm(word):
    return re.sub(r'[^\w]', '', word.lower().replace('ё', 'е'))


def find_phrase(words, phrase):
    """Index of the one place in words where phrase starts. PURE."""
    have = [(i, norm(w)) for i, w in enumerate(words) if norm(w)]
    want = [norm(w) for w in phrase.split() if norm(w)]
    if not want:
        raise ValueError('empty phrase')
    hits = [have[i][0] for i in range(len(have) - len(want) + 1)
            if [w for _, w in have[i:i + len(want)]] == want]
    if len(hits) != 1:
        raise ValueError('phrase %r found %d times in the story - it must be found once' % (phrase, len(hits)))
    return hits[0]


def anchors(scenes, lang, words, times, story_seconds):
    """The align list of one language. PURE."""
    out = []
    for n, sc in enumerate(scenes):
        at = sc.get('at')
        if n == 0:
            if at:
                raise ValueError('%s: the first scene takes no "at"' % sc['name'])
            out.append('start')
        elif isinstance(at, str):
            if at != 'moral' and not at.startswith('moral:'):
                raise ValueError('%s: a string "at" is "moral" or "moral:F"' % sc['name'])
            out.append(at)
        elif isinstance(at, dict) and at.get(lang):
            i = find_phrase(words, at[lang])
            out.append('story:%.3f' % (max(times[i][0] - LEAD, 0) / story_seconds))
        else:
            raise ValueError('%s: no "at" for %s' % (sc['name'], lang))
    return out


def clip_name(prefix, scene):
    return '%s-%s' % (prefix, scene['name'])


def motion_plan(s):
    return {'scenes': {clip_name(s['prefix'], c): {
        'still': 'out/refs/%s-%d.jpg' % (clip_name(s['prefix'], c), c['still']),
        'mode': c.get('mode', 'in'), 'focus_y': c.get('focus_y', 0.5)} for c in s['scenes']}}


def clips_spec(s):
    return {'common': s['clips_note'], 'clips': [{
        'file': clip_name(s['prefix'], c) + '.mp4', 'sidecar': clip_name(s['prefix'], c),
        'note': c['note']} for c in s['scenes']]}


def _mix_gap():
    spec = importlib.util.spec_from_file_location('mix_gap', os.path.join(HERE, 'mix-gap.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def narration(slug, lang, spoken):
    """(our words, their times, story seconds) or None when the language is not narrated yet."""
    base = os.path.join(REPO, 'out', 'work', 'adults', slug, lang, 'adults-%s-%s-story.' % (lang, slug))
    paths = [base + 'mp3', base + 'txt', base + 'mp3.scribe.json']
    if not all(os.path.exists(p) for p in paths):
        return None
    if os.path.getmtime(paths[2]) < os.path.getmtime(paths[0]):
        raise SystemExit('FAILED: %s is older than its mp3 - run scribe-srt.py --lang %s' % (paths[2], lang))
    text = io.open(paths[1], encoding='utf-8-sig').read().strip()
    text = re.sub(r'\s*(ﷺ|\ufdfa)\s*', ' %s ' % spoken, text)
    words = text.split()
    hyp = json.load(io.open(paths[2], encoding='utf-8'))['words']
    times = sa.align(words, hyp)[0]
    mg = _mix_gap()
    return words, times, mg.duration(mg.ffmpeg_bin(), paths[0])


def write_json(path, data):
    io.open(os.path.join(REPO, path), 'w', encoding='utf-8', newline='\n').write(
        json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    print('wrote %s' % path)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Set file -> motion, clips and render plans (dry run unless --write).')
    ap.add_argument('--set', required=True, help='out/set-<n>.json')
    ap.add_argument('--write', action='store_true')
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    s = json.load(io.open(args.set, encoding='utf-8-sig'))
    for k in ('number', 'slug', 'prefix', 'clips_note', 'beds', 'scenes'):
        if not s.get(k):
            raise SystemExit('FAILED: the set file has no "%s"' % k)
    missing = [p['still'] for p in motion_plan(s)['scenes'].values()
               if not os.path.exists(os.path.join(REPO, p['still']))]
    if missing:
        raise SystemExit('FAILED: no such still: ' + ', '.join(missing))

    spec = importlib.util.spec_from_file_location('stt_validate', os.path.join(HERE, 'stt-validate.py'))
    stt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(stt)
    files = [clip_name(s['prefix'], c) + '.mp4' for c in s['scenes']]
    langs, waiting = {}, []
    for lang in LANGS:
        if lang not in s['beds']:
            continue
        got = narration(s['slug'], lang, stt.PROPHET_SPOKEN[lang])
        if got is None:
            waiting.append(lang)
            continue
        al = anchors(s['scenes'], lang, *got)
        langs[lang] = {'bed': s['beds'][lang], 'gain': 'auto', 'align': al}
        print('%s  %s' % (lang, al))
    if waiting:
        print('render plan waits for narration + scribe-srt: %s' % ', '.join(waiting))
    if not args.write:
        print('DRY RUN - nothing written. Add --write.')
        return 0
    write_json('out/motion-%s.json' % s['number'], motion_plan(s))
    write_json('out/clips-%s.json' % s['number'], clips_spec(s))
    for c in s['scenes']:
        side = os.path.join(REPO, 'assets', 'still-prompts', clip_name(s['prefix'], c) + '-still.json')
        if os.path.exists(side):
            d = json.load(io.open(side, encoding='utf-8-sig'))
            if d.get('chosen') != c['still']:
                d['chosen'] = c['still']
                io.open(side, 'w', encoding='utf-8', newline='\n').write(
                    json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    if not waiting:
        write_json('out/render-%s.json' % s['slug'],
                   {'slug': s['slug'], 'scenes': files, 'scenes_slow': files, 'langs': langs})
    return 0


if __name__ == '__main__':
    sys.exit(main())
