/* AllMath - התנהגות המסגרת החדשה (tools/layout.py בונה את ה-HTML). לא מחליף שום מנגנון קיים:
   שדה החיפוש, כפתורי הכלים, הלוח והחיפוש החכם ממשיכים לעבוד דרך המזהים והאירועים שלהם. */
(function(){
  'use strict';
  var body = document.body;
  if(!document.querySelector('.am-top')) return;
  var mt = document.getElementById('menuToggle');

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
        body.classList.toggle('am-tool', m !== 'guide');
      };
      new MutationObserver(mark).observe(body, {attributes: true, attributeFilter: ['class']});
      mark();
    }
  } catch(e){}

  // ---------- 4. התקדמות אמיתית מהלוח: ✓ ליד סעיף שסומן כבוצע ----------
  try {
    var K = /\/calculus-1\//.test(location.pathname) ? 'C' : /\/algebra-solutions\//.test(location.pathname) ? 'A' : null;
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
            top.dataset.progress = secs.length ? done + '/' + secs.length : ''; }
        });
      };
      paint();
      window.addEventListener('storage', paint);
      document.addEventListener('visibilitychange', function(){ if(document.visibilityState === 'visible') paint(); });
      var t = 0;
      document.addEventListener('change', function(e){ if(e.target.closest && e.target.closest('#plan')){ clearTimeout(t); t = setTimeout(paint, 300); } });
      new MutationObserver(function(){ clearTimeout(t); t = setTimeout(paint, 300); }).observe(body, {attributes: true, attributeFilter: ['class']});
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
      document.getElementById('amProgTxt').textContent = done + ' מתוך ' + all + ' נושאים סומנו בלוח הלמידה';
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
    document.addEventListener('click', function(e){ drops.forEach(function(d){ if(d.open && !d.contains(e.target)) d.open = false; }); });
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape') drops.forEach(function(d){ if(d.open){ d.open = false; d.querySelector('summary').focus(); } }); });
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
