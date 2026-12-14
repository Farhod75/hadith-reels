// scripts/comments/collect.js - agent #15 (browser collector, READ ONLY). v2: nested IG replies, noise filter. v3: own replies counted (P481).
// TikTok: Studio does NOT show comments TikTok auto-filtered/hid (only All/Not replied/Replied) - check those on the phone.
// Run in the Playwright browser that is signed in to Meta Business Suite, YouTube Studio and TikTok Studio:
//   browser_run_code_unsafe  filename=.playwright-mcp/comments-collect.js
// Returns {collected_at, items:[{platform, author, text, when, video, creator}]}. Nothing is posted or deleted here.
async (page) => {
  const ASSET = '1423366717525447', BIZ = '1985396645464439', YTCH = 'UCr4Y-G_66R1ju97R9eZbe3w';
  const out = []; const errors = [];
  page.on('dialog', d => d.dismiss().catch(() => {}));
  const clip = s => (s || '').replace(/\s+/g, ' ').trim().slice(0, 140);

  // ---- TikTok Studio (comments page; reading only - uploads stay on the phone, P467)
  try {
    await page.goto('https://www.tiktok.com/tiktokstudio/comment', {timeout: 30000}); await page.waitForTimeout(7000);
    for (let k = 0; k < 4; k++) { await page.mouse.wheel(0, 4000); await page.waitForTimeout(1200); }
    const rows = await page.evaluate(() => {
      const dels = [...document.querySelectorAll('*')].filter(e => e.childElementCount === 0 && e.textContent.trim() === 'Delete');
      return dels.map(d => {
        let item = d; for (let k = 0; k < 10; k++) { item = item.parentElement; if (item.innerText.split('\n').length >= 5) break; }
        let row = item; for (let k = 0; k < 6; k++) { const p = row.parentElement; if (!p) break;
          const dc = [...p.querySelectorAll('*')].filter(e => e.childElementCount === 0 && e.textContent.trim() === 'Delete').length; if (dc > 1) break; row = p; }
        return row.innerText;
      });
    });
    for (const r of rows) {
      const L = r.split('\n').map(s => s.trim()).filter(Boolean);
      const author = L[0]; const creator = L[1] === 'Creator';
      const dot = L.indexOf('·'); const when = L[dot + 1];
      const rep = L.indexOf('Reply'); const del = L.indexOf('Delete');
      const text = L.slice(dot + 2, rep - 1).join(' ');
      out.push({platform: 'tiktok', author, creator, when, text, video: clip(L.slice(del + 1).join(' '))});
    }
  } catch (e) { errors.push('tiktok: ' + e.message.slice(0, 120)); }

  // ---- YouTube Studio comments inbox (default filter = not yet replied)
  try {
    await page.goto(`https://studio.youtube.com/channel/${YTCH}/comments/inbox`, {timeout: 30000}); await page.waitForTimeout(8000);
    const th = await page.evaluate(() => [...document.querySelectorAll('ytcp-comment-thread')].map(t => t.innerText));
    for (const t of th) {
      const L = t.split('\n').map(s => s.trim()).filter(Boolean);
      const m = L[0].match(/^(@\S+)\s*•\s*(.*)$/) || [null, L[0], ''];
      const rep = L.indexOf('Reply');
      out.push({platform: 'youtube', author: m[1], creator: false, when: m[2], text: L.slice(1, rep).join(' '), video: clip(L.slice(rep + 2).join(' '))});
    }
  } catch (e) { errors.push('youtube: ' + e.message.slice(0, 120)); }

  // ---- Meta Business Suite inbox: Instagram and Facebook comments, post by post
  for (const [plat, path] of [['instagram', 'instagram'], ['facebook', 'facebook']]) {
    try {
      await page.goto(`https://business.facebook.com/latest/inbox/${path}?asset_id=${ASSET}&business_id=${BIZ}`, {timeout: 30000}); await page.waitForTimeout(9000);
      const n = await page.evaluate(() => [...document.querySelectorAll('[role=presentation]')].filter(e => /прокомментировал|commented/.test(e.innerText) && e.innerText.length < 2500).length);
      for (let i = 0; i < Math.min(n, 15); i++) {
        await page.evaluate(i => { const it = [...document.querySelectorAll('[role=presentation]')].filter(e => /прокомментировал|commented/.test(e.innerText) && e.innerText.length < 2500)[i]; it && it.click(); }, i);
        await page.waitForTimeout(3500);
        // v2: open nested replies ("Посмотреть ответы (N)" / "View replies")
        for (let k = 0; k < 6; k++) {
          const v = page.getByText(/^(Посмотреть ответы|Показать ответы|View replies|View \d+ repl)/);
          const c = await v.count(); if (!c) break;
          for (let j = 0; j < c; j++) { await v.nth(0).click({timeout: 3000}).catch(() => {}); await page.waitForTimeout(1200); }
        }
        const body = await page.locator('body').innerText();
        const cap = body.lastIndexOf('\nsahihhadithreels'); const video = clip(cap >= 0 ? body.slice(cap + 17, cap + 200) : '');
        // P481: our own replies have no 'Отправить сообщение' button - make it optional, or they are never seen and answered stays false
        const chunks = body.split(/\nОтветить\n(?:Отправить сообщение\n)?Параметры|\nReply\n(?:Send message\n)?Options/);
        for (let c = 0; c < chunks.length - 1; c++) {
          const L = chunks[c].split('\n'); let s = L.length - 1; while (s > 0 && L[s].trim() !== '​' && L[s].trim() !== '') s--;
          const NOISE = /^(Посмотреть ответы|Показать ответы|Скрыть ответы|View replies|Hide replies|View \d+ repl|Отметки .Нравится.|\d+ (likes?|отмет)|Изменено|Edited)/i;
          const seg = L.slice(s + 1).map(x => x.trim()).filter(x => x && x !== '\u200b' && !NOISE.test(x));
          if (seg.length < 2) continue;
          const WHEN = /^\d+\s*(мин|ч|дн|нед|сек|min|h|d|w|s)\.?$|^(Сегодня|Вчера|Today|Yesterday)/i;
          let wi = seg.length - 1; while (wi > 0 && !WHEN.test(seg[wi])) wi--;
          if (wi === 0) wi = seg.length - 1;
          out.push({platform: plat, author: seg[0], creator: seg[0] === 'sahihhadithreels', when: seg[wi], text: seg.slice(1, wi).join(' '), video});
        }
      }
    } catch (e) { errors.push(plat + ': ' + e.message.slice(0, 120)); }
  }
  // v2: answered = a creator comment on the same platform mentions @author (IG/TikTok) or follows in the YT thread
  const mine = out.filter(o => o.creator || /^@?SahihHadithReels$/i.test(o.author || ''));
  for (const o of out) o.answered = !o.creator && mine.some(m => m.platform === o.platform && (m.text || '').includes('@' + (o.author || '').replace(/^@/, '')));
  const result = {collected_at: new Date().toISOString(), errors, items: out};
  // v4: also save to the PC via scripts/comments/receive.py (silently skipped if it is not running)
  try { await page.request.post('http://127.0.0.1:8765/', {data: result, timeout: 5000}); result.saved = true; } catch (e) { result.saved = false; }
  return result;
}
