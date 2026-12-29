# -*- coding: utf-8 -*-
"""ההסברים שלפני השאלות: דוגמה מומצאת שפותרים יחד שלב אחר שלב, ובתוכה הריבועים (נוסחה, מה צריך לדעת, שימי לב, בדיקה).
נקרא מ-plan.py (apply). התוכן: tools/lessons/calculus.py, tools/lessons/algebra.py. אחרי שינוי: node tools/lesson_images.js (התמונות לקובץ היומי).

מפתח 'ex4-s1' = ההסבר המלא של הנושא, בראש הסעיף, לפני השאלה הראשונה. מפתח 'ex4-s1-q2' = הסבר קצר לפני שאלה מסוימת שיש בה משהו חדש (new).
idea: הרעיון. f: (כותרת, שורות, שם בדף הנוסחאות או None). know0: (כותרת, שורות). q: שאלת הדוגמה. steps: [(כותרת, שורות, ריבועים)]. go: מה דומה ומה שונה בשאלה שלה.
ריבועים: ('f', כותרת, שורות, דף), ('know', כותרת, שורות), ('warn', [טעויות]), ('check', שורות), ('alt', הדרך השנייה, למה עדיפה הדרך שלנו, שורות) - כלתור נפתח.
שורות: טקסט עם $נוסחה$, '$$נוסחה$$' בשורה לבד, '= תווית | ערך', '↓ נוסחה | הערה', 'svg:שם'."""
import html, importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('samples_l', os.path.join(HERE, 'samples.py')); S = importlib.util.module_from_spec(_s); _s.loader.exec_module(S)
import reminders as R
RE = re.compile(r'<!--ls-->.*?<!--/ls-->\n?', re.S)


QG = {}


def load(k):
    p = os.path.join(HERE, 'lessons', {'C': 'calculus', 'A': 'algebra'}[k] + '.py')
    sp = importlib.util.spec_from_file_location('lessons_' + k, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    sys.path.insert(0, os.path.join(HERE, 'lessons'))
    import more
    for x, v in more.M[k].items(): m.L[x]['more'] = v      # מה שהיה רק בסיכום השיטה הקודם
    return m.L


mt = S.mathify


def kv(rows):
    """שורות של תווית וערך. כשבערך יש מילים הן תמיד זו לצד זו (הטקסט יכול לרדת שורה), והתווית נשארת בצד ימין גם כשהיא נוסחה"""
    out = ''
    for x in rows:
        k, v = (y.strip() for y in x[2:].split(' | ', 1)) if ' | ' in x else ('', x[2:].strip())
        if not (k and S._has_heb(v)): out += S._kv(x); continue
        w = ' wide' if sum(R._visible(m) for m in re.findall(r'\$([^$]+)\$', k)) + len(re.sub(r'\$[^$]*\$', '', k)) * .7 > 15 else ''      # תווית ארוכה: הטקסט מתחתיה
        out += f'<div class="kv-k{w}">{mt(k)}</div><div class="kv-v heb{w}">{mt(v)}</div>'
    return f'<div class="kv">{out}</div><!--/kv-->'


def glue(h):
    """סימן פיסוק אחרי נוסחה לא יורד לבד לשורה הבאה"""
    return re.sub(r'(</math>(?:</[a-z]+>)*)(?=[.,;:?!])', '\\1&#8288;', h)


def lines(ls, no=''):
    """no = מספר השלב: פריט שהוא (כותרת, שורות) הוא תת-שלב ממוספר - 2.1, 2.2"""
    out, i, k = '', 0, 0
    while i < len(ls):
        x = ls[i]
        if isinstance(x, tuple) and x[0] == 'alt': out += box(x); i += 1; continue
        if isinstance(x, tuple):
            k += 1; out += f'<div class="ls-sub"><span class="ls-sn">{no}.{k}</span> {mt(x[0])}</div>' + lines(x[1]); i += 1; continue
        if x.startswith(('= ', '↓ ')):
            j = i
            while j < len(ls) and isinstance(ls[j], str) and ls[j][:2] == x[:2]: j += 1
            out += kv(ls[i:j]) if x[0] == '=' else S.render_lines(ls[i:j]); i = j; continue
        if x.startswith('svg:'): out += S.special_line(x)
        elif x.startswith('$$'): out += '<div class="formula">' + R.mwrap(x[2:-2], True) + '</div>'
        else: out += f'<p>{glue(mt(x))}</p>'
        i += 1
    return out


def box(b):
    if b[0] == 'alt':      # דרך נוספת: נפתח בלחיצה
        return (f'<details class="ls-alt"><summary><span>יש עוד דרך: {mt(b[1])}</span></summary><div class="ls-ab"><p><b>למה בחרנו בדרך שלמעלה?</b> {mt(b[2])}</p>'
                f'<p class="ls-ah">כך נראית הדרך השנייה:</p>{lines(b[3])}</div></details>')
    if b[0] == 'f':
        fs = f'<p class="ls-fs">📄 בדף הנוסחאות: {mt(b[3])}</p>' if b[3] else ''
        return f'<div class="ls-box ls-f"><div class="ls-bh">📐 {mt(b[1])}</div>{lines(b[2])}{fs}</div>'
    if b[0] == 'know': return f'<div class="ls-box ls-k"><div class="ls-bh">💡 {mt(b[1])}</div>{lines(b[2])}</div>'
    if b[0] == 'warn': return '<div class="ls-box ls-w"><div class="ls-bh">⚠️ טעויות נפוצות</div><ul>' + ''.join(f'<li>{mt(x)}</li>' for x in b[1]) + '</ul></div>'
    return f'<div class="ls-box ls-c"><div class="ls-bh">✅ בדיקה</div>{lines(b[1])}</div>'


def terms(seg, qids, seen):
    """המושגים מתוך "מה הכוונה?" של השאלות qids, בלי מה שכבר הוסבר בסעיף. בשאלה עצמה הריבוע מוסתר (בקשה מ-27.12: ההסבר למושג בא לפני השאלה)"""
    out = []
    for q in qids:
        a = seg.index(f'<div class="box box-q sample" id="{q}"'); b = seg.find('<div class="qg"', a); z = seg.find('<div class="box box-q sample" id="', a + 10)
        if b < 0 or (z > 0 and b > z): continue
        for r in re.findall(r'<div class="qg-r">.*?</div>', seg[b:S.div_end(seg, b)], flags=re.S):
            t = re.sub(r'<[^>]+>', '', r)
            if t not in seen: seen.add(t); out.append(r)
    return out


def lesson(key, d, qid, qg=(), dia=''):
    h = f'<!--ls--><div class="ls" id="ls-{key}" data-q="{qid}"><div class="ls-p"><div class="ls-h">' + (f'חדש בשאלה הבאה: {mt(d["new"])}' if d.get('new') else 'לפני השאלה הראשונה') + '</div>' + lines(d['idea']) + dia + '</div>'
    if qg: h += '<div class="ls-p"><div class="ls-box ls-g"><div class="ls-bh">📖 מושגים שיופיעו בשאלה' + ('' if d.get('new') else ' ובהמשך הסעיף') + '</div>' + ''.join(qg) + '</div></div>'
    if d.get('know0'): h += '<div class="ls-p">' + box(('know', *d['know0'])) + '</div>'
    if d.get('f'): h += '<div class="ls-p">' + box(('f', *d['f'])) + '</div>'
    h += '<div class="ls-p ls-q"><div class="ls-bh">שאלת דוגמה, נפתור אותה יחד</div>' + lines(d['q']) + '</div>'
    for n, (t, ls, bx) in enumerate(d['steps'], 1):
        h += f'<div class="ls-p ls-s"><div class="ls-st"><span class="ls-n">{n}</span><b>{mt(t)}</b></div>{lines(ls, n)}{"".join(box(b) for b in bx)}</div>'
    if SITE_C[0] and 'L:' + key in S.SG.S: h += '<div class="ls-p">' + S.SG.html('L:' + key, mt) + '</div>'
    if d.get('more'): h += '<div class="ls-p">' + box(('know', 'עוד דברים שכדאי להכיר', d['more'])) + '</div>'
    h += '<div class="ls-p ls-go"><div class="ls-bh">עכשיו השאלה שלך</div>' + lines(d['go']) + f'<a class="ls-a" href="#{qid}">לשאלה ↓</a></div></div>'
    return R.fix_cols(R.fix_bars(h)) + '<!--/ls-->\n'


def dia_of(seg, at):
    """השרטוט שעומד לבד בסעיף, לפני השאלה הראשונה (לא בתוך השלבים)"""
    for m in re.finditer('<div class="dia">', seg[:seg.index('<div class="box box-q sample"')]):
        b = seg[at:m.start()]
        if m.start() >= at and len(re.findall(r'<div\b', b)) == b.count('</div>'): return seg[m.start():S.div_end(seg, m.start())]
    return ''


def strip(page): return RE.sub('', page).replace('<div class="qg" hidden>', '<div class="qg">').replace('<div class="summary-sheet" hidden>', '<div class="summary-sheet">').replace('<div class="key-idea" hidden>', '<div class="key-idea">')


def summary(k, u, d, key):
    """סיכום הנושא (tools/lessons/summary.py). כל .us-p הוא חלק שנשאר שלם גם בקובץ היומי"""
    import fs_use as F
    P = lambda title, body: f'<div class="us-p"><div class="us-h">{title}</div>{body}</div>'
    h = f'<!--ls--><div class="ls us" id="sum-ex{u}"><div class="us-p us-top"><div class="us-k">סיכום הנושא</div><h4 class="us-t">{mt(d["t"])}</h4><p>{key}</p></div>'
    if d['fs']:
        it = [f'<div class="us-f"><div class="us-w">{mt(w)}</div>{F.text_html(F.CAT[k][j][2])}</div>' for j, w in d['fs']]
        h += '<div class="us-p"><div class="us-h">📄 מדף הנוסחאות</div>' + it[0] + '</div>' + ''.join(f'<div class="us-p us-in">{x}</div>' for x in it[1:])
        h += '<a class="ls-a us-a" href="files/formulas.pdf" target="_blank" rel="noopener">לדף הנוסחאות המלא ↗</a>'
    else: h += P('📄 מדף הנוסחאות', '<p>בנושא הזה אין נוסחה שלוקחים מהדף. הכול צריך לזכור.</p>')
    for n, (t, ls) in enumerate(d['mem']):
        h += f'<div class="us-p{" us-in" if n else ""}">' + ('' if n else '<div class="us-h">🧠 לזכור בעל פה, לא מופיע בדף</div>') + f'<div class="us-m"><b class="us-s">{mt(t)}</b>{lines(ls)}</div></div>'
    h += P('🔍 מה רואים, ומה עושים', '<dl class="us-d">' + ''.join(f'<div><dt>{mt(a)}</dt><dd>{mt(b)}</dd></div>' for a, b in d['how']) + '</dl>')
    h += P('⚠️ טעויות נפוצות', '<ul class="us-l">' + ''.join(f'<li>{mt(x)}</li>' for x in d['warn']) + '</ul>')
    return R.fix_cols(R.fix_bars(h + '</div>')) + '<!--/ls-->\n'


def summaries(k, page):
    sys.path.insert(0, os.path.join(HERE, 'lessons'))
    import summary as M
    for u, d in M.SUM[k].items():
        a = page.index(f'<section class="exercise" id="ex{u}"'); z = page.index('</section>', a); seg = page[a:z]
        key = re.search(r'<div class="key-idea">\s*<h4>.*?</h4>\s*<p>(.*?)</p>', seg, re.S)[1]; at = seg.index('<div class="summary-sheet">')
        seg = seg[:at] + summary(k, u, d, key) + seg[at:].replace('<div class="summary-sheet">', '<div class="summary-sheet" hidden>', 1).replace('<div class="key-idea">', '<div class="key-idea" hidden>', 1)
        page = page[:a] + seg + page[z:]
    return page


SITE_C = [False]


def inject(k, page):
    D = load(k); SITE_C[0] = k == 'C'
    for key, d in D.items():
        sid = re.match(r'ex\d+-s\d+', key)[0]
        a = page.index(f'<h3 class="q" id="{sid}"'); z = re.compile(r'<h3 class="q" id="|</section>').search(page, a + 10).start()
        seg = page[a:z]
        ids = re.findall(r'<div class="box box-q sample" id="([^"]+)"', seg)
        if key == sid: qid, at = ids[0], seg.index('<div class="callout callout-id">')
        else:
            qid = key + '-sample'; assert qid in ids, key
            at = seg.index(f'<div class="box box-q sample" id="{qid}"')
        if key == sid:      # כל המושגים של הסעיף: ההסבר הראשון, ומה שחדש בשאלה עם הסבר משלה - בהסבר שלה
            seen, own = set(), [x + '-sample' for x in D if x.startswith(sid + '-q')]
            QG[sid] = terms(seg, [x for x in ids if x not in own], seen)
            for x in own: QG[x[:-7]] = terms(seg, [x], seen)
            seg = seg.replace('<div class="qg">', '<div class="qg" hidden>'); page = page[:a] + seg + page[z:]
            at = seg.index('<div class="callout callout-id">')
        dia = ''
        if key == sid:      # השרטוט של השיטה עובר לתוך ההסבר
            dia = dia_of(seg, at)
        page = page[:a + at] + lesson(key, d, qid, QG[key], dia) + page[a + at:]
    return summaries(k, page)
