"""hv_short.py - HV "fabricated vs authentic" short, any claim, from one config file (P467 lane).

  python scripts/hv-short/hv_short.py scripts/hv-short/shorts/<slug>.json tts      # ElevenLabs via /api/tts
  python scripts/hv-short/hv_short.py scripts/hv-short/shorts/<slug>.json cfg      # phases -> out/<slug>-render.json
  python scripts/hv-short/hv_short.py scripts/hv-short/shorts/<slug>.json render [--langs en ru]

Config (scripts/hv-short/shorts/<slug>.json):
  slug, claim_ar (Arabic of the claim, shown on the card), grade_ar (e.g. موضوع), bed (out/backgrounds/<bed>),
  langs.<l>.text   - the narration (operator-approved)
  langs.<l>.marks  - three phrases of the narration where the stamp, the authentic card and the CTA start
  langs.<l>.L      - on-screen labels: k, tr, stamp, src, dorarw, authh, autht, ref, cta1
No people, no moon or crescent; the HV mark is a check badge (page.html).
"""
import io, json, os, re, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FF = r'C:\ffmpeg\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe'
LABELS = ('k', 'tr', 'stamp', 'src', 'dorarw', 'authh', 'autht', 'ref', 'cta1')


def load(path):
    c = json.load(io.open(path, encoding='utf-8'))
    for key in ('slug', 'claim_ar', 'grade_ar', 'bed', 'langs'):
        if not c.get(key):
            raise SystemExit('config: missing %r' % key)
    for l, v in c['langs'].items():
        if len(v.get('marks', [])) != 3:
            raise SystemExit('config: %s needs exactly 3 marks' % l)
        for m in v['marks']:
            if m not in v['text']:
                raise SystemExit('config: %s mark %r is not in the narration' % (l, m))
        miss = [k for k in LABELS if not v.get('L', {}).get(k)]
        if miss:
            raise SystemExit('config: %s labels missing: %s' % (l, ', '.join(miss)))
    return c


def phases(text, marks, duration, lead=0.4):
    """Stamp / authentic card / CTA start times: each mark's share of the text x voice length (+ lead-in)."""
    return [round(text.index(m) / len(text) * duration + lead, 2) for m in marks]


def voice_path(slug, l):
    return os.path.join(ROOT, 'out', 'work', 'adults', slug, l, 'adults-%s-%s-story.mp3' % (l, slug))


def duration(mp3):
    e = subprocess.run([FF, '-i', mp3], capture_output=True, text=True).stderr
    h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', e).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def step_tts(c, langs):
    for l in langs:
        body = json.dumps({'text': c['langs'][l]['text'], 'lang': l, 'style': 'adults', 'slug': c['slug'], 'section': 'story'}).encode()
        req = urllib.request.Request('http://localhost:3002/api/tts', data=body, headers={'Content-Type': 'application/json'})
        r = urllib.request.urlopen(req, timeout=300); print(l, r.getcode(), len(r.read()), flush=True)


def step_cfg(c, langs):
    out = {'claim_ar': c['claim_ar'], 'grade_ar': c['grade_ar'], 'bed': c['bed'], 'langs': {}}
    for l in langs:
        v = c['langs'][l]; D = duration(voice_path(c['slug'], l))
        out['langs'][l] = {'L': v['L'], 'P': phases(v['text'], v['marks'], D), 'D': round(D + 0.4, 2)}
        print(l, round(D, 1), out['langs'][l]['P'])
    p = os.path.join(ROOT, 'out', '%s-render.json' % c['slug'])
    json.dump(out, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('wrote', p)


def step_render(c, langs):
    for l in langs:
        subprocess.run(['node', os.path.join(HERE, 'render.js'), c['slug'], l], check=True, cwd=ROOT,
                       env=dict(os.environ, NODE_PATH=os.path.join(ROOT, 'node_modules')), shell=(os.name == 'nt'))


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) < 2 or argv[1] not in ('tts', 'cfg', 'render'):
        raise SystemExit(__doc__)
    c = load(argv[0]); langs = list(c['langs'])
    if '--langs' in argv:
        langs = argv[argv.index('--langs') + 1:]
    {'tts': step_tts, 'cfg': step_cfg, 'render': step_render}[argv[1]](c, langs)


if __name__ == '__main__':
    main()
