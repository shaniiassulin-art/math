// סנכרון הסימונים של לוח הלמידה (ותוצאות המבחנים) בין המכשירים. שרת: netlify/functions/sync.mjs (המקור: tools/sync/).
// עובד רק אחרי שמפעילים אותו בלוח ומחברים מכשירים עם קוד. מפתח ה-Gemini לא נשלח.
(function(){
  try {
  var KEY = 'studyPlan_v2', RES = KEY + ':tests', PUSH = KEY + ':pushed', DAYS = KEY + ':days', CODE = 'syncCode_v1', DEV = 'syncDev_v1', LOG = 'syncLog_v1', VER = 'syncVer_v1', SENT = 'syncSent_v1', LAST = 'syncLast_v1';
  function raw(k){ try { return localStorage.getItem(k); } catch(e){ return null; } }
  function load(k, d){ try { var v = JSON.parse(raw(k) || 'null'); return v == null ? d : v; } catch(e){ return d; } }
  function put(k, v){ try { if(v === null) localStorage.removeItem(k); else localStorage.setItem(k, typeof v === 'string' ? v : JSON.stringify(v)); return true; } catch(e){ return false; } }
  var AB = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  function rnd(n, ab){ var a = new Uint8Array(n); crypto.getRandomValues(a); return [].map.call(a, function(x){ return ab[x % ab.length]; }).join(''); }
  function norm(c){ var x = String(c || '').toUpperCase().replace(/^.*#/, '').replace(/[^A-Z0-9]/g, ''); return /^[A-Z2-9]{16}$/.test(x) ? x : ''; }
  function code(){ return norm(raw(CODE)); }
  function dev(){ var d = raw(DEV); if(!d){ d = rnd(12, 'abcdefghijklmnopqrstuvwxyz234567'); put(DEV, d); } return d; }
  function hash(s){ var h = 5381; for(var i = 0; i < s.length; i++) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h.toString(36) + '.' + s.length; }
  var derived = function(id){ return /^\d{4}-\d\d-\d\d-[A-Z]-learn$/.test(id); };   // מחושב בכל מכשיר מהסעיפים עצמם
  var rank = function(v){ return typeof v === 'string' ? 2 : v ? 1 : 0; };

  // מה שהופיע בלוח בכל יום (studyPlan_v2:days) נשלח כמזהים d:<תאריך>:<סעיף>
  var meta = function(id){ return id === '__pushed' || id.slice(0, 2) === 'd:'; };
  // מה השתנה כאן מאז הפעם הקודמת -> נרשם עם שעה
  var restored = false, opened = true;   // הבדיקה הראשונה אחרי פתיחת הדף
  function stamp(){
    var T = load(LOG, null), first = !T, now = Date.now(); T = T || {};
    var had = Object.keys(T).some(function(id){ return !meta(id) && T[id][1]; });
    var L = load(KEY, {}), p = load(PUSH, ''), start = opened; opened = false;
    // כל הסימונים נעלמו בין ביקור לביקור = הדפדפן מחק אותם, לא את. משחזרים מהרישום במקום למחוק גם בשאר המכשירים
    // (הסרה אמיתית נרשמת תמיד מיד, עוד לפני שהדף נסגר)
    if(had && (raw(KEY) === null || (start && !Object.keys(L).some(function(id){ return L[id] && !derived(id); })))){ restored = apply(T, {}); return T; }
    var cur = {}; Object.keys(L).forEach(function(id){ if(!derived(id) && L[id]) cur[id] = typeof L[id] === 'string' ? L[id] : 1; });
    if(p) cur.__pushed = p;
    if(raw(DAYS) === null) Object.keys(T).forEach(function(id){ if(id.slice(0, 2) === 'd:' && T[id][1]) cur[id] = 1; });
    else { var D = load(DAYS, {}); Object.keys(D).forEach(function(d){ D[d].forEach(function(id){ cur['d:' + d + ':' + id] = 1; }); }); }
    Object.keys(cur).forEach(function(id){ if(!T[id] || T[id][1] !== cur[id]) T[id] = [first ? 1 : now, cur[id]]; });
    Object.keys(T).forEach(function(id){ if(T[id][1] && !cur[id]) T[id] = [now, 0]; });
    put(LOG, T); return T;
  }
  function mergeIn(T, M){ Object.keys(M || {}).forEach(function(id){ var a = T[id], b = M[id]; if(!a || b[0] > a[0] || (b[0] === a[0] && rank(b[1]) > rank(a[1]))) T[id] = b; }); return T; }
  function fire(k){ var e; try { e = new StorageEvent('storage', {key: k}); } catch(x){ e = new Event('storage'); } window.dispatchEvent(e); }
  // כותב את המצב המאוחד לדפדפן; מחזיר true אם משהו השתנה כאן
  function apply(T, R){
    var L = load(KEY, {}), N = {}, ch = false;
    Object.keys(L).forEach(function(id){ if(derived(id)) N[id] = L[id]; });
    Object.keys(T).forEach(function(id){ if(!meta(id) && T[id][1]) N[id] = T[id][1]; });
    var ids = Object.keys(N); if(ids.length !== Object.keys(L).filter(function(i){ return L[i]; }).length || ids.some(function(i){ return N[i] !== L[i]; })){ put(KEY, N); ch = true; }
    var p = T.__pushed && T.__pushed[1] || '', d = new Date(), td = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
    var D0 = load(DAYS, {}), D1 = {}; Object.keys(T).sort().forEach(function(id){ var m = /^d:(\d{4}-\d\d-\d\d):(.+)$/.exec(id); if(m && T[id][1]) (D1[m[1]] = D1[m[1]] || []).push(m[2]); });
    var same = function(x, y){ return (x || []).slice().sort().join() === (y || []).slice().sort().join(); }, dd = Object.keys(Object.assign({}, D0, D1)).filter(function(k){ return !same(D0[k], D1[k]); });
    if(dd.length){ put(DAYS, D1); if(dd.some(function(k){ return k < td; })) ch = true; }
    if(p !== (load(PUSH, '') || '')){ if(p === td || load(PUSH, '') === td) ch = true; put(PUSH, p ? JSON.stringify(p) : null); }
    var r0 = load(RES, {}), rc = false; Object.keys(R || {}).forEach(function(k){ if(!r0[k] || r0[k].at < R[k].at){ r0[k] = R[k]; rc = true; } });
    if(rc) put(RES, r0);
    if(ch) fire(KEY); if(rc) fire(RES);
    return ch || rc;
  }
  var busy = false, again = false, t0 = Date.now(), stale = false, status = '', onStatus = [];
  function say(s){ status = s; onStatus.forEach(function(f){ f(s); }); }
  function sigOf(T, R){ return hash(JSON.stringify(T) + Object.keys(R).sort().map(function(k){ return k + R[k].at; }).join()); }
  function sync(keep){
    var c = code(); if(!c) return Promise.resolve(false);
    if(busy){ again = true; return Promise.resolve(false); }
    busy = true;
    var T = stamp(), back = restored, R = load(RES, {}), sig = sigOf(T, R), body = {code: c, dev: dev(), v: raw(VER) || ''};
    restored = false;
    if(raw(SENT) !== sig){ body.m = T; body.r = R; }
    var s = JSON.stringify(body);
    return fetch('/api/sync', {method: 'POST', headers: {'content-type': 'application/json'}, body: s, keepalive: !!keep && s.length < 60000}).then(function(r){ if(!r.ok) throw new Error('sync ' + r.status); return r.json(); }).then(function(j){
      if(code() !== c) return false;
      if(j.gone){ stop(); say('gone'); return false; }
      var ch = false;
      if(!j.same){ var T2 = mergeIn(stamp(), j.m); put(LOG, T2); ch = apply(T2, j.r); }
      if(body.m) put(SENT, sig);
      if(!j.same){ var T3 = load(LOG, {}), R3 = load(RES, {}); if(sigOf(mergeIn({}, j.m), j.r) === sigOf(sorted(T3), R3)) put(SENT, sigOf(T3, R3)); }
      put(VER, j.v); put(LAST, String(Date.now())); say('ok');
      ch = ch || back; if(ch) changed();
      return ch;
    }).catch(function(e){ say(navigator.onLine === false ? 'offline' : 'error'); if(window.console) console.warn('sync', e && e.message); return false; })
      .then(function(x){ busy = false; if(again){ again = false; setTimeout(sync, 200); } return x; });
  }
  function sorted(o){ var x = {}; Object.keys(o).sort().forEach(function(k){ x[k] = o[k]; }); return x; }
  // הגיעו סימונים ממכשיר אחר: בפתיחת הדף - טוענים מחדש כדי שהתוכנית תתחלק נכון; באמצע עבודה - רק כפתור
  function planView(){ return document.body.classList.contains('plan-mode') || !!document.getElementById('todayCols'); }
  function safe(){ return !document.body.classList.contains('plt-open') && !document.body.classList.contains('xm-on') && !document.querySelector('.pl-learned, .pl-file:disabled'); }
  function reload(){ put('syncReload_v1', String(Date.now())); location.reload(); }
  function changed(){
    stale = true;
    if(planView() && safe() && Date.now() - t0 < 8000 && Date.now() - (+raw('syncReload_v1') || 0) > 15000){ reload(); return; }
    if(planView()) banner();
  }
  function banner(){
    if(document.querySelector('.am-syncbar')) return;
    var b = document.createElement('button'); b.type = 'button'; b.className = 'am-syncbar'; b.textContent = '🔄 התקבלו סימונים ממכשיר אחר · לעדכון התוכנית';
    b.addEventListener('click', reload); document.body.appendChild(b);
  }
  function stop(){ [CODE, LOG, VER, SENT, LAST].forEach(function(k){ put(k, null); }); say('off'); }
  function start(c){ c = norm(c) || rnd(16, AB); if(c !== code()){ [LOG, VER, SENT].forEach(function(k){ put(k, null); }); if(!put(CODE, c)) return Promise.resolve(false); } return sync(); }
  function link(){ return location.origin + '/sync/#' + code(); }
  function wipe(){ return fetch('/api/sync', {method: 'POST', headers: {'content-type': 'application/json'}, body: JSON.stringify({code: code(), dev: dev(), wipe: true})}).then(function(r){ if(!r.ok) throw new Error('wipe'); stop(); }); }
  window.amSync = {start: start, stop: stop, now: sync, link: link, code: code, wipe: wipe, norm: norm};

  if(document.documentElement.hasAttribute('data-sync-page')) return;   // עמוד החיבור מפעיל לבד
  sync();
  var lastSeen = '', snap = function(){ return (raw(KEY) || '') + (raw(PUSH) || '') + (raw(RES) || '').length; };
  lastSeen = snap();
  setInterval(function(){
    if(!code() || document.visibilityState === 'hidden') return;
    var s = snap(); if(s !== lastSeen){ lastSeen = s; sync(); }
    if(stale && document.body.classList.contains('plan-mode') && !document.querySelector('.am-syncbar')) banner();
  }, 1500);
  setInterval(function(){ if(document.visibilityState !== 'hidden') sync(); }, 45000);
  document.addEventListener('visibilitychange', function(){ sync(document.visibilityState === 'hidden'); });
  window.addEventListener('pagehide', function(){ sync(true); });
  window.addEventListener('online', function(){ sync(); });

  // סריקת הברקוד מתוך האתר. התמונה מהמצלמה מפוענחת במכשיר עצמו ולא נשלחת לשום מקום
  function scan(){
    if(document.querySelector('.am-scan')) return;
    var w = document.createElement('div'); w.className = 'am-scan'; w.setAttribute('role', 'dialog'); w.setAttribute('aria-modal', 'true'); w.setAttribute('aria-label', 'סריקת הברקוד');
    w.innerHTML = '<div class="am-scan-in"><b>סריקת הברקוד</b><p>במכשיר שכבר מחובר: לוח הלמידה ← "☁️ מסונכרן". מכוונים את המצלמה לברקוד שמופיע שם.</p>'
      + '<div class="am-scan-v"><video playsinline muted autoplay></video></div><p role="status">פותחת את המצלמה...</p>'
      + '<div class="am-scan-b"><label tabindex="0" role="button">בחירת תמונה של הברקוד<input type="file" accept="image/*" hidden></label><button type="button">סגירה</button></div></div>';
    document.body.appendChild(w);
    var v = w.querySelector('video'), m = w.querySelector('[role=status]'), f = w.querySelector('input'), x = w.querySelector('button'), back = document.activeElement, st = null, off = false, cv = document.createElement('canvas'), cx = cv.getContext('2d', {willReadFrequently: true});
    function close(){ off = true; if(st) st.getTracks().forEach(function(t){ t.stop(); }); document.removeEventListener('keydown', key); w.remove(); if(back && back.focus) back.focus(); }
    function key(e){ if(e.key === 'Escape') close(); }
    function read(src, sw, sh, max){ var k = Math.min(1, max / Math.max(sw, sh)); cv.width = Math.round(sw * k); cv.height = Math.round(sh * k); cx.drawImage(src, 0, 0, cv.width, cv.height); var r = window.jsQR(cx.getImageData(0, 0, cv.width, cv.height).data, cv.width, cv.height); return r && r.data; }
    // רק ברקוד של הסנכרון; כל ברקוד אחר לא עושה כלום
    function got(t){ if(!t) return false; var c = /\/sync\/#/.test(t) ? norm(t) : ''; if(!c){ m.textContent = 'זה ברקוד אחר. צריך את הברקוד שמופיע בלוח הלמידה.'; return false; }
      off = true; if(st) st.getTracks().forEach(function(z){ z.stop(); }); m.textContent = '✓ נסרק. מחברת...'; start(c).then(function(){ location.reload(); }); return true; }
    function tick(){ if(off) return; if(v.readyState >= 2 && v.videoWidth && got(read(v, v.videoWidth, v.videoHeight, 720))) return; setTimeout(tick, 180); }
    x.addEventListener('click', close); document.addEventListener('keydown', key); x.focus();
    f.parentNode.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); f.click(); } });
    var lib = window.jsQR ? Promise.resolve() : new Promise(function(ok, no){ var s = document.createElement('script'); s.src = '/sync/jsqr.js'; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
    f.addEventListener('change', function(){ var file = f.files[0]; if(!file) return; var im = new Image(), u = URL.createObjectURL(file); f.value = '';
      im.onerror = function(){ m.textContent = 'לא הצלחתי לפתוח את התמונה.'; };
      im.onload = function(){ lib.then(function(){ var t = read(im, im.naturalWidth, im.naturalHeight, 1000) || read(im, im.naturalWidth, im.naturalHeight, 1800); URL.revokeObjectURL(u); if(!t) m.textContent = 'לא מצאתי ברקוד בתמונה. לנסות תמונה קרובה וחדה יותר.'; else got(t); }); }; im.src = u; });
    var cam = navigator.mediaDevices && navigator.mediaDevices.getUserMedia ? navigator.mediaDevices.getUserMedia({audio: false, video: {facingMode: 'environment', width: {ideal: 1280}}}) : Promise.reject({name: 'NotFoundError'});
    cam.then(function(s){ st = s; if(off){ s.getTracks().forEach(function(t){ t.stop(); }); return; } v.srcObject = s; var pl = v.play(); if(pl && pl.catch) pl.catch(function(){});
      return lib.then(function(){ m.textContent = 'מחפשת ברקוד...'; tick(); }, function(){ m.textContent = 'הסורק לא נטען. לבדוק את האינטרנט ולנסות שוב.'; });
    }).catch(function(e){ w.querySelector('.am-scan-v').hidden = true; m.textContent = e && e.name === 'NotAllowedError' ? 'אין לאתר הרשאה למצלמה. אפשר לאשר אותה בהגדרות, או לבחור תמונה של הברקוד.' : 'לא הצלחתי לפתוח את המצלמה. אפשר לצלם את הברקוד ולבחור את התמונה.'; });
  }
  window.amSync.scan = scan;

  // אייקון במסך הבית (אייפון / אייפד) שומר בנפרד מהדפדפן: אם הוא לא מחובר - אומרים מה לעשות
  var app = navigator.standalone === true || (window.matchMedia && matchMedia('(display-mode: standalone)').matches);
  if(app && !code() && raw('syncAsked_v1') !== '1'){
    var ask = document.createElement('div'); ask.className = 'am-askjoin';
    ask.innerHTML = '<b>לחבר את האייקון הזה לסימונים שלך?</b><p>האייקון במסך הבית שומר בנפרד מהדפדפן. סורקים פעם אחת את הברקוד ממכשיר שכבר מחובר.</p><div><button type="button" data-j="2">📷 סריקת הברקוד</button></div><p>או להדביק את הקישור או הקוד:</p>'
      + '<input type="text" dir="ltr" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="קוד או קישור הסנכרון" placeholder="XXXX-XXXX-XXXX-XXXX"><div><button type="button" data-j="1">חיבור</button><button type="button" data-j="0">לא עכשיו</button></div><p role="status"></p>';
    document.body.appendChild(ask);
    ask.addEventListener('click', function(e){ var j = e.target.dataset && e.target.dataset.j; if(!j) return;
      if(j === '2'){ scan(); return; }
      if(j === '0'){ put('syncAsked_v1', '1'); ask.remove(); return; }
      var c = norm(ask.querySelector('input').value), m = ask.querySelector('[role=status]'); if(!c){ m.textContent = 'הקוד לא מלא. צריך 16 אותיות ומספרים, או את הקישור כולו.'; return; }
      m.textContent = 'מחברת...'; start(c).then(function(){ location.reload(); }); });
  }

  // ---------- הכפתור והחלון בלוח הלמידה ----------
  var tools = document.querySelector('#plan .pl-tools'); if(!tools) return;
  var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pl-btn'; btn.id = 'plSync'; btn.setAttribute('aria-expanded', 'false');
  var after = document.getElementById('plLearned'); var tile = after && after.closest('.pl-tile');
  if(tile){ var tl = document.createElement('div'); tl.className = 'pl-tile'; btn.className = 'pl-tb'; tl.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7h11l-3-3M17 17H6l3 3"/></svg><small>אותם סימונים בכל המכשירים</small>'; tl.insertBefore(btn, tl.lastChild); tile.insertAdjacentElement('afterend', tl); }
  else if(after) after.insertAdjacentElement('afterend', btn); else tools.insertBefore(btn, tools.firstChild);
  function label(){
    if(!code()){ btn.textContent = btn.closest('.pl-tile') ? 'סנכרון' : 'סנכרון בין המכשירים'; return; }
    var l = +raw(LAST), d = new Date(l), h = l ? d.getHours() + ':' + ('0' + d.getMinutes()).slice(-2) : '';
    btn.textContent = status === 'error' ? '⚠️ הסנכרון לא הצליח · ננסה שוב' : status === 'offline' ? '☁️ אין אינטרנט · יסתנכרן אחר כך' : '☁️ מסונכרן' + (h ? ' · ' + h : '');
    var sm = document.querySelector('.pl-kit > summary small'); if(sm) sm.textContent = status === 'error' ? 'הסנכרון לא הצליח' : status === 'offline' ? 'אין אינטרנט' : 'מסונכרן' + (h ? ' ' + h : '');      // המצב נראה גם כשהכלים סגורים
  }
  onStatus.push(function(){ label(); }); label(); setTimeout(label, 50);
  var bx = null;
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function draw(msg){
    if(!bx) return;
    var c = code();
    bx.innerHTML = '<b>סנכרון בין המכשירים</b>' + (c
      ? '<p class="pl-how">המכשיר הזה מחובר. כדי לחבר מכשיר נוסף: פותחים בו את לוח הלמידה, פותחים "כלים והסברים", לוחצים "סנכרון בין המכשירים" ואז "📷 סריקת הברקוד". עושים את זה פעם אחת בכל מכשיר.</p>'
        + '<div class="am-qr" role="img" aria-label="קוד לסריקה שמחבר מכשיר נוסף"></div>'
        + '<div class="pl-row"><button type="button" class="pl-btn" data-a="copy">🔗 העתקת הקישור</button></div>'
        + '<p class="pl-how">או להקליד במכשיר השני את הקוד: <b dir="ltr" class="am-code">' + c.replace(/(.{4})(?=.)/g, '$1-') + '</b></p>'
        + '<p class="pl-how">הקישור והקוד אישיים: מי שיש לו אותם יכול לראות ולשנות את הסימונים שלך.</p>'
        + '<div class="pl-row"><button type="button" class="pl-chip" data-a="scan">חיבור לברקוד ממכשיר אחר</button><button type="button" class="pl-chip" data-a="off">ניתוק המכשיר הזה</button><button type="button" class="pl-chip" data-a="wipe">מחיקת הסימונים מהשרת</button></div>'
      : '<p class="pl-how">מה שמסמנים במכשיר אחד יופיע בכל המכשירים המחוברים. בשרת נשמרים רק הסימונים ותוצאות המבחנים, בלי שם ובלי מייל.</p>'
        + '<p class="pl-how"><b>כבר הפעלת במכשיר אחר?</b> סורקים את הברקוד שמופיע בו:</p><div class="pl-row"><button type="button" class="pl-btn" data-a="scan">📷 סריקת הברקוד</button></div>'
        + '<p class="pl-how"><b>זה המכשיר הראשון?</b></p><div class="pl-row"><button type="button" class="pl-btn" data-a="on">הפעלת הסנכרון</button></div>'
        + '<label class="am-codein"><span>אפשר גם להדביק את הקוד או הקישור:</span><input type="text" dir="ltr" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="XXXX-XXXX-XXXX-XXXX"></label>'
        + '<div class="pl-row"><button type="button" class="pl-chip" data-a="join">חיבור המכשיר</button></div>')
      + '<p class="am-syncmsg" aria-live="polite">' + esc(msg || '') + '</p>';
    if(c){ var q = bx.querySelector('.am-qr'), go = function(){ var z = window.qrcode(0, 'M'); z.addData(link()); z.make(); q.innerHTML = z.createSvgTag({cellSize: 4, margin: 8, scalable: true}); };
      if(window.qrcode) go(); else { var s = document.createElement('script'); s.src = '/sync/qr.js'; s.onload = go; s.onerror = function(){ q.remove(); }; document.head.appendChild(s); } }
  }
  btn.addEventListener('click', function(){
    if(bx){ bx.remove(); bx = null; btn.setAttribute('aria-expanded', 'false'); return; }
    bx = document.createElement('div'); bx.className = 'pl-panel am-syncbox'; tools.insertAdjacentElement('afterend', bx); btn.setAttribute('aria-expanded', 'true'); draw();
    bx.addEventListener('click', function(e){
      var a = e.target.dataset && e.target.dataset.a; if(!a) return;
      if(a === 'scan') scan();
      if(a === 'on') start().then(function(){ draw(status === 'ok' ? '✓ הסנכרון פועל. עכשיו מחברים את המכשיר השני.' : 'לא הצלחתי להתחבר לשרת. ננסה שוב לבד בעוד רגע.'); });
      if(a === 'join'){ var c = norm(bx.querySelector('input').value); if(!c){ bx.querySelector('.am-syncmsg').textContent = 'הקוד לא מלא. צריך 16 אותיות ומספרים.'; return; } start(c).then(function(){ location.reload(); }); }
      if(a === 'copy'){ var u = link(), m = bx.querySelector('.am-syncmsg'); (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function(){ m.textContent = '✓ הקישור הועתק. שולחים אותו לעצמך ופותחים במכשיר השני.'; }, function(){ m.innerHTML = '<span dir="ltr">' + esc(u) + '</span>'; }); }
      if(a === 'off'){ stop(); draw('המכשיר נותק. הסימונים נשארו כאן, ולא יתעדכנו יותר מהמכשירים האחרים.'); }
      if(a === 'wipe'){ if(e.target.dataset.sure){ wipe().then(function(){ draw('✓ נמחק מהשרת. הסימונים נשארו בכל מכשיר בנפרד.'); }, function(){ bx.querySelector('.am-syncmsg').textContent = 'המחיקה לא הצליחה. לנסות שוב.'; }); } else { e.target.dataset.sure = '1'; e.target.textContent = 'למחוק? לחיצה נוספת מאשרת'; } }
    });
  });
  } catch(err){ if(window.console) console.error('sync', err); }
})();
