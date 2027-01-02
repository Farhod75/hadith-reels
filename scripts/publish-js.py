"""publish-js.py - P439: the per-reel Playwright scripts for Meta, TikTok and YouTube.

Until P439 these came from out/{metajs,ytjs,ttjs}<N>.py, copied set to set (out/ is archived by
tidy-out, and the 90 s Checks wait + the exact "Create" button lived only in the latest copy).

  python scripts/publish-js.py --number 7536                 # all three platforms, all four languages
  python scripts/publish-js.py --number 7536 --platform yt --langs en

Reads out/set-<N>.json (slug) and out/texts-<N>.json (meta, tt, yt_title, yt_desc, yt_tags per
language). Writes <platform><N>-<lang>.js into the Playwright MCP folder of the newest
AnthropicClaude app-* (the folder moves on every desktop update - P-note 2026-11-17), or --dir.
Run each file with browser_run_code_unsafe (filename). Nothing is clicked here; publishing still
waits for the operator's "да". P485: the yt<N>-<lang>.js file stops BEFORE Done; yt-finish.js presses
Done (publishes) and is run only after the operator's word.

P445 - Meta in four files per language, run in this order (clear the file chooser with
browser_file_upload and no paths after metaup and metacover):
  metaup<N>-<l>.js     opens the Reels composer and picks the reel (copied into <dir>/upload/)
  meta<N>-<l>.js       pastes the caption
  metacover<N>-<l>.js  uploads the language's cover
  metashare.js         refuses without a cover, waits for the copyright check, sets the
                       audience (radio 3, checkbox 4 off), checks both, shares, clicks Done
YouTube: a previous upload still running makes Studio ask "leave site?"; the script dismisses
it, waits and retries, and returns {blocked} instead of leaving the page.
"""
import argparse
import glob
import io
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'))
import reel_gate  # noqa: E402  P522

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['en', 'ru', 'uz', 'tj']
YT_CHECKS_MS = 90000   # under the device bridge's ~140 s; a timeout leaves a Draft to finish by hand

META = '''async (page) => {
  const TXT=%s;
  const ed = page.locator('[contenteditable=true]').last();
  await ed.click(); await page.keyboard.press('Control+A'); await page.keyboard.press('Delete');
  await page.keyboard.insertText(TXT);
  await page.waitForTimeout(1500);
  return {len: (await ed.innerText()).length, want: TXT.length};
}'''

TT = '''async (page) => {
  const TXT=%s;
  const ed = page.locator('.public-DraftEditor-content').first();
  await ed.click(); await page.keyboard.press('Control+A'); await page.keyboard.press('Delete');
  await page.keyboard.insertText(TXT);
  await page.waitForTimeout(1500); await page.keyboard.press('Escape'); await page.waitForTimeout(800);
  const want = {'Reuse of content': false, 'AI-generated content': true, 'Music copyright check': true};
  const res = await page.evaluate((want)=>{ const out={}; for (const s of document.querySelectorAll('input[type=checkbox],[role=switch]')) { let p=s; for(let i=0;i<6&&p;i++){ p=p.parentElement; if(p && p.innerText && p.innerText.trim().length>3) break; } const lab=(p?p.innerText.trim():''); for (const k in want) { if (lab.startsWith(k)) { const cur = s.checked ?? (s.getAttribute('aria-checked')==='true'); if (cur!==want[k]) s.click(); out[k]=true; } } } return out; }, want);
  await page.waitForTimeout(2500);
  const ai = page.getByRole('button', {name:/Turn on|Confirm/}); if (await ai.count()) await ai.first().evaluate(e=>e.click()).catch(()=>{});
  const len = await ed.evaluate(e=>e.innerText.length);
  return {len, want: TXT.length, res};
}'''

COMPOSER = ('https://business.facebook.com/latest/reels_composer'
            '?asset_id=1423366717525447&business_id=1985396645464439')

META_UP = '''async (page) => {
  const V=%s;
  await page.goto(%s);
  await page.getByText(/Добавить видео|Загрузить видео/).first().waitFor({timeout:90000}).catch(()=>{}); // P515: slow link
  await page.waitForTimeout(3000);
  // P453: a dropped Meta session lands on login/checkpoint - stop before the file chooser waits 30 s
  if (/login|checkpoint/i.test(page.url()) || !(await page.getByText(/Добавить видео|Загрузить видео/).count()))
    return {stop: 'Meta: logged out or checkpoint - log in in this browser, then run this file again', url: page.url()};
  const [fc] = await Promise.all([page.waitForEvent('filechooser', {timeout:30000}),
    page.getByText(/Добавить видео|Загрузить видео/).first().click()]);
  await fc.setFiles(V);
  return 'reel picked - clear the chooser (browser_file_upload, no paths), then run meta<N>-<lang>.js';
}'''

META_COVER = '''async (page) => {
  const C=%s;
  // P473: the caption's last #tag opens Meta's hashtag list over the Thumbnail block, and the thumbnails
  // take up to ~2 min to load - close the list, scroll the block into view, then wait
  // P477: a cover already picked whose upload stalled is re-picked through 'Изменить изображение'
  if (await page.getByText('Изменить изображение').count()) {
    const [fc] = await Promise.all([page.waitForEvent('filechooser'), page.getByText('Изменить изображение').first().click()]);
    await fc.setFiles(C);
    return 'cover re-picked - clear the chooser, then run metashare.js';
  }
  await page.getByText('Сведения о видео Reels').first().click().catch(()=>{});
  // P477: at most ~100 s per call - a longer call outlives the tool request and the browser was restarted
  for (let i = 0; i < 20 && !(await page.getByText('Загрузить изображение').count()); i++) {
    await page.getByText('Миниатюра', {exact:true}).first().scrollIntoViewIfNeeded().catch(()=>{});
    await page.waitForTimeout(5000); }
  if (!(await page.getByText('Загрузить изображение').count()))
    return {wait: 'thumbnails still loading - run this file again'};
  await page.getByText('Загрузить изображение').first().click(); await page.waitForTimeout(1500);
  const [fc] = await Promise.all([page.waitForEvent('filechooser'), page.getByText('Загрузить изображение').last().click()]);
  await fc.setFiles(C);
  return 'cover picked - clear the chooser, then run metashare.js';
}'''

# P524: pressing() runs right before the publish click, so publish-run.mjs records "unknown" only from there on
META_SHARE = '''async (page, pressing = () => {}) => {
  const cov = await page.getByText('Изменить изображение').count();
  if (!cov) return {stop: 'no cover - never publish without one'};
  const clean = page.getByText('Нарушений авторских прав не обнаружено').first();
  if (!(await clean.waitFor({timeout:300000}).then(() => true, () => false)))
    return {stop: 'the copyright check did not finish in 5 min - nothing shared, run again'};
  // P477: while the cover upload hangs, Далее and Поделиться stay disabled ('Подождите, идет загрузка
  // миниатюры') - do not press on; re-pick the cover with metacover<N>-<lang>.js and run this again
  const enabled = async (name, s) => { for (let i = 0; i < s; i++) {
    if ((await page.getByRole('button', {name}).last().getAttribute('aria-disabled')) !== 'true') return true;
    await page.waitForTimeout(1000); } return false; };
  if (!(await enabled('Далее', 30))) return {stop: 'cover upload stalled - run metacover<N>-<lang>.js again (re-picks), clear the chooser, then this file (P477)'};
  const next = () => page.getByRole('button', {name:'Далее'}).last().click();
  await next(); await page.waitForTimeout(3000);
  await next(); await page.waitForTimeout(4000);
  const radios = page.locator('input[type=radio]');
  await radios.nth(2).check({force:true}); await page.waitForTimeout(800);
  const cbs = page.locator('input[type=checkbox]');
  if (await cbs.nth(3).isChecked()) await cbs.nth(3).uncheck({force:true});
  await page.waitForTimeout(800);
  const r = []; for (let i=0;i<await radios.count();i++) r.push(await radios.nth(i).isChecked());
  const c = []; for (let i=0;i<await cbs.count();i++) c.push(await cbs.nth(i).isChecked());
  if (JSON.stringify(r)!==%s || JSON.stringify(c)!==%s) return {stop:'audience not as expected - nothing shared', r, c};
  if (!(await enabled('Поделиться', 30))) return {stop: 'Поделиться stays disabled - hover it to read why; nothing shared (P477)'};
  pressing();
  await page.getByRole('button', {name:'Поделиться'}).last().click();
  await page.getByRole('button', {name:'Готово'}).first().waitFor({timeout:100000});
  await page.getByRole('button', {name:'Готово'}).first().click();
  await page.waitForTimeout(3000);
  return {cov, shared: page.url()};
}'''
RADIOS = [False, False, True, True, False]
CHECKS = [False, True, False, False, False]

YT = '''async (page) => {
  const V=%s, C=%s, TITLE=%s, DESC=%s, TAGS=%s;
  // P445: an upload still running makes Studio ask "leave site?" - dismiss, wait, retry; never leave it
  let blocked = false, ok = false;
  const onDialog = d => { blocked = true; d.dismiss().catch(()=>{}); };
  page.on('dialog', onDialog);
  for (let i = 0; i < 4 && !ok; i++) {
    blocked = false;
    await page.goto('https://studio.youtube.com', {timeout: 20000}).catch(()=>{});
    if (!blocked) ok = true; else await page.waitForTimeout(10000);
  }
  page.off('dialog', onDialog);
  if (!ok) return {blocked: 'the previous upload is still running - run this file again in a minute'};
  await page.getByRole('button', {name:'Create', exact:true}).first().click();
  await page.getByText('Upload videos').first().click();
  await page.locator('input[name=Filedata]').setInputFiles(V);
  const tb = page.locator('#textbox');
  await tb.first().waitFor({timeout:120000});
  await page.waitForTimeout(3000);
  // P508: Google can cover the form with "Verify it's you". Only the operator may answer it.
  if (await page.getByText(/Verify it.s you/).first().isVisible().catch(()=>false))
    return {blocked: "Google asks to verify it is you - run publish-run.mjs --verify, confirm it yourself, then run again"};
  await tb.nth(0).click(); await page.keyboard.press('Control+A'); await page.keyboard.press('Delete');
  await page.keyboard.insertText(TITLE);
  await tb.nth(1).click(); await page.keyboard.press('Control+A'); await page.keyboard.press('Delete');
  await page.keyboard.insertText(DESC);
  // P470: the last #tag opens Studio's hashtag dropdown, which covers the made-for-kids radio; moving focus
  // to the title closes it (Escape closes the whole upload dialog and leaves a draft).
  // P489 (#5066): a real click on the title was intercepted by that same dropdown, so focus the title
  // through the DOM - no hit-testing, no screen coordinates.
  await page.waitForTimeout(800); await tb.nth(0).evaluate(e => e.focus()); await page.waitForTimeout(500);
  await page.locator('#file-loader').setInputFiles(C);
  await page.waitForTimeout(4000);
  await page.locator('[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]').click();
  await page.locator('#toggle-button').click();
  // P542: every reel is made of realistic AI scenes, so the AI question is always answered Yes
  const ai = page.locator('[name=VIDEO_HAS_ALTERED_CONTENT_YES]');
  await ai.click(); await page.waitForTimeout(500);
  if (await ai.getAttribute('aria-checked') !== 'true') return {blocked: 'the AI question was not answered - look at the form, nothing published'};
  const tags = page.getByRole('textbox', {name: /Tags/i});
  await tags.click(); await page.keyboard.insertText(TAGS + ',');
  for (let i=0;i<3;i++){ await page.locator('#next-button').click(); await page.waitForTimeout(1500); }
  await page.locator('[name=PUBLIC]').click();
  await page.getByText(/Checks complete/i).first().waitFor({timeout:%d}).catch(()=>{});
  return {ready: 'filled, PUBLIC set, NOT published - run yt-finish.js only on the operator word (P485)',
          checks: await page.getByText(/Checks complete/i).count()};
}'''

# P485: the press of Done (= publish) is its own file, run only after the operator's word.
YT_FINISH = '''async (page, pressing = () => {}) => {
  await page.getByText(/Checks complete/i).first().waitFor({timeout:95000}).catch(()=>{});
  if (!(await page.getByText(/Checks complete/i).count())) return {wait: 'checks not complete - run this file again'};
  const link = await page.locator('ytcp-video-info a').first().innerText().catch(()=>null);
  pressing();
  await page.locator('#done-button').click();
  await page.waitForTimeout(4000);
  const close = page.locator('#close-button');
  if (await close.count()) await close.first().click().catch(()=>{});
  return link;
}'''


def j(x):
    return json.dumps(x, ensure_ascii=False)


def need(texts, lang, *keys):
    t = texts.get(lang) or {}
    missing = [k for k in keys if not (t.get(k) or '').strip()]
    if missing:
        raise SystemExit('texts: %s has no %s' % (lang, ', '.join(missing)))
    return t


def meta_up_js(video, url=COMPOSER):
    return META_UP % (j(video), j(url))


def meta_cover_js(cover):
    return META_COVER % j(cover)


def meta_share_js():
    js = lambda b: j(json.dumps([bool(x) for x in b]).replace(' ', ''))
    return META_SHARE % (js(RADIOS), js(CHECKS))


def meta_js(texts, lang):
    return META % j(need(texts, lang, 'meta')['meta'])


def tt_js(texts, lang):
    return TT % j(need(texts, lang, 'tt')['tt'])


def yt_js(texts, lang, number, slug, repo=REPO):
    t = need(texts, lang, 'yt_title', 'yt_desc', 'yt_tags')
    w = os.path.join(repo, 'out', 'work', 'adults', slug, lang)
    v = os.path.join(w, 'adults-%s-%s-reel.mp4' % (lang, slug))
    c = os.path.join(w, 'cover-%s-%s.jpg' % (number, lang))
    return YT % (j(v), j(c), j(t['yt_title']), j(t['yt_desc']), j(t['yt_tags']), YT_CHECKS_MS)


def playwright_dir(base=None):
    default = base is None
    base = base or os.path.join(os.environ.get('LOCALAPPDATA', ''), 'AnthropicClaude')
    dirs = [d for d in glob.glob(os.path.join(base, 'app-*', '.playwright-mcp')) if os.path.isdir(d)]
    if not dirs and default:   # 2026-12-13: the desktop app now keeps it in %LOCALAPPDATA%\\Temp\\.playwright-mcp
        t = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Temp', '.playwright-mcp')
        if os.path.isdir(t):
            return t
    if not dirs:
        raise SystemExit('no AnthropicClaude app-*\\.playwright-mcp folder - pass --dir')
    return max(dirs, key=os.path.getmtime)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--number', required=True)
    ap.add_argument('--platform', default='meta,tt,yt')
    ap.add_argument('--langs', default=','.join(LANGS))
    ap.add_argument('--dir')
    a = ap.parse_args(argv)
    sp = os.path.join(REPO, 'out', 'set-%s.json' % a.number)
    slug = json.load(io.open(sp, encoding='utf-8'))['slug']
    texts = json.load(io.open(os.path.join(REPO, 'out', 'texts-%s.json' % a.number), encoding='utf-8'))
    d = a.dir or playwright_dir()
    up = os.path.join(d, 'upload')
    short = []                              # P522: before any script is written
    for l in a.langs.split(','):
        why = reel_gate.problem(os.path.join(REPO, 'out', 'work', 'adults', slug, l, 'adults-%s-%s-reel.mp4' % (l, slug)))
        if why:
            short.append('%s  %s' % (l, why))
    if short:
        raise SystemExit('FAILED, nothing written:\n' + '\n'.join(short))
    for p in a.platform.split(','):
        for l in a.langs.split(','):
            if p == 'meta':
                js = meta_js(texts, l)
                w = os.path.join(REPO, 'out', 'work', 'adults', slug, l)
                os.makedirs(up, exist_ok=True)
                for f in ('adults-%s-%s-reel.mp4' % (l, slug), 'cover-%s-%s.jpg' % (a.number, l)):
                    if os.path.exists(os.path.join(w, f)):
                        shutil.copy2(os.path.join(w, f), os.path.join(up, f))
                    else:
                        print('WARNING: %s missing - Meta needs it in %s' % (f, up))
                for name, code in (('metaup', meta_up_js(os.path.join(up, 'adults-%s-%s-reel.mp4' % (l, slug)))),
                                   ('metacover', meta_cover_js(os.path.join(up, 'cover-%s-%s.jpg' % (a.number, l))))):
                    o = os.path.join(d, '%s%s-%s.js' % (name, a.number, l))
                    io.open(o, 'w', encoding='utf-8', newline='\n').write(code)
                    print(o)
            elif p == 'tt':
                js = tt_js(texts, l)
            elif p == 'yt':
                js = yt_js(texts, l, a.number, slug)
            else:
                raise SystemExit('platform: meta, tt or yt')
            out = os.path.join(d, '%s%s-%s.js' % (p, a.number, l))
            io.open(out, 'w', encoding='utf-8', newline='\n').write(js)
            print(out)
            if p == 'yt':
                o = os.path.join(d, 'yt-finish.js')
                io.open(o, 'w', encoding='utf-8', newline='\n').write(YT_FINISH)
                print(o)
    if 'meta' in a.platform:
        o = os.path.join(d, 'metashare.js')
        io.open(o, 'w', encoding='utf-8', newline='\n').write(meta_share_js())
        print(o)
    if 'yt' in a.platform:
        for l in a.langs.split(','):
            w = os.path.join(REPO, 'out', 'work', 'adults', slug, l)
            for f in ('adults-%s-%s-reel.mp4' % (l, slug), 'cover-%s-%s.jpg' % (a.number, l)):
                if not os.path.exists(os.path.join(w, f)):
                    print('WARNING: %s missing - the YouTube script will fail' % f)


if __name__ == '__main__':
    sys.exit(main())