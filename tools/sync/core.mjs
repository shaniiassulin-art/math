// סנכרון הסימונים בין מכשירים. לכל מכשיר קובץ משלו בשרת (<קוד מוצפן>/<מכשיר>) שרק הוא כותב אליו; בקריאה מאחדים את כולם.
// m = {מזהה: [זמן, ערך]} (0 = הוסר), r = תוצאות מבחנים {מפתח: {at, ...}}. הקוד עצמו לא נשמר - רק הגיבוב שלו.
import { createHash } from 'node:crypto';

const ID = /^[\w.:-]{1,90}$/, LIST = /^[\w|:.~-]{1,60000}$/, VAL = v => v === 0 || v === 1 || (typeof v === 'string' && /^\d{4}-\d\d-\d\d$/.test(v));
const sha = s => createHash('sha256').update(s).digest('hex');
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const rank = v => (typeof v === 'string' ? 2 : v ? 1 : 0);

export function merge(list) {
  const m = {}, r = {};
  for (const d of list) {
    for (const [id, x] of Object.entries(d.m || {})) { const c = m[id]; if (!c || x[0] > c[0] || (x[0] === c[0] && rank(x[1]) > rank(c[1]))) m[id] = x; }
    for (const [k, x] of Object.entries(d.r || {})) if (!r[k] || x.at > r[k].at) r[k] = x;
  }
  const sort = o => Object.fromEntries(Object.keys(o).sort().map(k => [k, o[k]]));
  return { m: sort(m), r: sort(r) };
}

function clean(b) {
  const now = Date.now(), m = {}, r = {};
  if (b.m && typeof b.m === 'object') for (const [id, x] of Object.entries(b.m).slice(0, 4000))
    if (ID.test(id) && id !== '__proto__' && Array.isArray(x) && Number.isFinite(x[0]) && x[0] > 0 && (VAL(x[1]) || (/^[pnc]:\d{4}-\d\d-\d\d$/.test(id) && typeof x[1] === 'string' && LIST.test(x[1])))) m[id] = [Math.min(Math.round(x[0]), now), x[1]];
  if (b.r && typeof b.r === 'object') for (const [k, x] of Object.entries(b.r).slice(0, 200))
    if (ID.test(k) && k !== '__proto__' && x && typeof x === 'object' && Number.isFinite(x.at)) r[k] = x;
  return { m, r };
}

// ---------- שיחות עם Gemini ----------
// כל שיחה מגיעה מוצפנת מהמכשיר (המפתח נגזר מהקוד ולא נשמר כאן), בחלקים. השרת רואה רק מזהה, שעה וגודל.
// chat/<קוד מוצפן>/m/<מזהה>~<זמן>~<מספר חלקים> (0 חלקים = נמחקה), chat/<קוד מוצפן>/d/<מזהה>~<זמן>/<חלק>
const CID = /^[\w-]{5,40}$/, T = t => Number.isSafeInteger(t) && t > 1e12 && t < 1e13;
async function chats(store, pre, b) {
  const list = async () => {
    const { blobs } = await store.list({ prefix: pre + 'm/' }), o = {};
    for (const x of blobs) { const [id, t, n] = x.key.slice(pre.length + 2).split('~'); if (!o[id] || +t > o[id][0]) o[id] = [+t, +n]; }
    return o;
  };
  // מה שהוחלף: מוחקים גרסאות ישנות של השיחה
  const sweep = async (id, t) => {
    const olds = [...(await store.list({ prefix: `${pre}m/${id}~` })).blobs, ...(await store.list({ prefix: `${pre}d/${id}~` })).blobs];
    for (const x of olds) if (+x.key.slice(pre.length + 2).split('~')[1].split('/')[0] < t) await store.delete(x.key);
  };
  if (b.chat === 'list') return json({ chats: await list() });
  if (b.chat === 'del') {
    if (!Array.isArray(b.ids) || b.ids.length > 50 || !b.ids.every(x => Array.isArray(x) && CID.test(x[0]) && T(x[1]))) return json({ error: 'del' }, 400);
    for (const [id, t] of b.ids) { await store.setJSON(`${pre}m/${id}~${t}~0`, 0); await sweep(id, t); }
    return json({ ok: true });
  }
  if (!CID.test(b.id || '') || !T(b.t) || !Number.isInteger(b.i) || b.i < 0 || b.i > 30) return json({ error: 'chat' }, 400);
  const part = `${pre}d/${b.id}~${b.t}/${b.i}`;
  if (b.chat === 'get') { const d = await store.get(part, { type: 'json' }); return d ? json({ d }) : json({ none: true }); }
  if (b.chat === 'put') {
    if (typeof b.d !== 'string' || !/^[A-Za-z0-9+/=]+$/.test(b.d) || !Number.isInteger(b.n) || b.n < 1 || b.n > 30 || b.i >= b.n) return json({ error: 'put' }, 400);
    await store.setJSON(part, b.d);
    if (b.i === b.n - 1) { await store.setJSON(`${pre}m/${b.id}~${b.t}~${b.n}`, 0); await sweep(b.id, b.t); }
    return json({ ok: true });
  }
  return json({ error: 'op' }, 400);
}

export const handler = getStore => async req => {
  if (req.method !== 'POST') return json({ error: 'method' }, 405);
  const raw = await req.text();
  if (raw.length > 2_000_000) return json({ error: 'size' }, 413);
  let b; try { b = JSON.parse(raw); } catch { return json({ error: 'json' }, 400); }
  if (!b || !/^[A-Z2-9]{16}$/.test(b.code || '') || !/^[a-z0-9]{8,24}$/.test(b.dev || '')) return json({ error: 'code' }, 400);
  const store = getStore(), pre = sha('allmath-sync:' + b.code) + '/', cpre = 'chat/' + pre;
  if (b.chat) return (await store.get(pre + 'GONE', { type: 'json' })) ? json({ gone: true }) : chats(store, cpre, b);
  if (b.wipe) {
    const { blobs } = await store.list({ prefix: pre });
    await store.setJSON(pre + 'GONE', { at: Date.now() });
    for (const x of blobs) if (!x.key.endsWith('/GONE')) await store.delete(x.key);
    for (const x of (await store.list({ prefix: cpre })).blobs) await store.delete(x.key);
    return json({ gone: true });
  }
  if (b.m || b.r) {
    if (await store.get(pre + 'GONE', { type: 'json' })) return json({ gone: true });
    await store.setJSON(pre + b.dev, clean(b));
  }
  const { blobs } = await store.list({ prefix: pre });
  if (blobs.some(x => x.key.endsWith('/GONE'))) return json({ gone: true });
  const all = (await Promise.all(blobs.slice(0, 40).map(x => store.get(x.key, { type: 'json' })))).filter(Boolean);
  const out = merge(all), v = sha(JSON.stringify(out)).slice(0, 16);
  return json(v === b.v ? { v, same: true, devices: all.length } : { v, ...out, devices: all.length });
};
