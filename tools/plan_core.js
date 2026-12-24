// חלוקת הסעיפים לימים לפי מה שסומן - חישוב אחד ללוח הלמידה (plan_assets.html) ולכרטיס "היום" בדף הבית (hub_template.html).
// L = ימי הלמידה של קורס אחד לפי הסדר: [{date, secs: [{id, min, q: [שאלות החובה]}]}]. מחזיר {תאריך: [מזהים לפי סדר הקורס]}.
// הכללים: מה שסומן מופיע רק ביום שבו סומן (סימון ישן בלי תאריך - ביום שעבר), ולעולם לא בתוכנית של היום או של יום עתידי.
// מה שלא סומן - רק מ-cut והלאה, מחולק מחדש באותו יחס בין הימים אם משהו השתנה.
// nv = סעיף שלא הופיע באף מבחן: אם לא סומן הוא נשאר ביום שלו ולא עובר הלאה.
// snap = {תאריך: [מה שהופיע בלוח באותו יום]}. out.ghosts = {תאריך: [מה שהיה באותו יום ועבר ליום אחר]} - כדי שיום שעבר ייראה כמו שהיה.
function amPlanSplit(L, done, today, cut, snap){
  var out = {}, all = [], order = {};
  L.forEach(function(d){ out[d.date] = []; d.secs.forEach(function(s){ order[s.id] = all.length; all.push({id: s.id, nv: s.nv, day: d.date, m0: s.min, m: amPlanMin(s, done)}); }); });
  out.ghosts = {}; snap = snap || {};
  if(!L.length) return out;
  var dates = L.map(function(d){ return d.date; });
  var last = function(lim, strict){ var r = null; dates.forEach(function(x){ if(strict ? x < lim : x <= lim) r = x; }); return r; };
  var shown = function(id){ var r = null; dates.forEach(function(d){ if(d < cut && (snap[d] || []).indexOf(id) >= 0) r = d; }); return r; };
  var moved = false, undone = [], doneFut = {};
  all.forEach(function(s){
    var v = done[s.id];
    // סעיף רשות שסומן "לא רוצה לעשות": נשאר ביום שבו סומן, ולא עובר לשום יום אחר
    var sk = !v && done[s.id.replace('-sec-', '-skip-')];
    if(sk){ var at = out[sk] ? sk : s.day; out[at].push(s.id); if(at >= cut) doneFut[at] = (doneFut[at] || 0) + s.m0; if(s.day >= cut && at !== s.day) moved = true; return; }
    if(!v && s.nv){ var home = shown(s.id) || (s.day < cut && !snap[s.day] ? s.day : null); if(home){ out[home].push(s.id); return; } }
    if(!v){ undone.push(s); if(s.day < cut) moved = true; return; }
    var to = typeof v === 'string' ? (v === today ? (out[today] ? today : last(today)) : last(v < today ? v : today, v >= today))
      : s.day < today ? s.day : last(today, true);
    if(to === null) to = v === today || out[s.day] === undefined ? dates[0] : s.day < today ? s.day : null;
    if(to === null){ to = dates[0]; }
    out[to].push(s.id); s.at = to;
    if(to >= cut) doneFut[to] = (doneFut[to] || 0) + s.m0;
    if(s.day >= cut && to !== s.day) moved = true;
  });
  var fut = L.filter(function(d){ return d.date >= cut; });
  if(!fut.length) fut = [L[L.length - 1]];
  if(!moved) undone.forEach(function(s){ out[s.day].push(s.id); });
  else {
    var sum = function(xs){ return xs.reduce(function(a, x){ return a + x; }, 0); };
    var base = fut.map(function(d){ return sum(d.secs.map(function(s){ return s.min; })); }), keep = fut.map(function(d){ return doneFut[d.date] || 0; });
    var sc = (sum(keep) + sum(undone.map(function(s){ return s.m; }))) / (sum(base) || 1), i = 0;
    var room = fut.map(function(d, n){ return Math.max(base[n] * sc - keep[n], 0); });
    fut.forEach(function(d, n){
      var left = sum(undone.slice(i).map(function(s){ return s.m; })), target = left * room[n] / (sum(room.slice(n)) || 1), acc = 0;
      while(i < undone.length && (n === fut.length - 1 || acc + undone[i].m / 2 <= target)){ out[d.date].push(undone[i].id); acc += undone[i].m; i++; }
    });
  }
  // סימון "לא בוצע, להעביר" ביום מסוים: עובר מיד ליום הלמידה הבא (גם רשות), ובמקור נשאר סימן. למחרת הלוח מחלק מחדש כרגיל
  all.forEach(function(s){
    var mv = done[amMoveKey(s.id)]; if(!mv || done[s.id] || done[s.id.replace('-sec-', '-skip-')]) return;
    var h = null; dates.forEach(function(d){ if(out[d].indexOf(s.id) >= 0) h = d; });
    var to = h && h <= mv ? dates.filter(function(d){ return d > mv && d >= cut; })[0] : null; if(!to) return;
    out[h].splice(out[h].indexOf(s.id), 1); out[to].push(s.id); if(mv >= cut) (out.ghosts[mv] = out.ghosts[mv] || []).push(s.id); });
  dates.forEach(function(d){ if(d >= cut) return;
    var was = snap[d] || all.filter(function(s){ var v = done[s.id]; return s.day === d && !done[s.id.replace('-sec-', '-skip-')] && (!v || (typeof v === 'string' && v > d)); }).map(function(s){ return s.id; });
    var g = was.filter(function(id){ return id in order && out[d].indexOf(id) < 0; }); if(g.length) out.ghosts[d] = g; });
  dates.forEach(function(d){ out[d].sort(function(a, b){ return order[a] - order[b]; }); });
  return out;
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
