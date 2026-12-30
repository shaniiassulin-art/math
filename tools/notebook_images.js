// דפי המחברת (tools/notebook.py) כתמונות: node tools/notebook_images.js [regex]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), cp = require('child_process');
const ROOT = path.resolve(__dirname, '..'), W = 480, L = 34;
const f = n => 'data:font/woff2;base64,' + fs.readFileSync(path.join(__dirname, 'fonts', n)).toString('base64');
const CSS = `@font-face{font-family:Heb;src:url(${f('gveret-levin-hebrew-400-normal.woff2')})}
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
mi.up,mtext{font-family:Num;font-size:1em} mo{font-family:Num,"Latin Modern Math"} mo.big{font-family:"Latin Modern Math"}
.an{width:fit-content;max-width:100%;padding:4px 14px;margin-inline-start:auto;border:2px solid #3E4147;border-radius:5px 9px 6px 10px} .an p{line-height:1.5!important}
.nw{white-space:nowrap}
.div{width:fit-content;position:relative;padding-inline-start:30px} .dr{display:grid;position:relative;height:${L}px;align-items:baseline;width:fit-content} .dr span{white-space:nowrap} .dg{text-align:center} .dt{text-align:left}
.dv{display:flex;align-items:stretch} .dv .dr{border-top:2px solid #3E4147;margin-top:-1px;padding-right:8px} .dv .by{height:${L - 4}px;border-left:2px solid #3E4147;border-bottom:2px solid #3E4147;padding:0 8px 0 10px;margin-top:1px}
.dr.rem{top:4px} .dr .mn{position:absolute;left:-26px;top:2px;font-style:normal} .dr u{grid-row:1;align-self:end;height:2px;background:#3E4147;margin-bottom:-1px;margin-left:-2px}
`;
module.exports = { CSS, W, L };
(async () => {
  cp.execFileSync('python3', [path.join(__dirname, 'notebook.py')], { stdio: 'inherit' });
  const P = JSON.parse(fs.readFileSync(path.join(__dirname, 'notebook', 'pages.json'), 'utf8')), only = process.argv[2] && new RegExp(process.argv[2]);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: 900 }, deviceScaleFactor: 2 });
  await p.setContent(`<style>${CSS}</style><svg width="0" height="0" style="position:absolute"><filter id="pencil" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.2 2.05" result="gm"/><feComposite in="d" in2="gm" operator="in"/></filter></svg><div id="pg"><div id="ink"></div></div>`);
  for (const site of Object.keys(P)) {
    const out = path.join(ROOT, site, 'nb-img'); fs.mkdirSync(out, { recursive: true }); let ix = { q: {} }; try { ix = JSON.parse(fs.readFileSync(path.join(out, 'index.json'), 'utf8')); } catch (e) {}
    const q = {};
    for (const k of Object.keys(P[site])) { if (only && !only.test(site + '/' + k)) { if (ix.q[k]) q[k] = ix.q[k]; continue; }
      const wide = await p.evaluate(([h, L]) => { const ink = document.getElementById('ink'); ink.innerHTML = h;
        // הפעולות הגדולות נשארות בגופן מתמטי, והפונקציות בכתב רגיל
        ink.querySelectorAll('mo').forEach(o => { const t = o.textContent.trim(); if (/^[∫∑∏(){}[\]|]$/.test(t) && (o.getAttribute('stretchy') === 'true' || /[∫∑∏]/.test(t))) o.classList.add('big'); });
        ink.querySelectorAll('mi').forEach(o => { if (o.textContent.trim().length > 1) o.classList.add('up'); });
        // כל עמודה בחילוק הארוך ברוחב אחיד בכל השורות
        ink.querySelectorAll('.div').forEach(d => { const R = [...d.querySelectorAll('.dr')], n = R[0].children.length, w = []; R.forEach(r => [...r.querySelectorAll('.dg,.dt')].forEach((c, i) => { const m = c.querySelector('math'); w[i] = Math.max(w[i] || 0, m ? m.getBoundingClientRect().width : 0); }));
          const g = w.map(x => (x ? Math.ceil(x) + 4 : 0) + 'px').join(' '); R.forEach(r => { r.style.gridTemplateColumns = g; r.querySelectorAll('.dg,.dt').forEach((c, i) => { c.style.gridArea = '1/' + (i + 1); }); }); });
        ink.querySelectorAll('.div').forEach(d => { const k = ink.getBoundingClientRect().width / d.getBoundingClientRect().width; if (k < 1) d.style.zoom = Math.floor(k * 100) / 100; });
        // כל שורה תופסת מספר שלם של שורות בדף
        const bad = []; [...ink.children].forEach(e => { e.style.minHeight = ''; e.style.paddingBlock = ''; const H = e.getBoundingClientRect().height, n = Math.max(1, Math.ceil((H - 4) / L)), pad = n * L - H; if (Math.abs(pad) > .1) { if (pad > 0) { e.style.marginTop = pad / 2 + 'px'; e.style.marginBottom = pad / 2 + 'px'; } else { e.style.marginTop = pad + 'px'; } }
          const c = e.querySelector('math'); [...e.querySelectorAll('math')].forEach(m => { const r = m.getBoundingClientRect(), i = ink.getBoundingClientRect(); if (r.right > i.right + 2 || r.left < i.left - 2) bad.push(Math.round(Math.max(r.right - i.right, i.left - r.left)) + ':' + m.textContent.slice(0, 30)); }); });
        return bad; }, [P[site][k], L]);
      if (wide.length) console.log('רחב', site, k, wide.join(' | '));
      const el = await p.$('#pg'), bb = await el.boundingBox(), png = path.join('/tmp', 'nb.png'); await el.screenshot({ path: png }); cp.execFileSync('convert', [png, '-quality', '80', path.join(out, k + '.webp')]); q[k] = [Math.round(bb.width * 2), Math.round(bb.height * 2)]; }
    fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify({ v: Date.now().toString(36), q })); console.log(site, Object.keys(q).length);
  }
  await b.close();
})();
