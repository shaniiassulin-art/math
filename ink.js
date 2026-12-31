// דף מחברת אחרי כל שאלה: כתיבה בעט (Apple Pencil, עכבר או אצבע), מרקר, מחק, סימון והזזה, ביטול וחזרה.
// הדפים נשמרים ב-IndexedDB (amChats_v1, רשומות "ink-…"), ולכן הסנכרון של השיחות (sync.js) מעביר אותם, מוצפנים, בין המכשירים המקושרים.
// הקואורדינטות יחסיות: רוחב הדף = 1000 יחידות בכל מסך. קו: {i: מזהה, z: סדר, k: p עט / h מרקר, c: צבע, w: עובי, p: [x, y, לחץ, …]} (בעשיריות יחידה)
(function(){
  'use strict';
  var W = 1000, LINE = 52, MIN = LINE * 11, GROW = LINE * 7, MAX = 6400, IDX = 'inkIdx_v1', SET = 'inkSet_v1', SITE = {'algebra-solutions': 'A', 'calculus-1': 'C', 'algebra-theory': 'T'};

  // ---------- איחוד: כתבו באותו דף בשני מכשירים. שום קו לא נעלם, ומה שנמחק נשאר מחוק ----------
  function merge(a, b){ var x = {}, m = {}; a.x.concat(b.x).forEach(function(i){ x[i] = 1; }); a.s.concat(b.s).forEach(function(s){ if(!x[s.i]) m[s.i] = s; });
    var n = a.t > b.t ? a : b, o = JSON.parse(JSON.stringify(n)); o.s = Object.keys(m).map(function(i){ return m[i]; }).sort(function(p, q){ return p.z - q.z; }); o.x = Object.keys(x).slice(-4000); o.H = Math.max(a.H, b.H); return o; }
  window.amInkMerge = merge;
  if(window.amInk || !window.indexedDB || !window.PointerEvent) return;

  var L = SITE[location.pathname.split('/').filter(Boolean)[0]]; if(!L) return;
  function load(k, d){ try { return JSON.parse(localStorage.getItem(k)) || d; } catch(e){ return d; } }
  function put(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  var UA = navigator.userAgent, IPAD = navigator.maxTouchPoints > 1 && /Macintosh|iPad/.test(UA), TAB = IPAD || (/Android/.test(UA) && !/Mobile/.test(UA)), PHONE = !TAB && /iPhone|iPod|Mobile/.test(UA), idx = load(IDX, {}), PADS = {};      // בכל המכשירים אותו דבר: כפתור מעל "הצגת הפתרון" פותח וסוגר את הדף
  var COL = {k: ['#0E151D', 'שחור'], b: ['#1F55C4', 'כחול'], r: ['#D22F2F', 'אדום'], g: ['#1C7F4A', 'ירוק']}, HCOL = {k: '#FFE14A', b: '#8CC8FF', r: '#FFA9B8', g: '#9BE8A8'}, HN = {k: 'צהוב', b: 'תכלת', r: 'ורוד', g: 'ירוק'}, WID = {1: 1.4, 2: 2.1, 3: 3.6}, HW = {1: 18, 2: 28, 3: 42}, ER = {1: 9, 2: 18, 3: 36};
  var S = Object.assign({tool: 'pen', c: 'k', w: 2, hc: 'k', hw: 2, ew: 2, whole: 0, sh: 1, finger: PHONE ? 1 : 0}, load(SET, {}));
  function setS(o){ Object.assign(S, o); put(SET, S); Object.keys(PADS).forEach(function(k){ if(PADS[k].bar) paintBar(PADS[k]); }); }

  // ---------- שמירה ----------
  var DB = null;
  function db(){ return DB || (DB = new Promise(function(ok, no){ var q = indexedDB.open('amChats_v1', 1); q.onupgradeneeded = function(){ q.result.createObjectStore('c', {keyPath: 'id'}); }; q.onsuccess = function(){ ok(q.result); }; q.onerror = function(){ DB = null; no(q.error); }; })); }
  function tx(mode, f){ return db().then(function(d){ return new Promise(function(ok, no){ var t = d.transaction('c', mode), o = {}; f(t.objectStore('c'), o); t.oncomplete = function(){ ok(o.v); }; t.onerror = t.onabort = function(){ no(t.error); }; }); }); }
  function mark(P){ var on = P.D.s.length > 0; if(on ? idx[P.id] !== P.D.H : idx[P.id]){ idx = load(IDX, {}); if(on) idx[P.id] = P.D.H; else delete idx[P.id]; put(IDX, idx); label(P.id); } }
  function save(P){
    clearTimeout(P.tm); P.tm = 0; if(!P.dirty || P.saving) return P.saving || Promise.resolve(); P.dirty = false; P.since = 0; var D = P.D, base = P.base, rv = P.rev;
    return P.saving = tx('readwrite', function(o, r){ o.get(P.id).onsuccess = function(e){ var c = e.target.result, n = D, mg = false;
      if(c && c.ink && c.t !== base){ n = merge(D, c); mg = true; }      // בינתיים הגיע עדכון ממכשיר אחר: מאחדים
      n = {id: P.id, ink: 1, site: L, title: P.name, h: [], H: n.H, s: n.s, x: n.x, t: Math.max(Date.now(), (c ? c.t : 0) + 1)}; o.put(n); r.v = [n, mg]; }; }).then(function(v){
      P.saving = null; P.base = v[0].t; if(window.amChats) amChats.kept(P.id, v[0].t);
      if(v[1] && P.rev === rv && !P.act){ P.D = v[0]; P.D.s = v[0].s.slice(); P.un = []; P.re = []; P.sel = null; size(P); draw(P); } else if(v[1]) P.D = merge(P.D, v[0]);
      mark(P); say(P, ''); if(P.dirty) later(P);
    }, function(){ P.saving = null; P.dirty = true; say(P, 'הדף לא נשמר. ייתכן שזה חלון פרטי, או שאין מקום במכשיר.'); });
  }
  // נשמר פחות משנייה אחרי שהעט מתרומם, וגם באמצע כתיבה רצופה - לפחות פעם ב-4 שניות
  function later(P){ if(!P.since) P.since = Date.now(); clearTimeout(P.tm); P.tm = setTimeout(function(){ if(P.act) later(P); else save(P); }, Date.now() - P.since > 4000 ? 0 : 700); }
  function flush(){ Object.keys(PADS).forEach(function(k){ if(PADS[k].dirty) save(PADS[k]); }); }
  function say(P, t){ if(!P.msg) return; P.msg.textContent = t; P.msg.hidden = !t; }
  function fresh(P){ return {id: P.id, H: MIN, s: [], x: [], t: 0}; }
  function read(P){ return tx('readonly', function(o, r){ o.get(P.id).onsuccess = function(e){ r.v = e.target.result; }; }).then(function(c){
    if(P.dirty || P.act || (c ? c.t : 0) === P.base) return; P.base = c ? c.t : 0; P.D = c && c.ink ? c : fresh(P); P.un = []; P.re = []; P.sel = null; mark(P); size(P); draw(P); if(P.bar) paintBar(P); }, function(){}); }

  // ---------- ציור ----------
  // קו אחד = צורה סגורה אחת שממלאים פעם אחת, ולכן השוליים חדים והעובי עדין ומשתנה לפי הלחץ. הצורה נשמרת ליד הקו ולא מחושבת שוב
  var OLD = {2.3: 1.4, 3.6: 2.1, 5.8: 3.6};
  function dense(p, st){ var n = p.length / 3, q = [], i, j, o = [];
    for(i = 0; i < n; i++){ var a = Math.max(0, i - 1) * 3, b = i * 3, c = Math.min(n - 1, i + 1) * 3, e = i && i < n - 1; q.push([(e ? (p[a] + 2 * p[b] + p[c]) / 4 : p[b]) / 10, (e ? (p[a + 1] + 2 * p[b + 1] + p[c + 1]) / 4 : p[b + 1]) / 10, (p[a + 2] + p[b + 2] + p[c + 2]) / 300]); }
    for(i = 0; i < n - 1; i++){ var p0 = q[i ? i - 1 : 0], p1 = q[i], p2 = q[i + 1], p3 = q[i + 2 < n ? i + 2 : n - 1], m = Math.max(1, Math.ceil(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / st));
      for(j = 0; j < m; j++){ var t = j / m, t2 = t * t, t3 = t2 * t, f = function(d){ return .5 * (2 * p1[d] + (p2[d] - p0[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t2 + (3 * p1[d] - p0[d] - 3 * p2[d] + p3[d]) * t3); }; o.push([f(0), f(1), p1[2] + (p2[2] - p1[2]) * t]); } }
    o.push(q[n - 1]); return o; }
  function pts(s, st){ if(!s.g) return dense(s.p, st); var o = []; for(var i = 0; i < s.p.length; i += 3) o.push([s.p[i] / 10, s.p[i + 1] / 10, s.p[i + 2] / 100]); return o; }
  function shape(s){ if(s._p) return s._p; var P = new Path2D(), i, o;
    if(s.k === 'h'){ o = pts(s, 4); P.moveTo(o[0][0], o[0][1]); if(o.length < 2) P.lineTo(o[0][0] + .1, o[0][1]); for(i = 1; i < o.length; i++) P.lineTo(o[i][0], o[i][1]); }
    else { o = pts(s, 1.6); var w = OLD[s.w] || s.w, n = o.length, rs = o.map(function(v){ return w * .6 * (.9 + .25 * Math.min(1, v[2])); });
      if(n === 1){ P.arc(o[0][0], o[0][1], rs[0] * 1.25, 0, 7); }
      else { for(i = 0; i < n; i++){ var x = o[i][0], y = o[i][1], r = rs[i]; P.moveTo(x + r, y); P.arc(x, y, r, 0, 6.2832); if(!i) continue; var u = o[i - 1], q = rs[i - 1], dx = x - u[0], dy = y - u[1], l = Math.hypot(dx, dy); if(l < .01) continue; dx /= l; dy /= l;
          P.moveTo(u[0] + dy * q, u[1] - dx * q); P.lineTo(x + dy * r, y - dx * r); P.lineTo(x - dy * r, y + dx * r); P.lineTo(u[0] - dy * q, u[1] + dx * q); P.closePath(); } } }
    if(!s.live) Object.defineProperty(s, '_p', {value: P}); return P; }
  function path(g, s, k, m){ g.save(); var X = g.canvas._x || 0, Y = g.canvas._y || 0; if(m) g.setTransform(k * m[0], 0, 0, k * m[0], k * m[1] + X, k * m[2] + Y); else g.setTransform(k, 0, 0, k, X, Y);
    if(s.k === 'h'){ g.globalCompositeOperation = 'multiply'; g.strokeStyle = HCOL[s.c]; g.lineWidth = s.w; g.lineCap = g.lineJoin = 'round'; g.stroke(shape(s)); } else { g.fillStyle = COL[s.c][0]; g.fill(shape(s)); } g.restore(); }
  function clear(c){ var g = c.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); return g; }
  function kk(P){ return P.cv.width / W * P.z; }
  function draw(P){ if(!P.live) return; off(P); var g = clear(P.cv), k = kk(P), sel = P.sel && P.sel.s; var t0 = P.oy / P.z - 30, t1 = t0 + P.vh / P.u / P.z + 60; P.D.s.forEach(function(s){ var h = bb(s); if(h[3] > t0 && h[1] < t1 && (!sel || sel.indexOf(s) < 0)) path(g, s, k); }); over(P); hint(P); }
  function soonDraw(P){ if(!P.raf) P.raf = requestAnimationFrame(function(){ P.raf = 0; draw(P); }); }
  function soonOver(P){ if(!P.ra2) P.ra2 = requestAnimationFrame(function(){ P.ra2 = 0; if(P.act) over(P); }); }
  function live(P){ if(P.ra3) return; P.ra3 = requestAnimationFrame(function(){ P.ra3 = 0; var a = P.act; if(!a || a.t !== 'pen') return; if(a.s.k !== 'p' || !a.dr){ over(P); a.dr = a.s.p.length; return; }
    if(a.s.p.length > a.dr){ var f = Math.max(0, a.dr - 9); path(P.ov.getContext('2d'), {live: 1, k: 'p', c: a.s.c, w: a.s.w, p: a.s.p.slice(f)}, kk(P)); a.dr = a.s.p.length; } }); }
  function hint(P){ if(P.ft) P.ft.hidden = !P.D.s.length; P.hint.hidden = !!(P.D.s.length || P.act); if(P.al && !P.act && P.u){ P.al.hidden = !P.full && used(P) * P.z * P.u <= P.vh; P.al.textContent = P.full ? '⤡ לצמצם את המחברת' : '⤢ להציג את כל מה שכתבתי'; } }
  function over(P){ var g = clear(P.ov), k = kk(P), u = P.cv.width / W, q = P.sel, a = P.act; g.setTransform(1, 0, 0, 1, P.ov._x || 0, P.ov._y || 0);
    if(a && a.t === 'pen' && a.s.p.length) path(g, a.s, k);
    if(a && a.t === 'lasso' && a.p.length > 1){ g.strokeStyle = '#3A5F86'; g.lineWidth = 2.5 * u; g.setLineDash([9 * u, 7 * u]); g.beginPath(); a.p.forEach(function(v, i){ g[i ? 'lineTo' : 'moveTo'](v[0] * k, v[1] * k); }); g.stroke(); g.setLineDash([]); }
    if(a && a.t === 'era' && a.at){ g.strokeStyle = '#8A97A6'; g.lineWidth = 1.5 * u; g.beginPath(); g.arc(a.at[0] * k, a.at[1] * k, ER[S.ew] * u, 0, 7); g.stroke(); }
    if(q){ var b = box(q); q.s.forEach(function(s){ path(g, s, k, [q.f, b[0] - q.b[0] * q.f, b[1] - q.b[1] * q.f]); }); g.strokeStyle = '#3A5F86'; g.lineWidth = 2 * u; g.setLineDash([9 * u, 7 * u]); g.strokeRect(b[0] * k, b[1] * k, (b[2] - b[0]) * k, (b[3] - b[1]) * k); g.setLineDash([]);
      g.fillStyle = '#fff'; g.lineWidth = 3 * u; g.beginPath(); g.arc(b[2] * k, b[3] * k, 11 * u, 0, 7); g.fill(); g.stroke(); } }
  // הקנבס בדיוק בגודל של הפיקסלים במסך, ומתחיל בדיוק על פיקסל: אחרת הדפדפן מותח אותו והקו מטושטש
  function used(P){ var y = 0; P.D.s.forEach(function(s){ y = Math.max(y, bb(s)[3]); }); return Math.ceil(y / LINE + 1) * LINE; }
  function size(P){ var w = P.pg.clientWidth; if(!w) return; var u = P.u = w / W, vh = Math.round(Math.min(Math.max(w * MIN / W, 340), Math.max(300, innerHeight * .7))), ct = Math.max(vh, (P.full ? P.more ? P.D.H : used(P) : P.D.H) * P.z * u); P.vh = P.full ? ct : vh;
    P.pg.style.height = P.vh + 'px'; P.wr.style.height = ct + 'px'; P.wr.style.width = Math.max(1, P.z) * w + 'px'; P.vw.style.height = P.vh + 'px'; P.vw.style.width = w + 'px'; P.pg.style.overflowY = P.full ? 'hidden' : ''; if(P.pg.clientWidth !== w && !P.again){ P.again = 1; size(P); P.again = 0; return; } pos(P); if(!P.live) return;
    var r = window.devicePixelRatio || 1, cw = Math.floor(w * r), ch = Math.floor(P.vh * r); if(ch * cw > 15e6 || ch > 16000){ var f = Math.min(Math.sqrt(15e6 / (ch * cw)), 16000 / ch); r *= f; cw = Math.floor(cw * f); ch = Math.floor(ch * f); }
    var q = P.vw.getBoundingClientRect(), fx = (q.left + window.scrollX) * r, fy = (q.top + window.scrollY) * r; fx = (Math.ceil(fx) - fx) / r; fy = (Math.ceil(fy) - fy) / r;
    [P.cv, P.ov].forEach(function(c){ if(c.width !== cw || c.height !== ch){ c.width = cw; c.height = ch; } c.style.width = cw / r + 'px'; c.style.height = ch / r + 'px'; c.style.left = fx + 'px'; c.style.top = fy + 'px'; }); }
  function pos(P){ P.ox = P.z > 1 ? P.pg.scrollLeft / P.u : -W * (1 - P.z) / 2; P.oy = P.pg.scrollTop / P.u; }

  // ---------- הגדלה והקטנה של הדף בלבד (האתר עצמו לא גדל) ----------
  // z = הגדלה, ox ו-oy = כמה גללו בתוך המחברת
  var ZMIN = 1, ZMAX = 4;
  function off(P){ var u = P.cv.width / W; [P.cv, P.ov].forEach(function(c){ c._x = -P.ox * u; c._y = -P.oy * u; }); var t = P.pg.style; t.setProperty('--z', P.z); t.setProperty('--x', Math.max(0, -P.ox / W * 100) + '%'); t.setProperty('--y', -P.oy / W * 100 + 'cqw'); }
  // הנקודה v של הדף נשארת במקום c במסך
  function view(P, z, v, c){ P.z = Math.max(ZMIN, Math.min(ZMAX, z)); if(Math.abs(P.z - 1) < .04) P.z = 1; var w = P.pg.clientWidth; P.wr.style.height = Math.max(P.pg.clientHeight, P.D.H * P.z * P.u) + 'px'; P.wr.style.width = Math.max(1, P.z) * w + 'px'; P.pg.scrollLeft = (v[0] * P.z - c[0]) * P.u; P.pg.scrollTop = (v[1] * P.z - c[1]) * P.u; pos(P); soonDraw(P); }
  function settle(P){ if(!P.full){ size(P); draw(P); zbar(P); return; } var y = P.pg.getBoundingClientRect().top - P.pg.scrollTop; size(P); P.pg.scrollTop = 0; pos(P); var fix = function(){ var d = P.pg.getBoundingClientRect().top - y; if(Math.abs(d) > .5) window.scrollBy({top: d, behavior: 'instant'}); }; fix(); draw(P); zbar(P); requestAnimationFrame(fix); }
  function zoomTo(P, z){ var r = P.pg.getBoundingClientRect(), u = 1 / P.u, c = [W / 2, (Math.max(r.top, 0) + Math.min(r.bottom, innerHeight)) / 2 * u - r.top * u]; view(P, z, [(c[0] + P.ox) / P.z, c[1] / P.z], c); settle(P); }
  function zbar(P){ if(!P.zp) return; P.zp.textContent = Math.round(P.z * 100) + '%'; P.zo.disabled = P.z <= ZMIN; P.zi.disabled = P.z >= ZMAX; }

  // ---------- שינויים, ביטול וחזרה ----------
  function begin(P){ P.s0 = P.D.s.slice(); }
  function commit(P){ var A = new Set(P.s0), B = new Set(P.D.s), op = {rm: P.s0.filter(function(s){ return !B.has(s); }), ad: P.D.s.filter(function(s){ return !A.has(s); })}; P.s0 = null; if(!op.rm.length && !op.ad.length) return false; note(P, op, 1); P.un.push(op); if(P.un.length > 200) P.un.shift(); P.re = []; changed(P); return true; }
  function note(P, op, dir){ var out = dir > 0 ? op.rm : op.ad, inn = dir > 0 ? op.ad : op.rm, o = {}; inn.forEach(function(s){ o[s.i] = 1; }); P.D.x = P.D.x.filter(function(i){ return !o[i]; }).concat(out.map(function(s){ return s.i; })).slice(-4000); }
  function step(P, dir){ var op = (dir < 0 ? P.un : P.re).pop(); if(!op) return; P.sel = null; var out = new Set(dir < 0 ? op.ad : op.rm); P.D.s = P.D.s.filter(function(s){ return !out.has(s); }).concat(dir < 0 ? op.rm : op.ad).sort(function(a, b){ return a.z - b.z; }); note(P, op, dir); (dir < 0 ? P.re : P.un).push(op); changed(P); draw(P); }
  function changed(P){ P.dirty = true; P.rev++; later(P); paintBar(P); hint(P); }
  function uid(){ return Math.random().toString(36).slice(2, 9); }
  var zz = 0; function znext(){ return zz = Math.max(Date.now(), zz + .01); }
  function bb(s){ if(s._b) return s._b; var p = s.p, a = 1e9, b = 1e9, c = -1e9, d = -1e9; for(var i = 0; i < p.length; i += 3){ a = Math.min(a, p[i]); b = Math.min(b, p[i + 1]); c = Math.max(c, p[i]); d = Math.max(d, p[i + 1]); } b = [a / 10, b / 10, c / 10, d / 10]; Object.defineProperty(s, '_b', {value: b}); return b; }

  // ---------- מחק ----------
  function near(px, py, a, b){ var dx = b[0] - a[0], dy = b[1] - a[1], l = dx * dx + dy * dy, t = l ? Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / l)) : 0; return Math.hypot(px - a[0] - t * dx, py - a[1] - t * dy); }
  function fine(p){ var o = p.slice(0, 3); for(var i = 3; i < p.length; i += 3){ var n = Math.ceil(Math.hypot(p[i] - p[i - 3], p[i + 1] - p[i - 2]) / 40); for(var j = 1; j <= n; j++) for(var q = 0; q < 3; q++) o.push(Math.round(p[i - 3 + q] + (p[i + q] - p[i - 3 + q]) * j / n)); } return o; }
  function erase(P, a, b){ var R = ER[S.ew] / P.z, hit = false, out = [];
    P.D.s.forEach(function(s){ var r = R + s.w / 2, q = bb(s); if(Math.max(a[0], b[0]) < q[0] - r || Math.min(a[0], b[0]) > q[2] + r || Math.max(a[1], b[1]) < q[1] - r || Math.min(a[1], b[1]) > q[3] + r){ out.push(s); return; }
      var p = fine(s.p), n = p.length / 3, runs = [], run = [], any = false; for(var i = 0; i < n; i++){ if(near(p[i * 3] / 10, p[i * 3 + 1] / 10, a, b) < r){ any = true; if(run.length) runs.push(run); run = []; } else run.push(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]); } if(run.length) runs.push(run);
      if(!any){ out.push(s); return; } hit = true; if(!S.whole) runs.forEach(function(u){ if(u.length > 3) out.push({i: uid(), z: s.z, k: s.k, c: s.c, w: s.w, p: u, g: s.g}); }); });
    if(hit) P.D.s = out; return hit; }

  // ---------- קשקוש על מה שכתוב = מחיקה ----------
  // קשקוש: הלוך ושוב מעל קווים שכבר כתובים. אחרי 3 שינויי כיוון נמחק כבר תוך כדי, ובהרמת העט מספיקים 2. מה שרובו מתחת לקשקוש נמחק (וביטול מחזיר אותו)
  function hull(p){ p = p.slice().sort(function(a, b){ return a[0] - b[0] || a[1] - b[1]; }); var f = function(l){ var h = []; l.forEach(function(v){ while(h.length > 1){ var a = h[h.length - 2], b = h[h.length - 1]; if((b[0] - a[0]) * (v[1] - a[1]) - (b[1] - a[1]) * (v[0] - a[0]) <= 0) h.pop(); else break; } h.push(v); }); h.pop(); return h; }; return f(p).concat(f(p.slice().reverse())); }
  function scribble(P, s, need){ var o = dense(s.p, 4), n = o.length, mx = 0, my = 0, a = 0, b = 0, c = 0, len = 0; if(n < 14) return null;
    o.forEach(function(v){ mx += v[0] / n; my += v[1] / n; }); o.forEach(function(v, j){ var x = v[0] - mx, y = v[1] - my; a += x * x; b += x * y; c += y * y; if(j) len += Math.hypot(v[0] - o[j - 1][0], v[1] - o[j - 1][1]); });
    var th = .5 * Math.atan2(2 * b, a - c), ok = [th, th + Math.PI / 2].some(function(t){ var ux = Math.cos(t), uy = Math.sin(t), pr = o.map(function(v){ return (v[0] - mx) * ux + (v[1] - my) * uy; }), ex = Math.max.apply(null, pr) - Math.min.apply(null, pr), rev = 0, dir = 0, last = pr[0]; if(ex < 14) return false;
      for(var i = 1; i < n; i++){ if(dir >= 0 && pr[i] > last || dir <= 0 && pr[i] < last){ if(!dir && Math.abs(pr[i] - last) > ex * .3) dir = pr[i] > last ? 1 : -1; if(dir) last = pr[i]; } else if(dir && Math.abs(pr[i] - last) > ex * .4){ dir = -dir; rev++; last = pr[i]; } }
      return rev >= need && len > ex * (need + .3); });
    if(!ok) return null; var H = hull(o), hit = P.D.s.filter(function(q){ var r = bb(q), h = bb(s); if(r[2] < h[0] || r[0] > h[2] || r[3] < h[1] || r[1] > h[3]) return false; var p = fine(q.p), m = p.length / 3, k = 0; for(var j = 0; j < m; j++) if(inside(p[j * 3] / 10, p[j * 3 + 1] / 10, H)) k++; return k >= m * .45; });
    return hit.length ? new Set(hit) : null; }

  // ---------- יישור אוטומטי: קו, סוגר מרובע, משולש, מלבן, מצולע, עיגול ואליפסה ----------
  // בכתיבה רגילה מיישרים רק צורה גדולה וברורה, כדי שאותיות ומספרים לא ישתנו. מי שמחזיק את העט במקום בסוף הקו - מיישר בכל גודל (force)
  function geo(raw, force, onlyLine){
    var g0 = [], q; for(var z0 = 0; z0 < raw.length; z0 += 3){ var X0 = raw[z0] / 10, Y0 = raw[z0 + 1] / 10, pv = g0[g0.length - 1]; if(pv){ var sx = pv[0], sy = pv[1], m0 = Math.ceil(Math.hypot(X0 - sx, Y0 - sy) / 3); for(var j0 = 1; j0 <= m0; j0++) g0.push([sx + (X0 - sx) * j0 / m0, sy + (Y0 - sy) * j0 / m0]); } else g0.push([X0, Y0]); }      // בלי החלקה של נקודות רחוקות: בכתיבה מהירה היא מעגלת את הפינות
    q = g0.map(function(v, j){ var a = g0[Math.max(0, j - 1)], b = g0[Math.min(g0.length - 1, j + 1)]; return [(a[0] + 2 * v[0] + b[0]) / 4, (a[1] + 2 * v[1] + b[1]) / 4]; }); var n = q.length; if(n < 5) return null;
    var D = function(a, b){ return Math.hypot(a[0] - b[0], a[1] - b[1]); }, xs = q.map(function(v){ return v[0]; }), ys = q.map(function(v){ return v[1]; }), x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys), dg = Math.hypot(x1 - x0, y1 - y0), len = 0, i;
    for(i = 1; i < n; i++) len += D(q[i], q[i - 1]); if(dg < 14) return null;
    var ax = function(a, b, t){ var g = Math.abs(Math.atan2(b[1] - a[1], b[0] - a[0])) * 180 / Math.PI; return g < t || g > 180 - t ? 'h' : Math.abs(g - 90) < t ? 'v' : ''; };
    var a = q[0], b = q[n - 1], ch = D(a, b), dev = 0; q.forEach(function(v){ dev = Math.max(dev, near(v[0], v[1], a, b)); });
    // קו: מתיישר גם כשהוא קצת גלי או מקושת. קו אופקי (שבר, חיצים, קו תחתון) כבר מאורך קטן; קו עומד או אלכסוני קצר נשאר, כי הוא בדרך כלל חלק מאות או ספרה
    if(dev < Math.max(3, ch * (force ? .09 : .065)) && len < ch * 1.15){ if(!force && ch < (ax(a, b, 15) === 'h' ? 34 : 64)) return null; var k = ax(a, b, 8), m; if(k === 'h'){ m = (a[1] + b[1]) / 2; return [[a[0], m], [b[0], m]]; } if(k === 'v'){ m = (a[0] + b[0]) / 2; return [[m, a[1]], [m, b[1]]]; } return [a, b]; }
    if(onlyLine) return null;
    // סוגר מרובע ומלבן כמו שכותבים אותם באמת: צלעות קצת עקומות, נטויות ומקושתות, ופינה מעוגלת. מה שקובע הוא שהקו באמת נשבר בפינות (ב-C ובסוגר עגול הוא לא)
    var bw = x1 - x0 || 1, bh = y1 - y0 || 1, best = function(sx, sy, f, t){ var k = f, m = 1e9; for(var j = f; j <= t; j++){ var d = sx * (q[j][0] - x0) / bw + sy * (q[j][1] - y0) / bh; if(d < m){ m = d; k = j; } } return k; },
      walk = function(f, t){ var l = 0; for(var j = f + 1; j <= t; j++) l += D(q[j], q[j - 1]); return l; }, devi = function(f, t){ var m = 0; for(var j = f; j <= t; j++) m = Math.max(m, near(q[j][0], q[j][1], q[f], q[t])); return m; },
      bend = function(k, R){ var i0 = k, i1 = k; while(i0 > 0 && D(q[i0], q[k]) < R) i0--; while(i1 < n - 1 && D(q[i1], q[k]) < R) i1++; if(i0 === k || i1 === k) return 0; var t = Math.abs(Math.atan2(q[i1][1] - q[k][1], q[i1][0] - q[k][0]) - Math.atan2(q[k][1] - q[i0][1], q[k][0] - q[i0][0])); return (t > Math.PI ? 2 * Math.PI - t : t) * 180 / Math.PI; };
    var br = null; [1, -1].forEach(function(o){ if(br) return; var a1 = best(o, 1, 0, n - 1), a2 = best(o, -1, 0, n - 1), f = Math.min(a1, a2), t = Math.max(a1, a2), A = q[f], B = q[t], h = D(A, B); if(Math.abs(B[1] - A[1]) < (force ? 14 : 28)) return;
      if(ax(A, B, 0) || Math.abs(Math.atan2(B[0] - A[0], Math.abs(B[1] - A[1]))) > .5 || devi(f, t) > h * .17 || walk(f, t) > h * 1.2) return;
      var leg = function(c, e){ var C = q[c], far = c, d = e > c ? 1 : -1; for(var j = c; j !== e + d; j += d) if((q[j][0] - C[0]) * o > (q[far][0] - C[0]) * o) far = j; var l = (q[far][0] - C[0]) * o, u = Math.min(c, far), v = Math.max(c, far), z = D(q[u], q[v]); if(l < Math.max(5, h * .1) || l > h * 1.5 || Math.abs(q[far][1] - C[1]) > l * .85 || devi(u, v) > z * .22 || walk(Math.min(far, e), Math.max(far, e)) > Math.max(6, z * .4)) return 0; return l; };
      var l1 = leg(f, 0), l2 = leg(t, n - 1); if(!l1 || !l2 || Math.max(l1, l2) > Math.min(l1, l2) * 3.5) return;
      var b1 = bend(f, Math.min(h * .16, l1 * .8)), b2 = bend(t, Math.min(h * .16, l2 * .8)); if(Math.min(b1, b2) < 42 || b1 + b2 < 105) return;
      var bx = 0; for(var j = f; j <= t; j++) bx += q[j][0] / (t - f + 1); var L = (l1 + l2) / 2 * o; br = [[bx + L, A[1]], [bx, A[1]], [bx, B[1]], [bx + L, B[1]]]; });
    if(br) return br;
    if(ch < dg * .24 && (force || dg > 80) && Math.min(bw, bh) > dg * .15){ var K = [best(1, 1, 0, n - 1), best(-1, 1, 0, n - 1), best(-1, -1, 0, n - 1), best(1, -1, 0, n - 1)], c4 = K.map(function(k){ return q[k]; }), okS = c4.every(function(v, j){ return ax(v, c4[(j + 1) % 4], 15) === (j % 2 ? 'v' : 'h'); });
      if(okS){ var ds = q.map(function(v){ return Math.min.apply(null, c4.map(function(u, j){ return near(v[0], v[1], u, c4[(j + 1) % 4]); })); }), av = ds.reduce(function(x, y){ return x + y; }, 0) / n, sharp = K.filter(function(k){ return bend(k, Math.min(bw, bh) * .2) > 48; }).length;
        if(av < dg * .03 && Math.max.apply(null, ds) < dg * .1 && sharp >= 3 && len < 2.35 * (bw + bh)){ var lx = (c4[0][0] + c4[3][0]) / 2, Rx = (c4[1][0] + c4[2][0]) / 2, ty = (c4[0][1] + c4[1][1]) / 2, by = (c4[2][1] + c4[3][1]) / 2; return [[lx, ty], [Rx, ty], [Rx, by], [lx, by], [lx, ty]]; } } }
    var closed = ch < Math.max(10, len * .13) && len > dg * 1.7; if(closed && !force && dg < 90) return null;
    // פינות: הנקודות שבהן הקו באמת נשבר, ולא מתעגל
    var eps = Math.max(4, dg * .055), rdp = function(l){ var A = l[0], B = l[l.length - 1], w = 0, bd = 0; for(var j = 1; j < l.length - 1; j++){ var d = near(l[j][0], l[j][1], A, B); if(d > bd){ bd = d; w = j; } } return bd <= eps ? [A, B] : rdp(l.slice(0, w + 1)).slice(0, -1).concat(rdp(l.slice(w))); };
    var path0 = q; if(closed){ var cx = 0, cy = 0, far = 0, fi = 0; q.forEach(function(v){ cx += v[0] / n; cy += v[1] / n; }); q.forEach(function(v, j){ var d = D(v, [cx, cy]); if(d > far){ far = d; fi = j; } }); path0 = q.slice(fi).concat(q.slice(0, fi + 1)); }
    var V = rdp(path0), N = path0.length, st = Math.max(3, Math.round(N * .06)), idx0 = V.map(function(v){ return path0.indexOf(v); }); if(closed) idx0[V.length - 1] = N - 1;
    var turn = function(A, B, C){ var t = Math.abs(Math.atan2(C[1] - B[1], C[0] - B[0]) - Math.atan2(B[1] - A[1], B[0] - A[0])); return t > Math.PI ? 2 * Math.PI - t : t; };
    var at = function(j){ return closed ? path0[(j + N * 2) % N] : path0[Math.max(0, Math.min(N - 1, j))]; }, C = [], soft = 0;
    V.forEach(function(v, j){ if(!closed && (!j || j === V.length - 1)){ C.push(v); return; } if(closed && j === V.length - 1) return; var pr = V[j ? j - 1 : V.length - 2], nx = V[j + 1], t = turn(pr, v, nx), w = idx0[j], lt = turn(at(w - st), v, at(w + st)); if(t < .35) return; if(lt < t * .6) soft++; C.push(v); });
    if(closed){ C = C.filter(function(v, j){ var u = C[(j + 1) % C.length]; return D(u, v) > dg * .12; });
      var mx = (x0 + x1) / 2, my = (y0 + y1) / 2, rx = (x1 - x0) / 2, ry = (y1 - y0) / 2, er = 0, em = 0; q.forEach(function(v){ var d = Math.abs(Math.hypot((v[0] - mx) / rx, (v[1] - my) / ry) - 1); er += d / n; em = Math.max(em, d); });
      if(rx > 6 && ry > 6 && er < .085 && em < .27){ if(Math.abs(rx - ry) < Math.max(rx, ry) * .16) rx = ry = (rx + ry) / 2; var M = Math.max(40, Math.round((rx + ry) * 3.2 / 5)), o = []; for(i = 0; i <= M; i++) o.push([mx + rx * Math.cos(i / M * 2 * Math.PI), my + ry * Math.sin(i / M * 2 * Math.PI)]); return o; }
      if(soft > 1 || C.length < 3 || C.length > 6) return null;
      var E = C.map(function(v, j){ return ax(v, C[(j + 1) % C.length], C.length === 4 ? 14 : 8); });
      if(C.length === 4 && E.every(Boolean) && E[0] !== E[1]){ var X = C.map(function(v){ return v[0]; }).sort(function(p, r){ return p - r; }), Y = C.map(function(v){ return v[1]; }).sort(function(p, r){ return p - r; }), l = (X[0] + X[1]) / 2, R = (X[2] + X[3]) / 2, t = (Y[0] + Y[1]) / 2, B = (Y[2] + Y[3]) / 2; return [[l, t], [R, t], [R, B], [l, B], [l, t]]; }
      C = C.map(function(v){ return v.slice(); }); E.forEach(function(e, j){ var u = C[j], v = C[(j + 1) % C.length], m; if(e === 'h'){ m = (u[1] + v[1]) / 2; u[1] = v[1] = m; } else if(e === 'v'){ m = (u[0] + v[0]) / 2; u[0] = v[0] = m; } });
      return C.concat([C[0].slice()]); }
    // פינה שיצאה קצת מעוגלת מתפצלת לשתי נקודות קרובות: מאחדים
    for(i = 1; i < C.length - 2; i++) if(D(C[i], C[i + 1]) < dg * .13){ C.splice(i, 2, [(C[i][0] + C[i + 1][0]) / 2, (C[i][1] + C[i + 1][1]) / 2]); i--; }
    if(C.length < 3 || C.length > 6) return null;
    if(C.length === 4){ var s1 = D(C[0], C[1]), s2 = D(C[1], C[2]), s3 = D(C[2], C[3]), w1 = C[0][0] - C[1][0], w2 = C[3][0] - C[2][0];      // סוגר מרובע
      if(ax(C[1], C[2], 16) === 'v' && ax(C[0], C[1], soft ? 32 : 38) === 'h' && ax(C[2], C[3], soft ? 32 : 38) === 'h' && w1 * w2 > 0 && s2 > (soft ? 2 : 1.5) * Math.max(s1, s3) && (force || s2 >= 30)){ var vx = (C[1][0] + C[2][0]) / 2, h = (Math.abs(w1) + Math.abs(w2)) / 2 * (w1 > 0 ? 1 : -1); return [[vx + h, C[1][1]], [vx, C[1][1]], [vx, C[2][1]], [vx + h, C[2][1]]]; } }
    if(soft) return null; if(!force && (dg < 110 || C.length > 3 || !ax(C[0], C[1], 9) || !ax(C[1], C[2], 9))) return null;
    C = C.map(function(v){ return v.slice(); }); for(i = 0; i < C.length - 1; i++){ var e = ax(C[i], C[i + 1], 9); if(e === 'h') C[i + 1][1] = C[i][1]; else if(e === 'v') C[i + 1][0] = C[i][0]; }
    return C; }
  // החזקה בסוף הקו: תמיד מיישרת. קודם מורידים את הרעד של היד מהרגע שהעט עמד במקום, ואם זו לא צורה מוכרת - זה קו ישר
  function held(raw, onlyLine, hi){
    var n = raw.length, i = Math.max(0, Math.min(hi, n - 3)), hx = raw[i], hy = raw[i + 1]; while(i > 3 && Math.hypot(raw[i - 3] - hx, raw[i - 2] - hy) < 110) i -= 3;
    var p = raw.slice(0, i + 3); if(p.length < 6) p = raw.slice(0, 3).concat(raw.slice(n - 3)); else { var k = 0, x = 0, y = 0; for(var j = i; j < n; j += 3){ x += raw[j]; y += raw[j + 1]; k++; } p[p.length - 3] = x / k; p[p.length - 2] = y / k; }
    var A = [p[0] / 10, p[1] / 10], B = [p[p.length - 3] / 10, p[p.length - 2] / 10], ch = Math.hypot(A[0] - B[0], A[1] - B[1]), dev = 0, len = 0; for(j = 0; j < p.length; j += 3){ dev = Math.max(dev, near(p[j] / 10, p[j + 1] / 10, A, B)); if(j) len += Math.hypot(p[j] - p[j - 3], p[j + 1] - p[j - 2]) / 10; }
    var o = geo(p, 1, onlyLine), line = ch >= 10 && (dev < Math.max(4, ch * .17) && len < ch * 1.35 || !o && dev < ch * .4 && len < ch * 1.6 || onlyLine);
    if(ch < 40 && len < ch * 1.3 && !(o && o.length > 5)) line = ch >= 10;
    if(line && !(o && (o.length === 4 || o.length === 2))){ var g = Math.abs(Math.atan2(B[1] - A[1], B[0] - A[0])) * 180 / Math.PI, m; if(g < 8 || g > 172){ m = (A[1] + B[1]) / 2; return [[A[0], m], [B[0], m]]; } if(Math.abs(g - 90) < 8){ m = (A[0] + B[0]) / 2; return [[m, A[1]], [m, B[1]]]; } return [A, B]; }
    return o; }
  function flat(o){ var p = []; o.forEach(function(v){ p.push(Math.round(Math.max(0, Math.min(W, v[0])) * 10), Math.round(Math.max(0, v[1]) * 10), 45); }); return p; }

  // ---------- סימון ----------
  function inside(x, y, poly){ var c = false; for(var i = 0, j = poly.length - 1; i < poly.length; j = i++){ var a = poly[i], b = poly[j]; if((a[1] > y) !== (b[1] > y) && x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
  function pick(P, poly){ var s = P.D.s.filter(function(s){ var p = fine(s.p), n = p.length / 3, k = 0; for(var i = 0; i < n; i++) if(inside(p[i * 3] / 10, p[i * 3 + 1] / 10, poly)) k++; return k > n / 2; });
    if(!s.length && poly.length < 6){ var c = poly[0], best = null, bd = 16; P.D.s.forEach(function(q){ var p = fine(q.p); for(var i = 0; i < p.length; i += 3){ var d = Math.hypot(p[i] / 10 - c[0], p[i + 1] / 10 - c[1]); if(d < bd){ bd = d; best = q; } } }); if(best) s = [best]; }      // נגיעה על קו מסמנת אותו
    select(P, s); }
  function select(P, s){ if(!s.length){ P.sel = null; } else { var b = [1e9, 1e9, -1e9, -1e9]; s.forEach(function(q){ var r = bb(q), m = q.w / 2 + 6; b = [Math.min(b[0], r[0] - m), Math.min(b[1], r[1] - m), Math.max(b[2], r[2] + m), Math.max(b[3], r[3] + m)]; }); P.sel = {s: s, b: b, dx: 0, dy: 0, f: 1}; } draw(P); paintBar(P); }
  function box(q){ return [q.b[0] + q.dx, q.b[1] + q.dy, q.b[0] + q.dx + (q.b[2] - q.b[0]) * q.f, q.b[1] + q.dy + (q.b[3] - q.b[1]) * q.f]; }
  function moved(q, nid, col){ if(!q.dx && !q.dy && q.f === 1 && !nid) return q.s; return q.s.map(function(s){ var p = s.p.slice(); for(var i = 0; i < p.length; i += 3){ p[i] = Math.round((q.b[0] + q.dx + (p[i] / 10 - q.b[0]) * q.f) * 10); p[i + 1] = Math.round((q.b[1] + q.dy + (p[i + 1] / 10 - q.b[1]) * q.f) * 10); } return {i: nid ? uid() : s.i, z: nid === 2 ? znext() : s.z, k: s.k, c: col || s.c, w: Math.max(.8, Math.round(s.w * q.f * 10) / 10), p: p, g: s.g}; }); }
  function drop(P, col){ var q = P.sel; if(!q || (!q.dx && !q.dy && q.f === 1 && !col)) return; begin(P); var n = moved(q, 1, col), old = new Set(q.s); P.D.s = P.D.s.filter(function(s){ return !old.has(s); }).concat(n).sort(function(a, b){ return a.z - b.z; }); room(P, box(q)[3]); commit(P); select(P, n); }
  function del(P){ var q = P.sel; if(!q) return; begin(P); var old = new Set(q.s); P.D.s = P.D.s.filter(function(s){ return !old.has(s); }); P.sel = null; commit(P); draw(P); }
  function dup(P){ var q = P.sel; if(!q) return; begin(P); var n = moved({s: q.s, b: q.b, dx: 24, dy: 24, f: 1}, 2); P.D.s = P.D.s.concat(n); room(P, q.b[3] + 24); commit(P); select(P, n); }
  // מתקרבים לתחתית - הדף מתארך לבד
  function room(P, y){ var g = false; while(P.D.H < MAX && y > P.D.H - LINE * 2){ P.D.H += GROW; g = true; } if(g || P.full){ size(P); draw(P); } return g; }

  // ---------- עט, אצבע ועכבר ----------
  var penAt = 0, penDown = false;
  function wire(P){
    var c = P.ov, at = function(e){ var r = P.pg.getBoundingClientRect(); return [((e.clientX - r.left) / P.u + P.ox) / P.z, ((e.clientY - r.top) / P.u + P.oy) / P.z]; }, id = null, down = 0, pin = null, wt = 0;
    function inSel(v){ var q = P.sel; if(!q) return 0; var b = box(q); return Math.hypot(v[0] - b[2], v[1] - b[3]) < 30 / P.z ? 2 : v[0] > b[0] - 8 && v[0] < b[2] + 8 && v[1] > b[1] - 8 && v[1] < b[3] + 8 ? 1 : 0; }
    // האצבע גוללת את העמוד, והעט כותב. כף היד שנשענת על המסך בזמן הכתיבה לא מזיזה כלום
    // שתי אצבעות: מגדילות, מקטינות ומזיזות את הדף. אצבע אחת (כשהיא לא כותבת): גוללת בתוך המחברת, ובקצה - את העמוד
    P.pg.addEventListener('scroll', function(){ if(Math.abs(P.pg.scrollTop / P.u - P.oy) + Math.abs(P.z > 1 ? P.pg.scrollLeft / P.u - P.ox : 0) < .01) return; pos(P); soonDraw(P); }, {passive: true});
    function two(e){ var r = P.pg.getBoundingClientRect(), a = e.targetTouches[0], b = e.targetTouches[1], u = 1 / P.u; return {d: Math.max(20, Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY)), c: [((a.clientX + b.clientX) / 2 - r.left) * u, ((a.clientY + b.clientY) / 2 - r.top) * u], u: u}; }
    function hold(q){ return {d: q.d, z: P.z, v: [(q.c[0] + P.ox) / P.z, (q.c[1] + P.oy) / P.z]}; }
    function stop(){ if(!pin) return; pin = null; settle(P); }
    c.addEventListener('touchstart', function(e){ var l = e.targetTouches;
      if(l.length > 1 && !pin && !penDown && Date.now() - penAt > 300 && l[0].touchType !== 'stylus' && l[1].touchType !== 'stylus' && (id === null || Date.now() - down < 400)){
        if(P.act){ if(P.s0){ P.D.s = P.s0; P.s0 = null; } if(P.act.t === 'move'){ P.sel.dx = P.act.dx; P.sel.dy = P.act.dy; } P.act = null; draw(P); } id = null; pin = hold(two(e)); }
      if(pin){ if(e.cancelable) e.preventDefault(); return; } var t = e.changedTouches[0]; if(t.touchType === 'stylus' || penDown || Date.now() - penAt < 600 || S.finger && e.touches.length === 1 || t.radiusX > 34 || inSel(at(t))) e.preventDefault(); }, {passive: false});
    c.addEventListener('touchmove', function(e){
      if(pin && e.targetTouches.length > 1){ if(e.cancelable) e.preventDefault(); var q = two(e); if(!pin.on && Math.abs(q.d / pin.d - 1) > .06){ pin = hold(q); pin.on = 1; }
        if(pin.on) view(P, pin.z * q.d / pin.d, pin.v, q.c); else { var y = (pin.v[1] * P.z - q.c[1]) * P.u; view(P, P.z, pin.v, q.c); y -= P.pg.scrollTop; if(Math.abs(y) > 1) window.scrollBy({top: y, behavior: 'instant'}); } return; }
      if(id !== null && e.cancelable) e.preventDefault(); }, {passive: false});
    ['touchend', 'touchcancel'].forEach(function(n){ c.addEventListener(n, function(e){ if(e.targetTouches.length < 2) stop(); }); });
    // במחשב: Ctrl עם הגלגלת, או שתי אצבעות על משטח המגע
    c.addEventListener('wheel', function(e){ if(e.ctrlKey){ e.preventDefault(); e.stopPropagation(); if(P.act) return; var r = P.pg.getBoundingClientRect(), u = 1 / P.u, m = [(e.clientX - r.left) * u, (e.clientY - r.top) * u], v = at(e); view(P, P.z * Math.exp(-Math.max(-20, Math.min(20, e.deltaY)) * .01), v, m); clearTimeout(wt); wt = setTimeout(function(){ settle(P); }, 180); }
    }, {passive: false});
    c.addEventListener('contextmenu', function(e){ e.preventDefault(); });
    function add(e, a){ var v = at(e), p = a.s.p, n = p.length, x = Math.round(Math.max(0, Math.min(W, v[0])) * 10), y = Math.round(Math.max(0, Math.min(Math.max(P.D.H, P.vh / P.u / P.z), v[1])) * 10), pr = e.pointerType === 'pen' && e.pressure ? e.pressure : .5; if(n && Math.hypot(x - p[n - 3], y - p[n - 2]) < 9 / Math.max(1, P.z)) return;
      a.pr = a.pr == null ? pr : a.pr * .65 + pr * .35; p.push(x, y, Math.round(a.pr * 100)); }
    c.addEventListener('pointerdown', function(e){
      if(e.pointerType === 'pen'){ penAt = Date.now(); penDown = true; if(S.finger && !PHONE) setS({finger: 0}); }
      if(pin || id !== null || (e.button > 0 && e.button !== 5)) return; var v = at(e), hs = inSel(v);
      if(e.pointerType === 'touch' && !hs && (!S.finger || !e.isPrimary || penDown || Date.now() - penAt < 600)) return;
      e.preventDefault(); e.stopPropagation(); id = e.pointerId; down = Date.now(); try { c.setPointerCapture(id); } catch(x){} P.last = Date.now();
      var tool = e.buttons & 32 ? 'era' : S.tool;
      if(hs){ var q = P.sel; P.act = {t: 'move', from: v, dx: q.dx, dy: q.dy, h: hs}; return; }
      if(P.sel){ P.sel = null; draw(P); paintBar(P); if(tool === 'lasso' && e.pointerType === 'touch'){ id = null; return; } }
      if(tool === 'pen' || tool === 'hl'){ var h = tool === 'hl'; P.act = {t: 'pen', n: 0, s: {live: 1, i: uid(), z: znext(), k: h ? 'h' : 'p', c: h ? S.hc : S.c, w: h ? HW[S.hw] : WID[S.w], p: []}}; add(e, P.act); over(P); }
      else if(tool === 'era'){ begin(P); P.act = {t: 'era', at: v}; if(erase(P, v, v)) draw(P); else over(P); }
      else P.act = {t: 'lasso', p: [v]};
      hint(P); });
    c.addEventListener('pointermove', function(e){ if(e.pointerId !== id || !P.act) return; if(e.pointerType === 'pen') penAt = Date.now(); e.preventDefault(); e.stopPropagation(); var a = P.act, v = at(e);
      if(a.t === 'pen' && a.raw) return;
      if(a.t === 'pen' && (!a.hp || Math.hypot(v[0] - a.hp[0], v[1] - a.hp[1]) > 18 / P.z)){ a.hp = v; a.hi = a.s.p.length; clearTimeout(a.ht); a.ht = setTimeout(function(){ if(P.act !== a || a.sc) return; var o = held(a.s.p, a.s.k === 'h', a.hi); if(!o) return; a.raw = a.s.p; a.s.p = flat(o); a.s.g = 1; over(P); }, 380); }
      if(a.t === 'pen'){ var l = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (l.length ? l : [e]).forEach(function(x){ add(x, a); }); if(a.s.k === 'p' && ++a.n % 3 === 0){ var h = scribble(P, a.s, a.sc ? 2 : 3); if(h){ if(!a.sc){ a.sc = 1; begin(P); } P.D.s = P.D.s.filter(function(s){ return !h.has(s); }); draw(P); } }
        live(P); }
      else if(a.t === 'era'){ var hit = erase(P, a.at, v); a.at = v; if(hit) soonDraw(P); else over(P); }
      else if(a.t === 'lasso'){ var z = a.p[a.p.length - 1]; if(Math.hypot(v[0] - z[0], v[1] - z[1]) > 3){ a.p.push(v); over(P); } }
      else { var q = P.sel; if(a.h === 2){ q.f = Math.max(.25, Math.min(4, Math.max((v[0] - q.b[0] - q.dx) / (q.b[2] - q.b[0]), (v[1] - q.b[1] - q.dy) / (q.b[3] - q.b[1])))); } else { q.dx = Math.max(-q.b[0], Math.min(W - q.b[2], a.dx + v[0] - a.from[0])); q.dy = Math.max(-q.b[1], a.dy + v[1] - a.from[1]); } over(P); } });
    function up(e){ if(e.pointerType === 'pen'){ penDown = false; penAt = Date.now(); } if(e.pointerId !== id) return; id = null; var a = P.act; P.act = null; if(!a) return; clearTimeout(a.ht); e.stopPropagation();
      if(a.t === 'pen'){ if(e.type === 'pointercancel' && a.s.p.length < 12){ draw(P); return; } delete a.s.live; var sc = a.s.k === 'p' && !a.raw && scribble(P, a.s, 2); if(!a.sc) begin(P); if(sc || a.sc){ if(sc) P.D.s = P.D.s.filter(function(s){ return !sc.has(s); }); commit(P); draw(P); hint(P); return; } var G = a.raw ? a.s : null, F = a.s; if(G) F = {i: uid(), z: G.z, k: G.k, c: G.c, w: G.w, p: a.raw}; else if(S.sh){ var o = geo(F.p, 0, F.k === 'h'); if(o) G = {i: uid(), z: F.z, k: F.k, c: F.c, w: F.w, p: flat(o), g: 1}; }
        P.D.s.push(F); path(P.cv.getContext('2d'), F, kk(P)); over(P); commit(P);
        if(G){ begin(P); P.D.s = P.D.s.filter(function(s){ return s !== F; }).concat(G); commit(P); draw(P); }      // שני צעדים: "ביטול" מחזיר קודם את מה שצויר ביד
        room(P, bb(G || F)[3]); }
      else if(a.t === 'era'){ commit(P); draw(P); }
      else if(a.t === 'lasso') pick(P, a.p);
      else drop(P); hint(P); }
    c.addEventListener('pointerup', up); c.addEventListener('pointercancel', up);
  }

  // ---------- סרגל הכלים ----------
  var I = {pen: 'M4 20l1-4L16 5l3 3L8 19l-4 1zM14 7l3 3', hl: 'M9 15l-3 3H3l3-5L15 4l5 5-9 8zM12 20h9', era: 'M8 19l-5-5L13 4l7 7-8 8zM8 19h12M8 9l7 7', lasso: 'M12 4c5 0 9 2.5 9 6s-4 6-9 6-9-2.5-9-6 4-6 9-6zM7 15c-2 1-2 4 0 5', un: 'M9 5L4 10l5 5M4 10h10a6 6 0 010 12h-3', re: 'M15 5l5 5-5 5M20 10H10a6 6 0 000 12h3', sh: 'M3 20h9l-4.500-8zM14 4h7v7h-7zM4 8L10 3', fin: 'M9 11V5a1.5 1.5 0 013 0v5l5 1.5c1.5.5 2 1.5 1.7 3L17.5 20H10l-4-6c1-1.5 2-1 3 0z'};
  var NAME = {pen: 'עט', hl: 'מרקר', era: 'מחק', lasso: 'סימון והזזה', un: 'ביטול', re: 'חזרה', fin: 'כתיבה באצבע', sh: 'יישור אוטומטי של קווים וצורות'};
  function el(t, c, x){ var e = document.createElement(t); if(t === 'button') e.type = 'button'; if(c) e.className = c; if(x) e.textContent = x; return e; }
  function ic(k, f){ var b = el('button', 'ink-b'); b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + I[k] + '"/></svg>'; b.title = NAME[k]; b.setAttribute('aria-label', NAME[k]); b.addEventListener('click', f); return b; }
  function mkBar(P){ var b = P.bar = el('div', 'ink-bar'); b.setAttribute('role', 'toolbar'); b.setAttribute('aria-label', 'כלי כתיבה');
    P.t = {}; var g = el('div', 'ink-g'); ['pen', 'hl', 'era', 'lasso'].forEach(function(k){ g.appendChild(P.t[k] = ic(k, function(){ if(P.sel && k !== 'lasso'){ P.sel = null; draw(P); } setS({tool: k}); })); }); b.appendChild(g);
    P.opt = el('div', 'ink-g ink-opt'); b.appendChild(P.opt); var u = el('div', 'ink-g ink-end'); P.t.fin = ic('fin', function(){ setS({finger: S.finger ? 0 : 1}); }); if(!PHONE && navigator.maxTouchPoints) u.appendChild(P.t.fin);
    u.appendChild(P.t.un = ic('un', function(){ step(P, -1); })); u.appendChild(P.t.re = ic('re', function(){ step(P, 1); })); b.appendChild(u);
    var z = el('div', 'ink-g ink-z'), zb = function(t, n, f){ var d = el('button', 'ink-t', t); d.title = n; d.setAttribute('aria-label', n); d.addEventListener('click', f); z.appendChild(d); return d; };
    P.zo = zb('−', 'הקטנת הדף', function(){ zoomTo(P, P.z / 1.25); }); P.zp = zb('100%', 'חזרה לגודל רגיל', function(){ zoomTo(P, 1); }); P.zi = zb('+', 'הגדלת הדף', function(){ zoomTo(P, P.z * 1.25); }); b.insertBefore(z, u); zbar(P);
    P.box.insertBefore(b, P.pg); paintBar(P); }
  function paintBar(P){ if(!P.bar) return; ['pen', 'hl', 'era', 'lasso'].forEach(function(k){ P.t[k].setAttribute('aria-pressed', String(S.tool === k)); }); P.t.fin.setAttribute('aria-pressed', String(!!S.finger)); P.t.un.disabled = !P.un.length; P.t.re.disabled = !P.re.length; P.ov.style.touchAction = S.finger ? 'none' : 'pan-x pan-y';
    var key = P.sel ? 'sel' : [S.tool, S.c, S.w, S.hc, S.hw, S.ew, S.whole, S.sh].join(); if(P.ok === key) return; P.ok = key; var o = P.opt; o.textContent = '';
    var dots = function(cur, f, hl){ Object.keys(COL).forEach(function(c){ var d = el('button', 'ink-c'); d.style.setProperty('--c', hl ? HCOL[c] : COL[c][0]); d.title = hl ? HN[c] : COL[c][1]; d.setAttribute('aria-label', 'צבע ' + d.title); d.setAttribute('aria-pressed', String(cur === c)); d.addEventListener('click', function(){ f(c); }); o.appendChild(d); }); };
    var wid = function(cur, f){ [1, 2, 3].forEach(function(w){ var d = el('button', 'ink-w'); d.style.setProperty('--w', [0, 4, 8, 13][w] + 'px'); d.title = ['', 'דק', 'בינוני', 'עבה'][w]; d.setAttribute('aria-label', 'עובי ' + d.title); d.setAttribute('aria-pressed', String(cur === w)); d.addEventListener('click', function(){ f(w); }); o.appendChild(d); }); };
    var tx = function(t, f, on){ var d = el('button', 'ink-t', t); if(on != null) d.setAttribute('aria-pressed', String(on)); d.addEventListener('click', f); o.appendChild(d); };
    if(P.sel){ tx('מחיקה', function(){ del(P); }); tx('שכפול', function(){ dup(P); }); if(P.sel.s.every(function(s){ return s.k === 'p'; })) dots('', function(c){ drop(P, c); }); }
    else if(S.tool === 'pen'){ dots(S.c, function(c){ setS({c: c}); }); wid(S.w, function(w){ setS({w: w}); }); var sb = ic('sh', function(){ setS({sh: S.sh ? 0 : 1}); }); sb.setAttribute('aria-pressed', String(!!S.sh)); o.appendChild(sb); }
    else if(S.tool === 'hl'){ dots(S.hc, function(c){ setS({hc: c}); }, 1); wid(S.hw, function(w){ setS({hw: w}); }); }
    else if(S.tool === 'era'){ wid(S.ew, function(w){ setS({ew: w}); }); tx('למחוק קו שלם', function(){ setS({whole: S.whole ? 0 : 1}); }, !!S.whole); }
    else o.appendChild(el('span', 'ink-tip', 'מקיפים בעט מה שרוצים להזיז')); }

  // ---------- הדף עצמו ----------
  function mkPad(b, id){ var P = {id: id, el: b, un: [], re: [], rev: 0, base: 0, sel: null, act: null, z: 1, ox: 0, oy: 0}; P.D = fresh(P); P.D.H = idx[id] || MIN; P.name = 'דף מחברת'; PADS[id] = P;
    var x = P.box = el('div', 'ink'); P.pg = el('div', 'ink-pg'); P.cv = el('canvas'); P.ov = el('canvas'); P.cv.width = P.cv.height = P.ov.width = P.ov.height = 1; P.ov.setAttribute('role', 'img'); P.ov.setAttribute('aria-label', 'דף מחברת לכתיבת הפתרון'); P.hint = el('span', 'ink-hint', TAB ? 'אפשר לפתור כאן עם העט' : 'אפשר לפתור כאן'); P.pg.dir = 'ltr'; P.hint.dir = 'rtl'; P.wr = el('div'); P.vw = el('div', 'ink-vw'); P.pg.appendChild(P.wr); P.wr.appendChild(P.vw); P.vw.appendChild(P.cv); P.vw.appendChild(P.ov); P.vw.appendChild(P.hint); P.hint.hidden = !!idx[id]; x.appendChild(P.pg);
    P.ft = el('div', 'ink-ft'); P.ft.hidden = !idx[id]; var aq = el('button', '', '✨ לשאול את Gemini על מה שכתבתי'); aq.addEventListener('click', function(){ if(window.amAskInk) window.amAskInk(b); }); P.ft.appendChild(aq);
    var mr = el('button', '', '+ עוד שורות'); mr.addEventListener('click', function(){ if(P.D.H >= MAX){ say(P, 'הדף הגיע לאורך המרבי.'); return; } P.D.H = Math.min(MAX, Math.max(P.D.H, Math.ceil(P.vh / P.u / P.z / LINE) * LINE) + GROW); P.dirty = true; P.rev++; P.more = 1; size(P); draw(P); later(P); if(!P.full) P.pg.scrollTo({top: P.pg.scrollHeight, behavior: 'smooth'}); }); P.ft.appendChild(mr);
    P.al = el('button'); P.al.hidden = true; P.al.addEventListener('click', function(){ P.full = !P.full; P.more = 0; if(P.full) P.pg.scrollTop = 0; size(P); draw(P); if(!P.full && P.box.getBoundingClientRect().top < 0) b._ink && BTN[id].scrollIntoView({block: 'start'}); }); P.ft.appendChild(P.al); x.appendChild(P.ft);
    P.msg = el('p', 'ink-msg'); P.msg.setAttribute('role', 'status'); P.msg.hidden = true; x.appendChild(P.msg);
    b.insertBefore(x, b.querySelector(':scope > .sample-btn')); size(P); wire(P); see.observe(x); return P; }
  // רק דפים שקרובים למסך תופסים זיכרון
  var see = new IntersectionObserver(function(es){ es.forEach(function(e){ var P = PADS[e.target.parentNode && e.target.parentNode._ink]; if(!P) return;
    if(e.isIntersecting && !P.live){ P.live = true; if(!P.bar) mkBar(P); size(P); draw(P); read(P); } else if(!e.isIntersecting && P.live && !P.act){ if(P.dirty) save(P); P.live = false; P.cv.width = P.cv.height = P.ov.width = P.ov.height = 1; } }); }, {rootMargin: '500px 0px'});
  function init(){
    [].forEach.call(document.querySelectorAll('.box.sample'), function(b){ var s = b.querySelector(':scope > .sample-btn'); if(!s || !b.id || !b.querySelector('.sample-q')) return; var id = ('ink-' + L + '-' + b.id.replace(/-sample$/, '')).slice(0, 40); b._ink = id;
      btn(b, id); });
    window.addEventListener('am-chats', function(e){ var got = e.detail.filter(function(i){ return i.indexOf('ink-' + L + '-') === 0; }); if(!got.length) return;
      got.forEach(function(id){ var P = PADS[id]; if(P){ read(P); return; } get(id).then(function(c){ idx = load(IDX, {}); if(c && c.s && c.s.length) idx[id] = c.H; else delete idx[id]; put(IDX, idx); label(id); }); }); });
    // בזמן כתיבה לא יוצאים מהשאלה בטעות: החלקה מקצה המסך ("אחורה" של הדפדפן), או כף יד שנוגעת בקישור
    var used0 = 0, open1 = function(){ return Object.keys(PADS).some(function(k){ var q = PADS[k]; if(q.box.hidden) return false; var r = q.box.getBoundingClientRect(); return r.height && r.bottom > 0 && r.top < innerHeight; }); };
    ['pointerdown', 'pointermove', 'pointerup'].forEach(function(n){ document.addEventListener(n, function(e){ if(e.target.closest && e.target.closest('.ink') && (n !== 'pointermove' || e.buttons)){ used0 = Date.now(); } }, true); });
    document.addEventListener('touchstart', function(e){ var t = e.touches[0]; if(e.touches.length === 1 && t.touchType !== 'stylus' && (t.clientX < 26 || t.clientX > innerWidth - 26) && e.cancelable && !e.target.closest('a, button, input, textarea') && open1()) e.preventDefault(); }, {passive: false});
    // גם גלילה בתוך המחברת נחשבת שימוש
    ['scroll', 'touchmove'].forEach(function(n){ document.addEventListener(n, function(e){ var t = e.target; if(t && t.closest && t.closest('.ink')){ used0 = Date.now(); } }, {capture: true, passive: true}); });
    document.addEventListener('click', function(e){ if(e.pointerType === 'touch' && !e.target.closest('.ink') && (penDown || Date.now() - penAt < 1000 || Date.now() - used0 < 400)){ e.preventDefault(); e.stopPropagation(); return; } }, true);
    // בזמן עבודה במחברת גם "אחורה" של הדפדפן לא מוציא מהשאלה (sync.js)
    window.amBusy = function(){ return Date.now() - used0 < 8000 && open1(); }; guard = function(){ if(window.amHold) amHold(); };
    var rz = 0; window.addEventListener('resize', function(){ clearTimeout(rz); rz = setTimeout(function(){ Object.keys(PADS).forEach(function(k){ if(PADS[k].live){ size(PADS[k]); draw(PADS[k]); } }); }, 150); });
    document.addEventListener('visibilitychange', function(){ if(document.visibilityState === 'hidden') flush(); }); window.addEventListener('pagehide', flush);
    document.addEventListener('keydown', function(e){ if(!(e.ctrlKey || e.metaKey) || e.altKey || !/^[zyZY]$/.test(e.key) || /^(INPUT|TEXTAREA)$/.test((document.activeElement || {}).tagName)) return; var P = Object.keys(PADS).map(function(k){ return PADS[k]; }).filter(function(p){ return p.live && p.last; }).sort(function(a, b){ return b.last - a.last; })[0]; if(!P) return; var r = P.box.getBoundingClientRect(); if(r.bottom < 0 || r.top > innerHeight) return; e.preventDefault(); step(P, e.shiftKey || /y/i.test(e.key) ? 1 : -1); });
  }
  function get(id){ return tx('readonly', function(o, r){ o.get(id).onsuccess = function(e){ r.v = e.target.result; }; }); }
  var BTN = {}, guard = function(){};
  function label(id){ var o = BTN[id], P = PADS[id]; if(!o) return; var op = !!P && !P.box.hidden; o.setAttribute('aria-expanded', String(op)); o.textContent = op ? '✏️ לסגור את המחברת' : idx[id] ? '✏️ לפתוח את המחברת · כבר כתבת כאן' : '✏️ לפתוח את המחברת'; }
  function btn(b, id){ var o = BTN[id] = el('button', 'ink-open'); b.insertBefore(o, b.querySelector(':scope > .sample-btn')); label(id);
    o.addEventListener('click', function(){ var P = PADS[id]; if(!P) mkPad(b, id); else { P.box.hidden = !P.box.hidden; if(P.box.hidden && P.dirty) save(P); } label(id); if(!PADS[id].box.hidden) guard(); }); }
  // התמונה של הדף, לבדיקת הפתרון עם Gemini
  window.amInk = {has: function(b){ return !!(b._ink && idx[b._ink]); },
    image: function(b){ var P = PADS[b._ink]; return (P && (P.live || P.dirty) ? Promise.resolve(P.D) : get(b._ink)).then(function(c){ P = {D: c || {s: []}}; if(!P.D.s.length) return null; var y = 0; P.D.s.forEach(function(s){ y = Math.max(y, bb(s)[3]); }); y = Math.min(P.D.H, y + 40); var k = Math.min(1.5, 3000 / y), c = el('canvas'); c.width = W * k; c.height = Math.ceil(y * k); var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); P.D.s.forEach(function(s){ path(g, s, k); }); return c.toDataURL('image/jpeg', .85).split(',')[1]; }); },
    flush: flush, pads: PADS};

  var css = el('style'); css.textContent = `
  .ink-open{ display:block; width:fit-content; min-height:44px; margin:0 0 12px; padding:0 18px; border:1px solid #3A5F86; border-radius:10px; background:#fff; color:#1E3A5F; font:inherit; font-weight:700; cursor:pointer; } .ink-open:focus-visible{ outline:3px solid #A8C4E2; outline-offset:2px; } .ink[hidden]{ display:none; }
  html{ overscroll-behavior-x:none; }
  .ink{ margin:0 0 24px; border:1px solid #C9D6E4; border-radius:12px; background:#fff; -webkit-user-select:none; user-select:none; -webkit-touch-callout:none; }
  .ink-bar{ position:sticky; top:var(--top-h,0); z-index:5; display:flex; flex-wrap:wrap; align-items:center; gap:4px 8px; padding:6px 8px; border-bottom:1px solid #DDE4EC; border-radius:12px 12px 0 0; background:#F7F9FB; }
  .ink-g{ display:flex; align-items:center; gap:2px; } .ink-z{ margin-inline-start:auto; direction:ltr; } .ink-bar .ink-z button{ padding:0 4px; font-size:1.35rem; } .ink-bar .ink-z button:nth-child(2){ min-width:46px; font-size:.85rem; }
  .ink-bar button{ display:grid; place-items:center; min-width:38px; height:44px; padding:0; border:0; border-radius:8px; background:transparent; color:#33475B; cursor:pointer; font:600 .92rem/1 inherit; font-family:inherit; touch-action:manipulation; }
  .ink-bar svg{ width:23px; height:23px; fill:none; stroke:currentColor; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round; }
  .ink-b[aria-pressed=true]{ background:#DCE7F2 !important; color:#1E3A5F !important; } .ink-bar button:disabled{ opacity:.35; cursor:default; } .ink-bar button:focus-visible{ outline:2px solid #3A5F86; outline-offset:-2px; }
  .ink-bar .ink-c{ min-width:30px; } .ink-c::before{ content:''; width:20px; height:20px; border-radius:50%; background:var(--c); box-shadow:0 0 0 1px rgba(30,50,70,.18); } .ink-c[aria-pressed=true]::before{ box-shadow:0 0 0 2px #F7F9FB,0 0 0 4px #3A5F86; }
  .ink-bar .ink-w{ min-width:30px; } .ink-w::before{ content:''; width:var(--w); height:var(--w); border-radius:50%; background:#7C8A99; } .ink-w[aria-pressed=true]::before{ background:#1E3A5F; } .ink-w[aria-pressed=true]{ background:#DCE7F2 !important; }
  .ink-bar .ink-t{ padding:0 12px; } .ink-t[aria-pressed=true]{ background:#DCE7F2 !important; color:#1E3A5F; } .ink-tip{ padding:0 8px; font-size:.92rem; color:#5B6B7C; }
  .ink-pg{ position:relative; overflow:auto; overscroll-behavior-x:none; scrollbar-width:thin; overflow-anchor:none; background:#EDF1F5; container-type:inline-size; }
  .ink-vw{ position:sticky; top:0; left:0; overflow:hidden; }
  .ink-vw::before{ content:''; position:absolute; inset:0 var(--x,0%); background:repeating-linear-gradient(transparent 0 calc(5.2cqw*var(--z,1) - 1px),#DFE7EF calc(5.2cqw*var(--z,1) - 1px) calc(5.2cqw*var(--z,1))) 0 var(--y,0) / 100% calc(5.2cqw*var(--z,1)) #fff; }
  .ink-vw canvas{ position:absolute; left:0; top:0; max-width:none; } .ink-vw canvas + canvas{ cursor:crosshair; }
  .ink-hint{ position:absolute; inset-inline-start:20px; top:1.4cqw; font-size:.95rem; line-height:1.4; color:#7C8A99; pointer-events:none; } .ink-hint[hidden],.ink-msg[hidden]{ display:none; }
  .ink-ft{ display:flex; flex-wrap:wrap; gap:8px; padding:8px 12px; border-top:1px solid #DDE4EC; } .ink-ft[hidden],.ink-ft button[hidden]{ display:none; } .ink-ft button{ min-height:44px; padding:0 14px; border:1px solid #CBD5DF; border-radius:10px; background:#fff; color:#1E3A5F; font:600 .95rem/1.2 inherit; font-family:inherit; cursor:pointer; }
  .ink-msg{ margin:0; padding:8px 16px; color:#9A3412; font-size:.92rem; }
  @media (max-width:560px){ .ink-bar{ gap:2px 4px; padding:4px; }   .ink-opt{ order:3; flex:1 0 100%; } .ink-bar .ink-b{ min-width:35px; } .ink-g{ gap:0; } .ink-bar .ink-z button{ min-width:32px; } .ink-bar .ink-z button:nth-child(2){ display:none; } }
  @media print{ .ink,.ink-open{ display:none !important; } }`; document.head.appendChild(css);
  init();
})();
