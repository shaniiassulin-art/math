// חלוקת הסעיפים לימים לפי מה שסומן - חישוב אחד ללוח הלמידה (plan_assets.html) ולכרטיס "היום" בדף הבית (hub_template.html).
// L = ימי הלמידה של קורס אחד לפי הסדר: [{date, secs: [{id, min, q: [שאלות החובה]}]}]. מחזיר {תאריך: [מזהים לפי סדר הקורס]}.
// הכללים: מה שסומן מופיע רק ביום שבו סומן (סימון ישן בלי תאריך - ביום שעבר), ולעולם לא בתוכנית של היום או של יום עתידי.
// מה שלא סומן - רק מ-cut והלאה, מחולק מחדש באותו יחס בין הימים אם משהו השתנה.
function amPlanSplit(L, done, today, cut){
  var out = {}, all = [], order = {};
  L.forEach(function(d){ out[d.date] = []; d.secs.forEach(function(s){ order[s.id] = all.length; all.push({id: s.id, day: d.date, m0: s.min, m: amPlanMin(s, done)}); }); });
  if(!L.length) return out;
  var dates = L.map(function(d){ return d.date; });
  var last = function(lim, strict){ var r = null; dates.forEach(function(x){ if(strict ? x < lim : x <= lim) r = x; }); return r; };
  var moved = false, undone = [], doneFut = {};
  all.forEach(function(s){
    var v = done[s.id];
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
  dates.forEach(function(d){ out[d].sort(function(a, b){ return order[a] - order[b]; }); });
  return out;
}
// הזמן של סעיף שחלק משאלות החובה בו כבר נפתרו
function amPlanMin(s, done){
  var q = s.q || [], n = q.filter(function(x){ return done[x]; }).length;
  return done[s.id] || !q.length ? s.min : Math.max(10, Math.round(s.min * (1 - 0.5 * n / q.length) / 5) * 5);
}
