// ההסברים שלפני השאלות (tools/lessons.py) כתמונות לקובץ היומי: <אתר>/lesson-img/<מפתח>-<חלק>.jpg + index.json {v, q: {מפתח: [[רוחב, גובה], ...]}}
// שימוש, אחרי שהאתרים נבנו:  node tools/lesson_images.js
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..'), W = 680;
const T = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png' };
const HEB = 'U+0590-05FF, U+200C-2010, U+20AA, U+25CC, U+FB1D-FB4F', LAT = 'U+0000-00FF, U+0131, U+2000-206F, U+2212, U+2215';
const FONT = [[400, 400], [600, 700], [700, 700]].map(([w, f]) => [['hebrew', HEB], ['latin', LAT]].map(([s, r]) => `@font-face{font-family:'Assistant';font-weight:${w};font-display:block;src:url(/tools/fonts/assistant-${s}-${f}-normal.woff2) format('woff2');unicode-range:${r}}`).join('')).join('');
(async () => {
  const srv = http.createServer((q, r) => { let p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
    if (!p.startsWith(ROOT) || !fs.existsSync(p)) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': T[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const b = await chromium.launch(), v = Date.now().toString(36);
  for (const site of ['calculus-1', 'algebra-solutions']) {
    const out = path.join(ROOT, site, 'lesson-img'); fs.mkdirSync(out, { recursive: true });
    const p = await b.newPage({ viewport: { width: W + 80, height: 1200 }, deviceScaleFactor: 2 });
    await p.route(/fonts\.googleapis\.com/, r => r.fulfill({ contentType: 'text/css', body: FONT })); await p.route(/fonts\.gstatic\.com/, r => r.abort());
    await p.goto(`http://127.0.0.1:${srv.address().port}/${site}/`, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
    // סעיף בלי הסבר משלו באתר (נושאים שלא הופיעו במבחנים): ההסבר בקובץ נבנה מ"איך מזהים" ומשלבי הפתרון של הסעיף, כדי שאף שאלה לא תבוא בלי הסבר לפניה
    await p.evaluate(() => { document.querySelectorAll('h3.q[id^="ex"]').forEach(h => { if (document.getElementById('ls-' + h.id)) return;
      const d = document.createElement('div'); d.className = 'ls ls-auto'; d.id = 'ls-' + h.id; const add = html => { const x = document.createElement('div'); x.className = 'ls-p'; x.innerHTML = html; x.querySelectorAll('button,.fx-btn,.fs-use-a,[id]').forEach(e => e.matches('button,.fx-btn,.fs-use-a') ? e.remove() : e.removeAttribute('id')); if (x.textContent.trim()) d.appendChild(x); };
      let e = h.nextElementSibling, idt = '', steps = [], defs = []; for (; e && !e.matches('h3.q, .sample, .summary-sheet'); e = e.nextElementSibling) { if (e.matches('.callout-id')) idt = [...e.querySelectorAll('p')].map(x => x.outerHTML).join(''); else if (e.matches('.callout-def')) defs.push([...e.children].filter(x => !x.matches('.callout-title')).map(x => x.outerHTML).join('')); else if (e.matches('.callout-steps')) steps = [...e.querySelectorAll('ol.steps > li')]; }
      if (!steps.length) return; add('<h4>איך פותרים</h4>' + (idt ? '<p><b>מתי משתמשים בזה?</b></p>' + idt : '')); defs.forEach(add);
      steps.forEach((li, i) => { const t = li.querySelector('.tline'), rest = []; if (!t) { add((i + 1) + '. ' + li.innerHTML); return; }      // כל שלב נחתך לחלקים קטנים, כדי שייכנסו לעמוד
        [...li.children].forEach(c => { if (c === t || c.matches('button')) return; if (c.matches('.step-more, .step-learn')) rest.push(...c.children); else rest.push(c); });
        let head = '<div>' + (i + 1) + '. ' + t.innerHTML + '</div>'; rest.forEach(c => { if (c.matches('.sl-h')) { head += '<p><b>' + c.innerHTML + '</b></p>'; return; } add(head + c.outerHTML); head = ''; }); if (head) add(head); }); document.body.appendChild(d); }); });
    const L = await p.evaluate(W => { document.head.insertAdjacentHTML('beforeend', `<style>#xr{position:absolute;top:0;left:0;width:${W}px;background:#fff;direction:rtl;z-index:99999} body > :not(#xr){visibility:hidden!important} #xr .ls{margin:0!important;border:0!important;padding:0!important;background:#fff!important} #xr .ls-p{margin:0!important} #xr .us-p{margin:0!important;padding-bottom:6px} #xr .us-top{padding-bottom:12px} #xr .us-k{display:none} #xr .xans{padding:2px 0 4px;color:#1F2A47;font-size:17px;line-height:1.8} #xr .us-h{border-top:1px solid #CBD5E1} #xr .ls-a{display:none!important} #xr .ls-alt > summary::after{display:none!important}</style>`);
      document.body.insertAdjacentHTML('beforeend', '<div id="xr"></div>'); return [...document.querySelectorAll('.ls')].map(e => [e.id.replace(/^ls-/, ''), e.querySelectorAll(':scope > .ls-p, :scope > .us-p').length]); }, W);
    const only = process.argv[2] && new RegExp(process.argv[2]);      // אפשר לצייר רק חלק: node tools/lesson_images.js '^sum-'
    let q = {}; if (only) { try { q = JSON.parse(fs.readFileSync(path.join(out, 'index.json'), 'utf8')).q; } catch (e) {} }
    for (const [key, n] of L) { if (only && !only.test(key)) continue; q[key] = [];
      for (let i = 0; i < n; i++) {
        await p.evaluate(([key, i]) => { const s = document.getElementById(key.startsWith('sum-') ? key : 'ls-' + key), c = s.cloneNode(false); c.removeAttribute('id'); c.appendChild(s.querySelectorAll(':scope > .ls-p, :scope > .us-p')[i].cloneNode(true)); c.querySelectorAll('details').forEach(d => { d.open = true; }); const x = document.getElementById('xr'); x.replaceChildren(c); window.scrollTo(0, 0); }, [key, i]);
        const el = await p.$('#xr'), bb = await el.boundingBox(); await el.screenshot({ path: path.join(out, `${key}-${i + 1}.jpg`), type: 'jpeg', quality: 82 }); q[key].push([Math.round(bb.width * 2), Math.round(bb.height * 2)]);
      } }
    // התשובה הסופית של כל שאלה, לעמוד התשובות שבסוף הקובץ היומי
    const A = await p.evaluate(() => [...document.querySelectorAll('.box.sample')].filter(b => !/^rv-/.test(b.id) && document.querySelector('#' + b.id.replace(/-sample$/, '') + '-sol .sol-ans')).map(b => b.id.replace(/-sample$/, '')));
    for (const x of A) { const key = 'ans-' + x; if (only && !only.test(key)) continue;
      await p.evaluate(x => { const c = document.querySelector('#' + x + '-sol .sol-ans').cloneNode(true); c.querySelectorAll('.sol-ans-lbl').forEach(e => e.remove()); c.className = 'xans'; document.getElementById('xr').replaceChildren(c); window.scrollTo(0, 0); }, x);
      const el = await p.$('#xr'), bb = await el.boundingBox(); await el.screenshot({ path: path.join(out, `${key}-1.jpg`), type: 'jpeg', quality: 80 }); q[key] = [[Math.round(bb.width * 2), Math.round(bb.height * 2)]]; }
    fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify({ v, q })); console.log(site, L.length); await p.close();
  }
  await b.close(); srv.close();
})();
