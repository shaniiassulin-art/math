# -*- coding: utf-8 -*-
"""דף המחברת: בסוף כל פתרון - תמונה של הפתרון כמו שכותבים אותו במחברת ובמבחן.
התוכן: מה שנכתב ביד ב-tools/notebook/{c,a,t}.txt; לכל שאלה אחרת - השלבים הקצרים של הפתרון (tools/samples), בלי ההערות הלימודיות (auto).  "#שאלה", ואחריה שורות: טקסט עם $נוסחה$, "$$נוסחה$$" בשורה משלה,
"÷מחולק ; מחלק" (חילוק ארוך, מחושב כאן), "! תשובה" (במסגרת).
שימוש:  python3 tools/notebook.py  (כותב notebook/pages.json) ואז  node tools/notebook_images.js [regex]   -> <אתר>/nb-img/<שאלה>.webp + index.json"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = {'calculus-1': 'c', 'algebra-solutions': 'a', 'algebra-theory': 't'}
RV = {'calculus-1': 'review_calculus', 'algebra-solutions': 'review_algebra'}      # שאלות ממבחנים; באתר החומר אותן שאלות כמו בתרגול


def glue(x):
    """סימן פיסוק נצמד לנוסחה שלפניו ולא יורד לבד לשורה הבאה"""
    x = re.sub(r'(\$[^$]+\$)\s+([.,:;])(?=\s|$)', r'\1\2', x)
    return re.sub(r'(?<![\w$])((?:[א-ת]{1,2}-)?\(?\$[^$]+\$\)?[.,:;]?)', lambda m: '<span class="nw">' + m[1] + '</span>' if not re.fullmatch(r'\$[^$]+\$', m[1]) else m[1], x)

def parse(site):
    out, k, ps = {}, None, [os.path.join(HERE, 'notebook', SITE[site] + n + '.txt') for n in ('', '2')]
    for ln in '\n'.join(open(p, encoding='utf-8').read() for p in ps if os.path.exists(p)).split('\n'):
        if ln.startswith('#'):
            k = ln[1:].strip(); assert k not in out, k; out[k] = []
        elif ln.strip(): out[k].append(ln.strip())
    return out


DROPT = re.compile(r'^(ה?כלל|הכללים|הכלים|הכלי|תזכורת|שימי לב|מה מחפשים|למה|מה הכתיב|ה?רעיון|מה קובע|זוכרים|נזכרים|איך|מה (יכול|בודקים|נתון|קורה|אומר|מבקשים|צריך)|הגדרה|הגדרות|כלים|אינטואיציה|לקח|המסקנה הכללית|קודם מבינים|מבינים)')
DROPL = re.compile(r'שימי לב|לזכור|קל יותר|קל ל|בחינם|בציור|כדאי|טעות נפוצה|הטעות הנפוצה|טיפ|זכרי|כאן אין בעיה|בקובץ הפתרון|בפתרון הרשמי|הכלל:|הכלי|תמיד עוזר|הרעיון|למה\?|תמיד הסימן|בדיקה מהירה|המטרה:|יותר נוח|נוח יותר|אפשר גם|דרך אחרת|לא נבהלים|בגרף רואים|להשוואה|אותו אינטגרל כמו|זה רמז|המלכודת|מעגל אינסופי|מדמיינים|כמעט תמיד המצב|"מרים"|כלל הזהב|השיטה:|שיטת גאוס:|קיצור דרך|הכלל ל|כללי פעולות|איך קוראים|לא מאחדים|לא כופלים במכנה|במצגת|^(כותבים איבר כללי|צריך לבדוק שתי|במקום לחלק|כשבתוך האינטגרל|כדי להוכיח התכנסות|מתי ניתנת|כאן רוצים|שמים את|הצגה קוטבית|קוטנגנס הוא|אף אחת מהן|זוויות שונות|הפונקציה אף פעם|בת.ל =|מדרגים למשולשת, ועוקבים)')
VERB = re.compile(r'^(מציבים|מצמצמים|מחלקים|כופלים|גוזרים|מחסרים|מחסירים|מחברים|מפרקים|מוציאים|משווים|פותרים|מאפסים|מדרגים|מחשבים|מסמנים|מכנה|חיתוך|קמירות|עלייה|תחום|אסימפטוט|גבול|מקרה|כפל בצמוד|פירוק|בדיקת|בודקים|מניחים|חזקות|נגזרת|אינטגר|שטח|נפח|הצבה|אינדוקציה|בסיס|צעד|לופיטל|קצוות|נקודות|מינימום|מקסימום|משמאל|מימין|כיוון|מוצאים|כותבים|בוחרים|מקום|רושמים|המקרה|זוגיות|מעבירים|מעלים|משלימים|השלמה|הפרש|המשיק|משוואת|שיפוע)')


def auto(q, graphs=()):
    """דף מחברת מהשלבים הקצרים: אותיות הסעיפים, הנוסחאות והנימוקים. בלי כללים, תזכורות והערות לימוד"""
    def clean(x):
        x = re.sub(r'</?(b|i|small)>', '', re.sub(r'<br>', ' ', str(x)))
        return re.sub(r'[✓✗]', '', x).strip().lstrip('§').strip()
    out, part = [], None
    for t, ls in q['steps']:
        t = clean(re.sub(r'^שלב \d+( במצגת)?\s*[:\-]\s*', '', t)); m = re.match(r'^([א-ת])(?:\s*[-–:]\s*(.*))?$', t)
        if m:
            if m[1] != part: part = m[1]; out.append(part + '.')
            t = m[2] or ''
        if DROPT.search(t): continue
        body = []
        for l in ls:
            l = clean(l)
            if not l or re.match(r'^[a-z]+:', l) or DROPL.search(l): continue
            if l.startswith(('= ', '↓ ')):
                a = [z.strip() for z in re.split(r'(?:^|\s)\|(?=\s)', l[2:]) if z.strip()]
                if len(a) > 1:
                    one = re.fullmatch(r'\$([^$]+)\$', a[0]); two = re.match(r'\$([^$]+)\$', a[1])
                    if one and two and not re.search(r'[=<>]|\\(leq?|geq?|to|ne|neq|in|approx|leftrightarrow)\b|L_|^[a-z]$', one[1]) and not re.match(r'\s*(=|\\to|<|>|\\)', two[1]) and '=' not in two[1].split('\\')[0]:
                        body.append(f'${one[1]}={two[1]}$' + a[1][two.end():])
                    else: body.append(f'{a[0]}: {a[1]}')
                elif a: body.append(a[0])
                continue
            l = l.lstrip('•').strip()
            if re.fullmatch(r'\$\$.+\$\$', l) and '\\qquad' in l and 'begin{' not in l: body += ['$$' + z.strip(' ,') + '$$' for z in l[2:-2].split('\\qquad') if z.strip(' ,')]
            else: body.append(l)
        if not body: continue
        if VERB.match(t): out.append(t.rstrip(':') + ':')
        out += ['$$' + l[1:].rstrip('.')[:-1] + '$$' if re.fullmatch(r'\$[^$]+\$[.]?', l) else l for l in body]
    res = []
    for l in out:
        if res and re.fullmatch(r'[א-ת]\.', res[-1]) and not l.startswith('$$'): res[-1] += ' ' + l
        else: res.append(l)
    res += ['~' + g for g in graphs]
    ans = clean(q['ans']); ans = re.split(r'\s(?=[א-ח]\. )', ans) if re.search(r'(^|\s)א\. ', ans) else [ans]
    return res + ['! ' + a.strip() for a in ans if a.strip()]


def everything(site, S):
    """{שאלה: שורות} לכל השאלות באתר: מה שנכתב ביד, ולשאר auto"""
    keep, S.detail = S.detail, lambda s, d: d
    try: data = S.load(site)
    finally: S.detail = keep
    S.SITE[0] = site; hand, out = parse(site), {}
    for sid, v in data.items():
        for i, q in enumerate(v if isinstance(v, list) else [v]):
            k = sid if not i else f'{sid}-q{i + 1}'
            out[k] = hand.pop(k, None) or auto(q, [d for _, d in S.OG.dia(site, k, q.get('dia', [])) if not d.startswith('cap:')])
    if site in RV:
        import review
        for q in review.data(RV[site]).Q: out['rv-' + q['id']] = hand.pop('rv-' + q['id'], None) or auto(q)
    assert not hand, list(hand)
    return out


CALC = re.compile(r'^(חשבו|מצאו את הגבול|מצאו את ערך|פשטו|פתחו|גזרו|מצאו את הנגזרות?|רשמו בהצגה|רשמו הצגה|פתרו)')


def ask(q):
    """השאלה בעיפרון בתחילת השורות הריקות של הקובץ היומי, חלק לכל סעיף: [[גרסה מלאה, גרסה קצרה], ...].
    חישוב: הביטוי וסימן שוויון, וממשיכים משם. שאלה במילים: הנתון והמשימה"""
    t = re.sub(r'\s+', ' ', re.sub(r'</?[a-z][^>]*>', ' ', q['q'].split('§§OPTS§§')[0])).replace('\\ ', ' ').strip()
    ms = [m for m in re.finditer(r'(?:^|(?<=\s))([א-י])\. ', t)]; seq = []
    for m in ms:
        if not seq or 'אבגדהוזחטי'.find(m[1]) > 'אבגדהוזחטי'.find(seq[-1][1]): seq.append(m)
    if len(seq) < 2: intro, parts = '', [('', t)]
    else: intro, parts = t[:seq[0].start()].strip(), [(m[1], t[m.end():(seq[i + 1].start() if i + 1 < len(seq) else len(t))].strip()) for i, m in enumerate(seq)]
    head = intro or t; calc = bool(CALC.match(head))
    out = []
    def one(let, x):
        x = x.strip().rstrip('.,;'); pre = let + '. ' if let else ''
        y = re.sub(r'^(חשבו|גזרו|פתרו|פשטו)?:?\s*(את\s+)?(?=\$)', '', x) if calc else x
        m = re.fullmatch(r'\$([^$]+)\$(.{0,30})', y)
        if m and (calc or let) and not re.search(r'[א-ת]{3}', m[2]):
            f = m[1].strip(); eq = re.search(r'=|\\begin\{cases|\\leq?(?![a-z])|\\geq?(?![a-z])', re.sub(r'_\{[^{}]*\}', '', f))
            return ['@' + pre + '|' + f + ('=' if calc and not eq else '')]
        fs = re.findall(r'\$[^$]+\$', x)
        return [pre + x] + ([pre + ' , '.join(fs[:6])] if fs else [])
    if intro and '$' in intro and not calc: out.append([intro.rstrip(':') , ' , '.join(re.findall(r'\$[^$]+\$', intro)[:6])])
    for let, x in parts: out.append(one(let, x))
    if len(out) > 1 and not parts[0][0] == '' and intro and '$' in intro and not calc: out[0] = ['+' + z for z in out[0]]      # הנתון ומיד אחריו סעיף א, בלי מקום לפתרון ביניהם
    return out


def ask_html(x, mathify):
    """'@א. |נוסחה' - האות מימין והביטוי משמאל, כדי שאפשר יהיה להמשיך לכתוב אחרי ה-="""
    if x.startswith('@'):
        a, f = x[1:].split('|', 1); return f'<div class="qm"><b>{a}</b><div class="m">{mathify("$" + chr(92) + "displaystyle " + f + "$")}</div></div>'
    x = glue(re.sub(r'\$([^$]+)\$', r'$\\displaystyle \1$', x)); return f'<p>{mathify(x)}</p>'


def longdiv(a, b):
    """חילוק ארוך כמו בפתרונות של הקורס: המנה למעלה, המחלק מימין לקו, וכל חזקה בעמודה שלה"""
    import sympy as sp
    a, b = (re.sub(r'(?<=\d)(?=[a-z(])', '*', z) for z in (a, b))
    A, B = sp.sympify(a), sp.sympify(b); x = sorted((A + B).free_symbols, key=str)[0]
    A, B = sp.Poly(A, x), sp.Poly(B, x); n = A.degree(); cols = n + 1
    def term(c, d, first):
        s = sp.latex(abs(c)) if (abs(c) != 1 or d == 0) else ''
        return ('-' if c < 0 else '' if first else '+'), s + (f'{x}^{d}' if d > 1 else f'{x}' if d == 1 else '')
    def row(p, cls='', down=None, sign=''):
        cells, first = '', True
        for d in range(n, -1, -1):
            c = p.coeff_monomial(x ** d) if not p.is_zero else 0
            zero = p.is_zero and d == 0
            show = c != 0 and (down is None or d >= down)
            if zero: g, t = '', '0'
            elif show: g, t = term(c, d, first); first = False
            else: g, t = '', ''
            cells += f'<span class="dg">{"$" + g + "$" if g else ""}</span><span class="dt">{"$" + t + "$" if t else ""}</span>'
        ds = [n - d for d in range(n, -1, -1) if (p.coeff_monomial(x ** d) if not p.is_zero else d == 0)]
        lead = min(ds)      # הקו מתחת למה שמחסרים: מהחזקה הראשונה ועד סוף השורה
        rule = f'<u style="grid-column:{2 * lead + 1}/-1"></u>' if cls == 'mul' else ''
        return f'<div class="dr {cls}">{sign}{cells}{rule}</div>'
    q, r, rows = sp.Poly(0, x), A, []
    while not r.is_zero and r.degree() >= B.degree():
        t = sp.Poly(r.LC() / B.LC() * x ** (r.degree() - B.degree()), x); q += t; m = t * B
        rows.append((m, 'mul', r.degree())); r = r - m; rows.append((r, 'rem', 0))
    assert sp.expand(q.as_expr() * B.as_expr() + r.as_expr() - A.as_expr()) == 0
    h = row(q, 'quo') + '<div class="dv">' + row(A, 'top') + f'<span class="by">${sp.latex(B.as_expr())}$</span></div>'
    for p, c, d in rows: h += row(p, c, sign='<i class="mn">$-$</i>' if c == 'mul' else '')
    return f'<div class="div" style="--n:{cols}">{h}</div>'


def html(lines, mathify):
    h = ''; ans = []
    def flush():
        nonlocal h, ans
        if ans: h += '<div class="an">' + ''.join(f'<p>{mathify(x)}</p>' for x in ans) + '</div>'; ans = []
    for x in lines:
        if x.startswith('!'): ans.append(re.sub(r'\$([^$]+)\$', r'$\\displaystyle \1$', glue(x[1:].strip()))); continue
        flush()
        if x.startswith('~'): h += '<div class="gr">' + _S.special_line(x[1:]) + '</div>'
        elif x.startswith('÷'): h += re.sub(r'\$[^$]+\$', lambda m: mathify(m[0]), longdiv(*x[1:].split(';')))
        elif re.fullmatch(r'\$\$.+\$\$', x): h += f'<div class="m">{mathify("$" + chr(92) + "displaystyle " + x[2:-2] + "$")}</div>'
        else:
            x = glue(x)
            x = re.sub(r'\$\$([^$]+)\$\$', r'$\1$', x)
            m = re.match(r'([א-ת])\.\s*(.*)$', x)
            h += f'<p class="sec"><b>{m[1]}.</b> {mathify(m[2])}</p>' if m else f'<p>{mathify(x)}</p>'
    flush(); return h


def put(site, page):
    """התמונה נכנסת אחרי התשובה, בתוך הפתרון"""
    page = re.sub(r'<!--nb-->.*?<!--/nb-->', '', page, flags=re.S)
    IX = {}
    for s in [site] + (['algebra-solutions'] if site == 'algebra-theory' else []):
        p = os.path.join(ROOT, s, 'nb-img', 'index.json')
        if os.path.exists(p):
            ix = json.load(open(p, encoding='utf-8'))
            for k, x in ix['q'].items():
                if s == site or k.startswith('rv-'): IX[k] = ('' if s == site else f'../{s}/', x)
    from samples import div_end
    out, last = [], 0
    for m in re.finditer(r'<div class="sample-sol" id="([\w-]+)-sol"', page):
        if m[1] not in IX: continue
        d, (w, h, v) = IX[m[1]]; j = div_end(page, m.start()) - len('</div>')
        out += [page[last:j], f'<!--nb--><figure class="nb"><figcaption>כך כותבים את זה במחברת ובמבחן</figcaption><img src="{d}nb-img/{m[1]}.webp?v={v}" width="{w // 2}" height="{h // 2}" '
                'loading="lazy" decoding="async" alt="דף מחברת עם הפתרון המלא, כמו שכותבים אותו במבחן"></figure><!--/nb-->']; last = j
    return ''.join(out) + page[last:]


if __name__ == '__main__':
    sys.path.insert(0, HERE); import samples as _S
    P, Q = {}, {}
    for s in SITE:
        P[s] = {}
        for k, v in everything(s, _S).items():
            _S.SITE[0] = s
            P[s][k] = html(v, _S.mathify)
    for s in RV:
        import review
        keep, _S.detail = _S.detail, lambda a, d: d
        data = _S.load(s); _S.detail = keep; _S.SITE[0] = s
        L = [(sid if not i else f'{sid}-q{i + 1}', q) for sid, v in data.items() for i, q in enumerate(v if isinstance(v, list) else [v])] + [('rv-' + q['id'], q) for q in review.data(RV[s]).Q]
        Q[s] = {k: [[('+' if z.startswith('+') else '') + ask_html(z.lstrip('+'), _S.mathify) for z in c] for c in ask(q)] for k, q in L}
    json.dump(Q, open(os.path.join(HERE, 'notebook', 'ask.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(P, open(os.path.join(HERE, 'notebook', 'pages.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    if '-t' in sys.argv:
        for s in SITE: print('\n'.join('#' + k + '\n' + '\n'.join(v) for k, v in everything(s, _S).items()))
