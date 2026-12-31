// חלוקת הסעיפים לימים לפי מה שסומן - חישוב אחד ללוח הלמידה (plan_assets.html) ולכרטיס "היום" בדף הבית (hub_template.html).
// Ls = {C: ימי הלמידה של הקורס, A: ...}, וכל אחד: [{date, secs: [{id, min, nv, q: [שאלות החובה]}]}]. מחזיר לכל קורס {תאריך: [מזהים לפי הסדר]}.
// הכללים:
// 1. מה שסומן "בוצע" מופיע רק ביום שבו סומן, ולעולם לא בתוכנית של היום או של יום עתידי.
// 2. היום של היום לא משתנה אחרי שהוא הוצג פעם אחת (snap), חוץ ממה שסומן "לא בוצע".
// 3. כל השאר מתחלק על ימי הלמידה הבאים לפי הסדר, כך שכל הימים מסתיימים בערך באותה שעה - כולל המבחנים והמשימות של אותו יום (fix = {תאריך: דקות}).
// 4. סעיף שמבחן צריך (due = {סעיף: תאריך המבחן}) נכנס לפני המבחן, אם זה לא מאריך את היום ביותר מ-10 דקות (אחרת המבחן נדחה ליום של הסעיף).
// nv = רשות: אם לא סומן הוא נשאר ביום שלו ולא עובר הלאה, אלא אם סומן "לא בוצע".
// snap = {תאריך: [מה שהופיע בלוח באותו יום]}. out.ghosts = {תאריך: [מה שהיה באותו יום ועבר ליום אחר]}.
// הימים האחרונים (amLate) נשארים בלי למידה חדשה. רק מה שלא הספיקו עד אז עובר אליהם
function amLate(k, d){ return d > (k === 'C' ? '2027-01-12' : '2027-01-11'); }
function amPlanBoth(Ls, fix, due, done, today, cut, snap){
  var res = {}, st = {}, keep = {}, BR = 1.16;      // כולל ההפסקות: 10 דקות בערך על כל שעה של למידה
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
    var win = dates.filter(function(d){ return d >= cut && d !== frozen; }), w1 = win.filter(function(d){ return !amLate(k, d); }); if(w1.length) win = w1;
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
      ok.every(function(s, x){ if(w.length === 1 || acc + s.m / 2 <= goal || (x <= force && acc + s.m <= goal + 10)){ take.push(s); acc += s.m; return true; } return false; });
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
// ---------- הלוח מסתדר מחדש רק בשקלול (או ביום חדש) ----------
// studyPlan_v2:plan = {היום: [זמן, "מזהה|מזהה~20261231|R~<מבחן>"]} = הסימונים כפי שהיו בשקלול האחרון. לפיהם מחשבים מה מופיע בכל יום,
// וכל מה שסומן אחר כך מוצג מסומן במקומו ולא מזיז כלום. בלי רשומה להיום - לפי הסימונים עכשיו.
function amPlanPack(done, res){
  return Object.keys(done).filter(function(id){ return done[id] && !/-learn$|:r\d+$|^clr:|^__/.test(id); }).sort().map(function(id){ return id + (typeof done[id] === 'string' ? '~' + done[id].replace(/-/g, '') : ''); })
    .concat(Object.keys(res).sort().map(function(k){ return 'R~' + k; })).join('|');
}
function amPlanOpen(rec, done, res){
  if(!rec) return {done: done, res: res}; var D = {}, R = {};
  rec[1].split('|').forEach(function(x){ if(!x) return; var i = x.indexOf('~'); if(/^[LGTV]~/.test(x)) return; if(x.slice(0, 2) === 'R~'){ var k = x.slice(2); if(res[k]) R[k] = res[k]; return; }
    if(i < 0) D[x] = 1; else { var v = x.slice(i + 1); D[x.slice(0, i)] = v.slice(0, 4) + '-' + v.slice(4, 6) + '-' + v.slice(6); } });
  return {done: D, res: R};
}
// הסידור עצמו נשמר יחד עם השקלול (L = הסעיפים של כל יום, G = מה שהיה ביום ועבר, T = היום של כל מבחן), ולכן כל פתיחה וכל מכשיר מציגים בדיוק אותו לוח
function amLayPack(both){
  var o = []; ['C', 'A'].forEach(function(k){ var b = both[k]; if(!b) return; Object.keys(b).sort().forEach(function(d){ if(d !== 'ghosts' && b[d].length) o.push(['L', k, d].concat(b[d]).join('~')); });
    Object.keys(b.ghosts || {}).sort().forEach(function(d){ o.push(['G', k, d].concat(b.ghosts[d]).join('~')); }); });
  Object.keys(both.tests).sort().forEach(function(t){ o.push(['T', t, both.tests[t]].join('~')); }); o.push('V~2'); return o.join('|');      // V = גרסת החלוקה: סידור ששמור לפי חלוקה ישנה מחושב מחדש
}
// null = אין סידור שמור, או שהאתר התעדכן ויש בו סעיפים או מבחנים שלא היו
function amLayOpen(rec, Ls, ts){
  if(!rec || !/(^|\|)L~/.test(rec[1]) || !/(^|\|)V~2(\||$)/.test(rec[1])) return null; var out = {tests: {}}, seen = {}, n = 0, ok = true;
  Object.keys(Ls).forEach(function(k){ out[k] = {ghosts: {}}; Ls[k].forEach(function(d){ out[k][d.date] = []; d.secs.forEach(function(s){ seen[s.id] = 0; n++; }); }); });
  rec[1].split('|').forEach(function(x){ var a = x.split('~'); if(a[0] === 'T'){ out.tests[a[1]] = a[2]; return; } if(a[0] !== 'L' && a[0] !== 'G') return;
    if(!out[a[1]] || (a[0] === 'L' && !out[a[1]][a[2]])){ ok = false; return; } var ids = a.slice(3); if(a[0] === 'G'){ out[a[1]].ghosts[a[2]] = ids.filter(function(i){ return i in seen; }); return; }
    ids.forEach(function(i){ if(seen[i] !== 0){ ok = false; return; } seen[i] = 1; n--; out[a[1]][a[2]].push(i); }); });
  return ok && !n && ts.every(function(t){ return !t.test || out.tests[t.id]; }) ? out : null;
}
// הלוח המלא: סעיפים + מבחנים + משימות. ts = [{id, m: דקות, test, empty, r: תוצאה, need: [סעיפים שהמבחן בודק]}]. מחזיר {C, A: כמו amPlanBoth, tests: {מבחן: היום שלו}}
// מבחן אף פעם לא לפני הסעיפים שהוא בודק: אם סעיף נדחה, גם המבחן נדחה ליום של הסעיף.
// מבחנים שעברו מיום אחר מתפזרים על הימים הבאים (עד 100 דקות ביום, ועד 240 דקות מבחנים בסך הכול), ולא נערמים כולם ביום אחד.
function amPlanAll(Ls, ts, done, dates, today, cut, snap){
  var base = {}, day = {}, min = {}, open = [], nv = {}, both, n, LIM = 100, ALL = 240, lastL = '';
  var LEFT = 0; Object.keys(Ls).forEach(function(k){ Ls[k].forEach(function(d){ d.secs.forEach(function(s){ if(!done[s.id] && !done[s.id.replace('-sec-', '-skip-')] && (!s.nv || d.date >= cut || done[amMoveKey(s.id)]) && !(cut === today && (snap[today] || []).indexOf(s.id) >= 0 && dates.indexOf(today) >= 0)) LEFT += amPlanMin(s, done); }); }); });      // כמה דקות למידה נשארו
  var shownT = cut === today && snap[today] && dates.indexOf(today) >= 0 ? snap[today] : null, hadT = shownT && shownT.some(function(x){ return /^T-/.test(x); });
  Object.keys(Ls).forEach(function(k){ Ls[k].forEach(function(d){ if(d.date > lastL && !amLate(k, d.date)) lastL = d.date; d.secs.forEach(function(s){ if(s.nv) nv[s.id] = 1; }); }); });
  if(lastL < cut) lastL = dates[dates.length - 1];
  ts.forEach(function(t){
    var mv = done[amMoveKey(t.id)], orig = t.id.slice(0, 10), d;
    if(t.test && !t.empty && !t.r){
      min[t.id] = d = amTestDay(t.id, null, dates, cut, mv);
      open.push({id: t.id, m: t.m, big: t.big, orig: orig, need: t.need || [], keep: d === today && d !== orig && shownT && (!hadT || shownT.indexOf('T-' + t.id) >= 0)}); return; }
    d = !t.test ? amTaskDay(t.id, done[t.id], mv, dates, cut) : t.empty ? orig : amTestDay(t.id, t.r, dates, cut, mv);
    if(t.test) day[t.id] = d; base[d] = (base[d] || 0) + t.m + 10;
  });
  open.sort(function(a, b){ return a.orig < b.orig ? -1 : a.orig > b.orig ? 1 : 0; });
  var assign = function(){
    var own = Object.assign({}, base), ext = {};
    open.forEach(function(t){ if(min[t.id] === t.orig || (t.keep && min[t.id] === today)){ day[t.id] = min[t.id]; own[day[t.id]] = (own[day[t.id]] || 0) + t.m + 10; } });
    open.forEach(function(t){ if(min[t.id] === t.orig || (t.keep && min[t.id] === today)) return;
      var c = dates.filter(function(d){ return d >= min[t.id] && !(shownT && d === today); }), all = function(d){ return (own[d] || 0) + (ext[d] || 0) + t.m + 10; };
      var d = c.filter(function(x){ return all(x) <= ALL && (!ext[x] || ext[x] + t.m + 10 <= LIM); })[0];
      if(!d) (c.filter(function(x){ return x <= lastL; }).length ? c.filter(function(x){ return x <= lastL; }) : c).forEach(function(x){ if(!d || all(x) < all(d)) d = x; });
      day[t.id] = d = d || min[t.id]; ext[d] = (ext[d] || 0) + t.m + 10; });
    var f = Object.assign({}, own); Object.keys(ext).forEach(function(d){ f[d] = (f[d] || 0) + ext[d]; });
    // הימים האחרונים, שאין בהם למידה: מבחנים יומיים עוברים אליהם, עד שהם נגמרים בערך באותה שעה כמו שאר הימים (בקשה מ-1.1)
    var W = dates.filter(function(d){ return d >= cut && d <= lastL && !(shownT && d === today); }), Z = dates.filter(function(d){ return d > lastL && d >= cut; }), sum = function(){ return (LEFT * 1.16 + W.reduce(function(a, d){ return a + (f[d] || 0); }, 0)) / W.length; };
    if(W.length && Z.length) for(var g = 0; g < 40; g++){
      var z = Z.slice().sort(function(a, b){ return (f[a] || 0) - (f[b] || 0) || (a < b ? -1 : 1); })[0], gap = sum() - (f[z] || 0);
      var c = open.filter(function(t){ return !t.big && day[t.id] <= lastL && !(shownT && day[t.id] === today) && t.m + 10 <= gap * 1.1; }).sort(function(a, b){ return day[a.id] < day[b.id] ? 1 : day[a.id] > day[b.id] ? -1 : b.m - a.m; })[0];
      if(!c) break; f[day[c.id]] -= c.m + 10; day[c.id] = z; f[z] = (f[z] || 0) + c.m + 10; }
    return f;
  };
  // היום של הסעיף האחרון שהמבחן צריך ועוד לא נלמד
  var learnt = function(t){ var r = ''; Object.keys(Ls).forEach(function(k){ dates.forEach(function(d){ (both[k][d] || []).forEach(function(id){
    if(d > r && !done[id] && !nv[id] && t.need.indexOf(id) >= 0) r = d; }); }); }); return r; };
  for(n = 0; n < 8; n++){
    var f = assign(), due = {}, late = false;
    open.forEach(function(t){ t.need.forEach(function(x){ if(!due[x] || day[t.id] < due[x]) due[x] = day[t.id]; }); });
    both = amPlanBoth(Ls, f, due, done, today, cut, snap);
    open.forEach(function(t){ var l = learnt(t); if(l > day[t.id]){ min[t.id] = l; late = true; } });
    if(!late) break;
  }
  open.forEach(function(t){ var l = learnt(t); if(l > day[t.id]) day[t.id] = l; });
  both.tests = day; return both;
}
// שאלה שהציון האחרון שלה במבחן פחות מ-70 חוזרת במבחן יומי של אותו קורס, 3 ימים אחרי ההגשה או במבחן הראשון שאחרי זה (עד 4 חוזרות במבחן, השאר במבחן שאחריו).
// T = {מבחן: {subj, kind, items}}. kind: daily / exam (מבחן מלא, לא מוסיפים לו) / back (מבחן יומי בסוף הלוח, רק משאלות שחזרו) / old (מבחן טעויות ישן שהוגש).
// היום שבו נעשה משהו: יום הלימוד מתחיל ב-6:00 בבוקר. מה שנעשה לפני שהכלל הזה נכנס (31.12.2026) נשאר בתאריך שלו
function amDay(t){ return new Date(t < 1798720000000 ? t : t - 216e5); }
// מחזיר {מבחן: [{id, from: תאריך הטעות}]}. במבחן שכבר הוגש - מה שהיה בו בפועל, מעבר לשאלות הקבועות שלו.
function amBack(T, res, today){
  var GAP = 3, CAP = 4, FROM = '2026-12-28', out = {}, last = {}, known = {};
  var iso = function(d){ return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); };
  Object.keys(T).forEach(function(k){ T[k].items.forEach(function(id){ known[T[k].subj + id] = 1; }); });
  Object.keys(res).filter(function(k){ return res[k] && res[k].items && /^\d{4}-\d\d-\d\d-[CA]/.test(k); }).sort(function(a, b){ return res[a].at - res[b].at; }).forEach(function(k){
    var r = res[k], c = k[11];
    Object.keys(r.items).forEach(function(id){ if(known[c + id]) last[c + id] = {id: id, c: c, s: r.items[id].s, at: r.at}; });
    var more = (r.order || Object.keys(r.items)).filter(function(id){ return known[c + id] && T[k] && T[k].items.indexOf(id) < 0; });
    if(more.length) out[k] = more.map(function(id){ return {id: id, from: ''}; }); });
  var eff = function(k){ var d = k.slice(0, 10); return d < today ? today : d; };
  Object.keys(last).map(function(x){ return last[x]; }).filter(function(x){ return x.s < 70; }).sort(function(a, b){ return a.at - b.at || (a.id < b.id ? -1 : 1); }).forEach(function(x){
    var d = amDay(x.at), day = iso(d), due = iso(new Date(d.getFullYear(), d.getMonth(), d.getDate() + GAP, 12)); if(due < FROM) due = FROM;
    var c = Object.keys(T).filter(function(k){ return T[k].subj === x.c && !res[k] && (T[k].kind === 'daily' || T[k].kind === 'back'); })
      .sort(function(a, b){ var p = eff(a), q = eff(b); return p < q ? -1 : p > q ? 1 : a < b ? 1 : -1; });
    if(c.some(function(k){ return T[k].items.indexOf(x.id) >= 0; })) return;
    var to = c.filter(function(k){ return eff(k) >= due && (T[k].kind === 'back' || (out[k] || []).length < CAP); })[0]
      || c.filter(function(k){ return eff(k) > day && eff(k) >= FROM; }).pop(); if(!to) return;
    (out[to] = out[to] || []).push({id: x.id, from: day}); });
  return out;
}
// ---------- מבחן שנעשה רק בחלקו: כל שאלה מסומנת לחוד (tq:<מבחן>:<שאלה> = היום שבו נעשתה), וציון של חלק מהשאלות נשמר ב-p:<מבחן> ----------
function amTq(key, id){ return 'tq:' + key + ':' + id; }
// תוצאות המבחנים, ועוד מבחנים שכל השאלות שלהם סומנו אחת אחת בלי הגשה מלאה (self)
function amSelfRes(T, res, done, today){
  var back = amBack(T, res, today), out = Object.assign({}, res);
  Object.keys(T).forEach(function(k){
    var ids = T[k].items.concat((back[k] || []).map(function(x){ return x.id; })); if(res[k] || !ids.length) return;
    var vs = ids.map(function(id){ return done[amTq(k, id)]; }); if(!vs.every(Boolean)) return;
    var p = (res['p:' + k] || {}).items || {}, items = {}, d = vs.map(function(v){ return typeof v === 'string' ? v : k.slice(0, 10); }).sort().pop();
    ids.forEach(function(id){ items[id] = p[id] || {v: 'self', s: 100, fb: ''}; });
    out[k] = {at: new Date(+d.slice(0, 4), +d.slice(5, 7) - 1, +d.slice(8), 12).getTime(), self: 1, order: ids, items: items}; });
  return out;
}
// השאלות שנשארו למבחן ביום שבו הוא מופיע: בלי מה שנעשה ביום קודם (או היום, אם סומן "לא בוצע" והוא עובר למחר)
function amTqLeft(key, ids, done, today, r){
  var d = r ? amDay(r.at) : null, D = d ? d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2) : today, mv = !r && done[amMoveKey(key)] === today;
  return ids.filter(function(id){ var v = done[amTq(key, id)]; return !v || (typeof v === 'string' && (mv ? v > D : v >= D)); });
}
// הזמן של מה שנשאר. שאלה אמריקאית קצרה משאלה פתוחה
function amTqMin(m, ids, left, mc){
  var w = function(l){ return l.reduce(function(a, id){ return a + (mc(id) ? 4 : 15); }, 0); }; return left.length === ids.length || !left.length ? m : Math.max(5, Math.round(m * w(left) / w(ids) / 5) * 5);
}
function amBackMin(t, back, mc){ return !t || t.kind === 'old' ? 0 : (back || []).reduce(function(a, x){ return a + (mc(x.id) ? 4 : 15); }, 0); }
function amBackTxt(n, only){ return n === 1 ? (only ? 'שאלה אחת שחזרה ממבחן קודם' : 'ועוד שאלה אחת שחזרה') : (only ? '' : 'ועוד ') + n + ' שאלות שחזרו' + (only ? ' ממבחנים קודמים' : ''); }
// המפתח של הסימון "לא בוצע, להעביר": C-move-<סעיף>, ובמבחן / שיעורי בית mv:<מזהה>
function amMoveKey(id){ return /-sec-/.test(id) ? id.replace('-sec-', '-move-') : 'mv:' + id; }
// שאלת רשות היא "כבר תרגלת" רק אם סומנה שאלה דומה לה. refs = "a,b|c": בכל קבוצה צריך שאלה אחת שסומנה, או שהסעיף שלה סומן
function amDup(refs, k, done){ return !!refs && refs.split('|').every(function(g){ return g.split(',').some(function(x){ return done[k + '-q-' + x] || done[k + '-sec-' + x.replace(/(-q\d+)?-sample$/, '')]; }); }); }
// הזמן של סעיף: 10 דקות להסבר + per לכל שאלה (n), בלי שאלות רשות שכבר תורגלו
function amSecMin(per, n, refs, k, done){ n -= refs.filter(function(r){ return amDup(r, k, done); }).length; return n ? 10 + per * n : 0; }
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
  d = amDay(r.first || r.at); iso = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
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
