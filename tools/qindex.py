# -*- coding: utf-8 -*-
"""איפה באתר נמצא כל סעיף של כל קובץ תרגילים. נבנה אוטומטית משורות המקור של השאלות (src).
index(site, data): {קובץ: {(חלק, מספר שאלה): [(סעיפים כטקסט, אות ראשונה, id של הכרטיס)]}}
siblings(...): השורה בתוך הכרטיס - כל הסעיפים של אותה שאלה. filelist(...): הרשימה המלאה מתחת לכל קובץ בקבצי הקורס."""
import re
import sample_src

AB = 'אבגדהוזחטיכל'
KIND = {'תרגיל': 'hw', 'תרגיל כיתה': 'class-', 'תרגיל בית': 'home-', 'WeBWorK': 'ww', 'תרגיל הקדמה': 'intro'}


def parse(src):
    """-> [(קובץ, חלק, שאלה, [סעיפים], הערה)]"""
    m = re.match(r'(?:הנתונים של )?(תרגול נוסף ל)?(תרגיל כיתה|תרגיל בית|תרגיל הקדמה|תרגיל|WeBWorK) ?(\d*)\s*[,·]\s*(.*)$', src)
    if not m: return []
    ex, kind, n, rest = m.groups(); fid = KIND[kind] + n; out = []
    for q, p, l in re.findall(r'(\d+)\s*(?:\(([^)]*)\)|([א-ל])(?![א-ת]))?', rest):
        note, ls = '', []
        if l: ls = [l]
        elif p:
            r = re.fullmatch(r'\s*([א-ל])\s*-\s*([א-ל])\s*', p)
            if r: ls = list(AB[AB.index(r[1]):AB.index(r[2]) + 1])
            elif re.fullmatch(r'\s*[א-ל](\s*,\s*[א-ל])*\s*', p): ls = re.findall('[א-ל]', p)
            else: note = p
        out.append((fid, 'B' if ex else 'A', int(q), ls, note))
    # "שאלה 2א, 2ב ו-2ו" - אותה שאלה כמה פעמים: שורה אחת
    res = []
    for r in out:
        if res and res[-1][:3] == r[:3]: res[-1][3].extend(r[3])
        else: res.append(r)
    return res


def letters(q):
    """הסעיפים שכתובים בנוסח השאלה עצמו: א. ב. ג. ..."""
    n = 0
    for x in re.findall(r'(?:^|[\s:])([א-ל])\.(?=\s)', re.sub(r'\$[^$]*\$', '$', q)):
        if x == AB[n]: n += 1
    return list(AB[:n]) if n > 1 else []


# שאלות שמופיעות בשני קבצים בדיוק באותו נוסח: {(אתר, קובץ, חלק, שאלה): (הקובץ והשאלה שבהם הפתרון באתר, איך לכתוב)}
SAME = {('algebra-solutions', 'home-8', 'A', n): ('home-7', 'A', n + 4, f'זהה לשאלה {n + 4} בתרגיל בית 7') for n in (1, 2, 3)}


def index(site, data):
    ix = {}
    for sid, d in data.items():
        for k, q in enumerate(d if isinstance(d, list) else [d]):
            cid = sid if k == 0 else f'{sid}-q{k + 1}'
            ps = parse(q['src'])
            for fid, part, n, ls, note in ps:
                p = sample_src.PART.get(site, {}).get(cid)
                if not ls and p:
                    r = re.fullmatch(r'סעיפים ([א-ל])-([א-ל])', p)
                    if r: ls = list(AB[AB.index(r[1]):AB.index(r[2]) + 1])
                    else: note = p.replace(' (בקובץ אין סעיפים)', '')
                if not ls and not note and len(ps) == 1: ls = letters(q['q'])
                ix.setdefault(fid, {}).setdefault((part, n), []).append((ls, note, cid))
    for (s, fid, part, n), (f2, p2, n2, _) in SAME.items():
        if s == site: ix[fid][part, n] = list(ix[f2][p2, n2])
    for f in ix.values():
        for l in f.values(): l.sort(key=lambda r: AB.index(r[0][0]) if r[0] else 0)
    return ix


def lab(ls, note):
    if ls:
        run = ''.join(ls) in AB and len(ls) > 2
        return f'{ls[0]}-{ls[-1]}' if run else ', '.join(ls)
    return note


def topic(cid): m = re.match(r'ex(\d+)-s(\d+)', cid); return f'{m[1]}.{m[2]}'


def siblings(site, cid, src, ix):
    out = ''
    for fid, part, n, _, _ in parse(src):
        l = ix.get(fid, {}).get((part, n), [])
        if len({c for *_, c in l}) < 2: continue
        items = []
        for ls, note, c in l:
            t = lab(ls, note) or 'השאלה'
            items.append(f'<b>{t} (כאן)</b>' if c == cid else f'<a href="#{c}-sample">{t}<small> נושא {topic(c)}</small></a>')
        out += f'<span class="sample-sib">{"כל הסעיפים" if l[0][0] or l[-1][0] else "כל החלקים"} של שאלה {n} בקובץ: ' + ' '.join(items) + '</span>'
    return out


def filelist(site, fid, ix):
    f = ix.get(fid)
    if not f: return ''
    parts = [p for p in 'AB' if any(k[0] == p for k in f)]; rows = ''
    for p in parts:
        if len(parts) > 1: rows += f'<div class="fq-part">{"חלק א" if p == "A" else "חלק ב (תרגול נוסף)"}</div>'
        for (pp, n), l in sorted(f.items(), key=lambda x: x[0]):
            if pp != p: continue
            links = ' '.join(f'<a href="#{c}-sample">{lab(ls, note) or "השאלה המלאה"} <small>נושא {topic(c)}</small></a>' for ls, note, c in l)
            same = SAME.get((site, fid, pp, n))
            rows += f'<div class="fq-row"><b>שאלה {n}</b><span>{links}{f"<em>{same[3]}</em>" if same else ""}</span></div>'
    return (f'\n        <details class="fq"><summary>📋 כל השאלות והסעיפים מהקובץ הזה, עם פתרון באתר ({len(f)} שאלות)</summary>'
            f'<div class="fq-list">{rows}</div></details>')
