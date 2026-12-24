// חלוקת הסעיפים לימים לפי מה שסומן - חישוב אחד ללוח הלמידה (plan_assets.html) ולכרטיס "היום" בדף הבית (hub_template.html).
// Ls = {C: ימי הלמידה של הקורס, A: ...}, וכל אחד: [{date, secs: [{id, min, nv, q: [שאלות החובה]}]}]. מחזיר לכל קורס {תאריך: [מזהים לפי הסדר]}.
// הכללים:
// 1. מה שסומן "בוצע" מופיע רק ביום שבו סומן, ולעולם לא בתוכנית של היום או של יום עתידי.
// 2. היום של היום לא משתנה אחרי שהוא הוצג פעם אחת (snap), חוץ ממה שסומן "לא בוצע".
// 3. כל השאר מתחלק על ימי הלמידה הבאים לפי הסדר, כך שכל הימים מסתיימים בערך באותה שעה - כולל המבחנים והמשימות של אותו יום (fix = {תאריך: דקות}).
// 4. סעיף שמבחן צריך (due = {סעיף: תאריך המבחן}) נכנס לפני המבחן, אם זה לא מאריך את היום ביותר מ-25 דקות.
// nv = רשות: אם לא סומן הוא נשאר ביום שלו ולא עובר הלאה, אלא אם סומן "לא בוצע".
// snap = {תאריך: [מה שהופיע בלוח באותו יום]}. out.ghosts = {תאריך: [מה שהיה באותו יום ועבר ליום אחר]}.
function amPlanBoth(Ls, fix, due, done, today, cut, snap){
  var res = {}, st = {}, keep = {}, BR = 1.125;      // 10 דקות הפסקה על כל 80 דקות למידה
  snap = snap || {};
  Object.keys(Ls).forEach(function(k){
    var L = Ls[k], out = res[k] = {}, all = [], order = {}, un = [];
    out.ghosts = {};
    L.forEach(function(d){ out[d.date] = []; d.secs.forEach(function(s){ order[s.id] = all.length; all.push({id: s.id, nv: s.nv, day: d.date, m0: s.min, m: amPlanMin(s, done), mv: done[amMoveKey(s.id)] || ''}); }); });
    var dates = L.map(function(d){ return d.date; }); if(!dates.length) return;
    var last = function(lim, strict){ var r = null; dates.forEach(function(x){ if(strict ? x < lim : x <= lim) r = x; }); return r; };
    var shown = function(id){ var r = null; dates.forEach(function(d){ if(d < cut && (snap[d] || []).indexOf(id) >= 0) r = d; }); return r; };
    var frozen = cut === today && out[today] && snap[today] ? today : '';
    var at = function(d, s, m){ out[d].push(s.id); if(d >= cut) keep[d] = (keep[d] || 0) + m; };
    all.forEach(function(s){
      var v = done[s.id], sk = !v && done[s.id.replace('-sec-', '-skip-')];
      if(sk) return at(out[sk] ? sk : s.day, s, s.m0);
      if(!v){
        var home = s.nv ? shown(s.id) || (s.day < cut && !snap[s.day] ? s.day : null) : null;
        if(home && home > s.mv) return at(home, s, s.m);
        if(frozen && s.mv < today && snap[today].indexOf(s.id) >= 0) return at(today, s, s.m);
        return un.push(s);
      }
      var to = typeof v === 'string' ? (v === today ? (out[today] ? today : last(today)) : last(v < today ? v : today, v >= today))
        : s.day < today ? s.day : last(today, true);
      at(to === null || !out[to] ? dates[0] : to, s, s.m0);
    });
    var win = dates.filter(function(d){ return d >= cut && d !== frozen; });
    st[k] = {un: un, win: win.length ? win : [dates[dates.length - 1]], order: order, all: all, dates: dates};
  });
  var ks = Object.keys(st).sort(function(a, b){ var x = st[a].win, y = st[b].win; x = x[x.length - 1]; y = y[y.length - 1]; return x < y ? -1 : x > y ? 1 : a < b ? -1 : 1; });
  var D = {}; ks.forEach(function(k){ st[k].win.forEach(function(d){ D[d] = 1; }); }); D = Object.keys(D).sort();
  var sum = function(xs){ return xs.reduce(function(a, x){ return a + x; }, 0); }, left = function(k){ return sum(st[k].un.map(function(s){ return s.m; })); };
  var busy = function(d){ return (fix[d] || 0) + (keep[d] || 0) * BR; };
  D.forEach(function(d, n){
    // השעה המשותפת שבה כל הימים שנשארו מסתיימים: lo..hi = דקות עבודה ביום
    var rest = D.slice(n), need = sum(ks.map(left)), lo = 0, hi = 5000, i, mid, T = {};
    for(i = 0; i < 30; i++){ mid = (lo + hi) / 2; if(sum(rest.map(function(x){ return Math.max(0, mid - busy(x)) / BR; })) < need) lo = mid; else hi = mid; }
    rest.forEach(function(x){ T[x] = Math.max(0, hi - busy(x)) / BR; });
    var used = 0;
    ks.forEach(function(k, kn){
      var S = st[k], w = S.win.filter(function(x){ return x >= d; }); if(w[0] !== d) return;
      var other = ks.slice(kn + 1).some(function(o){ return st[o].un.length && st[o].win.indexOf(d) >= 0; });
      var tot = sum(w.map(function(x){ return T[x]; })), goal = !other ? T[d] - used : tot ? left(k) * T[d] / tot : left(k) / w.length;
      var ok = S.un.filter(function(s){ return s.mv < d; }), force = -1, acc = 0, take = [];
      ok.forEach(function(s, x){ if(due[s.id] && due[s.id] <= d) force = x; });
      ok.every(function(s, x){ if(w.length === 1 || acc + s.m / 2 <= goal || (x <= force && acc + s.m <= goal + 25)){ take.push(s); acc += s.m; return true; } return false; });
      if(w.length === 1) take = S.un.slice();
      take.forEach(function(s){ res[k][d].push(s.id); }); S.un = S.un.filter(function(s){ return take.indexOf(s) < 0; }); used += acc;
    });
  });
  ks.forEach(function(k){
    var S = st[k], out = res[k];
    S.dates.forEach(function(d){
      var was = d < cut ? snap[d] || S.all.filter(function(s){ var v = done[s.id]; return s.day === d && !done[s.id.replace('-sec-', '-skip-')] && (!v || (typeof v === 'string' && v > d)); }).map(function(s){ return s.id; })
        : S.all.filter(function(s){ return s.mv === d && !done[s.id]; }).map(function(s){ return s.id; });
      var g = was.filter(function(id){ return id in S.order && out[d].indexOf(id) < 0; }); if(g.length) out.ghosts[d] = g; });
    S.dates.forEach(function(d){ out[d].sort(function(a, b){ return S.order[a] - S.order[b]; }); });
  });
  return res;
}
// הדקות של המבחנים והמשימות בכל יום. ts = [{id, m, test, empty, r}]; מבחן ששייך ליום אחר נספר ביום שאליו עבר
function amPlanFix(ts, done, dates, cut){
  var f = {};
  ts.forEach(function(t){ var mv = done[amMoveKey(t.id)], d = t.test ? (t.empty ? t.id.slice(0, 10) : amTestDay(t.id, t.r, dates, cut, mv)) : amTaskDay(t.id, done[t.id], mv, dates, cut); f[d] = (f[d] || 0) + t.m + 10; });
  return f;
}
// לכל סעיף: היום של המבחן הראשון שצריך אותו. ts = [{id, r, need: [סעיפים]}]
function amPlanDue(ts, done, dates, cut){
  var u = {};
  ts.forEach(function(t){ if(t.r || !t.need) return; var d = amTestDay(t.id, null, dates, cut, done[amMoveKey(t.id)]); t.need.forEach(function(x){ if(!u[x] || d < u[x]) u[x] = d; }); });
  return u;
}
// המפתח של הסימון "לא בוצע, להעביר": C-move-<סעיף>, ובמבחן / שיעורי בית mv:<מזהה>
function amMoveKey(id){ return /-sec-/.test(id) ? id.replace('-sec-', '-move-') : 'mv:' + id; }
// הזמן של סעיף שחלק משאלות החובה בו כבר נפתרו
function amPlanMin(s, done){
  var q = s.q || [], n = q.filter(function(x){ return done[x]; }).length;
  return done[s.id] || !q.length ? s.min : Math.max(10, Math.round(s.min * (1 - 0.5 * n / q.length) / 5) * 5);
}
// באיזה יום מופיע מבחן: מה שלא נעשה בזמן עובר ליום הלמידה הבא; מה שנעשה באיחור נשאר ביום שבו נעשה. r = תוצאת המבחן, dates = ימי הלוח.
function amTestDay(key, r, dates, cut, mv){
  var orig = key.slice(0, 10), d, iso, home = null;
  if(!r){ home = orig >= cut ? orig : dates.filter(function(x){ return x >= cut; })[0] || orig;
    return mv && mv >= home ? dates.filter(function(x){ return x > mv; })[0] || home : home; }
  d = new Date(r.first || r.at); iso = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
  dates.forEach(function(x){ if(x <= iso) home = x; });
  return home && home > orig ? home : orig;
}
// שיעורי בית ושאר המשימות שקבועות ליום: עוברות רק אם סומן "לא בוצע, להעביר". v = הסימון שבוצעו (תאריך)
function amTaskDay(id, v, mv, dates, cut){
  var orig = id.slice(0, 10), home = orig; if(!mv || mv < orig) return orig;
  if(typeof v === 'string'){ dates.forEach(function(x){ if(x <= v) home = x; }); return home > orig ? home : orig; }
  return v ? orig : dates.filter(function(x){ return x > mv && x >= cut; })[0] || orig;
}
// איפה בתוך היום מופיע מבחן שעבר ליום אחר: מיד אחרי הסעיף האחרון שהמבחן צריך ונלמד באותו יום.
// need = הסעיפים שהמבחן בודק, ids = הסעיפים של אותו יום לפי הסדר, nv = סעיפי רשות. מחזיר מזהה סעיף, '' = הכול כבר נלמד קודם (לפני הלמידה), null = חסר סעיף שעוד לא נלמד (בסוף היום).
function amTestAfter(need, ids, done, nv){
  var at = ids.filter(function(id){ return need.indexOf(id) >= 0; }).pop();
  if(need.some(function(id){ return ids.indexOf(id) < 0 && !done[id] && !nv[id]; })) return null;
  return at || '';
}
