/* AllMath - התנהגות המסגרת החדשה (tools/layout.py בונה את ה-HTML). לא מחליף שום מנגנון קיים:
   שדה החיפוש, כפתורי הכלים, הלוח והחיפוש החכם ממשיכים לעבוד דרך המזהים והאירועים שלהם. */
(function(){
  'use strict';
  var body = document.body;
  if(!document.querySelector('.am-top')) return;
  var mt = document.getElementById('menuToggle');

  // ---------- 0. יחידה אחת על המסך ----------
  // כל התוכן נשאר בעמוד (החיפוש, מחולל המבחנים והלוח עובדים עליו כרגיל), אבל מוצגת רק היחידה שבה נמצאים.
  // בדפדפנים שתומכים (hidden=until-found) גם Ctrl+F מוצא בתוך יחידות סגורות ופותח אותן.
  try {
    var views = [].slice.call(document.querySelectorAll('.content > .exercise, .content > #intro'));
    var FOUND = 'onbeforematch' in document.documentElement, view = null;
    var setView = function(v){
      views.forEach(function(x){ if(x === v) x.removeAttribute('hidden'); else x.setAttribute('hidden', FOUND ? 'until-found' : ''); });
      view = v; body.classList.toggle('am-intro', v.id === 'intro');
      if(window.amPrep) window.amPrep();
      if(window.amSide) window.amSide(v.id);
      window.dispatchEvent(new Event('scroll'));
    };
    var viewOf = function(id){ var el = id && document.getElementById(id); return el ? views.filter(function(v){ return v.contains(el); })[0] || null : null; };
    // מציג את היחידה שמכילה את id. מחזיר true אם התחלפה יחידה
    window.amShow = function(id){ var v = viewOf(id); if(!v || v === view) return false; setView(v); window.scrollTo({top: 0, behavior: 'instant'}); return true; };
    var idOf = function(h){ try { h = decodeURIComponent(h.replace(/^#/, '')); } catch(e){} var m = /^hl:([^~]+)/.exec(h); if(!m) return h; return document.getElementById(m[1]) ? m[1] : (/^ex\d+-s\d+/.exec(m[1]) || [''])[0]; };
    window.amHash = function(){
      var h = location.hash, id = idOf(h); if(!window.amShow(id)) return;
      if(!/^#hl:/.test(h)){ var el = document.getElementById(id); if(el && el !== view) el.scrollIntoView({behavior: 'instant'}); }
    };
    // תוכן הקורס: בתוך יחידה מוצגים רק הנושאים שלה, ו"כל היחידות" מחזיר לרשימה
    (function(){
      var nav = document.getElementById('sidebar'), toc = document.getElementById('tocList'), box = document.getElementById('siteSearch'); if(!nav || !toc) return;
      var back = document.createElement('button'), cur = null, all = false; back.type = 'button'; back.className = 'toc-back'; back.textContent = 'כל היחידות'; toc.parentNode.insertBefore(back, toc);
      function paint(){
        var find = box && box.value.trim().length > 1, on = !!cur && !all && !find; nav.classList.toggle('in-unit', on);
        [].forEach.call(toc.querySelectorAll('.toc-group'), function(g){ g.classList.toggle('is-cur', g === cur); if(!find){ var d = g.querySelector('.toc-details'), o = on && g === cur; if(d && d.open !== o) d.open = o; } });
      }
      window.amSide = function(id){ var a = toc.querySelector('.top-link[href="#' + id + '"]'); cur = a ? a.closest('.toc-group') : null; all = false; paint(); if(cur) nav.scrollTop = 0; };
      back.addEventListener('click', function(){ all = true; paint(); nav.scrollTop = 0; var a = cur && cur.querySelector('.top-link'); if(a) a.focus({preventScroll: false}); });
      toc.addEventListener('click', function(e){ var s = e.target.closest('summary'); if(!s) return; var a = s.querySelector('.top-link'); if(!e.target.closest('a')){ e.preventDefault(); a.click(); return; } if(s.closest('.toc-group') === cur && all){ all = false; paint(); } });
      toc.addEventListener('toggle', function(){ paint(); }, true);
      if(box) box.addEventListener('input', function(){ setTimeout(paint, 0); });
    })();
    setView(viewOf(window.__amUnit) || views[0]);
    var bc = document.getElementById('amBootCss'); if(bc) bc.remove();
    views.forEach(function(v){ v.addEventListener('beforematch', function(){ if(v !== view) setView(v); }); });
    document.addEventListener('click', function(e){
      var a = e.target.closest && e.target.closest('a[href^="#"]'); if(!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
      window.amShow(idOf(a.getAttribute('href')));
    }, true);
    window.addEventListener('popstate', window.amHash);
    // קישור לסעיף אחר של אותה שאלה, או מרשימת השאלות שמתחת לקובץ: עוברים בדיוק לכרטיס של השאלה (גם אחרי שהעמוד מסתדר)
    document.addEventListener('click', function(e){
      var a = e.target.closest && e.target.closest('.fq a, .sample-sib a'); if(!a || e.ctrlKey || e.metaKey) return;
      var el = document.getElementById(a.getAttribute('href').slice(1)), stop = false; if(!el) return;
      setTimeout(function(){ ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function(ev){ window.addEventListener(ev, function(){ stop = true; }, {passive: true, once: true}); }); }, 0);
      [30, 350, 900].forEach(function(ms){ setTimeout(function(){ if(!stop) el.scrollIntoView({behavior: 'instant'}); }, ms); });
    });
    // כניסה בקישור ישיר לנושא: קופצים אליו אחרי שהעמוד מוכן (ברענון של אותו עמוד - נשארים במקום השמור)
    (function(){
      var id = idOf(location.hash), el = /^#ex\d+-/.test(location.hash) && document.getElementById(id); if(!el) return;
      var nav = (performance.getEntriesByType && performance.getEntriesByType('navigation')[0]) || {}; if(nav.type === 'reload') return;
      var stop = false; ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function(ev){ window.addEventListener(ev, function(){ stop = true; }, {passive: true, once: true}); });
      [0, 300, 900].forEach(function(ms){ setTimeout(function(){ if(!stop && view && view.contains(el) && !body.classList.contains('am-tool')) el.scrollIntoView({behavior: 'instant'}); }, ms); });
    })();
  } catch(e){ var bc2 = document.getElementById('amBootCss'); if(bc2) bc2.remove(); }

  // ---------- 0ב. המשך מהמקום שבו עצרת (בפתיחת הקורס ובדף הבית) ----------
  try {
    var LK = 'amLast_v1', slug = location.pathname.replace(/index\.html$/, '').split('/').filter(Boolean).pop() || '';
    var lastOf = function(){ try { return JSON.parse(localStorage.getItem(LK) || '{}') || {}; } catch(e){ return {}; } };
    var resume = document.getElementById('amResume');
    var resumePaint = function(){ var l = lastOf()[slug]; if(!resume || !l) return;
      resume.href = '#' + l.h; resume.innerHTML = ''; var k = document.createElement('span'), t = document.createElement('b');
      k.textContent = 'להמשיך מהמקום שבו עצרת'; t.textContent = 'יחידה ' + l.u + ' · ' + l.t; resume.appendChild(k); resume.appendChild(t); resume.hidden = false; };
    resumePaint();
    var lt0 = 0;
    window.addEventListener('scroll', function(){ clearTimeout(lt0); lt0 = setTimeout(function(){
      if(body.classList.contains('am-tool')) return;
      var a = document.querySelector('#tocList a.active'), h = a && a.getAttribute('href').slice(1); if(!h || !/^ex\d+/.test(h)) return;
      var h3 = document.getElementById(h), src = h3 && (h3.matches('h2,h3') ? h3 : h3.querySelector('h2.ex-title')); if(!src) return;
      var all = lastOf(), c = src.cloneNode(true); c.querySelectorAll('annotation').forEach(function(x){ x.remove(); });
      all[slug] = {h: h, u: a.dataset.ex, t: c.textContent.replace(/\s+/g, ' ').trim().slice(0, 90), ts: Date.now()};
      try { localStorage.setItem(LK, JSON.stringify(all)); } catch(e){} resumePaint(); }, 600); }, {passive: true});
  } catch(e){}

  // ---------- 0ג. בדיקה עצמית בסוף יחידה ----------
  document.addEventListener('click', function(e){
    var b = e.target.closest && e.target.closest('.sc-btns button'); if(!b) return;
    var q = b.closest('.sc-q'), ok = b.dataset.a === q.dataset.ok;
    q.querySelectorAll('.sc-btns button').forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    q.classList.toggle('is-ok', ok); q.classList.toggle('is-bad', !ok);
    q.querySelector('.sc-res').textContent = (ok ? '✓ צדקת. ' : '✗ לא מדויק. ') + 'הטענה ' + (q.dataset.ok === '1' ? 'נכונה.' : 'לא נכונה.');
    q.querySelector('.sc-why').hidden = false;
  });

  // ---------- 1. שדה החיפוש: בסרגל העליון במחשב, בראש המגירה במובייל ----------
  try {
    var mq = window.matchMedia('(min-width: 881px)');
    var box = document.querySelector('.sidebar .search-box') || document.querySelector('.search-box');
    var slot = document.getElementById('amSearchSlot');
    if(box && slot){
      var home = box.parentNode, after = box.nextSibling;
      var place = function(){
        if(mq.matches){ if(box.parentNode !== slot) slot.appendChild(box); }
        else if(box.parentNode !== home){ home.insertBefore(box, after && after.parentNode === home ? after : null); }
        body.classList.add('am-search-ready');
      };
      place();
      if(mq.addEventListener) mq.addEventListener('change', place); else if(mq.addListener) mq.addListener(place);
      var input = document.getElementById('siteSearch');
      // חיפוש בזמן שכלי פתוח (לוח, קבצים...): התוצאות הן בתוכן העניינים - חוזרים למדריך
      if(input) input.addEventListener('input', function(){
        if(input.value && /\b(plan|files|review|shorten)-mode\b/.test(body.className)) location.hash = '#intro';
      });
      // כפתור החיפוש בסרגל העליון (מובייל): פותח את המגירה ומתמקד בשדה
      var sb = document.getElementById('amSearchBtn');
      if(sb) sb.addEventListener('click', function(){
        if(mq.matches){ if(input) input.focus(); return; }
        if(mt){ mt.checked = true; mt.dispatchEvent(new Event('change', {bubbles: true})); }
        setTimeout(function(){ if(input){ input.focus(); } }, 60);
      });
    }
  } catch(e){}

  // ---------- 2. כפתור ☰ בסרגל העליון: נגיש במקלדת ----------
  try {
    var ml = document.querySelector('.am-menu');
    if(ml && mt){
      var sync = function(){ ml.setAttribute('aria-expanded', mt.checked ? 'true' : 'false'); };
      ml.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); mt.checked = !mt.checked; sync(); } });
      mt.addEventListener('change', sync); sync();
      document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && mt.checked){ mt.checked = false; sync(); ml.focus(); } });
    }
  } catch(e){}

  // ---------- 3. תפריט הכלים ----------
  try {
    var tools = document.getElementById('amTools');
    if(tools){
      var close = function(){ tools.open = false; };
      tools.addEventListener('click', function(e){ if(e.target.closest('.am-tools-menu a, .am-tools-menu button')) setTimeout(close, 0); });
      document.addEventListener('click', function(e){ if(tools.open && !tools.contains(e.target)) close(); });
      document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && tools.open){ close(); tools.querySelector('summary').focus(); } });
      tools.addEventListener('toggle', function(){ if(tools.open && mt) mt.checked = false; });
      // הכלי הפתוח מסומן בתפריט ובכפתור
      var mark = function(){
        var m = (body.className.match(/\b(plan|files|review|shorten)-mode\b/) || [])[1] || 'guide';
        document.querySelectorAll('.am-top [data-tool], .am-rail [data-tool]').forEach(function(a){
          if(a.dataset.tool === m) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
        });
        tools.classList.toggle('is-tool', m !== 'guide');
        var td = document.querySelector('.am-tests'); if(td) td.classList.toggle('is-tool', m === 'review');
        body.classList.toggle('am-tool', m !== 'guide');
      };
      new MutationObserver(mark).observe(body, {attributes: true, attributeFilter: ['class']});
      mark();
    }
  } catch(e){}

  // ---------- 4. התקדמות אמיתית מהלוח: ✓ ליד סעיף שסומן כבוצע ----------
  try {
    var K = /\/calculus-1\//.test(location.pathname) ? 'C' : /\/algebra-solutions\//.test(location.pathname) ? 'A' : /\/algebra-theory\//.test(location.pathname) ? 'T' : null;
    if(K){
      var paint = function(){
        var st = {};
        try { st = JSON.parse(localStorage.getItem('studyPlan_v2') || '{}') || {}; } catch(e){}
        document.querySelectorAll('#tocList .toc-group').forEach(function(g){
          var secs = g.querySelectorAll('.sub-toc a[href^="#ex"]:not(.toc-part-link)'), done = 0;
          secs.forEach(function(a){
            var on = !!st[K + '-sec-' + a.getAttribute('href').slice(1)];
            a.classList.toggle('is-done', on); if(on) done++;
          });
          var top = g.querySelector('.top-link');
          if(top){ top.classList.toggle('is-done', secs.length > 0 && done === secs.length);
            top.dataset.progress = secs.length ? done + '/' + secs.length : '';
            var uc = document.querySelector('.am-units a[data-ex="' + top.dataset.ex + '"]');
            if(uc){ var n = uc.querySelector('.au-c'); uc.classList.toggle('is-done', done > 0 && done === secs.length);
              n.textContent = n.dataset.n + ' נושאים' + (done ? ' · ' + done + ' הושלמו' : ''); uc.style.setProperty('--p', (secs.length ? 100 * done / secs.length : 0) + '%'); } }
        });
      };
      paint();
      // סימון "סיימתי" בסוף כל נושא - אותו סימון של הלוח (דרך תיבת הסימון שלו, אם הנושא נמצא בלוח)
      var KEY = 'studyPlan_v2', read = function(){ try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch(e){ return {}; } };
      var doneBtns = [];
      var btnPaint = function(){ var st = read(); doneBtns.forEach(function(b){ var on = !!st[K + '-sec-' + b.dataset.sid];
        b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? '✓ סיימתי את הנושא הזה' : 'סימון: סיימתי את הנושא הזה'; }); };
      document.querySelectorAll('.content article.topic').forEach(function(t){
        var h = t.querySelector('h3.q[id]'); if(!h) return;
        var b = document.createElement('button'); b.type = 'button'; b.className = 'am-done'; b.dataset.sid = h.id; t.appendChild(b); doneBtns.push(b);
        b.addEventListener('click', function(){
          var id = K + '-sec-' + h.id, on = !read()[id], li = document.querySelector('#plan li.pl-sec[data-id="' + id + '"] .pl-cb-s input');
          if(li){ li.checked = on; li.dispatchEvent(new Event('change', {bubbles: true})); }
          else { var st = read(), d = new Date(Date.now() - 216e5), p2 = function(x){ return (x < 10 ? '0' : '') + x; };
            if(on) st[id] = d.getFullYear() + '-' + p2(d.getMonth() + 1) + '-' + p2(d.getDate()); else delete st[id];
            try { localStorage.setItem(KEY, JSON.stringify(st)); } catch(e){} }
          paint(); btnPaint();
        });
      });
      btnPaint();
      var paint0 = paint; paint = function(){ paint0(); btnPaint(); };
      window.addEventListener('storage', function(){ paint(); });
      document.addEventListener('visibilitychange', function(){ if(document.visibilityState === 'visible') paint(); });
      var t = 0;
      document.addEventListener('change', function(e){ if(e.target.closest && e.target.closest('#plan')){ clearTimeout(t); t = setTimeout(function(){ paint(); }, 300); } });
      new MutationObserver(function(){ clearTimeout(t); t = setTimeout(function(){ paint(); }, 300); }).observe(body, {attributes: true, attributeFilter: ['class']});
    }
  } catch(e){}

  // ---------- 4ב. העמודה השמאלית: טבעת התקדמות (מהלוח) וטיפ מהיחידה הנוכחית ----------
  try {
    var ring = document.getElementById('amRing'), card = document.getElementById('amProgress');
    var ringPaint = function(){
      if(!ring || !card) return;
      var all = document.querySelectorAll('#tocList .sub-toc a[href^="#ex"]:not(.toc-part-link)').length;
      var done = document.querySelectorAll('#tocList .sub-toc a.is-done').length;
      if(!all) return;
      var pct = Math.round(100 * done / all);
      ring.setAttribute('stroke-dasharray', pct + ' ' + (100 - pct));
      document.getElementById('amProgPct').textContent = pct + '%';
      document.getElementById('amProgTxt').textContent = done + ' מתוך ' + all + ' נושאים הושלמו';
      card.hidden = false;
    };
    ringPaint();
    new MutationObserver(function(){ clearTimeout(ringPaint.t); ringPaint.t = setTimeout(ringPaint, 200); })
      .observe(document.getElementById('tocList') || body, {attributes: true, subtree: true, attributeFilter: ['class']});
    var tip = document.getElementById('amTip'), tipB = document.getElementById('amTipBody'), lastEx = null;
    var tipPaint = function(){
      if(!tip) return;
      var a = document.querySelector('#tocList a.active'), ex = a && a.dataset.ex;
      if(!ex || ex === lastEx) return; lastEx = ex;
      var k = document.querySelector('#ex' + ex + ' > .key-idea');
      if(!k){ tip.hidden = true; return; }
      var h = k.querySelector('h4'), p = k.querySelector('p');
      document.getElementById('amTipH').textContent = h ? h.textContent.replace(/^💡\s*/, '') : 'טיפ ללמידה';
      tipB.innerHTML = ''; if(p) tipB.appendChild(p.cloneNode(true));
      tip.hidden = false;
    };
    var tt = 0; window.addEventListener('scroll', function(){ clearTimeout(tt); tt = setTimeout(tipPaint, 150); }, {passive: true});
    setTimeout(tipPaint, 400);
  } catch(e){}

  // ---------- 4ג. תפריטים נפתחים (קורסים, בחירת קורס): נסגרים בלחיצה בחוץ וב-Escape ----------
  try {
    var drops = [].slice.call(document.querySelectorAll('.am-drop, .am-course-pick'));
    document.addEventListener('click', function(e){ drops.forEach(function(d){ if(d.open && (!d.contains(e.target) || e.target.closest('.am-drop-menu a, .am-drop-menu button'))) setTimeout(function(){ d.open = false; }, 0); }); });
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape') drops.forEach(function(d){ if(d.open){ d.open = false; d.querySelector('summary').focus(); } }); });
  } catch(e){}

  // ---------- 4ד. מעבר חלק לאתר השני: ברגע פנוי הדפדפן שומר אצלו את העמודים האחרים, וכך הם לא יורדים מחדש בכל לחיצה ----------
  try {
    var here = location.pathname.replace(/index\.html$/, ''), base = here.replace(/[^\/]+\/$/, '');
    var others = ['calculus-1/', 'algebra-solutions/'].map(function(x){ return base + x; }).filter(function(x){ return x !== here; });
    var net = navigator.connection || {}, KW = 'amWarm_v1';
    if(!net.saveData && !sessionStorage.getItem(KW) && /^https:|localhost/.test(location.href)) window.addEventListener('load', function(){ setTimeout(function(){
      try { sessionStorage.setItem(KW, '1'); } catch(e){}
      others.reduce(function(p, u){ return p.then(function(){ return fetch(u, {priority: 'low'}).then(function(r){ return r.arrayBuffer(); }); }); }, Promise.resolve()).catch(function(){});
    }, 6000); });
  } catch(e){}

  // ---------- 5. גרפים: לחיצה פותחת בגדול ----------
  try {
    var zoom = null, last = null;
    var shut = function(){ if(!zoom) return; zoom.remove(); zoom = null; body.style.overflow = ''; if(last && last.focus) last.focus(); };
    document.addEventListener('click', function(e){
      if(zoom && (e.target === zoom || e.target.closest('.am-zoom-x'))){ shut(); return; }
      var d = e.target.closest && e.target.closest('.content .dia');
      if(!d || zoom || e.target.closest('a, button')) return;
      last = d;
      zoom = document.createElement('div'); zoom.className = 'am-zoom'; zoom.setAttribute('role', 'dialog'); zoom.setAttribute('aria-modal', 'true');
      zoom.setAttribute('aria-label', 'גרף בתצוגה מוגדלת');
      var f = document.createElement('figure'); f.className = 'am-zoom-fig'; f.appendChild(d.cloneNode(true));
      var x = document.createElement('button'); x.type = 'button'; x.className = 'am-zoom-x'; x.setAttribute('aria-label', 'סגירה'); x.textContent = '✕';
      zoom.appendChild(x); zoom.appendChild(f); body.appendChild(zoom); body.style.overflow = 'hidden'; x.focus();
    });
    document.addEventListener('keydown', function(e){
      if(e.key === 'Escape' && zoom) shut();
      if((e.key === 'Enter' || e.key === ' ') && e.target.classList && e.target.classList.contains('dia')){ e.preventDefault(); e.target.click(); }
    });
    document.querySelectorAll('.content .dia').forEach(function(d){ d.tabIndex = 0; d.title = 'לחיצה להגדלה'; });
  } catch(e){}
})();

// כל הפניה לדף הנוסחאות נפתחת בכרטיסייה נפרדת, בעמוד הנכון
document.addEventListener('click', function(e){
  var t = e.target.closest && e.target.closest('[data-fs-page]'); if(!t) return;
  e.preventDefault();
  window.open('files/formulas.pdf#page=' + t.getAttribute('data-fs-page'), '_blank', 'noopener');
});

// הקו של הצמוד מעל ביטוי שלם (a+bi): הרבה גופנים מציירים אותו קצר מדי. כאן הוא קו אמיתי ברוחב הביטוי
function amBars(root){
  var N = 'http://www.w3.org/1998/Math/MathML';
  root.querySelectorAll('mover').forEach(function(m){
    var a = m.lastElementChild; if(m.children.length !== 2 || !/^[\u203E\u2015]$/.test(a.textContent.trim())) return;
    var t = document.createElementNS(N, 'mtable'), r = document.createElementNS(N, 'mtr'), d = document.createElementNS(N, 'mtd');
    t.setAttribute('class', 'am-ov'); d.setAttribute('style', 'border-top:1.4px solid currentColor;padding:2px 1px 0'); if(m.closest('math').getAttribute('displaystyle') === 'true') t.setAttribute('displaystyle', 'true');
    d.appendChild(m.firstElementChild); r.appendChild(d); t.appendChild(r); m.replaceWith(t);
  });
}
try { amBars(document); } catch(e){}

// "הסבר הנוסחה": ליד כל הפניה לדף הנוסחאות. ההסברים ב-fs-explain/*.json (המקור: tools/fs_explain.py), נטענים בלחיצה הראשונה
(function(){
  var ver = ((document.querySelector('script[src*="layout.js"]') || {}).src || '').split('?')[1] || '', C = /\/calculus-1\//.test(location.pathname) ? 'C' : 'A', data = null, uid = 0;
  function load(){ return data || (data = fetch('../fs-explain/' + C + '.json?' + ver).then(function(r){ if(!r.ok) throw new Error('fs-explain'); return r.json(); }).catch(function(e){ data = null; throw e; })); }
  // line = השורה שבה מופיע הכפתור: כשיש כמה נוסחאות באותו סעיף, נפתחת זו שמתאימה לשורה
  function fill(box, what, line){
    box.textContent = 'טוענת את ההסבר...';
    return load().then(function(d){
      var ks = /^k:/.test(what) ? (d.e[what.slice(2)] ? [what.slice(2)] : []) : d.map[what] || [], hit = ks.filter(function(k){ return d.e[k].x && new RegExp(d.e[k].x).test(line || ''); });
      if(!ks.length){ box.textContent = 'אין הסבר לנוסחה הזאת.'; return; }
      if(hit.length && ks.length > 1) ks = hit.concat(ks.filter(function(k){ return hit.indexOf(k) < 0; }));
      var open = hit.length ? hit.slice(0, 2) : ks.slice(0, 1);
      box.innerHTML = ks.map(function(k){ var x = d.e[k]; return ks.length === 1 ? '<div class="fx-one"><h4>' + x.t + '</h4>' + x.h + '</div>'
        : '<details class="fx-one"' + (open.indexOf(k) >= 0 ? ' open' : '') + '><summary>' + x.t + '</summary>' + x.h + '</details>'; }).join('');
      amBars(box); if(window.amFit){ window.amFit(box); if(!box._amT){ box._amT = 1; box.addEventListener("toggle", function(){ window.amFit(box); }, true); } }
    }, function(){ box.textContent = 'ההסבר לא נטען. לבדוק את האינטרנט וללחוץ שוב.'; box.dataset.err = '1'; });
  }
  window.amFx = {fill: fill};
  function flat(el){ var c = el.cloneNode(true); c.querySelectorAll('button,.fx').forEach(function(x){ x.remove(); }); return c.textContent.replace(/\s+/g, ' '); }
  // בטלפון: חלון ברוחב מלא מתחתית המסך (בתוך שלבי הפתרון אין מספיק רוחב לנוסחאות)
  function sheet(b, what){
    var w = document.createElement('div'), line = b && b.closest('.in-fs'); w.className = 'fx-sheet'; w.setAttribute('role', 'dialog'); w.setAttribute('aria-modal', 'true'); w.setAttribute('aria-label', 'הסבר הנוסחה');
    w.innerHTML = '<div class="fx-sheet-in"><div class="fx-sheet-h"><b>💡 הסבר הנוסחה</b><button type="button" aria-label="סגירה">✕</button></div><div class="fx"></div></div>';
    function key(e){ if(e.key === 'Escape'){ e.stopImmediatePropagation(); shut(); } }
    function shut(){ document.removeEventListener('keydown', key, true); w.remove(); document.documentElement.classList.remove('fx-lock'); if(b) b.focus({preventScroll: true}); }
    w.addEventListener('click', function(e){ if(e.target === w || e.target.closest('.fx-sheet-h button')) shut(); });
    document.addEventListener('keydown', key, true); document.body.appendChild(w); document.documentElement.classList.add('fx-lock'); w.querySelector('button').focus();
    fill(w.querySelector('.fx'), what || b.getAttribute('data-fx'), line ? flat(line) : '');
  }
  function toggle(b){
    var id = b.getAttribute('aria-controls'), box = id && document.getElementById(id);
    if(box && box.dataset.err){ box.remove(); box = null; }
    if(box){ box.hidden = !box.hidden; b.setAttribute('aria-expanded', String(!box.hidden)); return; }
    var use = b.closest('.fs-use-i');      // נוסחה שכתובה בתוך שלב הפתרון: ההסבר נפתח ונסגר מתחת לכפתור
    if(!use && window.innerWidth <= 700){ sheet(b); return; }
    var line = use ? null : b.closest('.in-fs'), at = use ? b : line || b.closest('.fs-step, .fs-row') || b, wrap = at.closest('.kv, .flow'); if(wrap) at = wrap;
    box = document.createElement('div'); box.className = 'fx'; box.id = 'fx' + (++uid); box.setAttribute('role', 'region'); box.setAttribute('aria-label', 'הסבר הנוסחה');
    if(use) use.appendChild(box); else at.insertAdjacentElement('afterend', box); b.setAttribute('aria-controls', box.id); b.setAttribute('aria-expanded', 'true');
    fill(box, b.getAttribute('data-fx'), line ? flat(line) : '');
  }
  document.querySelectorAll('.fs-tag[data-fs-what], .fs-chip[data-fs-what]').forEach(function(t){
    var b = document.createElement('button'); b.type = 'button'; b.className = 'fx-btn'; b.textContent = '💡 הסבר הנוסחה'; b.setAttribute('data-fx', t.getAttribute('data-fs-what')); b.setAttribute('aria-expanded', 'false');
    t.insertAdjacentElement('afterend', b);
  });
  document.addEventListener('click', function(e){ var b = e.target.closest && e.target.closest('.fx-btn'); if(b){ e.preventDefault(); toggle(b); } });
  // קישור מהקובץ היומי: #fx:<מפתח> פותח את ההסבר של הנוסחה
  function fxHash(){ var m = /^#fx:(\w+)$/.exec(location.hash); if(m){ var o = document.querySelector('.fx-sheet'); if(o) o.remove(); sheet(null, 'k:' + m[1]); } }
  window.addEventListener('hashchange', fxHash); setTimeout(fxHash, 300);
})();

/* ---------- נוסחה שרחבה מהמקום שלה ----------
   במקום פס גלילה בתוך ההסבר: מחלקים אותה לכמה שורות לפני סימן שוויון (או פסיק / פלוס), ורק אם אין איפה לחלק - מקטינים אותה. */
(function(){
  'use strict';
  var IMP = /^(⇒|⟹|⇔|⟺|⟸)$/, REL = /^(=|≤|≥|<|>|≠|≈|→|⇒|⟹|⇔|⟺|⟸|∈|⊆|∣)$/, OPEN = /^[(\[{⟨]$/, CLOSE = /^[)\]}⟩]$/;
  function blockOf(m){ var b = m.parentElement; while(b.parentElement && /^(inline|contents|ruby|math)/.test(getComputedStyle(b).display) && getComputedStyle(b).display !== 'inline-block' && getComputedStyle(b).display !== 'inline-flex') b = b.parentElement; return b; }
  function room(b){ var c = getComputedStyle(b); return b.clientWidth - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight); }
  function undo(b){ [].forEach.call(b.querySelectorAll('.am-br'), function(x){ if(x._math && blockOf(x) === b) x.replaceWith(x._math); }); [].forEach.call(b.querySelectorAll('math[data-am-fs]'), function(m){ if(blockOf(m) !== b) return; m.style.fontSize = ''; m.removeAttribute('data-am-fs'); }); }
  function shrink(m, w){ var r = m.getBoundingClientRect().width; if(r > w + 1){ m.style.fontSize = Math.max(0.5, Math.floor(98 * w / r) / 100) + 'em'; m.setAttribute('data-am-fs', '1'); } }
  function split(m, w){
    var row = m; while(row.children.length === 1 && /^(mrow|mstyle|semantics)$/.test(row.children[0].localName)) row = row.children[0];
    if(row.localName === 'semantics') row = row.children[0];
    var k = [], add = function(x){ if(x.localName === 'mrow' && x.children.length > 2 && x.getBoundingClientRect().width > w) [].forEach.call(x.children, add); else k.push(x); };   // קבוצה בסוגריים שרחבה מדי - מחלקים גם בתוכה
    [].forEach.call(row.children, add); if(k.length < 3 || !/^(math|mrow|mstyle)$/.test(row.localName)) return null;
    var R = k.map(function(x){ return x.getBoundingClientRect(); }), depth = 0, br = [];
    k.forEach(function(x, i){
      var t = x.localName === 'mo' ? x.textContent.trim() : '', p = i && k[i - 1].localName === 'mo' ? k[i - 1].textContent.trim() : '';
      if(CLOSE.test(t)) depth--;
      if(i > 0){ if(depth <= 0 && (IMP.test(t) || /^[,;]$/.test(p))) br.push([i, 1]); else if(REL.test(t) && depth <= 0) br.push([i, 2]); else if(/^[,;]$/.test(p) && depth <= 1) br.push([i, 3]); else if(/^[+\-−]$/.test(t) && !REL.test(p) && !/^[(\[{,;]$/.test(p)) br.push([i, depth <= 0 ? 3 : 4]); }
      if(OPEN.test(t)) depth++;
    });
    if(!br.length) return null;
    var cuts = [0], at = 0, end = R[k.length - 1].right;
    while(end - R[at].left > w){
      var ok = br.filter(function(b){ return b[0] > at && R[b[0] - 1].right - R[at].left <= w; }), best = null;
      [1, 2, 3, 4].some(function(c){ var x = ok.filter(function(b){ return b[1] === c && R[b[0] - 1].right - R[at].left > w * (c < 3 ? 0.2 : 0.35); }); if(x.length){ best = x[x.length - 1][0]; return true; } return false; });
      if(best === null){ var nx = br.filter(function(b){ return b[0] > at + (at ? 1 : 0); })[0]; if(!nx) break; best = nx[0]; }
      cuts.push(best); at = best;
    }
    if(cuts.length < 2) return null;
    var out = document.createElement('span'); out.className = 'am-br'; out._math = m;
    cuts.forEach(function(a, n){
      var mm = m.cloneNode(false), line = document.createElement('span'), host = mm; mm.removeAttribute('data-am-fs');
      if(row !== m){ host = row.cloneNode(false); mm.appendChild(host); }
      k.slice(a, cuts[n + 1]).forEach(function(x){ host.appendChild(x.cloneNode(true)); });
      line.appendChild(mm); out.appendChild(line);
    });
    m.replaceWith(out); return out;
  }
  function fit(b){
    var w = room(b); if(w < 40 || b._amW === b.clientWidth) return; b._amW = b.clientWidth;
    undo(b); w = room(b);
    [].slice.call(b.querySelectorAll('math')).filter(function(m){ return blockOf(m) === b && m.getBoundingClientRect().width > w + 1; }).forEach(function(m){
      var s = split(m, w); if(s) [].forEach.call(s.querySelectorAll('math'), function(x){ shrink(x, w); }); else shrink(m, w); });
    b._amW = b.clientWidth;
  }
  // קווי הדטרמיננטה: בגובה המטריצה, משני הצדדים
  function bars(root){ [].forEach.call(root.querySelectorAll('mtable'), function(t){ [['previousElementSibling', 'prefix'], ['nextElementSibling', 'postfix']].forEach(function(x){
    var o = t[x[0]]; if(o && o.localName === 'mo' && /^[|∣]$/.test(o.textContent.trim())){ o.textContent = '|'; o.setAttribute('stretchy', 'true'); o.setAttribute('fence', 'true'); o.setAttribute('form', x[1]); } }); }); }
  /* טבלת "תווית | ערך": כל השורות באותה טבלה נראות אותו דבר - או כולן זו ליד זו, או (כשאין מקום) כולן תווית ומתחתיה הערך.
     בהסברים הערכים מתחילים באותו קו; בתוך פתרון (kv-mid) הם באמצע, כמו שאר הנוסחאות שם. */
  function len(n){
    if(n.nodeType === 3) return n.nodeValue.trim().length; if(n.nodeType !== 1 || n.localName === 'annotation') return 0;
    var c = [].map.call(n.childNodes, len), sum = c.reduce(function(a, x){ return a + x; }, 0);
    if(n.localName === 'mfrac') return Math.max.apply(null, c); if(/^(msup|msub|munderover|munder|mover|msubsup)$/.test(n.localName)) return c[0] + (sum - c[0]) * .6;
    if(n.localName === 'mtable'){ var w = []; [].forEach.call(n.children, function(r){ [].forEach.call(r.children, function(d, i){ w[i] = Math.max(w[i] || 0, len(d) + 1.5); }); }); return w.reduce(function(a, x){ return a + x; }, 0); }
    return sum;
  }
  function kvs(root){
    var est = Math.min(window.innerWidth * .9 - 40, 740);
    [].forEach.call(root.querySelectorAll('.kv'), function(k){
      var K = 0, V = 0, n = 0, w = (k.clientWidth || est) - 28, mid = !!k.closest('.steps') && !k.closest('.ls-d, .sample');
      [].forEach.call(k.children, function(x){ var l = len(x) * (x.querySelector('math') ? 10.5 : 8.5); if(x.classList.contains('kv-k')){ n++; K = Math.max(K, l); } else if(!x.classList.contains('solo')) V = Math.max(V, l); });
      K = Math.min(K, w * .45);
      k.classList.toggle('kv-mid', mid); k.classList.toggle('kv-solo', !n); k.classList.toggle('kv-stack', n > 0 && (mid ? 2 * K : K) + 16 + V > w);
    });
  }
  window.amKv = kvs;
  // שורה שיש בה רק נוסחה (בלי מילים) - באמצע, כמו הנוסחאות שמעליה ומתחתיה
  function words(n){ return n.nodeType === 3 ? n.nodeValue : n.nodeType !== 1 || n.localName === 'math' ? '' : [].map.call(n.childNodes, words).join(''); }
  var WORD = /[\u0590-\u05FFa-zA-Z0-9]/;
  function mids(root){ [].forEach.call(root.querySelectorAll('.ls-d > p, .ls-p > p, .sol-line, .summary-sheet > p, .callout-check > p'), function(e){ if(e.querySelector('math') && !WORD.test(words(e))) e.classList.add('am-mid'); }); }
  // אות הסעיף בתרגיל (א. ב. ג.) בצד, והטקסט שלה באמצע
  function letters(root){ [].forEach.call(root.querySelectorAll('.plt-ex .sample-q, .plt-ex .tline, .sol-ans .tline, .sample-sol .sol-line, .sample .ls-d > p'), function(b){
    [].slice.call(b.childNodes).forEach(function(n){ var pv = n.previousSibling; if(n.nodeType !== 3 || (pv && pv.nodeName !== 'BR' && !(pv.nodeType === 3 && !pv.nodeValue.trim() && !pv.previousSibling))) return;
      var m = /^\s*(\((?:[א-י]|[ivx]{1,4}|\d)\)|[א-י]\.)(?=\s|$)/.exec(n.nodeValue); if(!m) return;
      var x = document.createElement('span'); x.className = 'am-sl'; x.textContent = m[1]; n.nodeValue = n.nodeValue.slice(m[0].length); b.insertBefore(x, n); b.classList.add('has-sl'); }); }); }
  window.amLetters = letters;
  window.amMid = function(root){ [].forEach.call(root.querySelectorAll('.us-f, .fs-use-f'), function(f){
    var m = [].filter.call(f.children, function(x){ return x.classList.contains('fs-use-m'); }).pop(), t = [], n = m && m.nextSibling; for(; n; n = n.nextSibling){ if(n.nodeType === 1 && n.localName !== 'math' && !/^(span|bdi)$/.test(n.localName)) return; t.push(n); }
    if(!t.length || !t.some(function(x){ return x.localName === 'math' || (x.querySelector && x.querySelector('math')); }) || WORD.test(t.map(words).join(''))) return;
    var d = document.createElement('div'); d.className = 'fs-use-m'; f.appendChild(d); t.forEach(function(x){ d.appendChild(x); });
  }); };
  function boxes(root){ var S = new Set(); [].forEach.call(root.querySelectorAll('math'), function(m){ S.add(blockOf(m)); }); return S; }
  var io = window.IntersectionObserver ? new IntersectionObserver(function(es){
    var G = new Set(); es.forEach(function(e){ if(e.isIntersecting) G.add(e.target._amG); });
    G.forEach(function(g){ g.forEach(function(b){ if(b.isConnected && b.offsetWidth) fit(b); }); });
  }, {rootMargin: '300px'}) : null;
  window.amFit = function(root){ kvs(root); boxes(root).forEach(function(b){ b._amW = 0; fit(b); }); };
  function watch(root){
    if(!io) return; var M = new Map();
    boxes(root).forEach(function(b){ var r = b.closest('.sample, h3.q, section, article') || document.body; if(!M.has(r)) M.set(r, []); M.get(r).push(b); });
    M.forEach(function(g){ g.forEach(function(b){ b._amG = g; io.unobserve(b); io.observe(b); }); });
  }
  // כל חלק של העמוד מוכן פעם אחת: מה שמוצג - מיד, השאר ברגעים פנויים. כך הכניסה לעמוד לא נתקעת על יחידות שלא רואים
  var ROOTS = [], ready = new Set(), box = document.querySelector('.content');
  [].forEach.call(document.body.children, function(x){ if(/^(SCRIPT|STYLE|TEMPLATE)$/.test(x.tagName)) return; if(!box || !x.contains(box)) ROOTS.push(x); });
  if(box){ [].push.apply(ROOTS, box.children); [].forEach.call(document.querySelectorAll('.sidebar, .am-rail'), function(x){ if(ROOTS.indexOf(x) < 0) ROOTS.push(x); }); }
  function prep(root){ if(ready.has(root)) return; ready.add(root); bars(root); letters(root); kvs(root); mids(root); window.amMid(root); watch(root); }
  function shown(){ ROOTS.forEach(function(r){ if(!ready.has(r) && r.offsetWidth) prep(r); }); }
  window.amPrep = shown;
  var idle = window.requestIdleCallback ? function(f){ requestIdleCallback(f, {timeout: 1500}); } : function(f){ setTimeout(f, 60); };
  function rest(){ var r = ROOTS.filter(function(x){ return !ready.has(x); })[0]; if(!r) return; prep(r); idle(rest); }
  var W = window.innerWidth, t = 0;
  window.addEventListener('resize', function(){ if(window.innerWidth === W) return; W = window.innerWidth; clearTimeout(t); t = setTimeout(function(){ ready.forEach(function(r){ kvs(r); watch(r); }); }, 200); });
  shown(); setTimeout(function(){ idle(rest); }, 400);
  new MutationObserver(shown).observe(document.body, {attributes: true, attributeFilter: ['class']});
})();
