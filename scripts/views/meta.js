// scripts/views/meta.js - P436. Run with browser_evaluate on
// https://business.facebook.com/latest/insights/content?asset_id=1423366717525447&business_id=1985396645464439
// AFTER the Filter has exactly two ticks: "Публикации" and one of "Лента Instagram" / "Лента Facebook"
// (filename: <raw>\views-ig.json or views-fb.json, an ABSOLUTE path, <raw> = %TEMP%\.playwright-mcp written out
// in full). Last 30 days only. Takes 2-5 minutes. Reload the page before the second filter.
// The table never holds more than 200 rows, and its loading sometimes stalls long before that. Without
// "Публикации" the Facebook list is half stories, so 100 posts were all it gave. So the list is read from both
// ends: newest first, then sorted by date the other way until a post of the first half shows up. Only that
// meeting proves nothing is missing; without it `error` is set and collect.py refuses the file.
// "Просмотры" of a cross-posted reel is Facebook + Instagram TOGETHER under either filter.
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const T = e => (e?.innerText || '').replace(/[\s\u200b]+/g, ' ').trim();
  const CAP = 200;
  await sleep(3000);
  const rowsNow = () => [...document.querySelectorAll('[role=row]')].slice(1);
  const head = document.querySelector('[role=row]');
  const cols = head ? [...head.querySelectorAll('[role=columnheader],[role=cell],[role=gridcell]')].map(T) : [];
  const out = {}; let stories = 0;
  const read = () => {
    const keys = [];
    for (const r of rowsNow()) {
      const c = [...r.querySelectorAll('[role=cell],[role=gridcell]')].map(T);
      if (c.length < 4 || !c[1]) continue;
      if (/^Ваша история/.test(c[0])) { stories++; continue; }
      const row = {}; cols.forEach((k, i) => { row[k] = c[i]; });
      row.caption = c[0].slice(0, 200); row.date = c[1];
      const k = c[1] + '|' + c[0].slice(0, 60);
      out[k] = row; keys.push(k);
    }
    return keys;
  };
  const scroll = up => document.querySelectorAll('*').forEach(e => {
    if (e.scrollHeight > e.clientHeight + 50 && getComputedStyle(e).overflowY !== 'visible') e.scrollTop = e.scrollHeight - up;
  });
  // Scroll until `met` says so, the cap is reached, or nothing new has come for 30 s (a batch of 10 takes up to 7 s).
  const walk = async met => {
    let n = 0, t = Date.now(); const t0 = t;
    while (Date.now() - t0 < 180000) {
      const now = rowsNow().length;
      if (now !== n) { n = now; t = Date.now(); }
      if (met && met(read())) return true;
      if (n >= CAP || Date.now() - t > 30000) break;
      scroll(1600); await sleep(250);           // up and down again: standing at the bottom loads nothing
      scroll(0); await sleep(600);
    }
    await sleep(3000);                          // the last batch fills in
    return met ? met(read()) : false;
  };
  await walk();
  const first = read(), newest = new Set(first);
  let error = null;
  if (stories) error = 'stories are in the list: tick "Публикации" in the filter as well';
  else if (!first.length) error = 'no posts found';
  else {
    const h = [...document.querySelectorAll('[role=columnheader]')].find(e => /^Дата публикации/.test(T(e)));
    (h?.querySelector('[role=button]') || h)?.click();
    let turned = false;
    for (let i = 0; i < 60 && !turned; i++) { await sleep(500); const k = read()[0]; turned = !!k && k !== first[0]; }
    await sleep(3000);
    if (!turned) error = 'could not sort by date';
    else if (!await walk(keys => keys.some(k => newest.has(k)))) {
      error = `the newest ${newest.size} posts and the oldest ones do not meet (the table holds ${CAP} rows at most)`;
    }
  }
  return { at: new Date().toISOString(), error, cols, rows: Object.values(out) };
}
