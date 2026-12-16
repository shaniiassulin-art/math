# -*- coding: utf-8 -*-
"""לוח למידה (#plan) - חדו״א 1 ואלגברה לינארית במקביל, ימים א׳-ה׳, 20.12.2026 עד 14.1.2027.

אותו לוח בשני האתרים (calculus-1, algebra-solutions), כעמוד נפרד כמו מבחני החזרה.
בכל יום, בכל קורס:
  1. ללמוד במדריך - רשימת הסעיפים המדויקת.
  2. מבחן יומי - שאלות מתרגילי הבית של אותם סעיפים (ובחלק מהימים גם שאלות ממבחנים). פותרים על דף, מצלמים ומגישים.
     הבדיקה: Gemini (עם המפתח של "חיפוש חכם") מקבל את קובץ השאלות ואת קובץ הפתרון הרשמי, ומחזיר ציון ומשוב לכל שאלה.
     שאלות אמריקאיות נבדקות בדף עצמו, מול התשובה של המבחן.
  3. אם נשאר זמן - שאר השאלות מהקבצים של אותם סעיפים (בדיקה עצמית מול קובץ הפתרון).
שבוע 4: מבחן מלא בכל יום (מבחנים שלא תרגלנו בשבועות 1-3), וביום האחרון "מבחן טעויות" - כל מה שלא הצליח.

המצב נשמר בדפדפן (localStorage, אותו מפתח בשני האתרים - הם באותו דומיין).
שימוש:  python3 tools/plan.py     (אחרי samples.py ו-build_hub.py; אפשר להריץ שוב - מחליף את הלוח הקודם)
"""
import datetime as dt
import html
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import review  # noqa: E402
import files_section  # noqa: E402

SITES = ['calculus-1', 'algebra-solutions']
SUBJ = {'C': dict(site='calculus-1', name='חדו״א 1', icon='📈', other='באתר החדו״א',
                  units=['calculus_12', 'calculus_34', 'calculus_510'], rv='review_calculus',
                  learned={'func', 'limits', 'cont', 'deriv', 'mvt', 'analysis', 'indef'}),
        'A': dict(site='algebra-solutions', name='אלגברה לינארית', icon='🧮', other='באתר האלגברה',
                  units=['algebra_solutions_u', 'algebra_solutions_u2'], rv='review_algebra',
                  learned={'complex', 'matrices', 'systems', 'det', 'spaces'})}
D = dt.date
DAYS = [D(2026, 12, 20) + dt.timedelta(days=i) for i in range(26)]
DAYS = [d for d in DAYS if d.weekday() not in (4, 5)]            # בלי שישי ושבת: 20 ימים, א׳-ה׳
assert len(DAYS) == 20 and DAYS[-1] == D(2027, 1, 14)

# ---------------------------------------------------------------- מה לומדים בכל יום (15 ימים) - (יחידה, מסעיף, עד סעיף)
LEARN = {
    'C': [(1, 1, 9), (1, 10, 19), (2, 1, 8), [(2, 9, 14), (3, 1, 3)], (3, 4, 10),
          [(3, 11, 15), (4, 1, 4)], (4, 5, 11), (4, 12, 15), (5, 1, 5), (6, 1, 7),
          (7, 1, 4), [(7, 5, 7), (8, 1, 3)], [(8, 4, 6), (9, 1, 2)], (9, 3, 4), (10, 1, 4)],
    'A': [(1, 1, 4), (1, 5, 9), (1, 10, 14), (2, 1, 5), (2, 6, 8),
          (3, 1, 4), (4, 1, 4), [(4, 5, 7), (5, 1, 2)], (5, 3, 5), (6, 1, 3),
          (6, 4, 6), (7, 1, 3), (7, 4, 6), [(8, 1, 3), (9, 1, 2)], (9, 3, 7)],
}
# שאלות ממבחנים בתוך המבחן היומי (חדו״א, שבועות 1-3): יום -> נושא. רק ממבחני תשפ״א-תשפ״ג, כדי שמבחני שבוע 4 יהיו חדשים.
EXAM_TOPIC_DAYS = {7: 'limits', 8: 'cont', 10: 'deriv', 11: 'mvt', 13: 'analysis', 14: 'indef'}
EARLY_EXAMS = {'21A', '22A', '22B', '23A', '23B'}
# שבוע 4
FINAL = {
    'C': [('exam', ['25A'], 'מועד א תשפ״ה'), ('exam', ['24A'], 'מועד א תשפ״ד'), ('exam', ['24S'], 'מבחן דוגמה תשפ״ד'),
          ('exam', ['26Q', '27Q'], 'שני בחני האמצע'), ('mistakes', None, 'מבחן טעויות')],
    'A': [('exam', ['S'], 'מבחן הדוגמה'), ('exam', ['A'], 'מועד א'), ('exam', ['B'], 'מועד ב'),
          ('review', None, 'חזרה'), ('mistakes', None, 'מבחן טעויות')],
}
CAP = 5
WEEKS = ['פונקציות וגבולות · מספרים מרוכבים ופולינומים',
         'רציפות ונגזרות · מטריצות ומערכות לינאריות',
         'משפטי הנגזרת, חקירה ואינטגרל · הופכית, דטרמיננטות ומרחבים',
         'מבחנים מלאים בשני הקורסים']
DAY_NAMES = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']
HEB = 'אבגדהוזחטיכלמנסעפצקרשת'


def esc(s): return html.escape(s, quote=True)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


# ---------------------------------------------------------------- המקור של כל סעיף -> שאלות בקבצים
def parse_src(src, subj, unit):
    """'תרגיל 1, שאלה 1(א,ב); תרגול נוסף, שאלה 1(ג)' -> [(file, part, n, subs)]; subs '' = כל השאלה"""
    out, cur = [], None
    for cl in re.split(r'[;·]', src):
        cl = cl.strip()
        if not cl: continue
        rest = cl
        m = re.match(r'תרגול נוסף(?: לתרגיל (\d+))?,?', cl)
        if subj == 'C' and m:
            cur = (f'hw{m.group(1) or unit}', 'extra'); rest = cl[m.end():]
        elif subj == 'C' and re.match(r'תרגיל (\d+)', cl):
            m = re.match(r'תרגיל (\d+),?', cl); cur = (f'hw{m.group(1)}', 'main'); rest = cl[m.end():]
        elif re.match(r'תרגיל כיתה (\d+)', cl):
            m = re.match(r'תרגיל כיתה (\d+),?', cl); cur = (f'class-{m.group(1)}', 'main'); rest = cl[m.end():]
        elif re.match(r'תרגיל בית (\d+)', cl):
            m = re.match(r'תרגיל בית (\d+),?', cl); cur = (f'home-{m.group(1)}', 'main'); rest = cl[m.end():]
        elif cl.startswith('תרגיל הקדמה'):
            cur = ('intro', 'main'); rest = cl[len('תרגיל הקדמה'):]
        if cur is None or 'שאל' not in rest: continue
        rest = re.sub(r'\(שלב \d+\)', '', rest[rest.index('שאל'):])
        for m in re.finditer(r'(\d+)\s*-\s*(\d+)|(\d+)\s*(?:\(([^)]*)\))?', rest):
            if m.group(1):
                out += [(cur[0], cur[1], n, '') for n in range(int(m.group(1)), int(m.group(2)) + 1)]
            else:
                subs = (m.group(4) or '').replace(' ', '')
                if subs and not re.fullmatch(r'[%s,\-]+' % HEB, subs): subs = ''
                out.append((cur[0], cur[1], int(m.group(3)), subs))
    return out


def file_name(f):
    if f == 'intro': return 'תרגיל ההקדמה'
    n = f.split('-')[-1].replace('hw', '')
    return ('תרגיל כיתה ' if f.startswith('class') else 'תרגיל בית ') + n


def norm_subs(s):
    """'א-ד,ב' -> 'א,ב,ג,ד'"""
    out = set()
    for x in s.split(','):
        if not x: continue
        m = re.fullmatch(r'(.)-(.)', x)
        if m and m.group(1) in HEB and m.group(2) in HEB:
            out |= set(HEB[HEB.index(m.group(1)):HEB.index(m.group(2)) + 1])
        else:
            out.add(x)
    return ','.join(sorted(out, key=lambda c: HEB.index(c) if c in HEB else 99))


def merge_subs(a, b):
    """'' = הכול"""
    if a == '' or b == '': return ''
    return norm_subs(a + ',' + b)


def build_data():
    units, srcs = {}, {}
    for k in SUBJ:
        units[k] = {}
        for mod in SUBJ[k]['units']:
            for u in load(os.path.join(HERE, 'units', mod + '.py'), mod).UNITS:
                secs = []
                for _, ss in u['parts']:
                    for s in ss:
                        sid = f'ex{u["n"]}-{s["id"]}'
                        secs.append((sid, s['title']))
                        srcs[(k, sid)] = parse_src(s.get('src', ''), k, u['n'])
                units[k][u['n']] = dict(short=u['short'], secs=secs)
    cfg = {k: json.load(open(os.path.join(ROOT, SUBJ[k]['site'], 'files', 'files.json'), encoding='utf-8')) for k in SUBJ}
    files = {k: {f['id']: f for f in cfg[k]['files']} for k in SUBJ}
    # כמה שאלות מוזכרות בכל חלק של כל קובץ - חיתוך תמונה רק כשהחלוקה של הקובץ מתאימה
    maxref = {}
    for (k, sid), qs in srcs.items():
        for f, p, n, s in qs: maxref[(k, f, p)] = max(maxref.get((k, f, p), 0), n)

    items = {}

    def hw_item(k, f, p, n, subs):
        subs = norm_subs(subs) if subs else ''
        iid = f'{f}:{p}:{n}' + (f':{subs}' if subs else '')
        lay = files[k][f]['layout']
        cnt = len(files_section.parts_of(lay).get(p, []))
        crop, page = None, None
        if cnt >= maxref[(k, f, p)] and n <= cnt:
            for label, segs in files_section.slices(lay):
                if label == (p, n):
                    crop = dict(w=lay['w'], x=lay.get('crop') or [0, lay['w']], segs=[[a, round(b, 1), round(c, 1)] for a, b, c in segs])
                    page = segs[0][0] if segs else None
        lbl = file_name(f) + (' · תרגול נוסף' if p == 'extra' else '') + f' · שאלה {n}'
        items[iid] = dict(k='hw', f=f, part=p, n=n, subs=subs, label=lbl, fl=file_name(f), crop=crop, page=page)
        return iid

    def ex_item(k, q, m):
        exams = dict(m.EXAMS)
        qt, _, op = q['q'].partition('§§OPTS§§')
        sol = '\n'.join(t + ': ' + ' / '.join(ls) for t, ls in q['steps']) + '\nתשובה: ' + q['ans']
        ans = q['ans'].strip()[:1] if q.get('mc') else ''
        items[q['id']] = dict(k='ex', label=f'{exams[q["exam"]]} · {q["num"]}', mc=bool(q.get('mc')), ans=ans,
                              nopts=len(op.split('|||')) if op else 0, text=qt.strip() + ('\nאפשרויות: ' + ' | '.join(
                                  f'{l}. {x}' for l, x in zip('אבגדהוזח', op.split('|||'))) if op else ''), sol=sol)
        return q['id']

    tests, days = {}, {k: [] for k in SUBJ}
    for k in SUBJ:
        m = review.data(SUBJ[k]['rv'])
        learned = lambda q: set(q['topics']) <= SUBJ[k]['learned']
        used_ex = set()
        tested = {}                                    # (f,p,n) -> subs שכבר נבדקו
        for i, spec in enumerate(LEARN[k]):
            spec = spec if isinstance(spec, list) else [spec]
            secs = []
            for u, a, b in spec:
                secs += [(u, j + 1, sid, t) for j, (sid, t) in enumerate(units[k][u]['secs']) if a <= j + 1 <= b]
            # מועמדים למבחן: שאלות "התרגיל" (חדו״א) / תרגיל הבית (אלגברה), לפי הסדר של הסעיפים
            per_sec, practice = [], {}
            for u, j, sid, t in secs:
                cand = []
                for f, p, n, s in srcs[(k, sid)]:
                    key = (f, p, n)
                    test_kind = (k == 'C' and p == 'main') or (k == 'A' and (f.startswith('home') or f == 'intro'))
                    if test_kind:
                        if key in tested and (tested[key] == '' or (s and set(norm_subs(s).split(',')) <= set(tested[key].split(',')))):
                            continue
                        if key in tested and s and tested[key]:
                            s = ','.join(x for x in norm_subs(s).split(',') if x not in tested[key].split(','))
                        cand.append((key, s))
                    else:
                        practice[key] = merge_subs(practice.get(key, s), s) if key in practice else s
                per_sec.append(cand)
            cap = CAP - (1 if i in EXAM_TOPIC_DAYS and k == 'C' else 0)
            chosen = {}
            r = 0
            while len(chosen) < cap and any(len(c) > r for c in per_sec):
                for c in per_sec:
                    if len(c) > r and len(chosen) < cap:
                        key, s = c[r]
                        chosen[key] = merge_subs(chosen[key], s) if key in chosen else s
                r += 1
            # אותה שאלה עם סעיפים נוספים באותו יום - מצרפים
            for c in per_sec:
                for key, s in c:
                    if key in chosen: chosen[key] = merge_subs(chosen[key], s)
                    else: practice[key] = merge_subs(practice[key], s) if key in practice else s
            for key, s in chosen.items():
                tested[key] = merge_subs(tested[key], s) if key in tested else s
            ids = [hw_item(k, f, p, n, s) for (f, p, n), s in sorted(chosen.items(), key=lambda kv: (kv[0][0].split('-')[0], int(re.sub(r'\D', '', kv[0][0]) or 0), kv[0][1] != 'main', kv[0][2]))]
            if k == 'C' and i in EXAM_TOPIC_DAYS:
                t = EXAM_TOPIC_DAYS[i]
                pool = [q for q in m.Q if q['exam'] in EARLY_EXAMS and t in q['topics'] and learned(q) and q['id'] not in used_ex]
                pool.sort(key=lambda q: (not q.get('mc'), q['exam'], q['id']))
                for q in pool[:3]:
                    used_ex.add(q['id']); ids.append(ex_item(k, q, m))
            prac = [hw_item(k, f, p, n, s) for (f, p, n), s in sorted(practice.items(), key=lambda kv: (kv[0][0], kv[0][1] != 'main', kv[0][2]))]
            key = f'{DAYS[i].isoformat()}-{k}'
            tests[key] = dict(subj=k, kind='hw', items=ids, title='מבחן יומי')
            days[k].append(dict(t='learn', secs=[(u, j, sid, tt) for u, j, sid, tt in secs], spec=spec, test=key, practice=prac))
        for j, (kind, ex, title) in enumerate(FINAL[k]):
            day = DAYS[15 + j]
            key = f'{day.isoformat()}-{k}'
            if kind == 'exam':
                qs = [q for q in m.Q if (set([q['exam']] + q.get('also', [])) & set(ex)) and learned(q) and q['id'] not in used_ex]
                tests[key] = dict(subj=k, kind='exam', items=[ex_item(k, q, m) for q in qs], title=title)
                days[k].append(dict(t='exam', test=key, title=title))
            elif kind == 'mistakes':
                tests[key] = dict(subj=k, kind='mistakes', items=[], title=title)
                days[k].append(dict(t='mistakes', test=key, title=title))
            else:
                days[k].append(dict(t='review'))
    return units, items, tests, days


# ---------------------------------------------------------------- HTML
def build(site, data):
    units, items, tests, days = data
    here = [k for k in SUBJ if SUBJ[k]['site'] == site][0]

    def base(k): return '' if k == here else f'../{SUBJ[k]["site"]}/'

    def files_line(k, ids):
        by = {}
        for iid in ids:
            it = items[iid]
            by.setdefault((it['f'], it['part']), []).append(it['n'] if not it['subs'] else f'{it["n"]} ({it["subs"]})')
        b = base(k)
        out = []
        for (f, p), ns in by.items():
            nm = file_name(f) + (' · תרגול נוסף' if p == 'extra' else '')
            out.append(f'<li><b>{nm}:</b> {"שאלה" if len(ns) == 1 else "שאלות"} {", ".join(map(str, ns))} '
                       f'<span class="pl-fl"><a href="{b}files/{f}.pdf" target="_blank" rel="noopener">קובץ</a> · '
                       f'<a href="{b}files/{f}-solution.pdf" target="_blank" rel="noopener">פתרון</a></span></li>')
        return '<ul class="pl-flist">' + ''.join(out) + '</ul>'

    def test_line(k, key):
        t = tests[key]
        n_hw = sum(1 for i in t['items'] if items[i]['k'] == 'hw')
        n_ex = len(t['items']) - n_hw
        n_mc = sum(1 for i in t['items'] if items[i]['k'] == 'ex' and items[i]['mc'])
        if t['kind'] == 'mistakes':
            what = 'כל השאלות שלא הצליחו במבחנים הקודמים (פחות מ-70)'
        elif t['kind'] == 'exam':
            what = f'{len(t["items"])} שאלות ({n_mc} אמריקאיות) · בתנאי מבחן, עם דף הנוסחאות בלבד'
        else:
            src = sorted({items[i]['fl'] for i in t['items'] if items[i]['k'] == 'hw'})
            what = f'{n_hw} שאלות מ{" ומ".join(src)}' + (f' + {n_ex} שאלות ממבחנים ({n_mc} אמריקאיות)' if n_ex else '')
        btn = (f'<button type="button" class="pl-test-btn" data-test="{key}">להתחלת המבחן</button>' if k == here else
               f'<a class="pl-test-btn" href="{base(k)}?test={key}#plan-{key[:10]}">למבחן {SUBJ[k]["other"]} ↗</a>')
        return (f'<li class="pl-task pl-test" data-id="{key}" data-test="{key}"><span class="pl-st" aria-hidden="true"></span><div class="pl-body">'
                f'<span class="pl-t">📝 {esc(t["title"])}</span> <span class="pl-sub">· {what}</span>'
                f'<div class="pl-res"></div><div class="pl-act">{btn}</div></div></li>')

    def col(k, i, day):
        d = days[k][i]
        key = f'{day.isoformat()}-{k}'
        b = base(k)
        steps = []
        if d['t'] == 'learn':
            rng = ' + '.join(f'יחידה {u}' + (f', סעיפים {a}–{z}' if not (a == 1 and z == len(units[k][u]['secs'])) else ' כולה')
                             for u, a, z in d['spec'])
            lis = ''.join(f'<li><a href="{b}#{sid}"><span class="pl-sn">{u}.{j}</span> {esc(t)}</a></li>' for u, j, sid, t in d['secs'])
            steps.append(f'<li class="pl-task" data-id="{key}-learn"><label class="pl-cb"><input type="checkbox" aria-label="סיימתי ללמוד"></label><div class="pl-body">'
                         f'<span class="pl-t">1. 📖 ללמוד במדריך · {rng}</span>'
                         f'<div class="pl-how">בכל סעיף: קוראים את ההסבר, פותרים לבד את שאלת הדוגמה, ורק אז פותחים את הפתרון.</div>'
                         f'<ol class="pl-secs">{lis}</ol></div></li>')
            steps.append(test_line(k, d['test']).replace('📝 מבחן יומי', '2. 📝 מבחן יומי'))
            if d['practice']:
                steps.append(f'<li class="pl-task pl-opt" data-id="{key}-prac"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">'
                             f'<span class="pl-t">3. ✏️ אם נשאר זמן: עוד תרגול מאותם סעיפים</span>'
                             f'<div class="pl-how">לא חלק מהמבחן. פותרים ובודקים לבד מול קובץ הפתרון.</div>{files_line(k, d["practice"])}</div></li>')
        elif d['t'] in ('exam', 'mistakes'):
            steps.append(test_line(k, d['test']))
            steps.append(f'<li class="pl-task" data-id="{key}-redo"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">'
                         f'<span class="pl-t">✏️ אחרי הבדיקה: לפתור שוב לבד כל שאלה שלא הצליחה</span>'
                         f'<div class="pl-how">לפי המשוב, ואז להשוות לפתרון המלא.</div></div></li>')
            if d['t'] == 'mistakes':
                steps.append(sheet_task(k, key))
        else:
            steps.append(sheet_task(k, key))
            last = max(units[k])
            links = ' · '.join(f'<a href="{b}#ex{n}">{n}</a>' for n in range(1, last + 1))
            steps.append(f'<li class="pl-task" data-id="{key}-keys"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">'
                         f'<span class="pl-t">🔁 הסיכום ונקודות המפתח בסוף כל יחידה</span>'
                         f'<div class="pl-files">יחידות {links}</div>'
                         f'<div class="pl-how">לכל סוג שאלה: איך מזהים אותו ומה הצעד הראשון.</div></div></li>')
        return (f'<div class="pl-col{" pl-here" if k == here else ""}" data-s="{k}"><div class="pl-ch">{SUBJ[k]["icon"]} {SUBJ[k]["name"]}</div>'
                f'<ul class="pl-tasks">{"".join(steps)}</ul></div>')

    def sheet_task(k, key):
        return (f'<li class="pl-task" data-id="{key}-sheet"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">'
                f'<a class="pl-go" href="{base(k)}files/formulas.pdf" target="_blank" rel="noopener">📄 מעבר על דף הנוסחאות</a>'
                f'<div class="pl-how">זה הדף שיהיה במבחן. לכל נוסחה: באיזה סוג שאלה משתמשים בה.</div></div></li>')

    h = ['\n    <!-- plan:start --><section class="plan-section" id="plan" aria-labelledby="planTitle">',
         '<h2 id="planTitle">🗓️ לוח למידה · 20.12–14.1</h2>',
         '<p class="pl-intro">חדו״א 1 ואלגברה לינארית במקביל, בימים א׳–ה׳. בכל יום, בכל קורס:</p>',
         '<ol class="pl-rules"><li><b>📖 ללמוד</b> את הסעיפים של היום במדריך.</li>'
         '<li><b>📝 מבחן יומי</b> על אותם סעיפים: השאלות מתרגילי הבית. פותרים על דף, מצלמים ומגישים. '
         'הבדיקה היא מול קובץ הפתרון הרשמי, ומקבלים ציון ומשוב לכל שאלה. אחרי הבדיקה המשימה מסומנת כבוצעה.</li>'
         '<li><b>✏️ אם נשאר זמן</b> - עוד שאלות מאותם סעיפים, בבדיקה עצמית.</li></ol>'
         '<p class="pl-intro">בשבוע האחרון: מבחן מלא בכל יום, ובסוף מבחן טעויות. הבדיקה משתמשת במפתח של "✨ חיפוש חכם".</p>',
         '<div class="pl-top">'
         + ''.join(f'<div class="pl-prog" data-s="{k}"><div class="pl-prog-h">{SUBJ[k]["icon"]} {SUBJ[k]["name"]} <b class="pl-pc">0%</b></div>'
                   f'<div class="pl-bar"><i></i></div><div class="pl-pn"></div></div>' for k in ['C', 'A'])
         + '</div>',
         '<div class="pl-tools"><button type="button" class="pl-btn" id="plToday">📍 היום</button>'
         '<label class="pl-chip"><input type="checkbox" id="plOpen"><span>רק מה שעוד לא עשיתי</span></label></div>']
    for i, day in enumerate(DAYS):
        if i % 5 == 0:
            if i: h.append('</div>')
            h.append(f'<div class="pl-week"><h3 class="pl-wh">שבוע {i // 5 + 1} <span>{WEEKS[i // 5]}</span></h3>')
        cols = col('C', i, day) + col('A', i, day)
        h.append(f'<article class="pl-day" id="plan-{day.isoformat()}" data-date="{day.isoformat()}">'
                 f'<header class="pl-dh"><span class="pl-dn">יום {DAY_NAMES[day.weekday()]}</span> <span class="pl-dd">{day.day}.{day.month}</span>'
                 f'<span class="pl-badge"></span></header><div class="pl-cols">{cols}</div></article>')
    h.append('</div>')
    # רק מה שהמבחנים של האתר הזה צריכים
    mine = {key: t for key, t in tests.items() if t['subj'] == here}
    need = {i for t in mine.values() for i in t['items']}
    pdata = dict(subj=here, name=SUBJ[here]['name'], tests=mine, items={i: items[i] for i in need})
    h.append('<script type="application/json" id="planData">' + json.dumps(pdata, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    h.append('</section><!-- plan:end -->\n')
    return ''.join(h)


ASSETS = open(os.path.join(HERE, 'plan_assets.html'), encoding='utf-8').read() if os.path.exists(os.path.join(HERE, 'plan_assets.html')) else ''


def apply(site, page, data):
    page = re.sub(r'\n?\s*<!-- plan:start -->.*?<!-- plan:end -->\n?', '\n', page, flags=re.S)
    a = page.find('<!-- plan-assets:start -->')
    if a != -1:
        page = page[:a] + page[page.index('<!-- plan-assets:end -->') + len('<!-- plan-assets:end -->\n'):]
    i = page.index('<!-- review:start -->')
    page = page[:i] + build(site, data).lstrip('\n') + '\n    ' + page[i:]
    i = page.rindex('</body>')
    return page[:i] + ASSETS + page[i:]


def main():
    data = build_data()
    if '--report' in sys.argv:
        units, items, tests, days = data
        for key, t in sorted(tests.items()):
            print(key, t['kind'], len(t['items']), ' | '.join(items[i]['label'] + (f' ({items[i]["subs"]})' if items[i].get('subs') else '') + ('' if items[i].get('crop') or items[i]['k'] == 'ex' else ' [no crop]') for i in t['items']))
        return
    for site in SITES:
        p = os.path.join(ROOT, site, 'index.html')
        page = apply(site, open(p, encoding='utf-8').read(), data)
        open(p, 'w', encoding='utf-8').write(page)
        print(f'{site}: study plan {len(DAYS)} days, {sum(1 for t in data[2].values() if t["subj"] == [k for k in SUBJ if SUBJ[k]["site"] == site][0])} tests')


if __name__ == '__main__':
    main()
