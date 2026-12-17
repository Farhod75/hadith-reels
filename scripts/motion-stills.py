"""motion-stills.py - FLUX stills -> 20 s scene clips with code motion (no Kling).

Folds out/motion3197.py, out/motion1969.py and out/motion10.py (2026-12-06/07) into one
script. A plan file names each scene's still and its motion; the clip goes to
out/backgrounds/new/<name>.mp4, where render-set.py looks for scenes.

  python scripts/motion-stills.py --plan out/motion-10.json            # dry run: lists the clips
  python scripts/motion-stills.py --plan out/motion-10.json --render   # writes them
  python scripts/motion-stills.py --plan out/motion-10.json --render --only b10-haram

Plan file:
  {"scenes": {
     "b10-taif":  {"still": "out/refs/b10-taif-2.jpg", "mode": "up"},
     "b10-haram": {"still": "out/refs/b10-haram-empty.jpg", "mode": "in", "zoom": [1.18, 0.10], "focus_y": 0.46},
     "b1969-crescent-dusk": {"still": "out/refs/b1969-crescent-dusk-2.jpg", "mode": "up",
        "overlay": {"text": "شعبان ← رمضان", "y": 700, "fade_in": 1.2, "px": 150}}
  }}

mode: in (slow push-in), up (tilt from bottom to top), left / right (pan). zoom = [start, growth]
for 'in'; focus_y = where the push-in is centred (0..1 of the height) - use it to keep a stray
detail at an edge out of frame. Every clip also gets a slow breathing light and film grain.
overlay: Arabic text drawn by Chromium (system Pillow has no RAQM, so it cannot shape Arabic),
faded in over the clip - keep it clear of anything sacred (P-notes #1969: it covered the hilal).
"""
import argparse
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
FF = r'C:\ffmpeg\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe'
D, FPS = 20, 30
N = D * FPS
MODES = ('in', 'up', 'left', 'right')


def zoompan(mode, zoom=None, focus_y=None, n=N, fps=FPS, seed=0):
    """The ffmpeg zoompan filter for one motion. Pure.

    P490: the old moves ran at a constant speed on a perfectly steady camera, which reads as
    a digital zoom. Now every move eases in and out (half linear, half smoothstep, so it never
    stalls) and the camera carries a slow hand-held drift - two low sines on x and y, a few
    source pixels, a different phase per clip (seed).
    """
    if mode not in MODES:
        raise ValueError('mode must be one of %s, not %r' % (', '.join(MODES), mode))
    h = hashlib.md5(str(seed).encode()).digest()
    ph = [h[i] / 255.0 * 6.2832 for i in range(4)]
    p = "(on/%d)" % n
    e = "(0.5*%s+0.5*%s*%s*(3-2*%s))" % (p, p, p, p)   # eased 0..1
    dx = "(5*sin(2*PI*on/%d*1.1+%.3f)+2.5*sin(2*PI*on/%d*2.9+%.3f))" % (n, ph[0], n, ph[1])
    dy = "(4*sin(2*PI*on/%d*0.9+%.3f)+2*sin(2*PI*on/%d*3.3+%.3f))" % (n, ph[2], n, ph[3])
    x = "iw/2-(iw/zoom/2)+" + dx
    y = "ih/2-(ih/zoom/2)+" + dy
    if mode == 'in':
        z0, dz = zoom or (1.0, 0.12)
        z = "%s+%s*%s" % (z0, dz, e)
        if focus_y is not None:
            y = "ih*%s-(ih/zoom/2)+%s" % (focus_y, dy)
    elif mode == 'up':
        z = "1.08"
        y = "(ih-ih/zoom)*(1-%s)+%s" % (e, dy)
    elif mode == 'right':
        z = "1.10"
        x = "(iw-iw/zoom)*%s+%s" % (e, dx)
    else:
        z = "1.10"
        x = "(iw-iw/zoom)*(1-%s)+%s" % (e, dx)
    return "zoompan=z='%s':x='%s':y='%s':d=%d:s=1080x1920:fps=%d" % (z, x, y, n, fps)


def base_filter(scene, seed=0):
    """scale/crop to 2160x3840, the motion, breathing light and grain. Pure."""
    return ("scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,"
            + zoompan(scene.get('mode', 'in'), scene.get('zoom'), scene.get('focus_y'), seed=seed)
            + ",eq=brightness='0.025*sin(2*PI*t/7)':eval=frame,noise=alls=3:allf=t")


def ffmpeg_cmd(name, scene, overlay_png=None, out_dir='out/backgrounds/new'):
    """The ffmpeg argv for one clip. Pure."""
    out = os.path.join(out_dir, name + '.mp4')
    if overlay_png:
        ov = scene['overlay']
        fc = ("[0:v]%s[b];[1:v]format=rgba,fade=in:st=%s:d=1.5:alpha=1[o];"
              "[b][o]overlay=0:%d:format=auto,format=yuv420p[v]" % (base_filter(scene, name), ov.get('fade_in', 1.2), ov.get('y', 700)))
        head = [FF, '-v', 'error', '-y', '-loop', '1', '-i', scene['still'], '-loop', '1', '-i', overlay_png,
                '-filter_complex', fc, '-map', '[v]']
    else:
        head = [FF, '-v', 'error', '-y', '-loop', '1', '-i', scene['still'], '-vf', base_filter(scene, name) + ',format=yuv420p']
    return head + ['-t', str(D), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out]


def check_plan(plan, root=REPO):
    """Reasons the plan cannot run - [] when it can. Pure apart from os.path.exists."""
    bad = []
    scenes = plan.get('scenes') or {}
    if not scenes:
        bad.append('the plan has no scenes')
    for name, sc in scenes.items():
        if not sc.get('still'):
            bad.append('%s: no still' % name)
        elif not os.path.exists(os.path.join(root, sc['still'])):
            bad.append('%s: still not found: %s' % (name, sc['still']))
        if sc.get('mode', 'in') not in MODES:
            bad.append('%s: mode %r' % (name, sc.get('mode')))
        if 'overlay' in sc and not sc['overlay'].get('text'):
            bad.append('%s: overlay without text' % name)
    return bad


OVERLAY_JS = r"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:420}});
await p.goto('file:///'+process.argv[2].replace(/\\/g,'/'));await p.waitForTimeout(800);
await p.screenshot({path:process.argv[3],omitBackground:true});await b.close();})();"""


def overlay_png(name, ov, tmp):
    # P482: the subset amiri-arabic-400.ttf lost its mark positioning - harakat floated in a row
    # above the words (#6576, #6416 overlays). Times New Roman (Windows) places them on their letters;
    # Amiri stays only as a fallback.
    font = 'file:///' + os.path.join(REPO, 'out', 'fonts', 'amiri-arabic-400.ttf').replace('\\', '/')
    html = ("<!doctype html><html><head><meta charset=utf-8><style>@font-face{font-family:A;src:url('%s')}"
            "html,body{margin:0;background:transparent;width:1080px;height:420px}"
            "div{font-family:'Times New Roman',A;font-size:%dpx;color:#fff;text-align:center;direction:rtl;line-height:420px;"
            "text-shadow:0 0 30px rgba(0,0,0,.65),0 4px 14px rgba(0,0,0,.6)}</style></head>"
            "<body><div>%s</div></body></html>" % (font, ov.get('px', 150), ov['text']))
    hp = os.path.join(tmp, name + '.html')
    js = os.path.join(tmp, 'ov.js')
    png = os.path.join(REPO, 'out', name + '-overlay.png')
    io.open(hp, 'w', encoding='utf-8').write(html)
    io.open(js, 'w', encoding='utf-8').write(OVERLAY_JS)
    # ov.js lives in a temp dir, so node would look for playwright next to it; point it at the repo
    env = dict(os.environ, NODE_PATH=os.path.join(REPO, 'node_modules'))
    subprocess.run(['node', js, hp, png], check=True, cwd=REPO, env=env, shell=(os.name == 'nt'))
    return png


def main(argv=None):
    ap = argparse.ArgumentParser(description='Stills -> code-motion scene clips (dry run unless --render).')
    ap.add_argument('--plan', required=True)
    ap.add_argument('--render', action='store_true')
    ap.add_argument('--only', nargs='*', default=[])
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    plan = json.load(io.open(args.plan, encoding='utf-8-sig'))
    bad = check_plan(plan)
    if bad:
        print('FAILED:\n  ' + '\n  '.join(bad))
        return 1
    names = [n for n in plan['scenes'] if not args.only or n in args.only]
    for n in names:
        sc = plan['scenes'][n]
        print('  %-24s %-6s %s%s' % (n, sc.get('mode', 'in'), sc['still'], '  + overlay' if 'overlay' in sc else ''))
    if not args.render:
        print('dry run - add --render')
        return 0
    os.makedirs(os.path.join(REPO, 'out', 'backgrounds', 'new'), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for n in names:
            sc = plan['scenes'][n]
            png = overlay_png(n, sc['overlay'], tmp) if 'overlay' in sc else None
            subprocess.run(ffmpeg_cmd(n, sc, png, os.path.join(REPO, 'out', 'backgrounds', 'new')), check=True, cwd=REPO)
            print('ok', n)
    return 0


if __name__ == '__main__':
    sys.exit(main())
