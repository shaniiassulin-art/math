# -*- coding: utf-8 -*-
"""שורת המקור של כל שאלה לדוגמה: איזה תרגיל, איזו שאלה, איזה סעיף - וקישור לעמוד בקובץ המקורי.
PART: שאלות שהמקור שלהן נכתב בלי סעיף, אף שבקובץ יש סעיפים או רשימה. נקבע ידנית מול קובצי ה-PDF."""
import json, os, re
import files_section as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_P7, _P4 = 'אחת מ-7 הפונקציות בשאלה (בקובץ אין סעיפים)', 'אחת מ-4 הפונקציות בשאלה (בקובץ אין סעיפים)'
AB, AC, AD = 'סעיפים א-ב', 'סעיפים א-ג', 'סעיפים א-ד'
PART = {
    'calculus-1': {
        'ex1-s4-q2': '3 מ-7 הפונקציות בשאלה (בקובץ אין סעיפים)', 'ex1-s4-q3': '2 מ-7 הפונקציות בשאלה (בקובץ אין סעיפים)',
        'ex1-s4-q4': '2 מ-4 הפונקציות בשאלה (בקובץ אין סעיפים)', 'ex1-s4-q5': '2 מ-4 הפונקציות בשאלה (בקובץ אין סעיפים)',
        'ex1-s5-q2': _P7, 'ex1-s6': _P7, 'ex1-s6-q3': _P7, 'ex1-s7-q5': _P4, 'ex1-s8': _P4, 'ex1-s8-q2': _P4, 'ex1-s8-q3': _P4,
        'ex1-s12': 'הטענה השנייה (בקובץ אין סעיפים)', 'ex1-s12-q2': 'הטענה הראשונה (בקובץ אין סעיפים)',
        'ex1-s19': AC, 'ex2-s3-q3': AB, 'ex2-s9-q3': AB, 'ex2-s10': AB, 'ex2-s11': AB, 'ex2-s11-q2': AB,
        'ex2-s12': 'סעיפים א-ו', 'ex2-s13': 'סעיפים א-ו', 'ex2-s14': 'סעיפים א-ה',
        'ex3-s13-q3': AC, 'ex3-s13-q4': AB, 'ex3-s14': AD, 'ex3-s14-q2': 'סעיפים א-ה',
        'ex4-s12': AD, 'ex4-s13': 'סעיפים א-ה', 'ex4-s14': 'סעיפים א-ה', 'ex4-s15': 'סעיפים א-ה',
        'ex6-s5': AB, 'ex6-s6': AB, 'ex6-s7': AB, 'ex7-s1-q2': AB, 'ex7-s2': AB, 'ex11-s9': AC, 'ex11-s10': AC,
        'ex12-s8': AB, 'ex12-s9': AD, 'ex12-s10': AC, 'ex13-s5': AC, 'ex13-s6': AC},
    'algebra-solutions': {
        'ex1-s1': 'רק המספרים הנתונים בשאלה', 'ex2-s7': AB, 'ex2-s7-q2': AB, 'ex2-s7-q3': AB, 'ex2-s8': AB,
        'ex5-s2': 'המטריצה D', 'ex10-s6': AC},
}
PAGE = {('calculus-1', 'hw3', 'extra', 8): 4, **{('calculus-1', 'hw10', 'extra', n): 2 if n < 42 else 3 for n in range(1, 73)},
        **{('algebra-solutions', 'class-6', 'main', n): 1 if n < 11 else 2 if n < 16 else 3 for n in range(1, 18)},
        **{('algebra-solutions', 'intro', 'main', n): 1 for n in range(1, 6)}}     # שאלת היישום בסוף הקובץ, בלי מספר בחלוקה
_CFG = {}


def _files(site):
    if site not in _CFG:
        p = os.path.join(ROOT, site, 'files', 'files.json')
        _CFG[site] = {f['id']: f for f in json.load(open(p, encoding='utf-8'))['files']} if os.path.exists(p) else {}
    return _CFG[site]


# באיזה עמוד בקובץ הפתרון נמצאת כל שאלה: {קובץ: {שאלה: עמוד, או {סעיף: עמוד}}}. 'B3' = שאלה 3 בחלק "תרגול נוסף".
# נקבע ידנית מול קובצי הפתרון (החלוקה האוטומטית ב-files.json לא מדויקת בחלק מהם).
def _r(txt):
    """'אבג1 דה2' -> {'א': 1, 'ב': 1, 'ג': 1, 'ד': 2, 'ה': 2}"""
    return {c: int(n) for cs, n in re.findall(r'([א-ת]+)(\d+)', txt) for c in cs}


SOLP = {
    'calculus-1': {
        'hw1': {1: 1, 2: _r('א1 בג2'), 3: 3, 4: _r('א3 ב4'), 5: 4, 6: 4, 7: 5, 8: 6, 9: 6,
                'B1': _r('אבגד7 ה8'), 'B2': 8, 'B3': 9, 'B4': 11, 'B5': 12, 'B6': 13, 'B7': 13, 'B8': 14, 'B9': 14, 'B10': _r('א14 בג15')},
        'hw2': {1: _r('אב1 ג2'), 2: 2, 3: 3, 4: _r('אב4 ג5'), 5: 5, 6: 6, 7: 6, 8: 7, 9: _r('א7 ב8'), 10: 8, 11: 9, 12: 9,
                'B1': _r('אב11 ג12'), 'B2': 12, 'B3': 13, 'B4': 14, 'B5': 14, 'B6': 15, 'B7': 15, 'B8': 15, 'B9': 15, 'B10': 16, 'B11': 17, 'B12': 17, 'B13': 19},
        'hw3': {1: _r('אבגדהו1 זחט2'), 2: 2, 3: 3, 4: 4, 5: _r('אבגד5 הו6'), 6: 6, 7: 7, 8: 8,
                'B1': _r('אב8 גדהו9 זחט10'), 'B2': 10, 'B3': 11, 'B4': 11, 'B5': _r('א11 בגדהו12 זחט13'), 'B6': 13, 'B7': 14, 'B8': 14},
        'hw4': {1: _r('אבג1 ד2'), 2: 2, 3: 3, 4: _r('א3 בגד4'), 5: _r('אבגד5 הו6'), 6: _r('א6 בג7'), 7: 8, 8: _r('א9 בגד10 ה11'), 9: 11,
                'B1': _r('א12 בגד13'), 'B2': 14, 'B3': 15, 'B4': 15, 'B5': 16, 'B6': _r('אבג17 ד18'), 'B7': _r('אב18 גדהוז19'), 'B8': 20, 'B9': _r('אב21 ג22 דה23')},
        'hw5': {1: 1, 2: 2, 3: 2, 4: 3, 5: 3, 6: 5, 'B1': 6, 'B2': 6, 'B3': 7, 'B4': 8, 'B5': _r('א8 בג9'), 'B6': 9, 'B7': 10},
        'hw6': {1: 1, 2: 2, 3: _r('א2 בג3'), 4: 3, 5: 3, 6: 4, 7: 4, 8: 4,
                'B1': _r('אב6 ג7'), 'B2': 7, 'B3': _r('אבג8 דהוז9'), 'B4': 9, 'B5': 10, 'B6': 10, 'B7': 11},
        'hw7': {1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 2, 7: 3, 8: 3, 9: 3, 10: 4,
                'B1': 5, 'B2': 5, 'B3': 6, 'B4': 6, 'B5': 6, 'B6': 7, 'B7': 7, 'B8': 7, 'B9': 8, 'B10': 8},
        'hw8': {1: 1, 2: _r('א1 בגד2'), 3: 2, 4: 3, 5: 3, 6: 3, 'B1': 5, 'B2': 5, 'B3': 6, 'B4': 7, 'B5': 8, 'B6': 8, 'B7': 8},
        'hw9': {1: _r('א1 ב3 ג4'), 2: 5, 3: 6, 4: 7, 5: 8, 6: 10, 7: 10, 8: 10,
                'B1': 12, 'B2': 13, 'B3': 15, 'B4': 15, 'B5': 16, 'B6': 17, 'B7': 18, 'B8': 18},
        'hw10': {1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2, 10: 2, 11: 3, 12: 3,
                 **{f'B{n}': p for p, ns in ((3, (1, 2)), (4, range(3, 11)), (5, (11, 13, 14, 15, 16, 17, 18, 19)), (6, range(20, 29)), (7, (12, *range(29, 38), 45)), (8, (38, 39, 40, 41, 42, 43, 44, 46, 47)),
                                              (9, range(48, 55)), (10, range(55, 62)), (11, range(62, 68)), (12, (68, 69, 70)), (0, (71, 72))) for n in ns}},
        'ww10': {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 3, 8: 3, 9: 3, 10: 4, 11: 4, 12: 4, 13: 5},
        'hw11': {1: _r('אב1 גדה2 ו3'), 2: _r('אבג3 ד4'), 3: 4, 4: 5, 'B1': _r('אבג6 דהוז7'), 'B2': _r('אבגדה8 וז9'), 'B3': 9, 'B4': 10},
        'hw12': {1: _r('אבגדה1 ו2'), 2: 2, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 5, 9: 5, 10: 6,
                 'B1': _r('אבגדהו7 זח8'), 'B2': 8, 'B3': 9, 'B4': 9, 'B5': 9, 'B6': 10, 'B7': 11, 'B8': 11},
        'hw13': {1: _r('אבג1 דהו2'), 2: _r('א2 בגדהו3'), 3: 4, 4: 4, 'B1': 6, 'B2': _r('אבגדה7 ו8'), 'B3': 8, 'B4': 8},
    },
    'algebra-solutions': {
        'class-1': {1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 3, 7: 3, 8: 3, 9: 4, 10: 4, 11: 4, 12: 4, 13: 5, 14: _r('אבגד5 הו6'), 15: 6, 16: 7},
        'home-1': {1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 3, 9: 3, 10: _r('א3 ב4')},
        'class-2': {1: _r('אבג1 ד2'), 2: 3, 3: 3, 4: _r('אב3 ג4'), 5: 4, 6: 5, 7: 5, 8: 5},
        'home-2': {1: 1, 2: 2, 3: 2, 4: 3, 5: 4, 6: 4, 7: 5},
        'class-3': {1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 3, 7: 4, 8: 5, 9: 5},
        'home-3': {1: 1, 2: 1, 3: 2, 4: 2, 5: 3},
        'class-4': {1: 1, 2: 1, 3: _r('א2 בג3 ד4 ה5'), 4: 6, 5: 7, 6: 7, 7: 9},
        'home-4': {1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 4, 7: 5},
        'class-5': {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 2, 7: _r('א2 בג3'), 8: 4, 9: 6, 10: 6},
        'home-5': {1: 1, 2: 1, 3: 2, 4: 2, 5: 2},
        'class-6': {1: 1, 2: 2, 3: 2, 4: 3, 5: 3, 6: 3, 7: 4, 8: 4, 9: 4, 10: 4, 11: 4, 12: 5, 13: 6, 14: _r('א7 ב8'), 15: _r('א8 ב9'), 16: 9, 17: 10},
        'home-6': {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 3, 9: 4, 10: 4, 11: 4, 12: 5, 13: 6, 14: 7},
        'class-7': {1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 2, 7: 3, 8: 4, 9: 5},
        'home-7': {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 4, 7: 5},
        'ww10': {1: 1, 2: 2, 3: 3, 4: 3, 5: 4, 6: 5},
        'home-8': {1: 1, 2: 2, 3: 3, 4: 4, 5: 4, 6: 5, 7: 5, 8: 6, 9: 6, 10: 7, 11: 7, 12: 7, 13: 8, 14: 8, 15: 9, 16: 10, 17: 10, 18: 11, 19: 11, 20: 12, 21: 12, 22: 12, 23: 13},
        'class-9': {1: 1, 2: 2, 3: 2, 4: 3, 5: 3, 6: 4, 7: 4, 8: 5, 9: 6, 10: 7, 11: 7, 12: 8, 13: 9},
        'class-8': {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 3, 8: 3, 9: 4, 10: 4, 11: 4, 12: 5, 13: 6, 14: 6, 15: 7, 16: 7, 17: 7, 18: 8, 19: 8, 20: 9, 21: 9, 22: 10},
        'home-9': {1: 1, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: _r('א4 ב5'), 8: 5, 9: 6, 10: 6},
        'home-10': {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: _r('א3 בג4'), 7: 5, 8: 6, 9: 7, 10: 8},
    },
}
# שאלה בלי סעיפים בקובץ: הפונקציה או הטענה המסוימת נמצאת בעמוד אחר מתחילת השאלה
SOLP_SID = {'calculus-1': {'ex1-s4-q3': 10, 'ex1-s5-q2': 11, 'ex1-s6': 10, 'ex1-s6-q3': 10, 'ex1-s4-q5': 12,
                           'ex1-s7-q5': 13, 'ex1-s8-q2': 13, 'ex1-s8-q3': 13}}
# סעיף שמסומן בקובץ הפתרון באות אחרת
SOL_AS = {('calculus-1', 'hw4', 'B1', 'ג'): 'ד', ('calculus-1', 'hw4', 'B1', 'ד'): 'ה'}
NO_SOL = '<span class="sample-nosol">אין קובץ פתרון רשמי לשאלה הזאת</span>'


def sol_page(site, fid, ex, q, sub, sid):
    """(העמוד בקובץ הפתרון, האות שבה הסעיף מסומן שם אם היא שונה)"""
    k = f'B{q}' if ex else q
    p = SOLP_SID.get(site, {}).get(sid) or SOLP[site][fid][k]
    if isinstance(p, dict): p = p[sub] if sub else min(p.values())
    return p, SOL_AS.get((site, fid, k, sub))


def _sol_link(site, fid, ex, q, sub, sid):
    f = _files(site).get(fid + '-solution')
    if not f: return NO_SOL
    pg, other = sol_page(site, fid, ex, q, sub, sid)
    if not pg: return NO_SOL
    return (f'<a class="sample-open sample-open-sol" href="files/{f["pdf"]}#page={pg}" target="_blank" rel="noopener">'
            f'לפתרון בקובץ, עמ׳ {pg}{f" (מסומן שם כסעיף {other})" if other else ""} ↗</a>')


def _link(site, t, sid=''):
    m = re.match(r'(תרגול נוסף ל)?(תרגיל כיתה|תרגיל בית|תרגיל הקדמה|תרגיל|WeBWorK) ?(\d*) · (?:שאלה|שאלות) (\d+)(?: ?\(?([א-ת])(?![א-ת]))?', t)
    if site not in PART or not m: return ''
    ex, kind, n, q, sub = m.groups()
    fid = {'תרגיל': 'hw' + n, 'תרגיל כיתה': 'class-' + n, 'תרגיל בית': 'home-' + n, 'WeBWorK': 'ww' + n, 'תרגיל הקדמה': 'intro'}[kind]
    f = _files(site).get(fid)
    if not f: return ''
    part, pg = 'extra' if ex else 'main', None
    if f.get('layout'):
        pg = next((segs[0][0] for lab, segs in F.slices(f['layout']) if lab == (part, int(q)) and segs), None)
    pg = PAGE.get((site, fid, part, int(q)), pg)
    return (f'<a class="sample-open" href="files/{f["pdf"]}{f"#page={pg}" if pg else ""}" target="_blank" rel="noopener">'
            f'לשאלה בקובץ המקורי{f", עמ׳ {pg}" if pg else ""}{", בכותרת תרגול נוסף" if ex else ""} ↗</a>'
            + _sol_link(site, fid, bool(ex), int(q), sub, sid))


def pretty(site, sid, t):
    """'תרגול נוסף לתרגיל 1 · שאלה 3ב' -> ['תרגיל בית 1', 'חלק ב', 'שאלה 3', 'סעיף ב']
    בכל קובץ של תרגיל בית בחדו״א: חלק א = השאלות הרגילות, חלק ב = "תרגול נוסף" בהמשך הקובץ (המספור מתחיל שוב מ-1)"""
    out = t.split(' · ')
    if site == 'calculus-1':
        m = re.fullmatch(r'(תרגול נוסף ל)?תרגיל (\d+)', out[0])
        if m: out[:1] = [f'תרגיל בית {m.group(2)}'] + ['חלק ב' if m.group(1) else 'חלק א']
    q = out[-1]
    m = re.fullmatch(r'(שאלה \d+)([א-ת])(?:-([א-ת]))?', q)
    if m: out[-1:] = [m.group(1), f'סעיפים {m.group(2)}-{m.group(3)}' if m.group(3) else f'סעיף {m.group(2)}']
    m = re.fullmatch(r'שאלה (\d+)([א-ת])((?:, \1[א-ת])*) ו-\1([א-ת])', q)
    if m: out[-1:] = [f'שאלה {m.group(1)}', 'סעיפים ' + ', '.join([m.group(2)] + re.findall('[א-ת]', m.group(3)) + [m.group(4)])]
    m = re.fullmatch(r'(שאלה \d+) \(([א-ת](?:[,\-] ?[א-ת])+)\)', q)
    if m: out[-1:] = [m.group(1), 'סעיפים ' + re.sub(r', ?', ', ', m.group(2))]
    m = re.fullmatch(r'(שאלה \d+) \((.+)\)', out[-1])
    if m and site in PART and sid.startswith('ex'): out[-1:] = [m.group(1), m.group(2)]
    p = PART.get(site, {}).get(sid)
    if p: out = [x for x in out if x != 'השפעת תרופה'] + [p]
    return out


def topic_src(site, src):
    """שורת המקור של נושא: 'תרגיל 1, שאלה 2(ג); תרגול נוסף, שאלות 3, 4' -> 'תרגיל בית 1: חלק א, שאלה 2(ג) · חלק ב, שאלות 3, 4'"""
    if site != 'calculus-1': return src
    out, cur = [], None
    for cl in re.split(r'\s*;\s*', src):
        m = re.match(r'(תרגול נוסף)?(?: ל)?(?:תרגיל (\d+))?,?\s*(.*)$', cl)
        if not m or not (m.group(1) or m.group(2)): out.append(cl); continue
        n = m.group(2) or cur
        out.append(('' if n == cur else f'תרגיל בית {n}: ') + ('חלק ב' if m.group(1) else 'חלק א') + (', ' + m.group(3) if m.group(3) else ''))
        cur = n
    return ' · '.join(out)


def html(site, sid, t, num, sib=''):
    m = re.match(r'ex(\d+)-s(\d+)', sid)
    chips = pretty(site, sid, t)
    n = (f'<span class="sample-num">{num[0]} מתוך {num[1]}</span>' if num and num[1] > 1 else '')
    top = (f'<span class="sample-top"><span class="sample-num">נושא {m.group(1)}.{m.group(2)}</span>{n}</span>' if m else n)
    data = ' · '.join(chips)
    return (f'<span class="sample-src" data-src="{data.replace(chr(34), "&quot;")}">{top}'
            f'<span class="sample-from"><b>📍 המקור:</b> {" · ".join(f"<span>{x}</span>" for x in chips)}</span>{_link(site, t, sid)}{sib}</span>')
