// scripts/views/yt.js - P436. Run with browser_evaluate on
// https://studio.youtube.com/channel/UCr4Y-G_66R1ju97R9eZbe3w/videos/short
// (filename: <raw>\views-yt.json, an ABSOLUTE path, <raw> = %TEMP%\.playwright-mcp written out in full;
// a relative name goes to C:\Windows\System32 and fails with EPERM).
// Walks every page of the Shorts list. A page is read only when Studio has really turned it: the footer range
// moved on, the row count fits the range, the ids are new. A click while a page is still loading skips that
// page, which is how R286-R345 went missing on 2027-01-01. The rows must add up to the "of N" in the footer;
// if not, `error` is set and collect.py refuses the file. Then reload the Studio page and run this again
// (Studio itself sometimes drops a row from a page; a reload brings it back).
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const rowsNow = () => [...document.querySelectorAll('ytcp-video-row')];
  const idOf = r => { const a = r.querySelector('a[href*="/video/"]'); return a ? a.getAttribute('href').split('/')[2] : null; };
  const foot = () => {   // "Rows per page: 30 1–30 of about 526" / "451–480 of 526" / "1–30 из 526"
    const t = (document.querySelector('ytcp-table-footer')?.innerText || '').replace(/\s+/g, ' ');
    const m = t.match(/(\d[\d,.]*)\s?[-\u2013\u2014]\s?(\d[\d,.]*)(?:\D+(\d[\d,. ]*))?/);
    const n = x => x ? Number(x.replace(/\D/g, '')) : null;
    return m ? { from: n(m[1]), to: n(m[2]), total: n(m[3]) } : null;
  };
  const out = {}, gaps = [];
  let expected = null, error = null, to = 0, key = '';
  const turned = async () => {
    for (let i = 0; i < 240; i++) {            // up to a minute for one page
      const f = foot(), ids = rowsNow().map(idOf), k = ids.join();
      if (f && ids.length && f.from > to && ids.length === f.to - f.from + 1 && ids.every(Boolean) && k !== key) {
        await sleep(300);
        if (rowsNow().map(idOf).join() === k) return { f, k };
      }
      await sleep(250);
    }
    return null;
  };
  for (;;) {
    const p = await turned();
    if (!p) { error = `the page after row ${to} did not load`; break; }
    for (const r of rowsNow()) {
      const g = s => (r.querySelector(s)?.innerText || '').replace(/\s+/g, ' ').trim();
      const id = idOf(r);
      out[id] = { id, title: g('#video-title'), vis: g('.tablecell-visibility'),
                  date: g('.tablecell-date'), views: g('.tablecell-views'),
                  comments: g('.tablecell-comments'), likes: g('.tablecell-likes') };
    }
    if (p.f.from !== to + 1) gaps.push(`${to + 1}-${p.f.from - 1}`);
    to = p.f.to; key = p.k; expected = p.f.total;
    const nx = document.querySelector('#navigate-after');
    if (!nx || nx.hasAttribute('disabled') || nx.getAttribute('aria-disabled') === 'true') break;
    nx.click();
  }
  const rows = Object.values(out);
  if (!error && !expected) error = 'no "of N" in the Studio footer';
  if (!error && rows.length !== expected) error = `${rows.length} rows, Studio says ${expected}`;
  if (error && gaps.length) error += ` (missing positions ${gaps.join(', ')})`;
  return { platform: 'youtube', at: new Date().toISOString(), expected, error, rows };
}
