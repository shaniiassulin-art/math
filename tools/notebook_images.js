// דפי המחברת (tools/notebook.py) כתמונות: node tools/notebook_images.js [regex]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), cp = require('child_process'), crypto = require('crypto');
const ROOT = path.resolve(__dirname, '..'), W = 480, L = 34;
const f = n => 'data:font/woff2;base64,' + fs.readFileSync(path.join(__dirname, 'fonts', n)).toString('base64');
const CSS = `/*6*/@font-face{font-family:Heb;src:url(${f('gveret-levin-hebrew-400-normal.woff2')})}
@font-face{font-family:Num;src:url(${f('patrick-hand-latin-400-normal.woff2')})}
*{box-sizing:border-box} body{margin:0;background:#fff}
#pg{width:${W}px;padding:${L}px 52px ${L}px 20px;direction:rtl;position:relative;background:#FDFCF7;overflow:hidden}
#pg::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(transparent 0 ${L - 1}px,#BCD3E8 ${L - 1}px ${L}px)}
#pg::after{content:"";position:absolute;top:0;bottom:0;right:38px;width:1.5px;background:#E8A0A0}
#ink{position:relative;z-index:1;color:#3E4147;font:25px/${L}px Heb,Num;filter:url(#pencil)}
#ink p{margin:0} #ink .sec b{font-weight:400;display:inline-block;margin-inline-end:4px;text-decoration:underline;text-underline-offset:4px}
#ink .sec{margin-top:0}
.m,.div{direction:ltr;text-align:left;unicode-bidi:isolate}
math{font-size:23px;direction:ltr;math-style:normal} mi{font-family:Num;text-transform:none;font-style:normal;font-size:1.03em} mn{font-family:Num;font-size:1.03em}
mi.up,mtext{font-family:Num;font-size:1em} mo{font-family:Num,"Latin Modern Math"} mover>mo:last-child{font-family:"Latin Modern Math"} mo.big{font-family:"Latin Modern Math"}
.an{width:fit-content;max-width:100%;padding:4px 14px;margin-inline-start:auto;border:2px solid #3E4147;border-radius:5px 9px 6px 10px} .an p{line-height:1.5!important}
.nw{white-space:nowrap} .gr{padding:${L}px 0 0;direction:ltr;text-align:center} .gr .dia{margin:0!important;border:0!important;background:none!important;box-shadow:none!important;padding:0!important} .gr img{max-width:340px;height:auto;filter:grayscale(1) contrast(1.1);mix-blend-mode:multiply} .gr svg{max-width:360px;height:auto;filter:grayscale(1)} .gr .dia-src,.gr .dia-cap,.gr .dia-leg,.gr [class*=leg]{display:none!important}
.div{width:fit-content;position:relative;padding-inline-start:30px} .dr{display:grid;position:relative;height:${L}px;align-items:baseline;width:fit-content} .dr span{white-space:nowrap} .dg{text-align:center} .dt{text-align:left}
.dv{display:flex;align-items:stretch} .dv .dr{border-top:2px solid #3E4147;margin-top:-1px;padding-right:8px} .dv .by{height:${L - 4}px;border-left:2px solid #3E4147;border-bottom:2px solid #3E4147;padding:0 8px 0 10px;margin-top:1px}
.dr.rem{top:4px} .dr .mn{position:absolute;left:-26px;top:2px;font-style:normal} .dr u{grid-row:1;align-self:end;height:2px;background:#3E4147;margin-bottom:-1px;margin-left:-2px}
`;
// השאלה בעיפרון על השורות של הקובץ היומי: אותו מרווח שורות (26 נקודות) ואותו קו מקווקו, כדי שההמשך יהיה רציף
const QW = 680, QL = 26 / 515 * QW, QCSS = `#pg.q{width:${QW}px;padding:0 6px;background:#fff} #pg.q::before{background:url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='7.92' height='${QL}'><rect y='${QL * 24 / 26 - .4}' width='3.96' height='.8' fill='#9e9e9e'/></svg>`)}")} #pg.q::after{display:none}
#pg.q #ink{font-size:24px;line-height:${QL}px;padding-bottom:0} .qm{display:flex;justify-content:space-between;align-items:center;direction:rtl} .qm b{font-weight:400}
.tx{width:${QW}px;padding:2px 0 4px;background:#fff;direction:rtl;font:600 13px/1.6 Assistant;color:#1F2A47} .tx.gd{font-weight:400;font-size:11px;color:#2B4C8C} .tx.hd{font-size:14px;font-weight:700;color:#34445E;line-height:1.7} .tx.nt{font-weight:400;font-size:13.5px;color:#46536A} .tx math{font-size:1.12em} .tx :is(mi,mn,mo,mtext){font-family:"Latin Modern Math";font-size:1em} .tx mi{text-transform:math-auto;font-style:normal}`;
(async () => {
  cp.execFileSync('python3', [path.join(__dirname, 'notebook.py')], { stdio: 'inherit' });
  const P = JSON.parse(fs.readFileSync(path.join(__dirname, 'notebook', 'pages.json'), 'utf8')), only = process.argv[2] && new RegExp(process.argv[2]);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: 900 }, deviceScaleFactor: 2 });
  // השרטוטים של האתר: אותם כללי עיצוב
  const DIA = (fs.readFileSync(path.join(ROOT, 'calculus-1', 'index.html'), 'utf8').match(/<style>[\s\S]*?<\/style>/g) || []).join('').match(/[^{}<>;]*\.dia[^{}<>]*\{[^{}]*\}/g) || [];
  await p.route('http://nb/**', r => { const f = path.join(ROOT, decodeURIComponent(new URL(r.request().url()).pathname)); return f.startsWith(ROOT) && fs.existsSync(f) && fs.statSync(f).isFile() ? r.fulfill({ path: f }) : r.fulfill({ contentType: 'text/html', body: '<!doctype html><title>nb</title>' }); });
  await p.goto('http://nb/calculus-1/');
  await p.setContent(`<style>${DIA.join('\n')}</style><style>${CSS}</style><svg width="0" height="0" style="position:absolute"><filter id="pencil" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.2 2.05" result="gm"/><feComposite in="d" in2="gm" operator="in"/></filter></svg><div id="pg"><div id="ink"></div></div>`);
  for (const site of Object.keys(P)) {
    const out = path.join(ROOT, site, 'nb-img'); fs.mkdirSync(out, { recursive: true }); let ix = { q: {} }; try { ix = JSON.parse(fs.readFileSync(path.join(out, 'index.json'), 'utf8')); } catch (e) {}
    const q = {}; let made = 0; await p.evaluate(s => { let b = document.querySelector('base') || document.head.appendChild(document.createElement('base')); b.href = 'http://nb/' + s + '/'; }, site);
    for (const k of Object.keys(P[site])) { const hash = crypto.createHash('md5').update(CSS + P[site][k] + (/columnlines="[^"]*solid/.test(P[site][k]) ? 'bar' : '')).digest('hex').slice(0, 8), file = path.join(out, k + '.webp');
      if ((ix.q[k] && ix.q[k][2] === hash && fs.existsSync(file)) || (only && !only.test(site + '/' + k))) { if (ix.q[k]) q[k] = ix.q[k]; continue; }
      const wide = await p.evaluate(async ([h, L]) => { const ink = document.getElementById('ink'); ink.innerHTML = h; await Promise.all([...ink.querySelectorAll('img')].map(i => i.decode().catch(() => 0)));
        // הקו במטריצה מורחבת: הדפדפן לא מצייר columnlines
        ink.querySelectorAll('mtable[columnlines]').forEach(t => { const c = t.getAttribute('columnlines').split(' '); [...t.children].forEach(r => c.forEach((v, i) => { if (v === 'solid' && r.children[i + 1]) { r.children[i].style.paddingRight = '.5em'; r.children[i + 1].style.borderLeft = '1.6px solid #3E4147'; r.children[i + 1].style.paddingLeft = '.5em'; } })); });
        // הפעולות הגדולות נשארות בגופן מתמטי, והפונקציות בכתב רגיל
        ink.querySelectorAll('mo').forEach(o => { const t = o.textContent.trim(); if (/^[∫∑∏(){}[\]|∣∥]$/.test(t) && o.getAttribute('stretchy') !== 'false') o.classList.add('big'); });
        ink.querySelectorAll('mi').forEach(o => { if (o.textContent.trim().length > 1) o.classList.add('up'); });
        ink.querySelectorAll('mi.up').forEach(o => { if (!/^(sin|cos|tan|cot|ln|log|arc\w+|dim|det|rank|Span|span)$/.test(o.textContent.trim())) return; let e = /^(msub|msup|msubsup)$/.test(o.parentElement.localName) && !o.previousElementSibling ? o.parentElement : o, n = e.nextElementSibling; const pv = e.previousElementSibling; if (pv && pv.localName !== 'mo') e.style.marginLeft = '.18em'; while (n && /^[\u2061\s]*$/.test(n.textContent) && n.localName !== 'mfrac') n = n.nextElementSibling; if (n && n.localName !== 'mo' && !/^[(|]/.test(n.textContent)) e.style.marginRight = '.18em'; });
        // קווי הדטרמיננטה בגובה המטריצה, וקווי ערך מוחלט צמודים לתוכן
        ink.querySelectorAll('mtable').forEach(t => [['previousElementSibling', 'prefix'], ['nextElementSibling', 'postfix']].forEach(([w, f]) => { const o = t[w]; if (o && o.localName === 'mo' && /^[|∣]$/.test(o.textContent.trim())) { o.textContent = '|'; o.setAttribute('stretchy', 'true'); o.setAttribute('symmetric', 'true'); o.setAttribute('fence', 'true'); o.setAttribute('form', f); } }));
        ink.querySelectorAll('mo').forEach(o => { if (/^[|∣]$/.test(o.textContent.trim()) && !/mtable/.test([o.previousElementSibling, o.nextElementSibling].map(z => z ? z.localName : '').join())) { o.setAttribute('lspace', '.06em'); o.setAttribute('rspace', '.06em'); } });
        // מינוס של מספר שלילי ואינסוף נצמדים למה שלידם
        ink.querySelectorAll('mo').forEach(o => { const t = o.textContent.trim(), pr = o.previousElementSibling, un = !pr || (pr.localName === 'mo' && !/^[)\]|}!′∞]$/.test(pr.textContent.trim())) || pr.localName === 'mspace';
          if (t === '∞' || (/^[-−+±]$/.test(t) && un)) { o.setAttribute('lspace', '0'); o.setAttribute('rspace', '0'); o.setAttribute('form', 'prefix'); } });
        // כל עמודה בחילוק הארוך ברוחב אחיד בכל השורות
        ink.querySelectorAll('.div').forEach(d => { const R = [...d.querySelectorAll('.dr')], n = R[0].children.length, w = []; R.forEach(r => [...r.querySelectorAll('.dg,.dt')].forEach((c, i) => { const m = c.querySelector('math'); w[i] = Math.max(w[i] || 0, m ? m.getBoundingClientRect().width : 0); }));
          const g = w.map(x => (x ? Math.ceil(x) + 4 : 0) + 'px').join(' '); R.forEach(r => { r.style.gridTemplateColumns = g; r.querySelectorAll('.dg,.dt').forEach((c, i) => { c.style.gridArea = '1/' + (i + 1); }); }); });
        ink.querySelectorAll('.div').forEach(d => { const k = ink.getBoundingClientRect().width / d.getBoundingClientRect().width; if (k < 1) d.style.zoom = Math.floor(k * 100) / 100; });
        // נוסחה רחבה: יורדים שורה לפני סימן שוויון, כמו שעושים בדף. רק אם אין איפה - מקטינים
        const REL = /^(=|≤|≥|<|>|≠|≈|→|⇒|⟹|⇔|⟺|⟸|∈)$/, max = () => ink.getBoundingClientRect().width;
        const brk = e => { const m = e.querySelector('math'); if (!m || m.getBoundingClientRect().width <= max()) return;
          let row = m; while (row.children.length === 1 && /^(mrow|mstyle|semantics)$/.test(row.children[0].localName)) row = row.children[0]; if (row.localName === 'semantics') row = row.children[0].localName === 'mrow' ? row.children[0] : row;
          let ks = [...row.children]; if (ks.length === 2 && ks[0].localName === 'mrow') ks = ks.flatMap(x => x.localName === 'mrow' ? [...x.children] : [x]);
          // כמה נוסחאות באותה שורה: כל אחת עוברת שלמה לשורה משלה
          const seg = [0], end = []; let dep = 0; ks.forEach((x, i) => { const t = x.textContent.trim(); if (x.localName === 'mo' && /^[(\[{]$/.test(t)) dep++; if (x.localName === 'mo' && /^[)\]}]$/.test(t)) dep--;
            if (dep === 0 && /^,$/.test(t) && ks[i + 1] && /^(mspace|mtext)$/.test(ks[i + 1].localName) && ks.slice(i + 1).some(y => y.localName === 'mo' && REL.test(y.textContent.trim())) && ks.slice(seg[seg.length - 1], i).some(y => y.localName === 'mo' && REL.test(y.textContent.trim()))) { let j = i + 1; while (ks[j] && /^(mspace|mtext)$/.test(ks[j].localName)) j++; const nx = ks.slice(j).findIndex(y => y.textContent.trim() === ','), sg = ks.slice(j, nx < 0 ? undefined : j + nx); if (sg.some(y => y.localName === 'mo' && REL.test(y.textContent.trim()))) { end.push(i); seg.push(j); } } });
          if (seg.length > 1) { end.push(ks.length); const parts = seg.map((a, n) => { const d = e.cloneNode(false), mm = m.cloneNode(false), r = document.createElementNS('http://www.w3.org/1998/Math/MathML', 'mrow'); ks.slice(a, end[n]).forEach(x => r.appendChild(x.cloneNode(true))); mm.appendChild(r); d.appendChild(mm); return d; }); e.replaceWith(...parts); parts.forEach(brk); return; }
          const rc = ks.map(x => x.getBoundingClientRect()), cut = [0]; let at = 0;
          for (let i = 1; i < ks.length; i++) { if (rc[ks.length - 1].right - rc[at].left <= max()) break; let best = 0; for (let j = at + 1; j < ks.length; j++) if (ks[j].localName === 'mo' && REL.test(ks[j].textContent.trim()) && rc[j - 1].right - rc[at].left <= max()) best = j; if (!best || best === at) break; cut.push(best); at = best; }
          if (cut.length > 1) { const parts = cut.map((a, n) => { const d = e.cloneNode(false), mm = m.cloneNode(false), r = document.createElementNS('http://www.w3.org/1998/Math/MathML', 'mrow'); ks.slice(a, cut[n + 1]).forEach(x => r.appendChild(x.cloneNode(true))); mm.appendChild(r); d.appendChild(mm); return d; }); e.replaceWith(...parts); } }; ink.querySelectorAll('.m').forEach(brk);
        ink.querySelectorAll('math').forEach(m => { const w = m.getBoundingClientRect().width, r = m.closest('.an') ? max() - 32 : max(); if (w > r && !m.closest('.div')) m.style.fontSize = Math.max(11, Math.floor(23 * r / w * 0.985 * 10) / 10) + 'px'; });
        // כל שורה תופסת מספר שלם של שורות בדף
        const bad = []; [...ink.children].forEach(e => { e.style.minHeight = ''; e.style.paddingBlock = ''; const H = e.getBoundingClientRect().height, n = Math.max(1, Math.ceil((H - 4) / L)), pad = n * L - H; if (Math.abs(pad) > .1) { if (pad > 0) { e.style.marginTop = pad / 2 + 'px'; e.style.marginBottom = pad / 2 + 'px'; } else { e.style.marginTop = pad + 'px'; } }
          const c = e.querySelector('math'); [...e.querySelectorAll('math')].filter(m => !m.closest('.gr')).forEach(m => { const r = m.getBoundingClientRect(), i = ink.getBoundingClientRect(); if (r.right > i.right + 2 || r.left < i.left - 2) bad.push(Math.round(Math.max(r.right - i.right, i.left - r.left)) + ':' + m.textContent.slice(0, 30)); }); });
        return bad; }, [P[site][k], L]);
      if (wide.length) console.log('רחב', site, k, wide.join(' | '));
      const el = await p.$('#pg'), bb = await el.boundingBox(), png = path.join('/tmp', 'nb.png'); await el.screenshot({ path: png }); cp.execFileSync('convert', [png, '-quality', '62', file]); q[k] = [Math.round(bb.width * 2), Math.round(bb.height * 2), hash]; made++; }
    fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify({ q })); console.log(site, Object.keys(q).length, 'חדשים', made);
  }
  // השאלות בעיפרון
  const ASK = JSON.parse(fs.readFileSync(path.join(__dirname, 'notebook', 'ask.json'), 'utf8'));
  await p.evaluate(c => { const s = document.createElement('style'); s.textContent = c; document.head.appendChild(s); document.getElementById('pg').className = 'q'; }, QCSS); await p.setViewportSize({ width: QW, height: 900 });
  for (const site of Object.keys(ASK)) {
    const out = path.join(ROOT, site, 'nb-img', 'q'); fs.mkdirSync(out, { recursive: true }); let ix = { q: {} }; try { ix = JSON.parse(fs.readFileSync(path.join(out, 'index.json'), 'utf8')); } catch (e) {}
    const q = {}; let made = 0;
    for (const k of Object.keys(ASK[site])) { const hash = crypto.createHash('md5').update(CSS + QCSS + JSON.stringify(ASK[site][k])).digest('hex').slice(0, 8);
      if ((ix.q[k] && ix.q[k][0] === hash) || (only && !only.test('q/' + site + '/' + k))) { if (ix.q[k]) q[k] = ix.q[k]; continue; }
      const R = [];
      for (const cand of ASK[site][k]) { let rows = 0, glue = 0;
        for (const h of cand) { glue = h[0] === '+' ? 1 : 0; rows = await p.evaluate(([h, L]) => { const ink = document.getElementById('ink'); ink.innerHTML = h; const W = ink.getBoundingClientRect().width;
            ink.querySelectorAll('mo').forEach(o => { const t = o.textContent.trim(); if (/^[∫∑∏(){}[\]|∣∥]$/.test(t) && o.getAttribute('stretchy') !== 'false') o.classList.add('big'); }); ink.querySelectorAll('mi').forEach(o => { if (o.textContent.trim().length > 1) o.classList.add('up'); });
        ink.querySelectorAll('mi.up').forEach(o => { if (!/^(sin|cos|tan|cot|ln|log|arc\w+|dim|det|rank|Span|span)$/.test(o.textContent.trim())) return; let e = /^(msub|msup|msubsup)$/.test(o.parentElement.localName) && !o.previousElementSibling ? o.parentElement : o, n = e.nextElementSibling; while (n && /^[\u2061\s]*$/.test(n.textContent) && n.localName !== 'mfrac') n = n.nextElementSibling; if (n && n.localName !== 'mo' && !/^[(|]/.test(n.textContent)) e.style.marginRight = '.18em'; });
            ink.querySelectorAll('math').forEach(m => { const w = m.getBoundingClientRect().width, r = m.closest('.qm') ? W - 40 : W; if (w > r) m.style.fontSize = Math.floor(23 * r / w * 9.8) / 10 + 'px'; });
            const e = ink.firstChild, H = e.getBoundingClientRect().height, n = Math.max(1, Math.ceil((H - 5) / L)), pad = n * L - H; ink.style.height = n * L + 'px'; e.style.marginTop = Math.max(0, pad / 2 - (n > 1 ? 0 : 2)) + 'px'; return n; }, [h.replace(/^\+/, ''), QL]);
          if (rows <= 4) break; }
        if (rows > 6) continue;
        const f = `${k}-${R.length + 1}`, png = '/tmp/nbq.png'; await (await p.$('#pg')).screenshot({ path: png }); cp.execFileSync('convert', [png, '-resize', `${QW * 2}x${Math.round(rows * QL * 2)}!`, '-modulate', '100,0', '-type', 'TrueColor', '-quality', '62', path.join(out, f + '.jpg')]); R.push([QW * 2, Math.round(rows * QL * 2), rows, glue]); }
      q[k] = [hash, ...R]; made++; }
    fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify({ q })); console.log(site, 'שאלות', Object.keys(q).length, 'חדשות', made);
  }
  // שורות טקסט של הקובץ היומי שיש בהן שבר, חזקה או שורש
  const TX = JSON.parse(fs.readFileSync(path.join(__dirname, 'notebook', 'txt.json'), 'utf8')), tout = path.join(ROOT, 'fs-img', 'txt'), TI = {}; fs.mkdirSync(tout, { recursive: true });
  const ff = n => fs.readFileSync(path.join(__dirname, 'fonts', n)).toString('base64');
  await p.evaluate(c => { const s = document.createElement('style'); s.textContent = c; document.head.appendChild(s); document.body.insertAdjacentHTML('beforeend', '<div id="tx" class="tx"></div>'); }, [[400, 400], [600, 700]].map(([w, f]) => ['hebrew', 'latin'].map(s => `@font-face{font-family:Assistant;font-weight:${w};src:url(data:font/woff2;base64,${ff(`assistant-${s}-${f}-normal.woff2`)});unicode-range:${s === 'hebrew' ? 'U+0590-05FF' : 'U+0000-00FF,U+2000-206F,U+2212'}}`).join('')).join('')); await p.evaluate(() => document.fonts.ready);
  for (const [key, val] of Object.entries(TX)) { const [h, cls] = Array.isArray(val) ? val : [val, /^(כאן|שוב)/.test(key) ? 'nt' : '']; const id = crypto.createHash('md5').update(key + h + cls).digest('hex').slice(0, 10), file = path.join(tout, id + '.jpg');
    await p.evaluate(async ([h, cls]) => { const e = document.getElementById('tx'); e.className = 'tx ' + cls; e.innerHTML = h; await document.fonts.ready; }, [h, cls]);
    const el = await p.$('#tx'), bb = await el.boundingBox(); if (!fs.existsSync(file)) { await el.screenshot({ path: '/tmp/tx.png' }); cp.execFileSync('convert', ['/tmp/tx.png', '-quality', '80', file]); } TI[key] = [id, Math.round(bb.width * 2), Math.round(bb.height * 2)]; }
  fs.writeFileSync(path.join(tout, 'index.json'), JSON.stringify(TI)); console.log('טקסט', Object.keys(TI).length);
  await b.close();
})();
