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
        'ex2-s12': 'סעיפים ב, ג, ד, ו', 'ex2-s13': 'סעיפים ב, ג, ה', 'ex2-s14': AD,
        'ex3-s13-q3': AC, 'ex3-s13-q4': AB, 'ex3-s14': 'סעיפים א, ב, ד', 'ex3-s14-q2': 'סעיפים א, ג, ד, ה',
        'ex4-s12': AD, 'ex4-s13': 'סעיפים ב-ה', 'ex4-s14': 'סעיפים א, ג', 'ex4-s15': 'סעיפים א-ה',
        'ex6-s5': AB, 'ex6-s6': AB, 'ex6-s7': AB, 'ex7-s1-q2': AB, 'ex7-s2': AB, 'ex11-s9': AC, 'ex11-s10': AC,
        'ex12-s8': AB, 'ex12-s9': AD, 'ex12-s10': AC, 'ex13-s5': AC, 'ex13-s6': AC},
    'algebra-solutions': {
        'ex1-s1': 'רק המספרים הנתונים בשאלה', 'ex2-s7': AB, 'ex2-s7-q2': AB, 'ex2-s7-q3': AB, 'ex2-s8': AB,
        'ex4-s1-q2': 'חלק מהחישובים בשאלה (בקובץ אין סעיפים)', 'ex5-s2': 'המטריצה D', 'ex10-s6': AC},
}
PAGE = {('calculus-1', 'hw3', 'extra', 8): 4}     # שאלת היישום בסוף הקובץ, בלי מספר בחלוקה
_CFG = {}


def _files(site):
    if site not in _CFG:
        p = os.path.join(ROOT, site, 'files', 'files.json')
        _CFG[site] = {f['id']: f for f in json.load(open(p, encoding='utf-8'))['files']} if os.path.exists(p) else {}
    return _CFG[site]


def _link(site, t):
    m = re.match(r'(תרגול נוסף ל)?(תרגיל כיתה|תרגיל בית|תרגיל הקדמה|תרגיל|WeBWorK) ?(\d*) · (?:שאלה|שאלות) (\d+)', t)
    if site not in PART or not m: return ''
    ex, kind, n, q = m.groups()
    fid = {'תרגיל': 'hw' + n, 'תרגיל כיתה': 'class-' + n, 'תרגיל בית': 'home-' + n, 'WeBWorK': 'ww' + n, 'תרגיל הקדמה': 'intro'}[kind]
    f = _files(site).get(fid)
    if not f: return ''
    part, pg = 'extra' if ex else 'main', None
    if f.get('layout'):
        pg = next((segs[0][0] for lab, segs in F.slices(f['layout']) if lab == (part, int(q)) and segs), None)
    pg = PAGE.get((site, fid, part, int(q)), pg)
    return (f'<a class="sample-open" href="files/{f["pdf"]}{f"#page={pg}" if pg else ""}" target="_blank" rel="noopener">'
            f'לשאלה בקובץ המקורי{f", עמ׳ {pg}" if pg else ""}{", בכותרת תרגול נוסף" if ex else ""} ↗</a>')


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


def html(site, sid, t, num):
    m = re.match(r'ex(\d+)-s(\d+)', sid)
    chips = pretty(site, sid, t)
    n = (f'<span class="sample-num">{num[0]} מתוך {num[1]}</span>' if num and num[1] > 1 else '')
    top = (f'<span class="sample-top"><span class="sample-num">נושא {m.group(1)}.{m.group(2)}</span>{n}</span>' if m else n)
    data = ' · '.join(chips)
    return (f'<span class="sample-src" data-src="{data.replace(chr(34), "&quot;")}">{top}'
            f'<span class="sample-from"><b>📍 המקור:</b> {" · ".join(f"<span>{x}</span>" for x in chips)}</span>{_link(site, t)}</span>')
