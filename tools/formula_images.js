// הנוסחאות של שלבי הפתרון (tools/fs_use.py) כתמונות, לקובץ היומי: fs-img/<C|A>/<מזהה>.jpg + index.json {v, q:{מזהה:[רוחב, גובה, מפתח ההסבר]}}
// שימוש, אחרי שינוי ב-CAT:  node tools/formula_images.js   (צריך שהאתרים כבר נבנו - העיצוב נלקח מהם)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http'), cp = require('child_process');
const ROOT = path.resolve(__dirname, '..'), W = 680;
const T = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.json': 'application/json', '.svg': 'image/svg+xml' };
const HEB = 'U+0590-05FF, U+200C-2010, U+20AA, U+25CC, U+FB1D-FB4F', LAT = 'U+0000-00FF, U+0131, U+2000-206F, U+2212, U+2215';
const FONT = [[400, 400], [600, 700], [700, 700]].map(([w, f]) => [['hebrew', HEB], ['latin', LAT]].map(([s, r]) => `@font-face{font-family:'Assistant';font-weight:${w};font-display:block;src:url(/tools/fonts/assistant-${s}-${f}-normal.woff2) format('woff2');unicode-range:${r};}`).join('')).join('');
(async () => {
  const cat = JSON.parse(cp.execFileSync('python3', ['-c', 'import sys,json;sys.path[:0]=["tools","tools/samples"];import fs_use as f,fs_why as w;print(json.dumps({k:{j:[f.F_inl(w.W[k][j][0])+chr(58),f.text_html(v[2]),v[3],f.F_inl(w.W[k][j][1])+chr(46)] for j,v in c.items()} for k,c in f.CAT.items()}))'], { cwd: ROOT, maxBuffer: 1e8 }));
  const srv = http.createServer((q, r) => { let p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
    if (!p.startsWith(ROOT) || !fs.existsSync(p)) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': T[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const b = await chromium.launch(), v = Date.now().toString(36);
  for (const [k, site] of [['C', 'calculus-1'], ['A', 'algebra-solutions']]) {
    const out = path.join(ROOT, 'fs-img', k); fs.mkdirSync(out, { recursive: true });
    const p = await b.newPage({ viewport: { width: W + 80, height: 900 }, deviceScaleFactor: 2 });
    await p.route(/fonts\.googleapis\.com/, r => r.fulfill({ contentType: 'text/css', body: FONT })); await p.route(/fonts\.gstatic\.com/, r => r.abort());
    await p.goto(`http://127.0.0.1:${srv.address().port}/${site}/`, { waitUntil: 'load' });
    await p.evaluate(W => { document.head.insertAdjacentHTML('beforeend', '<style>body > :not(#xr){visibility:hidden!important}</style>'); document.body.insertAdjacentHTML('beforeend', `<div id="xr" style="position:absolute;top:0;left:0;width:${W}px;background:#fff;z-index:99999;padding-bottom:3px"></div>`); }, W);
    const q = {};
    // j.jpg = למה + הנוסחה, j_h.jpg = איך מציבים (כשאין לשלב הסבר משלו)
    for (const [j, [why, html, ex, how]] of Object.entries(cat[k])) {
      const shot = async (inner, name) => {
        await p.evaluate(async inner => { const x = document.getElementById('xr'); x.innerHTML = `<div class="fs-use" style="margin:0"><div class="fs-use-i">${inner}</div></div>`; if (window.amBars) amBars(x); if (window.amMid) amMid(x); window.scrollTo(0, 0); await document.fonts.ready; }, inner);
        const el = await p.$('#xr'), bb = await el.boundingBox(); await el.screenshot({ path: path.join(out, name), type: 'jpeg', quality: 82 }); return [Math.round(bb.width * 2), Math.round(bb.height * 2)]; };
      const m = await shot(`<div class="fs-use-w">${why}</div><div class="fs-use-f">${html}</div>`, j + '.jpg'), h = await shot(`<div class="fs-use-w"><b>איך מציבים?</b> ${how}</div>`, j + '_h.jpg');
      q[j] = [...m, ex, ...h];
    }
    fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify({ v, q })); console.log(k, Object.keys(q).length); await p.close();
  }
  await b.close(); srv.close();
})();
