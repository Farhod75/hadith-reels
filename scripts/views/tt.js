// scripts/views/tt.js - P436. Run with browser_evaluate on
// https://www.tiktok.com/tiktokstudio/content
// (filename: <raw>\views-tt.json, an ABSOLUTE path, <raw> = %TEMP%\.playwright-mcp written out in full).
// The list is virtualised: scroll until nothing new appears six times running.
// Dates come as "Jan 1, 12:15 PM" (this year) and "Dec 12, 2026, 1:50 PM" (older). A post whose date fits
// neither sets `error`, and collect.py refuses the file: on 2027-01-01 a changed format left 8 posts of 525.
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  await sleep(6000);
  const DATE = /^[A-Z][a-z]{2}\s\d{1,2},\s(\d{4},?\s)?\d{1,2}:\d{2}\s?[AP]M$/;
  const seen = {}, odd = new Set(); let stale = 0;
  for (let s = 0; s < 150 && stale < 6; s++) {
    const before = Object.keys(seen).length;
    const L = document.body.innerText.split('\n').map(x => x.trim());
    for (let i = 1; i < L.length; i++) {
      if (L[i + 1] !== 'Everyone') continue;
      if (DATE.test(L[i])) {
        seen[L[i] + '|' + L[i - 1].slice(0, 60)] = { date: L[i], caption: L[i - 1].slice(0, 200),
          views: L[i + 2], likes: L[i + 3], comments: L[i + 4] };
      } else if (/\d{1,2}:\d{2}/.test(L[i]) && L[i].length < 40) odd.add(L[i]);
    }
    document.querySelectorAll('*').forEach(e => {
      if (e.scrollHeight > e.clientHeight + 50 && getComputedStyle(e).overflowY !== 'visible') e.scrollTop += 900;
    });
    window.scrollBy(0, 900); await sleep(1300);
    stale = Object.keys(seen).length === before ? stale + 1 : 0;
  }
  const rows = Object.values(seen);
  const error = odd.size ? `${odd.size} posts with an unknown date format, e.g. "${[...odd][0]}"`
    : rows.length ? null : 'no posts found';
  return { platform: 'tiktok', at: new Date().toISOString(), error, rows };
}
