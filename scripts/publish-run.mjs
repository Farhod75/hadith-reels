// publish-run.mjs - Meta (IG+FB) and YouTube for one set in one command.
//
//   node scripts/publish-run.mjs --check                      signed in to Meta and YouTube? posts nothing
//   node scripts/publish-run.mjs --number 6094                shows the plan, posts nothing
//   node scripts/publish-run.mjs --number 6094 --publish      publishes - only after the operator's "lg"
//   node scripts/publish-run.mjs --verify                     opens Studio for the operator to confirm who they are
//
// It runs the same per-reel steps publish-js.py writes (those used to be ~40 browser calls), in the
// same pinned browser profile the Playwright MCP uses, so that browser must be closed while it runs.
// out/publish-<N>.json records every post. A rerun skips what is done. A post that failed after the
// publish button was pressed is "unknown": look at the platform, then fix the record by hand -
// it is never repeated blindly, because a repeat is a double post.
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const REPO = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const LANGS = ['en', 'ru', 'uz', 'tj'];
const PLATFORMS = ['meta', 'yt'];

export function plan(platforms, langs, state) {
  const todo = [], unknown = [];
  for (const p of platforms)
    for (const l of langs) {
      const s = state[`${p}-${l}`]?.status;
      if (s === 'unknown') unknown.push(`${p}-${l}`);
      else if (s !== 'done') todo.push([p, l]);
    }
  return { todo, unknown };
}

// P531: tidy-out moves publish-<n>.json into the set's published folder. Without looking there a published
// set reads as "nothing posted yet" and would go out twice. A set-<n>.json in out/ is a set in work: its own file.
export function findState(out, n) {
  const top = path.join(out, `publish-${n}.json`);
  if (fs.existsSync(top) || fs.existsSync(path.join(out, `set-${n}.json`))) return top;
  for (const style of ['adults', 'kids']) {
    const root = path.join(out, 'published', style);
    for (const slug of fs.existsSync(root) ? fs.readdirSync(root) : []) {
      const f = path.join(root, slug, '_files', `publish-${n}.json`);
      if (fs.existsSync(f)) return f;
    }
  }
  return top;
}

// what a step returned: null = go on, "wait" = run it again, otherwise the reason to stop
export function verdict(result) {
  if (!result || typeof result !== 'object') return null;
  if (result.wait) return 'wait';
  if (result.stop || result.blocked) return result.stop || result.blocked;
  if ('want' in result && result.len < result.want) return `caption is ${result.len} of ${result.want} characters`;
  return null;
}

async function step(page, dir, file, tries = 3, pressing = undefined) {
  // the generated files are one function expression each, written by publish-js.py on this machine
  const fn = (0, eval)('(' + fs.readFileSync(path.join(dir, file), 'utf8') + ')');
  for (let i = 1; ; i++) {
    const result = await fn(page, pressing);
    const v = verdict(result);
    console.log(`  ${file}: ${JSON.stringify(result)}`);
    if (!v) return result;
    if (v !== 'wait' || i >= tries) throw new Error(`${file}: ${v}`);
  }
}

async function meta(page, dir, n, l, pressing) {
  await step(page, dir, `metaup${n}-${l}.js`);
  await step(page, dir, `meta${n}-${l}.js`);
  await step(page, dir, `metacover${n}-${l}.js`);
  const r = await step(page, dir, 'metashare.js', 1, pressing);
  return r.shared;
}

async function yt(page, dir, n, l, pressing) {
  const r = await step(page, dir, `yt${n}-${l}.js`);
  if (!r.checks) console.log('  checks still running - yt-finish waits for them');
  return await step(page, dir, 'yt-finish.js', 3, pressing);
}

function profileDir() {
  const cfg = JSON.parse(fs.readFileSync(path.join(process.env.APPDATA, 'Claude', 'claude_desktop_config.json'), 'utf8'));
  const args = cfg.mcpServers.playwright.args;
  return args[args.indexOf('--user-data-dir') + 1];
}

async function openBrowser() {
  const { chromium } = await import('@playwright/test');
  try {
    const ctx = await chromium.launchPersistentContext(profileDir(),
      { channel: 'chrome', headless: false, viewport: { width: 1400, height: 900 } });
    ctx.setDefaultTimeout(120000); // P515: slow uplink - Studio and the Meta composer load in over 30 s
    return ctx;
  } catch (e) {
    throw new Error('cannot open the pinned profile - close the Playwright MCP browser first (browser_close). ' + e.message.split('\n')[0]);
  }
}

async function check(page) {
  await page.goto('https://business.facebook.com/latest/reels_composer?asset_id=1423366717525447&business_id=1985396645464439');
  await page.getByText(/Добавить видео|Загрузить видео/).first().waitFor({ timeout: 45000 }).catch(() => {});
  const metaOk = !/login|checkpoint/i.test(page.url()) && (await page.getByText(/Добавить видео|Загрузить видео/).count()) > 0;
  await page.goto('https://studio.youtube.com');
  const create = page.getByRole('button', { name: 'Create', exact: true }).first();
  await create.waitFor({ timeout: 45000 }).catch(() => {});
  const ytOk = (await create.count()) > 0;
  console.log(`Meta: ${metaOk ? 'signed in' : 'NOT ready'} | YouTube: ${ytOk ? 'signed in' : 'NOT ready'}`);
  return metaOk && ytOk;
}

async function main(argv) {
  const opt = (name, dflt) => { const i = argv.indexOf(name); return i < 0 ? dflt : argv[i + 1]; };
  const has = (name) => argv.includes(name);
  if (has('--check')) {
    const ctx = await openBrowser();
    try { return (await check(ctx.pages()[0] ?? await ctx.newPage())) ? 0 : 1; } finally { await ctx.close(); }
  }
  if (has('--verify')) {
    // P508: the operator answers Google's "Verify it's you" in the pinned profile, then closes the window
    const ctx = await openBrowser();
    const page = ctx.pages()[0] ?? await ctx.newPage();
    await page.goto('https://studio.youtube.com');
    console.log('Studio is open. Create > Upload videos, answer "Verify it\'s you" if asked, then close the window.');
    await new Promise((done) => ctx.on('close', done));
    return 0;
  }
  const n = opt('--number');
  if (!n) { console.log('usage: --check | --verify | --number N [--publish] [--platform meta,yt] [--langs en,ru,uz,tj]'); return 2; }
  const platforms = opt('--platform', PLATFORMS.join(',')).split(',');
  const langs = opt('--langs', LANGS.join(',')).split(',');
  if (platforms.some((p) => !PLATFORMS.includes(p)) || langs.some((l) => !LANGS.includes(l)))
    throw new Error('platform: meta, yt - TikTok is posted from the phone. langs: en, ru, uz, tj');
  const stateFile = findState(path.join(REPO, 'out'), n);
  const state = fs.existsSync(stateFile) ? JSON.parse(fs.readFileSync(stateFile, 'utf8')) : {};
  const { todo, unknown } = plan(platforms, langs, state);
  if (unknown.length) throw new Error(`may already be posted: ${unknown.join(', ')} - check the platform, then edit ${path.relative(REPO, stateFile)}`);
  console.log(`to publish: ${todo.map((t) => t.join('-')).join(', ') || 'nothing'}`);
  if (!has('--publish')) { console.log('dry run - nothing posted. Add --publish (only after "lg").'); return 0; }
  if (!todo.length) return 0;

  // P508: publish-js.py reads out/texts-<N>.json, written from out/platform-<N>.md
  execFileSync('python', ['scripts/parse-platform.py', n], { cwd: REPO, encoding: 'utf8' });
  const dir = path.join(REPO, 'out', `publish-js-${n}`);
  fs.mkdirSync(dir, { recursive: true });
  const out = execFileSync('python', ['scripts/publish-js.py', '--number', n, '--platform', platforms.join(','),
    '--langs', langs.join(','), '--dir', dir], { cwd: REPO, encoding: 'utf8' });
  if (out.includes('WARNING')) throw new Error('publish-js.py:\n' + out);

  const ctx = await openBrowser();
  const save = () => fs.writeFileSync(stateFile, JSON.stringify(state, null, 1));
  try {
    const page = ctx.pages()[0] ?? await ctx.newPage();
    for (const [p, l] of todo) {
      const key = `${p}-${l}`;
      console.log(key);
      // P524: the step calls this right before its publish click; a stop before that leaves no record
      const pressing = () => { state[key] = { status: 'unknown', at: new Date().toISOString() }; save(); };
      const link = await (p === 'meta' ? meta : yt)(page, dir, n, l, pressing);
      state[key] = { status: 'done', link, at: new Date().toISOString() };
      save();
    }
  } finally {
    await ctx.close();
  }
  console.log('DONE ' + JSON.stringify(state));
  return 0;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  main(process.argv.slice(2)).then((c) => process.exit(c), (e) => { console.log('STOPPED: ' + e.message); process.exit(1); });
}
