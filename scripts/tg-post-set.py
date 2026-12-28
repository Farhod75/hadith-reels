#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tg-post-set.py - post a rendered reel set to the Telegram channel, one language after another.

Replaces the per-set out/tg_<n>.py scripts (automation, OPEN_ITEMS item 2, 2026-11-03).

What it does, per language, in the order given (default en ru uz tj):
  caption <= 1024  ->  one video message with the full caption.
  caption  > 1024  ->  the video with a SHORT caption, then the full caption as a reply to it
                       (operator 2026-11-02: split, never trim the matn or Arabic - P184).
                       The short caption is out/caption-<n>-<lang>-tg-video.txt when it exists,
                       otherwise derived from the full one: title, the 📖 and 🔍 lines, the first
                       four hashtags.

Safety, all from P350 (the #2747 publish that died with the remote call that started it):
  - DRY RUN by default. --post sends.
  - Every message id is written to out/tg-<n>.json the moment Telegram returns it, and a
    language already recorded there is REFUSED - a half-finished run is resumed, never
    repeated blind. --redo <lang> drops one language's record on purpose.
  - Stops at the first failure.
  - P524: a send whose answer was lost is looked up on the channel's public page; when the post is
    there its id is recorded and the run goes on, otherwise the language stays "unknown".
  - It is a long run: start it detached and read the log -
        Start-Process pwsh -ArgumentList '-NoProfile','-Command','python scripts/tg-post-set.py --number 2749 --slug muslim-2749 --post *> out/tg-2749.out' -WorkingDirectory (Get-Location).Path

Posting goes through the local dev server's /api/telegram/post (the bot token never leaves
.env.local). The server must be running: `npm run dev` (port 3002).
"""
import argparse
import html
import http.client
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'))
import al_mudarris as am  # noqa: E402  P433
import hv_android as ha  # noqa: E402  P472
import reel_gate  # noqa: E402  P522

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
API = 'http://localhost:3002/api/telegram/post'
CAPTION_LIMIT = 1024          # Telegram's limit for a video caption
MESSAGE_LIMIT = 4096          # and for a text message (the reply)
LANGS = ('en', 'ru', 'uz', 'tj')
CHANNEL_PAGE = 'https://t.me/s/SahihHadithReels'   # public, no token


def plain(text):
    """Letters and digits only: the page adds tags and emoji images, the caption has neither."""
    return ''.join(c for c in text if c.isalnum())


def channel_posts(page):
    """[(message id, has a video, plain text)] from the public channel page."""
    parts = re.split(r'data-post="[^"/]+/(\d+)"', page)
    posts = []
    for mid, body in zip(parts[1::2], parts[2::2]):
        m = re.search(r'class="tgme_widget_message_text[^>]*>(.*?)</div>', body, re.S)
        text = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1))) if m else ''
        posts.append((int(mid), 'tgme_widget_message_video' in body, plain(text)))
    return posts


def read_channel():
    req = urllib.request.Request(CHANNEL_PAGE, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        return channel_posts(urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace'))
    except (OSError, http.client.HTTPException):
        return []


def find_sent(caption, after, tries=6, pause=60):
    """Ids of video posts newer than `after` that carry this caption. No known `after` = no answer:
    an older post with the same text must never be taken for this one."""
    key = plain(caption)[:120]
    if after is None or not key:
        return []
    for i in range(tries):
        if i:
            time.sleep(pause)
        hits = [mid for mid, video, text in read_channel() if mid > after and video and text.startswith(key)]
        if hits:
            return hits
    return []


def needs_split(caption):
    return len(caption) > CAPTION_LIMIT


def derive_short(full):
    """Title, the source and verify lines, and the first four hashtags of the full caption."""
    lines = [l.rstrip() for l in full.strip().split('\n')]
    title = lines[0].strip()
    src = [l for l in lines if l.startswith(u'\U0001F4D6') or l.startswith(u'\U0001F50D')]
    tags = [l for l in lines if l.startswith('#')]
    tagline = ' '.join(tags[-1].split()[:4]) if tags else ''
    out = title + '\n\n' + '\n'.join(src)
    if tagline:
        out += '\n\n' + tagline
    return out


def plan_language(number, slug, lang, root=REPO, reel_id=None):
    """Everything needed to post one language, or a reason it cannot be posted.
    reel_id (R...): P433 - the Al-Mudarris line with its tagged link goes under the 🔍 line
    of the full caption and of the short one. None = no line (tests of the old shape)."""
    full_p = os.path.join(root, 'out', 'caption-%s-%s.txt' % (number, lang))
    short_p = os.path.join(root, 'out', 'caption-%s-%s-tg-video.txt' % (number, lang))
    reel = 'out/work/adults/%s/%s/adults-%s-%s-reel.mp4' % (slug, lang, lang, slug)
    if not os.path.exists(full_p):
        return {'lang': lang, 'error': 'missing ' + os.path.relpath(full_p, root)}
    if not os.path.exists(os.path.join(root, reel)):
        return {'lang': lang, 'error': 'missing ' + reel}
    full = io.open(full_p, encoding='utf-8-sig').read().strip()
    if reel_id:
        full = am.apply(full, 'telegram', lang, reel_id)
        full = ha.apply(full, 'telegram', lang)  # P472
    if len(full) > MESSAGE_LIMIT:
        return {'lang': lang, 'error': 'caption %d chars - over even the 4096 message limit' % len(full)}
    p = {'lang': lang, 'reel': reel, 'full': full, 'split': needs_split(full)}
    if p['split']:
        if os.path.exists(short_p):
            p['short'] = io.open(short_p, encoding='utf-8-sig').read().strip()
            if reel_id:
                p['short'] = am.apply(p['short'], 'telegram', lang, reel_id)
            p['short_source'] = os.path.relpath(short_p, root)
        else:
            p['short'] = derive_short(full)
            p['short_source'] = 'derived'
        if len(p['short']) > CAPTION_LIMIT:
            return {'lang': lang, 'error': 'short caption still %d chars' % len(p['short'])}
    return p


def load_state(path):
    if os.path.exists(path):
        return json.load(io.open(path, encoding='utf-8'))
    return {}


def save_state(path, state):
    tmp = path + '.tmp'
    io.open(tmp, 'w', encoding='utf-8').write(json.dumps(state, ensure_ascii=False, indent=2))
    os.replace(tmp, path)


def call(payload, api=API):
    req = urllib.request.Request(api, data=json.dumps(payload).encode('utf-8'),
                                 headers={'Content-Type': 'application/json'})
    try:
        r = urllib.request.urlopen(req, timeout=2400)   # over the route's own 30 min (P524)
        return r.getcode(), json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        b = e.read().decode('utf-8', 'replace')
        try:
            return e.code, json.loads(b)
        except ValueError:
            return e.code, {'error': b[:300]}
    except (OSError, http.client.HTTPException) as e:
        refused = isinstance(getattr(e, 'reason', e), ConnectionRefusedError)   # dev server not running
        return 0, {'error': '%s' % e, 'sent': 'no' if refused else 'unknown'}


def main(argv=None):
    ap = argparse.ArgumentParser(description='Post a reel set to Telegram (dry run unless --post).')
    ap.add_argument('--number', required=True, help='hadith number, as in out/caption-<number>-<lang>.txt')
    ap.add_argument('--slug', required=True, help='e.g. muslim-2749')
    ap.add_argument('--langs', nargs='*', choices=LANGS, default=list(LANGS))
    ap.add_argument('--post', action='store_true', help='actually send (default: dry run)')
    ap.add_argument('--redo', nargs='*', choices=LANGS, default=[],
                    help="forget these languages' recorded posts first (deliberate re-post)")
    args = ap.parse_args(argv)

    state_p = os.path.join(REPO, 'out', 'tg-%s.json' % args.number)
    log_p = os.path.join(REPO, 'out', 'tg-%s.log' % args.number)
    state = load_state(state_p)
    for l in args.redo:
        state.pop(l, None)

    try:
        ids = am.reel_ids(args.number, REPO)          # P433
    except ValueError as e:
        print('FAILED: %s' % e)
        return 1
    plans = [plan_language(args.number, args.slug, l, reel_id=ids.get(l)) for l in args.langs]
    for i, p in enumerate(plans):          # P522
        if 'error' not in p and p['lang'] not in state:
            why = reel_gate.problem(os.path.join(REPO, p['reel']))
            if why:
                plans[i] = {'lang': p['lang'], 'error': why}
    bad = [p for p in plans if 'error' in p]
    print('tg-post-set %s (%s) - %s' % (args.number, args.slug, 'POST' if args.post else 'DRY RUN'))
    for p in plans:
        l = p['lang']
        if 'error' in p:
            print('  %s  CANNOT POST: %s' % (l, p['error']))
        elif state.get(l, {}).get('video') == 'unknown':
            print('  %s  unknown from an earlier run - --post looks for it in the channel, never sends it again' % l)
        elif l in state:
            print('  %s  already posted: %s - skipped (pass --redo %s to post again)' % (l, state[l], l))
        else:
            how = ('video + reply (%d > %d; short caption %s, %d chars)'
                   % (len(p['full']), CAPTION_LIMIT, p['short_source'], len(p['short']))
                   if p['split'] else 'one video message, %d chars' % len(p['full']))
            print('  %s  %s  <- %s' % (l, how, p['reel']))
    if bad:
        print('FAILED: fix the above first - nothing was posted.')
        return 1
    if not args.post:
        print('dry run - nothing sent. Add --post (and run it detached, P350).')
        return 0

    log = io.open(log_p, 'a', encoding='utf-8')
    def note(*a):
        log.write(' '.join(str(x) for x in a) + '\n'); log.flush(); print('  ' + ' '.join(str(x) for x in a))
    for p in plans:
        l = p['lang']
        caption = p['short'] if p['split'] else p['full']
        if l in state and state[l].get('video') != 'unknown':
            continue
        if l in state:                                  # an earlier run lost the answer
            hits = find_sent(caption, state[l].get('after'), tries=1)
            if not hits:
                note(l, 'STILL UNKNOWN - look in the channel before --redo %s' % l)
                continue
            d = {'message_id': hits[0]}
        else:
            posts = read_channel()
            after = max(mid for mid, _, _ in posts) if posts else None
            c, d = call({'caption': caption, 'videoPath': p['reel']})
            hits = []
            if not (c == 200 and d.get('ok') and d.get('mode') == 'video'):
                if d.get('sent') != 'unknown' and 'fetch failed' not in str(d.get('error')):
                    note(l, 'VIDEO NOT POSTED', c, d.get('error')); return 2
                state[l] = {'video': 'unknown', 'after': after}      # P512: Telegram may have it already
                save_state(state_p, state)
                note(l, 'answer lost:', c, d.get('error'), '- looking in the channel')
                hits = find_sent(caption, after)
                if not hits:
                    note(l, 'UNKNOWN - not seen in the channel yet; run again later, or look before --redo %s' % l)
                    return 2
                d = {'message_id': hits[0]}
        if len(hits) > 1:
            note(l, 'WARNING: posted more than once:', hits)
        state[l] = {'video': d['message_id']}
        save_state(state_p, state)
        note(l, 'video posted: message_id', d['message_id'], '(found in the channel)' if hits else '')
        if p['split']:
            c2, d2 = call({'caption': p['full'], 'replyTo': d['message_id']})
            if not (c2 == 200 and d2.get('ok')):
                note(l, 'REPLY NOT POSTED', c2, d2.get('error'),
                     '- the video is up; post the full text as a reply by hand or re-run with --redo %s' % l)
                return 2
            state[l]['reply'] = d2['message_id']
            save_state(state_p, state)
            note(l, 'full text reply posted: message_id', d2['message_id'])
    lost = [p['lang'] for p in plans if state.get(p['lang'], {}).get('video') == 'unknown']
    if lost:
        note('NOT DONE - unknown:', ', '.join(lost))
        return 2
    note('DONE', json.dumps(state))
    return 0


if __name__ == '__main__':
    sys.exit(main())
