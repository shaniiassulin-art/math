// סנכרון הסימונים בין מכשירים. לכל מכשיר קובץ משלו בשרת (<קוד מוצפן>/<מכשיר>) שרק הוא כותב אליו; בקריאה מאחדים את כולם.
// m = {מזהה: [זמן, ערך]} (0 = הוסר), r = תוצאות מבחנים {מפתח: {at, ...}}. הקוד עצמו לא נשמר - רק הגיבוב שלו.
import { createHash } from 'node:crypto';

const ID = /^[\w.:-]{1,90}$/, VAL = v => v === 0 || v === 1 || (typeof v === 'string' && /^\d{4}-\d\d-\d\d$/.test(v));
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
    if (ID.test(id) && id !== '__proto__' && Array.isArray(x) && Number.isFinite(x[0]) && x[0] > 0 && VAL(x[1])) m[id] = [Math.min(Math.round(x[0]), now), x[1]];
  if (b.r && typeof b.r === 'object') for (const [k, x] of Object.entries(b.r).slice(0, 200))
    if (ID.test(k) && k !== '__proto__' && x && typeof x === 'object' && Number.isFinite(x.at)) r[k] = x;
  return { m, r };
}

export const handler = getStore => async req => {
  if (req.method !== 'POST') return json({ error: 'method' }, 405);
  const raw = await req.text();
  if (raw.length > 2_000_000) return json({ error: 'size' }, 413);
  let b; try { b = JSON.parse(raw); } catch { return json({ error: 'json' }, 400); }
  if (!b || !/^[A-Z2-9]{16}$/.test(b.code || '') || !/^[a-z0-9]{8,24}$/.test(b.dev || '')) return json({ error: 'code' }, 400);
  const store = getStore(), pre = sha('allmath-sync:' + b.code) + '/';
  if (b.wipe) {
    const { blobs } = await store.list({ prefix: pre });
    await store.setJSON(pre + 'GONE', { at: Date.now() });
    for (const x of blobs) if (!x.key.endsWith('/GONE')) await store.delete(x.key);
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
