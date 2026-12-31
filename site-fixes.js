(function(){
  // כפתור תוכן העניינים: מתחבא בגלילה למטה כדי לא להסתיר תוכן, וחוזר בגלילה למעלה
  var ly = window.scrollY, tk = 0;
  window.addEventListener('scroll', function(){ if(tk) return; tk = requestAnimationFrame(function(){ tk = 0; var y = window.scrollY;
    if(Math.abs(y - ly) > 8){ document.body.classList.toggle('fab-away', y > ly && y > 200); ly = y; } }); }, {passive: true});
  // רווח לפני sin / cos / ln ... בנוסחאות
  function sp(){ var F = /^(sin|cos|tan|cot|tg|ctg|ln|log|arcsin|arccos|arctan|arctg|sinh|cosh|exp|lim|max|min|det|rank|dim|span|Span|Re|Im)$/;
    [].forEach.call(document.getElementsByTagName('mi'), function(m){ var t = m.textContent; if(t.length > 1 && F.test(t) && m.previousElementSibling) m.classList.add('fn-sp'); }); }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', sp); else sp();
})();
// לחיצה כפולה על שורה בהסבר או בפתרון מסמנת אותה (כמו מרקר); עוד לחיצה כפולה מבטלת.
// נשמר יחד עם הסימונים של לוח הלמידה (studyPlan_v2, מפתחות mk:...), ולכן מסתנכרן בין המכשירים
(function(){
  var KEY = 'studyPlan_v2', SITE = (location.pathname.match(/(calculus-1|algebra-solutions|algebra-theory)/) || [])[1]; if(!SITE) return;
  var ROW = '.formula, .kv-v, .kv-k, .fl-step, .sol-bul, .sol-title, .sol-sub, .sol-ans, .ls-st, .ls-sub, .ls-h, .ls-bh, .qg-r, .tip-h, .box-title, .callout-title, .tline, .sol-line, p, li, td, h3.q';
  // שורות שנוספו אחר כך: רשימה נפרדת, כדי שהמספרים של הסימונים השמורים לא יזוזו
  var ROW2 = '.fs-use-f, .fs-use-n, .fs-use-w, .fs-use-h, .us-f, .rv-opt, .sx-r, .fl-arr, .us-h, .us-t, .us-k, .us-s, dd, dt', ANY = ROW + ', ' + ROW2;
  // כל שאר הטקסט: כיתוב של גרף, הסברים ברקע אפור, כותרות ומסגרות. רשימה שלישית, מאותה סיבה
  var ROW3 = '.dia-cap, .tip-t, .pr-row, .src-tag, .key-idea, .sol-gh, figcaption, h1, h2, h3:not(.q), h4, .sc-why, .dia-legend, .summary-sheet-title, .mline, .fq-row, .fq-part, .slide-note, .tags, .unit-goal, .callout, .rv-fh, .hero-sub', LIST = {'': ROW, b: ROW2, c: ROW3};
  function load(){ try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch(e){ return {}; } }
  function row(t){
    if(!t || !t.closest || t.closest('a, button, input, select, textarea, summary, label, .plan-section, .plt, #aiOverlay, .xa-modal, .ink, nav')) return null;
    var e = t.closest(ANY); if(!e || !e.closest('.content') || e.contains(t.closest('.dia-cap, .pr-row, .mline, .sc-why')) && e.matches('li, td')) e = t.closest(ROW3) || e; if(!e || !e.closest('.content')) return null;
    var h = e.closest('.sol-title, .sol-sub, .sol-bul, .fl-step, .kv-v, .kv-k, .formula, .qg-r'); return h || e;
  }
  // נגיעה ליד הטקסט (ברקע האפור, ברווח בין השורות או בשוליים) מסמנת את השורה שבאותו גובה. באייפד קשה לפגוע פעמיים בדיוק במספר קטן
  var ALL = ANY + ', ' + ROW3;
  function near(t, x, y){
    if(!t || !t.closest || t.closest('a, button, input, select, textarea, summary, label, .plan-section, .plt, #aiOverlay, .xa-modal, .ink, nav')) return null;
    var e = row(t); if(e && !e.querySelector(ALL)) return e;
    var box = t.closest('.kv, .flow, .qg, .sol-line, .sol-ans, .callout, .ls-p, .sol-step, .ls, .sample-sol, .box, li, section.exercise'); if(!box) return e;
    var best = null, bd = 25, bx = 0; [].forEach.call(box.querySelectorAll(ALL), function(q){ if(q.closest('.ink, a, button, summary, label') || q.querySelector(ALL)) return; var c = q.getBoundingClientRect(); if(!c.height || !q.textContent.trim()) return;
      var d = y < c.top ? c.top - y : y > c.bottom ? y - c.bottom : 0, h = x < c.left ? c.left - x : x > c.right ? x - c.right : 0; if(d < bd || d === bd && h < bx){ bd = d; bx = h; best = q; } });
    return best ? row(best) || best : e;
  }
  // תווית וערך באותה שורה מסומנים יחד
  function pair(e){ var o = e.classList.contains('kv-v') ? e.previousElementSibling : e.classList.contains('kv-k') ? e.nextElementSibling : null; return o && o.matches(e.classList.contains('kv-v') ? '.kv-k' : '.kv-v') ? [e, o] : [e]; }
  // מזהה קבוע: האלמנט הקרוב שיש לו id, והמספר של השורה בתוכו
  function idOf(e){ var a = e.parentElement.closest('[id]'); if(!a) return ''; var g = e.matches(ROW) ? '' : e.matches(ROW2) ? 'b' : 'c'; return 'mk:' + SITE + ':' + a.id + ':' + g + [].indexOf.call(a.querySelectorAll(LIST[g]), e); }
  function lead(e){ var p = pair(e); return p.length > 1 && e.classList.contains('kv-v') ? p[1] : e; }
  // הסימון נשמר עם תחילת הטקסט של השורה: אם נוספו שורות להסבר, הסימון נשאר על אותה שורה ולא על אותו מספר
  function txt(e){ return e.textContent.replace(/[\s\u2060]+/g, '').slice(0, 28); }
  var KEYS = new Map(), OLD = null;      // KEYS: שורה מסומנת -> המפתח השמור שלה. OLD: הטקסטים של השורות לפני 29.12, לסימונים שנשמרו בלי טקסט
  function find(k, v, pre){
    var m = /^(.+):([bc]?)(\d+)$/.exec(k.slice(pre.length)), a = m && document.getElementById(m[1]); if(!a) return null;
    var R = a.querySelectorAll(LIST[m[2]]), n = +m[3], s = typeof v === 'string' ? v : !m[2] && OLD && OLD[m[1]] ? OLD[m[1]][n] : '', best = -1;
    if(!s || (R[n] && txt(R[n]) === s)) return R[n] || null;
    [].forEach.call(R, function(x, i){ if(txt(x) === s && (best < 0 || Math.abs(i - n) < Math.abs(best - n))) best = i; }); return best < 0 ? null : R[best];
  }
  function paint(){
    var L = load(), pre = 'mk:' + SITE + ':', ks = Object.keys(L).filter(function(k){ return k.indexOf(pre) === 0 && L[k]; });
    if(!OLD && ks.some(function(k){ return typeof L[k] !== 'string'; })){ OLD = {}; fetch('mk-old.json').then(function(r){ return r.ok ? r.json() : {}; }).then(function(o){ OLD = o; paint(); }, function(){}); }
    [].forEach.call(document.querySelectorAll('.mk-row'), function(x){ x.classList.remove('mk-row'); }); KEYS.clear();
    ks.forEach(function(k){ var e = find(k, L[k], pre); if(e){ KEYS.set(e, k); pair(e).forEach(function(x){ x.classList.add('mk-row'); }); } });
  }
  function toggle(e){
    if(!e) return false; e = lead(e); var id = KEYS.get(e) || idOf(e); if(!id) return false;
    var L = load(); if(KEYS.has(e)) delete L[id]; else { while(L[id]) id = id.replace(/\d+$/, function(n){ return +n + 1000; }); L[id] = txt(e) || 1; }
    try { localStorage.setItem(KEY, JSON.stringify(L)); } catch(x){ return false; }
    try { window.getSelection().removeAllRanges(); } catch(x){}
    var ev; try { ev = new StorageEvent('storage', {key: KEY}); } catch(x){ ev = new Event('storage'); } window.dispatchEvent(ev);
    paint(); window.dispatchEvent(new CustomEvent('am-mkrow', {detail: {els: pair(e), on: !!L[id]}})); return true;
  }
  var tch = 0, last = null;
  // לחיצות מהירות (שלוש, ארבע) הן סימון אחד. הדפדפן לא בוחר לבד רק חלק מהשורה
  var dbl = 0;
  document.addEventListener('mousedown', function(e){ if(e.button === 0 && e.detail > 1 && near(e.target, e.clientX, e.clientY)) e.preventDefault(); });
  document.addEventListener('dblclick', function(e){ var n = Date.now(); if(n - tch < 800 || n - dbl < 700) return; if(toggle(near(e.target, e.clientX, e.clientY))) dbl = n; });
  window.amPair = pair;
  document.addEventListener('touchend', function(e){
    var t = e.changedTouches && e.changedTouches[0]; if(!t || e.touches.length){ last = null; return; }
    var now = Date.now(), r = near(e.target, t.clientX, t.clientY); if(r) r = lead(r);
    if(last && r && r === last.r && now - last.t < 450 && Math.abs(t.clientX - last.x) < 36 && Math.abs(t.clientY - last.y) < 36){ last = null; tch = now; if(toggle(r) && e.cancelable) e.preventDefault(); return; }
    last = r ? {r: r, t: now, x: t.clientX, y: t.clientY} : null; if(r) tch = now;
  }, {passive: false});
  window.addEventListener('storage', function(e){ if(!e.key || e.key === KEY) paint(); });
  function go(){ setTimeout(paint, 0); } if(document.readyState === 'complete') go(); else window.addEventListener('load', go);
})();
