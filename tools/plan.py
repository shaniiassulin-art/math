# -*- coding: utf-8 -*-
"""לוח למידה (#plan) - חדו״א 1 ואלגברה לינארית במקביל, ימים א׳-ה׳, 20.12.2026 עד 14.1.2027.

אותו לוח בשני האתרים (calculus-1, algebra-solutions), כעמוד נפרד כמו מבחני החזרה.
בכל יום, בכל קורס:
  1. ללמוד במדריך - רשימת הסעיפים המדויקת.
  2. מבחן יומי - שאלות מתרגילי הבית של אותם סעיפים (ובחלק מהימים גם שאלות ממבחנים). פותרים על דף, מצלמים ומגישים.
     הבדיקה: Gemini (עם המפתח של "חיפוש חכם") מקבל את קובץ השאלות ואת קובץ הפתרון הרשמי, ומחזיר ציון ומשוב לכל שאלה.
     שאלות אמריקאיות נבדקות בדף עצמו, מול התשובה של המבחן.
  3. אם נשאר זמן - שאר השאלות מהקבצים של אותם סעיפים (בדיקה עצמית מול קובץ הפתרון).
שבוע 4: מבחן מלא בכל יום (מבחנים שלא תרגלנו בשבועות 1-3), ושאלה שלא הצליחה חוזרת במבחן יומי כמה ימים אחר כך.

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
from plan_hl import HL as _HL_ALL  # noqa: E402
import files_section  # noqa: E402
import lessons  # noqa: E402
import exam_focus  # noqa: E402  מה חובה לפי מבחני העבר
import exam_like  # noqa: E402  לאיזו שאלת מבחן דומה כל שאלה לדוגמה
import fs_use  # noqa: E402  הנוסחה עצמה בתוך השלב
import fs_marks  # noqa: E402  הדגשת שורות שמופיעות בדף הנוסחאות
from ltr import bdi  # noqa: E402  כיוון של ביטויים בתוך עברית

SITES = ['calculus-1', 'algebra-solutions']
SUBJ = {'C': dict(site='calculus-1', name='חדו״א 1', icon='📈', other='באתר החדו״א',
                  units=['calculus_12', 'calculus_34', 'calculus_510', 'calculus_1113'], rv='review_calculus',
                  learned={'func', 'limits', 'cont', 'deriv', 'mvt', 'analysis', 'indef', 'definite', 'improper'}),
        'A': dict(site='algebra-solutions', name='אלגברה לינארית', icon='🧮', other='באתר האלגברה',
                  units=['algebra_solutions_u', 'algebra_solutions_u2', 'algebra_solutions_u3'], rv='review_algebra',
                  learned={'complex', 'matrices', 'systems', 'det', 'spaces', 'diag'})}
D = dt.date
DAYS = [D(2026, 12, 20) + dt.timedelta(days=i) for i in range(26)]
DAYS = [d for d in DAYS if d.weekday() not in (4, 5)]            # בלי שישי ושבת: 20 ימים, א׳-ה׳

# שיעורי בית (WeBWorK) שנוספים ללוז של יום מסוים - תוספת, לא במקום הלמידה של הנושא
HW = {
    D(2026, 12, 21): [dict(
        k='C', id='ww10', mins=120, unit=10, n=13, first=True,
        title='שיעורי בית: WeBWorK 10 - אינטגרלים לא מסוימים',
        url='https://webwork.iucc.ac.il/webwork2/AZ_calculus_1_2027_a/ex_10_indefinite_integrals_2027/',
        items=[(1, '∫(e²ˣ−1)/eˣ dx', ['ex10-s2', 'ex10-s1'], 'ex10-s2-q2-sample'), (2, '∫dx/√(5x+1)', ['ex10-s1'], 'ex10-s1-q2-sample'),
               (3, '∫cos√x/√x dx', ['ex10-s3'], 'ex10-s3-q2-sample'), (4, '∫cos³x·sin x dx (הצבה t=cos x)', ['ex10-s3'], 'ex10-s3-q3-sample'),
               (5, '∫ln x/x dx (הצבה)', ['ex10-s3'], 'ex10-s3-q3-sample'), (6, '∫(ln x)⁴/x dx', ['ex10-s3'], 'ex10-s3-q2-sample'),
               (7, '∫x·e^(−x²) dx (הצבה)', ['ex10-s3'], 'ex10-s3-q3-sample'), (8, '∫5x/(1+x⁴) dx', ['ex10-s3', 'ex11-s3'], 'ex10-s3-q4-sample'),
               (9, '∫x·e³ˣ dx (בחלקים)', ['ex10-s4'], 'ex10-s4-q2-sample'), (10, '∫x·cos x dx (בחלקים)', ['ex10-s4'], 'ex10-s4-q2-sample'),
               (11, '∫−7cos(ln x) dx', ['ex10-s4'], 'ex10-s4-q3-sample'), (12, '∫2sin(√x) dx (הצבה ואז בחלקים)', ['ex10-s3', 'ex10-s4'], 'ex10-s4-q4-sample'),
               (13, '∫x¹¹·cos(x⁶) dx', ['ex10-s3', 'ex10-s4'], 'ex10-s4-q4-sample')]),
        dict(
        k='A', id='ww10', mins=90, unit=9, n=6, first=True,
        title='שיעורי בית: WeBWorK 10 - Span ותלות לינארית',
        url='https://webwork.iucc.ac.il/webwork2/AZ_96004_2027_a/exercise_10_87_sem_1_alg/',
        items=[(1, 'ערך של a כך ש-v שייך ל-Span', ['ex10-s5', 'ex9-s1'], 'ex10-s5-q2-sample'), (2, 'שוויון בין Span-ים (w=…, z=…)', ['ex9-s7', 'ex9-s1'], 'ex9-s1-q2-sample'),
               (3, 'תלות לינארית של 4 מטריצות 2×2', ['ex9-s6', 'ex9-s2'], 'ex9-s2-q2-sample'), (4, 'תלות לינארית של 4 פולינומים', ['ex9-s6', 'ex9-s2'], 'ex9-s2-q2-sample'),
               (5, 'תלויה או בלתי תלויה - צירופים של u, v, w', ['ex9-s6'], 'ex9-s6-q2-sample'), (6, 'נכון או לא נכון על אי-תלות', ['ex9-s7', 'ex9-s6'], 'ex9-s7-q2-sample')])],
}
assert len(DAYS) == 20 and DAYS[-1] == D(2027, 1, 14)

# ---------------------------------------------------------------- מה לומדים בכל יום (חדו״א 16 ימים, אלגברה 15) - (יחידה, מסעיף, עד סעיף)
LEARN = {
    'C': [(1, 1, 10), (1, 11, 19), (2, 1, 9), [(2, 10, 14), (3, 1, 4)], (3, 5, 13),
          [(3, 14, 15), (4, 1, 7)], (4, 8, 15), (5, 1, 5), (6, 1, 7), (7, 1, 7),
          (8, 1, 6), (9, 1, 4), [(10, 1, 4), (11, 1, 4)], [(11, 5, 10), (12, 1, 3)], (12, 4, 11),
          (13, 1, 6)],                                                   # חדו״א: 16 ימי לימוד (יש 3 יחידות אינטגרלים)
    'A': [(1, 1, 4), (1, 5, 9), (1, 10, 14), (2, 1, 5), (2, 6, 8),
          (3, 1, 4), (4, 1, 4), [(4, 5, 7), (5, 1, 2)], (5, 3, 5), (6, 1, 3),
          (6, 4, 6), (7, 1, 6), [(8, 1, 3), (9, 1, 3)], [(9, 4, 7), (10, 1, 2)], [(10, 3, 6), (11, 1, 6)]],
}
# המבחן היומי: רק שאלות ממבחנים קודמים (לא מהקבצים - הדוגמאות במדריך הן כבר השאלות מהקבצים).
# כל שאלה נכנסת ביום שבו מסיימים את הסעיפים שהיא צריכה (need_unit). יותר מ-CAP באותו יום - עוברות ליום הבא.
DAILY_EXAMS = {'C': {'21A', '22A', '22B', '23A', '23B', '24A', '24S', '25S', '26Q', '27Q', '27M', '25B'}, 'A': {'A', 'B'}}
# אחרי ימי הלימוד - מבחנים שלא היו במבחנים היומיים (המבחנים החדשים ביותר)
FINAL = {
    # הלמידה נמשכת עד 12.1 (חדו״א) ו-11.1 (אלגברה), כדי שכל הימים יהיו באותו אורך (בקשה מ-1.1). לכן המבחנים המלאים של חדו״א ב-12-14.1 והמבחן לדוגמה באלגברה ב-11.1
    'C': [('open', None, 'למידה'), ('exam', ['25A'], 'מועד א תשפ״ה'), ('exam', ['26A', '27S'], 'מועד א תשפ״ו + בחינה לדוגמה תשפ״ז'),
          ('exam', ['26B'], 'מועד ב תשפ״ו')],
    'A': [('back', None, 'מבחן יומי'), ('exam', ['S'], 'מבחן הדוגמה'), ('review', None, 'חזרה'),
          ('catchup', None, 'השלמות'), ('back', None, 'מבחן יומי')],
}
SHELL = {'C': {D(2027, 1, x) for x in (12, 13, 14)}, 'A': {D(2027, 1, x) for x in (10, 11, 12, 13, 14)}}      # ימים בלי סעיפים קבועים, שהלוח יכול להעביר אליהם סעיפים כשהוא מאזן את הימים
CAP = 11
CAP_END = 14      # בשני ימי הלימוד האחרונים (אינטגרל מסוים ומוכלל) מותר יותר - אין אחריהם ימי לימוד


# ---------------------------------------------------------------- סדר עדיפויות: מה חוזר הכי הרבה במבחני החזרה
_PRIO = {}


def prio(k):
    """{סעיף: (מספר מבחנים שבהם הוא מופיע, מספר שאלות)} - לפי השיוך של כל שאלת מבחן לסעיפים במדריך"""
    if k not in _PRIO:
        from plan_guide import GUIDE
        m = review.data(SUBJ[k]['rv'])
        quiz = getattr(m, 'QUIZ', set())      # בחנים לדוגמה לא נספרים כמבחנים
        ex, n = {}, {}
        for q in m.Q:
            if q['exam'] in quiz: continue
            for sid in GUIDE.get(q['id'], []):
                ex.setdefault(sid, set()).update([q['exam']] + list(q.get('also', []))); n[sid] = n.get(sid, 0) + 1
        _PRIO[k] = ({sid: (len(ex[sid]), n[sid]) for sid in ex}, len(m.EXAMS) - len(quiz))
    return _PRIO[k]


def status(k, sid):
    """exam / base / skip - ראו exam_focus.py"""
    return exam_focus.status(k, sid, prio(k)[0])


def opt_reason(k, sid, x):
    """למה השאלה לא חובה. בנושא שחוזר במבחנים כל שאלות התרגול חובה (בקשת הסטודנטית, 23.12)"""
    if status(k, sid) == 'skip': return PF.reason(k, x) or 'הנושא הזה לא הופיע באף מבחן עבר, אבל עוד לא תרגלת משהו דומה. לא חובה, ויש לשאלה זמן ביום.'
    if like_txt(k, x)[0]: return None      # דומה מאוד לשאלה ממבחן = תמיד חובה (אישרה, 27.12)
    return None if prio_tier(k, sid) else PF.reason(k, x)


def opt_kind(k, sid, x):
    """שני סוגים של רשות (בקשה מ-28.12): dup = כבר תרגלת דבר זהה, בלי זמן בלוח. new = לא תרגלת, אבל לא הופיע במבחנים: כן נספר בזמן. None = חובה"""
    return None if not opt_reason(k, sid, x) else 'dup' if PF.reason(k, x) else 'new'


def opt_refs(k, x):
    """השאלות שדומות לשאלת הרשות x: [[מזהים], ...] - x נחשבת "כבר תרגלת" רק כשבכל קבוצה סומנה לפחות שאלה אחת (בקשה מ-29.12). בלי קבוצות = תמיד כתומה"""
    if not PF.reason(k, x): return []
    base = lambda s: [y for y in samples_plan(k, s) if y == s + '-sample'] or [f'{s}-sample']
    out = [base(s) if isinstance(s, str) else list(s) for s in PF.REFS[k].get(x, [re.sub(r'(-q\d+)?-sample$', '', x)])]
    assert out and all(x not in g for g in out), x
    return out


def prio_tier(k, sid):
    """2 = חוזר מאוד, 1 = חוזר, 0 = כמעט לא"""
    p, tot = prio(k)
    e = p.get(sid, (0, 0))[0]
    hi, mid = (5, 3) if k == 'C' else (3, 2)
    return 2 if e >= hi else 1 if e >= mid else 0


# חזרה ממוקדת בימי הסיום: הסעיפים שחוזרים הכי הרבה - פותרים שוב את שאלות הדוגמה בלי להציץ
FOCUS_DAYS = {'C': [D(2027, 1, 11), D(2027, 1, 12), D(2027, 1, 13)], 'A': [D(2027, 1, 11), D(2027, 1, 12), D(2027, 1, 13)]}


def add_focus():
    for i, tid, title, mins, th, qs, note in exam_focus.TOPICS:
        HW.setdefault(DAYS[i], []).append(dict(k='A', id=tid, kind='topic', mins=mins, title=title, th=th, qs=qs, note=note))
    for k in SUBJ:
        p, tot = prio(k)
        top = [sid for sid in sorted(p, key=lambda x: (-p[x][0], -p[x][1], x)) if prio_tier(k, sid) >= 1][:12 if k == 'C' else 9]      # רק הבולטים - שהימים האחרונים לא יהיו ארוכים מדי
        nd = len(FOCUS_DAYS[k])
        for i, day in enumerate(FOCUS_DAYS[k]):
            part = top[i::nd]
            if part:
                HW.setdefault(day, []).append(dict(k=k, id='focus', kind='focus', mins=10 * len(part), n=len(part), sids=part,
                                                   title='🎯 חזרה ממוקדת - מה שחוזר הכי הרבה במבחנים'))


FREEZE = 3   # 20.12-22.12 כבר נלמדו/בתהליך - לא משנים אותם (הסימונים שמורים לפי תאריך)


TARGETS = {}   # k -> דקות למידה רצויות לכל יום למידה (מ-FREEZE והלאה), כדי שכל הימים יהיו באורך דומה


def balance_learn(k, units):
    """מחלק מחדש את הסעיפים מיום FREEZE והלאה, לפי הסדר. בלי TARGETS - אותו זמן למידה בכל יום;
    עם TARGETS - לפי היעד של כל יום (כך שגם עם המבחנים ושיעורי הבית כל יום ייצא באורך דומה)"""
    spec = [x if isinstance(x, list) else [x] for x in LEARN[k]]
    rest = [(u, j) for sp in spec[FREEZE:] for u, a, b in sp for j in range(a, b + 1)]
    mins = [sec_min(k, u, units[k][u]['secs'][j - 1][0]) for u, j in rest]
    nd = len(spec) - FREEZE
    tg = TARGETS.get(k) or [1] * nd
    out, i = [], 0
    for d in range(nd):
        left = sum(mins[i:]); target = left * max(tg[d], 1) / sum(max(x, 1) for x in tg[d:])
        take, acc = [], 0
        while i < len(rest) and (d == nd - 1 or acc + mins[i] / 2 <= target or not take):
            if take and len(rest) - i <= nd - 1 - d: break        # שיישאר לפחות סעיף אחד לכל יום אחרי זה
            take.append(rest[i]); acc += mins[i]; i += 1
        groups = []
        for u, j in take:
            if groups and groups[-1][0] == u and groups[-1][2] == j - 1: groups[-1][2] = j
            else: groups.append([u, j, j])
        out.append([tuple(g) for g in groups])
    return spec[:FREEZE] + [g if len(g) > 1 else g[0] for g in out]


def day_lengths(data):
    """לכל יום: (אורך היום בדקות, {k: דקות למידה})"""
    units, items, tests, days = data
    out = []
    for i in range(len(DAYS)):
        rows = schedule(i, units, items, tests, days)[0]
        lm = {k: sum(z - a for a, z, kind, t, tk in rows if kind == 'learn' and tk and tk[1] == k) for k in SUBJ}
        out.append(((rows[-1][1] - DAY_START) if rows else 0, lm))
    return out


def drop_weekly(data):
    units, items, tests, days = data
    for k in days:
        for d in days[k]:
            w = d.get('weekly')
            if w and w[:10] > '2026-12-24': del tests[w]; del d['weekly']
    return data


QUIZ_ON = [False]


def build_balanced():
    """בונה, מודד את אורך כל יום, ומחלק מחדש את הלמידה כך שבכל יום (מ-FREEZE והלאה) יהיו בערך אותן שעות"""
    data = build_data()
    best = None
    for it in range(10):
        L = day_lengths(data)
        rng = [L[i][0] for i in range(FREEZE, max(len(LEARN[k]) for k in SUBJ))]
        score = max(rng) - min(rng)
        if best is None or score < best[0]:
            best = (score, {k: list(LEARN[k]) for k in SUBJ}, dict(TARGETS), data)
        nl = {k: len(LEARN[k]) for k in SUBJ}
        idx = range(FREEZE, max(nl.values()))
        tot = sum(L[i][0] for i in idx)
        T = tot / len(idx)
        new = {}
        for k in SUBJ:
            new[k] = []
            for i in range(FREEZE, nl[k]):
                other = L[i][0] - sum(L[i][1].values())
                learn_all = sum(L[i][1].values()) or 1
                budget = max(T - other, 30)
                new[k].append(budget * (L[i][1][k] or 1) / learn_all)
        if TARGETS:   # ריכוך - כדי שלא יקפוץ הלוך ושוב
            new = {k: [(a + b) / 2 for a, b in zip(new[k], TARGETS[k])] for k in new}
        TARGETS.clear(); TARGETS.update(new)
        data = build_data()
    TARGETS.clear(); TARGETS.update(best[2]); QUIZ_ON[0] = True      # רק אחרי האיזון, כדי שחלוקת הסעיפים לא תשתנה
    data = build_data()
    return data


def need_unit(k, q):
    """היחידה במדריך שצריך לסיים לפני השאלה: לפי הנושאים, ולפי השיטות שהפתרון משתמש בהן"""
    txt = q['q'] + ' ' + ' '.join(t + ' ' + ' '.join(ls) for t, ls in q['steps']) + q['ans']
    T = set(q['topics'])
    has = lambda *ws: any(w in txt for w in ws)
    if k == 'C':
        u = max({'func': 2, 'limits': 3, 'cont': 4, 'deriv': 6, 'mvt': 7, 'analysis': 8, 'indef': 10, 'definite': 12, 'improper': 13}[t] for t in T)
        if T & {'indef', 'definite', 'improper'} and has('שברים חלקיים', 'arctan', '\\sin^', '\\cos^', '\\sin^2', '\\cos^2'): u = max(u, 11)
        if T & {'limits', 'cont'} and has('e^', '1^\\infty', '\\ln', '\\sin', 'e}'): u = max(u, 4)      # e, ln, הגבול הטריגונומטרי
        if has('ערך הביניים', 'ויירשטראס'): u = max(u, 5)
        if T & {'limits', 'cont'} and has('\\prime', 'נגזרת', 'משיק'): u = max(u, 6)
        if has('רול', 'לגרנז', 'לגראנז'): u = max(u, 7)
        if has('לופיטל', 'קמיר', 'פיתול', 'אסימפטוט'): u = max(u, 8)
        if 'analysis' in T and has('קיצון', 'חקירה', 'עלייה', 'ירידה') and not has('אסימפטוט'): u = max(u, 9)
        return u
    u = max({'complex': 2, 'matrices': 4, 'systems': 5, 'det': 7, 'spaces': 9, 'diag': 11}[t] for t in T)
    if 'matrices' in T and has('הפיכ', '^{-1}', 'הופכית'): u = max(u, 6)
    if 'spaces' in T and not has('Span', 'פורש', 'תלוי', 'צירוף'): u = max(u, 8)
    if 'spaces' in T and has('בסיס', '\\dim', 'ממד', '_\\Gamma'): u = max(u, 10)
    return u
WEEKS = ['פונקציות וגבולות · מספרים מרוכבים ופולינומים',
         'רציפות, נגזרות ומשפטי הנגזרת · מטריצות ומערכות לינאריות',
         'חקירה ואינטגרלים (לא מסוים, מסוים ומוכלל) · הופכית, דטרמיננטות, מרחבים ובסיס',
         'אינטגרל מוכלל ומבחנים מלאים · מבחנים מלאים וחזרה']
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
    if not any(h.get('kind') == 'focus' for v in HW.values() for h in v): add_focus()
    units, srcs = {}, {}
    for k in SUBJ:
        units[k] = {}
        for mod in SUBJ[k]['units']:
            for u in load(os.path.join(HERE, 'units', mod + '.py'), mod).UNITS:
                secs = []
                for _, ss in u['parts']:
                    for s in ss:
                        sid = f'ex{u["n"]}-{s["id"]}'
                        secs.append((sid, s['title'].replace('det(A בחזקת -1)', 'det(A⁻¹)')))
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
        lbl = file_name(f) + ((' · חלק ב' if p == 'extra' else ' · חלק א') if k == 'C' else '') + f' · שאלה {n}'
        items[iid] = dict(k='hw', f=f, part=p, n=n, subs=subs, label=lbl, fl=file_name(f), crop=crop, page=page)
        return iid

    def ex_item(k, q, m):
        exams = dict(m.EXAMS)
        qt, _, op = q['q'].partition('§§OPTS§§')
        sol = '\n'.join(t + ': ' + ' / '.join(ls) for t, ls in q['steps']) + '\nתשובה: ' + q['ans']
        ans = q['ans'].strip()[:1] if q.get('mc') else ''
        items[q['id']] = dict(k='ex', label=f'{exams[q["exam"]]} · {q["num"]}', mc=bool(q.get('mc')), ans=ans,
                              nopts=len(op.split('|||')) if op else 0, ln=min(14, max(3, sum(len(ls) for _, ls in q['steps']))), text=qt.strip() + ('\nאפשרויות: ' + ' | '.join(
                                  f'{l}. {x}' for l, x in zip('אבגדהוזח', op.split('|||'))) if op else ''), sol=sol)
        ef = exam_pages.find(q['id'])      # הקובץ המקורי של המבחן, בעמוד של השאלה
        items[q['id']].update(ef=f'files/exams/{ef[0]}.pdf#page={ef[1]}', ep=ef[1], **({'es': 1} if ef[2] else {}))
        return q['id']

    import exam_pages
    from plan_guide import GUIDE
    tests, days = {}, {k: [] for k in SUBJ}
    for k in SUBJ:
        LEARN[k] = balance_learn(k, units)
        m = review.data(SUBJ[k]['rv'])
        learned = lambda q: set(q['topics']) <= SUBJ[k]['learned']
        # היום שבו נגמרת כל יחידה
        unit_end = {}
        for i, spec in enumerate(LEARN[k]):
            for u, a, b in (spec if isinstance(spec, list) else [spec]):
                unit_end[u] = i     # היום שבו נלמד הסעיף האחרון של היחידה
        due = {}
        for q in m.Q:
            if q['exam'] in DAILY_EXAMS[k] and learned(q):
                due.setdefault(max(unit_end[u] for u in unit_end if u <= max([need_unit(k, q)] + [int(x[2:].split('-')[0]) for x in GUIDE.get(q['id'], [])])), []).append(q)
        carry = []
        for i, spec in enumerate(LEARN[k]):
            spec = spec if isinstance(spec, list) else [spec]
            secs = []
            for u, a, b in spec:
                secs += [(u, j + 1, sid, t) for j, (sid, t) in enumerate(units[k][u]['secs']) if a <= j + 1 <= b]
            today = carry + sorted(due.get(i, []), key=lambda q: (not q.get('mc'), q['id']))
            cap = 99 if i == len(LEARN[k]) - 1 else CAP_END if i >= len(LEARN[k]) - 2 else CAP
            pick, carry = today[:cap], today[cap:]
            pick.sort(key=lambda q: (not q.get('mc'), q['id']))
            key = f'{DAYS[i].isoformat()}-{k}'
            if pick:
                tests[key] = dict(subj=k, kind='daily', items=[ex_item(k, q, m) for q in pick], title='מבחן יומי')
            days[k].append(dict(t='learn', secs=secs, spec=spec, test=key if pick else None))
        assert not carry, (k, [q['id'] for q in carry])
        # חימום: בתחילת כל יום - סעיף אחד מאתמול וסעיף אחד משבוע שעבר (שליפה מהזיכרון, בלי להסתכל)
        for i in range(1, len(LEARN[k])):
            days[k][i]['warm'] = []   # בלי חימום (בקשת הסטודנטית)
        # מבחן טעויות שבועי - בוטל (27.12): שאלה שלא הצליחה חוזרת במבחן יומי (amBack ב-plan_core.js). נשאר כאן רק לאיזון הימים, ו-drop_weekly מוריד אותו;
        # זה של 24.12 נשאר בקובץ ומוצג רק אם הוגש, כדי שהמשוב לא יימחק
        for i in (4, 9, 14):
            day = DAYS[i].isoformat()
            if any(t['subj'] == k and key[:10] < day for key, t in tests.items()):
                wkey = f'{day}-{k}-w'
                tests[wkey] = dict(subj=k, kind='old', items=[], title='מבחן טעויות שבועי')
                days[k][i]['weekly'] = wkey
        for j, (kind, ex, title) in enumerate(FINAL[k]):
            day = DAYS[len(LEARN[k]) + j]
            key = f'{day.isoformat()}-{k}'
            if kind == 'exam':
                used = {i for t in tests.values() if t['subj'] == k for i in t['items']}
                qs = [q for q in m.Q if (set([q['exam']] + q.get('also', [])) & set(ex)) and learned(q) and q['id'] not in used]
                tests[key] = dict(subj=k, kind='exam', items=[ex_item(k, q, m) for q in qs], title=title)
                days[k].append(dict(t='exam', test=key, title=title))
                if k == 'C' and j == len(FINAL[k]) - 1:      # ביום האחרון גם השאלות שחזרו ודף הנוסחאות
                    tests[key + '-b'] = dict(subj=k, kind='back', items=[], title='מבחן יומי'); days[k][-1].update(quiz=key + '-b', sheet=True)
            elif kind == 'open':
                days[k].append(dict(t='learn', secs=[], spec=[], test=None, free=True))
            elif kind == 'back':
                tests[key] = dict(subj=k, kind='back', items=[], title=title)
                days[k].append(dict(t='back', test=key, title=title))
            else:
                days[k].append(dict(t=kind))
    # שאלות ממבחנים שקבועות ביום מסוים (נושא ממוקד) - גם הן נכנסות לקובץ היומי
    for hs in HW.values():
        for h in hs:
            if h.get('kind') == 'topic':
                m = review.data(SUBJ[h['k']]['rv'])
                for q in m.Q:
                    if q['id'] in h['qs']: ex_item(h['k'], q, m)
    if QUIZ_ON[0]:      # הבחנים לדוגמה באלגברה, כמבחן נוסף באותו יום
        m = review.data(SUBJ['A']['rv'])
        for i, ex in exam_focus.QUIZZES:
            key = f'{DAYS[i].isoformat()}-A-q'
            tests[key] = dict(subj='A', kind='exam', items=[ex_item('A', q, m) for q in m.Q if q['exam'] == ex], title=dict(m.EXAMS)[ex])
            days['A'][i]['quiz'] = key
    # לכל שאלה: הסעיפים במדריך שמלמדים איך פותרים אותה (plan_guide.py)
    from plan_guide import GUIDE
    where = {(k, sid): (k, u, j, t) for k in units for u in units[k] for j, (sid, t) in enumerate(units[k][u]['secs'], 1)}
    for iid, it in items.items():
        if it['k'] != 'ex': continue
        if iid not in GUIDE and any(iid in h.get('qs', []) for hs in HW.values() for h in hs): it['guide'] = []; continue      # נושא שעוד אין לו סעיף במדריך
        assert iid in GUIDE, f'plan_guide.py: אין סעיפים לשאלה {iid}'
        kk = 'C' if iid[:2].isdigit() else 'A'      # אותם מזהי סעיפים קיימים בשני הקורסים
        it['guide'] = [[f'{where[kk, sid][1]}.{where[kk, sid][2]}', sid, where[kk, sid][3]] for sid in GUIDE[iid]]
    return units, items, tests, days



# ---------------------------------------------------------------- דף הנוסחאות: איפה כל סעיף במדריך משתמש בו
# (סעיף -> [(עמוד, מה מחפשים)]). בסעיף במדריך נוסף כפתור "📄 בדף הנוסחאות", שפותח את העמוד הזה בדף האמיתי.
_L = 'I. גבולות מיוחדים'
_TRIG = 'VIII. נוסחאות טריגונומטריות'
_IX = 'IX. נגזרות ואינטגרלים של פונקציות אלמנטריות'
_INV = '10-12, 14. מונוטוניות, קמירות, נקודת פיתול ואסימפטוטות'
FORMULAS = {
    'C': {
        'ex1-s3': [(2, _TRIG + ': tg ו-cot')],
        'ex4-s1': [(1, _L)], 'ex4-s2': [(1, _L), (2, _TRIG)], 'ex4-s3': [(1, _L)], 'ex4-s4': [(1, _L)],
        'ex4-s8': [(1, _L + ' - הגבולות של e')], 'ex4-s10': [(1, _L + ' - הגבולות של e')], 'ex4-s14': [(1, _L + ' - הגבולות של e')],
        'ex5-s1': [(1, '1. משפט ערך הביניים')], 'ex5-s2': [(1, '1. משפט ערך הביניים')], 'ex5-s3': [(1, '2. משפט ויירשטראס')],
        'ex6-s1': [(1, '15. משוואת הישר המשיק')], 'ex6-s2': [(1, '3-4. כללי גזירה וכלל השרשרת')], 'ex6-s3': [(1, '3-4. כללי גזירה וכלל השרשרת')],
        'ex6-s4': [(3, _IX + ' - עמודת הנגזרות')], 'ex6-s6': [(1, '5. נגזרת של פונקציה הפוכה')], 'ex6-s7': [(3, _IX + ' - עמודת הנגזרות')],
        'ex7-s1': [(1, '6. משפט פרמה')], 'ex7-s2': [(1, '7. משפט לגרנז׳ - המקרה הפרטי: רול')], 'ex7-s3': [(1, '7. משפט לגרנז׳')],
        'ex7-s4': [(1, '7. משפט לגרנז׳')], 'ex7-s5': [(1, '10. מונוטוניות')], 'ex7-s6': [(1, '10. מונוטוניות')],
        'ex7-s7': [(1, '9-10. קריטריון לפונקציה קבועה ומונוטוניות')],
        'ex8-s1': [(1, '6, 10. משפט פרמה ומונוטוניות')], 'ex8-s2': [(1, '8. כלל לופיטל')], 'ex8-s3': [(1, '8. כלל לופיטל')],
        'ex8-s4': [(1, '11-12. קמירות וקעירות, נקודת פיתול')], 'ex8-s5': [(1, '11-12. קמירות וקעירות, נקודת פיתול')],
        'ex8-s6': [(1, '14. אסימפטוטה משופעת / אופקית')],
        'ex9-s1': [(1, _INV)], 'ex9-s2': [(1, '10. מונוטוניות')], 'ex9-s3': [(1, _INV)], 'ex9-s4': [(1, _INV)],
        'ex10-s1': [(3, _IX + ' - עמודת האינטגרלים')], 'ex10-s2': [(2, _TRIG), (3, _IX + ' - עמודת האינטגרלים')],
        'ex10-s3': [(2, '16. אינטגרציה בהצבה')], 'ex10-s4': [(2, '16. אינטגרציה בחלקים')],
        'ex11-s3': [(3, _IX + ' - ∫dx/(a²+x²) = arctg')], 'ex11-s4': [(3, _IX + ' - ∫dx/(a²+x²) = arctg')],
        'ex11-s6': [(2, '16. אינטגרציה בהצבה')], 'ex11-s7': [(2, _TRIG + ': sin², cos² בזווית כפולה')],
        'ex11-s8': [(2, _TRIG + ': מכפלה לסכום')],
        'ex12-s1': [(2, '16. אינטגרציה בהצבה'), (2, '18. נוסחת ניוטון-לייבניץ')], 'ex12-s2': [(2, '16. אינטגרציה בחלקים'), (2, '18. נוסחת ניוטון-לייבניץ')],
        'ex12-s3': [(2, '18. נוסחת ניוטון-לייבניץ')], 'ex12-s6': [(2, '17, 19. המשפט היסודי וגזירת אינטגרל עם גבולות משתנים')],
        'ex12-s7': [(2, '19. גזירת אינטגרל עם גבולות משתנים'), (1, '8. כלל לופיטל')], 'ex12-s8': [(2, '18. נוסחת ניוטון-לייבניץ')],
        'ex12-s10': [(2, '18. נוסחת ניוטון-לייבניץ - "f רציפה ב-[a,b]"')], 'ex12-s11': [(2, '20. אורך קשת')],
        'ex13-s1': [(2, '18. נוסחת ניוטון-לייבניץ')], 'ex13-s2': [(2, '18. נוסחת ניוטון-לייבניץ')],
        'ex13-s3': [(2, '21, 23. מבחן ההשוואה הראשון ו-1/xᵖ')], 'ex13-s4': [(2, '22-23. מבחן ההשוואה הגבולי ו-1/xᵖ')],
        'ex13-s5': [(2, '16. אינטגרציה בחלקים')],
    },
    'A': {
        'ex1-s1': [(1, '7-8. המספר הצמוד והמודול')], 'ex1-s3': [(1, '8. מודול: z·z̄ = |z|²')],
        'ex1-s7': [(1, '8. מודול של מספר מרוכב')], 'ex1-s8': [(1, '7. הצמוד - טענות 1-2: ממשי / מדומה טהור')],
        'ex1-s9': [(1, '8. מודול של מספר מרוכב')], 'ex1-s10': [(1, '8. מודול של מספר מרוכב')],
        'ex1-s12': [(1, '9. הצגה קוטבית')], 'ex1-s13': [(1, '9. טענה 2 - נוסחת דה-מואבר')], 'ex1-s14': [(1, '9. טענה 2 - נוסחת דה-מואבר')],
        'ex2-s1': [(1, '9. טענה 3 - n הפתרונות של zⁿ = w')], 'ex2-s2': [(1, '9. טענה 3 - n הפתרונות של zⁿ = w')],
        'ex2-s3': [(1, '9. הצגה קוטבית וטענה 3')], 'ex2-s4': [(1, '9. טענה 3 - n הפתרונות של zⁿ = w')],
        'ex2-s5': [(1, '9. טענה 1 - ארגומנט של מכפלה ומנה')], 'ex2-s8': [(1, '9. טענה 3 - n הפתרונות של zⁿ = w')],
        'ex4-s6': [(1, '1. מטריצה משוחלפת')],
        'ex6-s1': [(1, '3. מטריצה ריבועית הפיכה')], 'ex6-s2': [(1, '3. מטריצה ריבועית הפיכה')], 'ex6-s3': [(1, '3. מטריצה ריבועית הפיכה')],
        'ex6-s4': [(1, '3. משפט: הפיכה אם ורק אם שקולת שורה ל-I')], 'ex6-s5': [(1, '3. (AB)⁻¹ = B⁻¹A⁻¹')],
        'ex7-s1': [(1, '4. דטרמיננטה של מטריצה ריבועית')], 'ex7-s2': [(1, '4. דטרמיננטה של מטריצה ריבועית')],
        'ex7-s3': [(1, '4. det(λA), det(A⁻¹)')], 'ex7-s4': [(1, '4. משפט: הפיכה אם ורק אם det ≠ 0')],
        'ex7-s5': [(1, '3. חישוב A⁻¹ בעזרת adj')],
        'ex8-s1': [(1, '10. תת-מרחב וקטורי')], 'ex8-s2': [(1, '10. תת-מרחב וקטורי')], 'ex8-s3': [(1, '10. תת-מרחב וקטורי')],
        'ex9-s4': [(1, '10. תת-מרחב וקטורי')],
        'ex10-s1': [(1, '4. משפט: הפיכה אם ורק אם det ≠ 0')], 'ex10-s2': [(1, '5. משפט: n = dim Null(A) + rank(A)')],
        'ex10-s3': [(1, '5. rank(A) = dim Col(A) = dim Row(A)')], 'ex10-s5': [(1, '5. rank(A) = dim Col(A)')],
    },
}
FS_PAGES = {'C': 3, 'A': 2}

# באיזה שלב בתוך "שלבי הפתרון" של הסעיף משתמשים בדף הנוסחאות: {סעיף: {מספר שלב (מ-0): [מספרי הערכים ב-FORMULAS]}}
FS_STEP = {
    'C': {
        'ex1-s3': {0: [0]}, 'ex4-s1': {2: [0]}, 'ex4-s2': {1: [1], 2: [0]}, 'ex4-s3': {2: [0]}, 'ex4-s4': {3: [0]},
        'ex4-s8': {3: [0]}, 'ex4-s10': {2: [0]}, 'ex4-s14': {1: [0]},
        'ex5-s1': {3: [0]}, 'ex5-s2': {0: [0]}, 'ex5-s3': {0: [0]},
        'ex6-s1': {1: [0]}, 'ex6-s2': {2: [0]}, 'ex6-s3': {0: [0]}, 'ex6-s4': {0: [0]}, 'ex6-s6': {2: [0]}, 'ex6-s7': {1: [0]},
        'ex7-s1': {0: [0]}, 'ex7-s2': {0: [0]}, 'ex7-s3': {1: [0]}, 'ex7-s4': {0: [0]}, 'ex7-s5': {1: [0]}, 'ex7-s6': {2: [0]}, 'ex7-s7': {1: [0]},
        'ex8-s1': {0: [0], 1: [0]}, 'ex8-s2': {1: [0]}, 'ex8-s3': {0: [0]}, 'ex8-s4': {0: [0], 1: [0]}, 'ex8-s5': {1: [0]}, 'ex8-s6': {1: [0], 2: [0]},
        'ex9-s1': {1: [0], 2: [0], 3: [0]}, 'ex9-s2': {0: [0]}, 'ex9-s3': {0: [0], 1: [0]}, 'ex9-s4': {1: [0], 2: [0]},
        'ex10-s1': {0: [0]}, 'ex10-s2': {0: [0], 1: [1]}, 'ex10-s3': {1: [0]}, 'ex10-s4': {1: [0]},
        'ex11-s3': {2: [0]}, 'ex11-s4': {2: [0]}, 'ex11-s6': {2: [0]}, 'ex11-s7': {0: [0], 1: [0]}, 'ex11-s8': {0: [0]},
        'ex12-s1': {0: [0], 2: [1]}, 'ex12-s2': {0: [0], 1: [1]}, 'ex12-s3': {2: [0]}, 'ex12-s6': {0: [0], 1: [0]}, 'ex12-s7': {1: [0, 1]},
        'ex12-s8': {2: [0]}, 'ex12-s10': {1: [0]}, 'ex12-s11': {0: [0]},
        'ex13-s1': {1: [0]}, 'ex13-s2': {1: [0]}, 'ex13-s3': {1: [0], 2: [0]}, 'ex13-s4': {2: [0]}, 'ex13-s5': {1: [0]},
    },
    'A': {
        'ex1-s1': {1: [0], 2: [0], 3: [0]}, 'ex1-s3': {2: [0]}, 'ex1-s7': {1: [0], 2: [0]}, 'ex1-s8': {0: [0]},
        'ex1-s9': {2: [0]}, 'ex1-s10': {0: [0]}, 'ex1-s12': {1: [0], 4: [0]}, 'ex1-s13': {1: [0]}, 'ex1-s14': {0: [0]},
        'ex2-s1': {3: [0]}, 'ex2-s2': {3: [0]}, 'ex2-s3': {1: [0], 2: [0]}, 'ex2-s4': {1: [0]}, 'ex2-s5': {2: [0]}, 'ex2-s8': {0: [0]},
        'ex4-s6': {0: [0]}, 'ex6-s1': {2: [0]}, 'ex6-s2': {1: [0]}, 'ex6-s3': {0: [0]}, 'ex6-s4': {1: [0], 2: [0]}, 'ex6-s5': {1: [0]},
        'ex7-s1': {0: [0]}, 'ex7-s2': {0: [0], 1: [0]}, 'ex7-s3': {0: [0]}, 'ex7-s4': {1: [0]}, 'ex7-s5': {2: [0]},
        'ex8-s1': {0: [0], 1: [0]}, 'ex8-s2': {0: [0], 1: [0]}, 'ex8-s3': {0: [0], 1: [0]}, 'ex9-s4': {2: [0]},
        'ex10-s1': {2: [0]}, 'ex10-s2': {2: [0]}, 'ex10-s3': {2: [0]}, 'ex10-s5': {1: [0]},
    },
}


def fs_chips(k, sid):
    return ''.join(f'<button type="button" class="fs-chip" data-fs-page="{p}" data-fs-what="{esc(w)}">📄 בדף הנוסחאות: {esc(w)} · עמ׳ {p}</button>'
                   for p, w in FORMULAS[k].get(sid, []))


def inject_prio(k, page):
    """מתחת לכותרת כל סעיף: כמה הוא נשאל במבחני העבר, והשאלות עצמן. סעיף שלא נשאל - רק מציינים"""
    page = re.sub(r'<!--pr-->.*?<!--/pr-->', '', page, flags=re.S)
    from plan_guide import GUIDE
    p, tot = prio(k)
    m_ = review.data(SUBJ[k]['rv']); ex = dict(m_.EXAMS)
    final = {x for kind, xs, _ in FINAL[k] if kind == 'exam' for x in xs}
    for sid in re.findall(r'<h3 class="q" id="(ex\d+-s\d+)">', page):
        m = re.search(r'<h3 class="q" id="%s">.*?</h3>\s*(<div class="src-tag">.*?</div>)?' % re.escape(sid), page, flags=re.S)
        if not m: continue
        st, t = status(k, sid), prio_tier(k, sid)
        if st == 'exam':
            e, n = p[sid]
            lab = ('🔥🔥 חוזר הרבה במבחנים' if t == 2 else '🔥 חוזר במבחנים' if t else '📝 הופיע במבחן') + f': ב-{e} מתוך {tot} מבחנים'
            qs = [q for q in m_.Q if sid in GUIDE.get(q['id'], [])]
            show = [q for q in qs if not ({q['exam']} | set(q.get('also', []))) & final]; kept = len(qs) - len(show)
            lis = ''.join(f'<li><a href="#rv-{q["id"]}-sample">{esc(ex[q["exam"]])} · {esc(q["num"])}</a></li>' for q in show)
            if kept: lis += f'<li>{"עוד שאלה אחת שמורה" if kept == 1 else f"עוד {kept} שאלות שמורות"} למבחנים המלאים בסוף הלוח</li>'
            box = f'<details class="pr-row pr-{t} pr-d"><summary>{lab} · לשאלות</summary><ul>{lis}</ul></details>'
        elif st == 'base': box = f'<div class="pr-row pr-b">🧰 לא נשאל ישירות במבחני העבר, אבל צריך לדעת אותו כדי להצליח במבחן. {bdi(exam_focus.BASE[k][sid])}.</div>'
        else: box = f'<div class="pr-row pr-s">⚪ לא הופיע באף אחד מ-{tot} מבחני העבר שבאתר, גם לא בתת-סעיף.</div>'
        page = page[:m.end()] + '<!--pr-->' + box + '<!--/pr-->' + page[m.end():]
    return page


def inject_chips(k, page):
    """כפתורי "בדף הנוסחאות" בסעיפים של המדריך, אחרי שורת המקור - וגם ליד השלב בשלבי הפתרון שמשתמש בדף"""
    page = re.sub(r'<!--fs-->.*?<!--/fs-->', '', page, flags=re.S)
    page = re.sub(r'<!--fss-->.*?<!--/fss-->', '', page, flags=re.S)
    assert set(FS_STEP[k]) == set(FORMULAS[k]), set(FS_STEP[k]) ^ set(FORMULAS[k])
    for sid in FORMULAS[k]:
        m = re.search(r'<h3 class="q" id="%s">.*?</h3>\s*(<div class="src-tag">.*?</div>)?' % re.escape(sid), page, flags=re.S)
        assert m, (k, sid)
        page = page[:m.end()] + '<!--fs--><div class="fs-row">' + fs_chips(k, sid) + '</div><!--/fs-->' + page[m.end():]
        a = page.index('<ol class="steps">', m.end()); z = page.index('</ol>', a)
        ol = page[a:z]; pos = [mm.start() for mm in re.finditer(r'\n\s*<li>', ol)] or [mm.start() for mm in re.finditer(r'<li>', ol)]
        nxt = page.find('<h3 class="q"', m.end())
        assert nxt == -1 or a < nxt, (k, sid, 'steps not in section')
        for i in sorted(FS_STEP[k][sid], reverse=True):
            assert i < len(pos), (k, sid, i)
            li_end = ol.index('<!--/t-->', pos[i]) + len('<!--/t-->')
            chips = ''.join(f'<button type="button" class="fs-chip fs-chip-s" data-fs-page="{FORMULAS[k][sid][j][0]}" data-fs-what="{esc(FORMULAS[k][sid][j][1])}">'
                            f'📄 בשלב הזה - דף הנוסחאות: {esc(FORMULAS[k][sid][j][1])} · עמ׳ {FORMULAS[k][sid][j][0]}</button>' for j in FS_STEP[k][sid][i])
            ol = ol[:li_end] + '<!--fss--><span class="fs-step">' + chips + '</span><!--/fss-->' + ol[li_end:]
        page = page[:a] + ol + page[z:]
    return page


# ---------------------------------------------------------------- שלבי הפתרון של כל סעיף (לקובץ השאלות היומי)
_SUP = dict(zip('0123456789+-−()n′', '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾ⁿ′'))
_SUB = dict(zip('0123456789', '₀₁₂₃₄₅₆₇₈₉'))
_STEPS = {}
RICH = {}      # שורות לקובץ היומי שיש בהן שבר, חזקה, שורש או אינדקס: {הטקסט: ה-HTML}. tools/notebook_images.js מצייר אותן


def _lin(n):
    from bs4 import NavigableString, Comment
    if isinstance(n, Comment):
        return ' '
    if isinstance(n, NavigableString):
        return str(n)
    t = n.name
    c = [x for x in n.children if not (isinstance(x, NavigableString) and not x.strip())]
    k = lambda i: _lin(c[i]) if i < len(c) else ''
    w = lambda x: x if len(x.strip()) <= 1 or re.fullmatch(r'[\w.]+', x.strip()) else '(' + x + ')'
    if t == 'mfrac':
        return w(k(0)) + '/' + w(k(1))
    if t == 'msup':
        e = k(1)
        return k(0) + (''.join(_SUP[ch] for ch in e) if e and all(ch in _SUP for ch in e) else '^' + w(e))
    if t == 'msub':
        e = k(1)
        return k(0) + (''.join(_SUB[ch] for ch in e) if e and all(ch in _SUB for ch in e) else '_' + w(e))
    if t == 'msubsup':
        return k(0) + '_' + w(k(1)) + '^' + w(k(2))
    if t == 'msqrt':
        return '√' + w(''.join(_lin(x) for x in c))
    if t in ('munder', 'munderover'):
        return k(0) + '_' + w(k(1)) + ' '
    if t == 'mover':
        return k(0) + ('̄' if k(1).strip() in ('¯', '‾', '―') else '')
    if t == 'mtable':
        return '[' + '; '.join(_lin(x) for x in c) + ']'
    if t == 'mtr':
        return ' '.join(_lin(x) for x in c)
    if t in ('script', 'style', 'button'):
        return ''
    return ''.join(_lin(x) for x in n.children)


_SPOIL = re.compile(r'^(?:\(?([א-ו])\)?\s*[-–:.]\s*)?((?:לא )?נכון\b.*|כן\b.*|לא\b(?! חייב).*|הפרכה.*|.*(?:סותר|לא קיים|אין פתרון|צודק).*)$')


def write_space(k, st, q, xid='', n=0):
    """[כותרת השלב, כמה שורות לכתוב בו, מה ממנו בדף הנוסחאות, האם לשרטט] - לפי מה שבאמת כתוב בפתרון של השלב.
    שורת חישוב = שורה; הסבר במילים בלי חישוב = בלי שורות (קוראים, לא כותבים), חוץ מהוכחות."""
    from bs4 import BeautifulSoup
    flat = lambda e: re.sub(r'\s+', ' ', _lin(e)).strip()
    t = st.select_one('.sol-title'); body = st.select_one('.sol-body') or st
    proof = bool(re.search('הוכיחו|הראו|הפריכו|נמקו', q))
    w, labels = 0.0, []
    det = bool(body.select_one('.ls-d'))      # פתרון מפורק: מקום לפי החישובים עצמם, לא לפי ההסברים
    for e in body.select('.formula' if det else '.fl-f, .formula, .kv-v, .sol-line, .sol-bul'):
        if e.find_parent(class_='tip-panel') or e.find_parent(class_='sol-title') or e.find_parent(class_='ls-alt'): continue
        x = flat(e)
        if 'sol-line' in e['class'] or 'sol-bul' in e['class']:
            ml = e.select('.mline')
            w += len(ml) if ml else (0.7 if proof or (e.find('math') and re.search('[=<>≤≥≠→⇒]', x)) else 0)
        else:
            rows = max([len(m.find_all('mtr')) for m in e.find_all('mtable')] or [1])
            w += max(1, rows)
    labels = fs_use.step_ids(SUBJ[k]['site'], xid, n, st)
    title = flat(t) if t else ''
    m = _SPOIL.match(title)
    if t and not m and t.find(['mfrac', 'msup', 'msub', 'msubsup', 'msqrt', 'mroot', 'mtable', 'munderover', 'munder']): RICH[f'{n + 1}. {title}'] = f'{n + 1}. ' + (t.select_one('.tline') or t).decode_contents()
    if m: title = f'סעיף {m.group(1)}: בודקים ומנמקים' if m.group(1) else 'בודקים ומנמקים'
    for _, _, w_ in fs_use.uses(SUBJ[k]['site'], xid, n) or []:
        if not w_: continue
        s_ = BeautifulSoup(fs_use.F_inl(w_), 'html.parser')
        if s_.find(['mfrac', 'msup', 'msub', 'msubsup', 'msqrt', 'mroot', 'mtable', 'munderover', 'munder']):
            for a_ in ('', 'שוב אותה נוסחה. '): RICH[f'{a_}כאן: {flat(s_)}'] = f'{a_}כאן: {s_}'
    return [title, min(5 if det else 9, int(-(-w // 1)) or int(det)), labels, int(bool(body.select_one('svg')) and bool(re.search('שרטט|סקיצ|ציירו', q))),
            {j: flat(BeautifulSoup(fs_use.F_inl(w), 'html.parser')) for j, _, w in fs_use.uses(SUBJ[k]['site'], xid, n) or [] if w}]


def steps_of(k, sid):
    """[[טקסט השלב, [דף הנוסחאות בשלב הזה]]] לפי שלבי הפתרון שבמדריך"""
    if k not in _STEPS:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(open(os.path.join(ROOT, SUBJ[k]['site'], 'index.html'), encoding='utf-8').read(), 'html.parser')
        out = {}
        for h in soup.select('h3.q[id]'):
            el = h.find_next_sibling()
            while el is not None and not (el.name == 'h3') and 'callout-steps' not in (el.get('class') or []):
                el = el.find_next_sibling()
            if el is None or el.name == 'h3':
                continue
            out[h['id']] = [re.sub(r'\s+', ' ', _lin(li.find(class_='tline') or li)).strip() for li in el.select('ol.steps > li')]
        sol = {}
        for smp in soup.select('div.sample[id]'):
            m = re.match(r'(ex\d+-s\d+)(?:-q(\d+))?-sample$', smp['id'])
            if m:
                q = smp.select_one('.sample-q'); qt = q.get_text(' ') if q else ''
                out_s = [write_space(k, st, qt, smp['id'][:-7], n) for n, st in enumerate(smp.select('.sol-step'))]
                sol.setdefault(m[1], {})[m[2] or '1'] = out_s
        _STEPS[k] = out
        _STEPS[k + ':sol'] = sol
    fs = FS_STEP[k].get(sid, {})
    return [[t, [f'{FORMULAS[k][sid][j][1]} · עמ׳ {FORMULAS[k][sid][j][0]}' for j in fs.get(i, [])]] for i, t in enumerate(_STEPS[k].get(sid, []))]


def sol_titles(k, sid):
    """{מספר שאלה לדוגמה: [כותרות שלבי הפתרון של השאלה עצמה]}"""
    steps_of(k, sid)
    return _STEPS[k + ':sol'].get(sid, {})


def uses_fs(k, sid):
    """האם יש שאלת תרגול בסעיף שבאמת משתמשת בדף הנוסחאות (רק אז מסמנים 📄 בלוח)"""
    t = sol_titles(k, sid)
    return any(st[2] for x in samples_plan(k, sid) for st in t.get((re.search(r'-q(\d+)-sample$', x) or [0, '1'])[1], []))


def like_of(k, x):
    """(סוג, ...) - האם השאלה x (עם הסיומת -sample) דומה לשאלה ממבחן"""
    x = x[:-7]; sid = re.match(r'ex\d+-s\d+', x)[0]; p, tot = prio(k)
    final = {e for kind, xs, _ in FINAL[k] if kind == 'exam' for e in xs}
    return exam_like.info(k, sid, x, review.data(SUBJ[k]['rv']), status(k, sid), (p.get(sid, (0, 0))[0], tot), final)


# שאלות באלגברה·תרגול שהחומר שלהן לא נלמד במצגות המקוצרות (נבדק מול כל המצגות, 31.12): סעיף -> מה חסר.
# שאלה שמשלבת כללים שכן מופיעים במצגות לא נמצאת כאן, גם אם אין במצגות דוגמה זהה לה.
NO_DECK = {
    'ex1-s4': 'במצגות מופיע רק הכלל <span dir="ltr">i² = −1</span>, בלי זה שהחזקות של i חוזרות על עצמן כל 4',
    'ex3-s1': 'חילוק ארוך מופיע במצגות רק כשלב בתוך פתרון, ותמיד בלי שארית',
    'ex3-s3': 'המשפט על שורשים רציונליים (מחלק של האיבר החופשי חלקי מחלק של המקדם המוביל) לא מופיע במצגות',
}


def no_deck(k, x):
    m = re.match(r'ex\d+-s\d+', x)
    return NO_DECK.get(m[0]) if k == 'A' and m else None


def ex_tag(k, x):
    """התגית ליד כל שאלה בלוח: מה הקשר שלה למבחנים (לכל שאלה יש תגית)"""
    return {'like': 'דומה למבחן', 'topic': 'נושא מהמבחן', 'base': 'בסיס למבחן'}.get(like_of(k, x)[0], 'לא במבחן')


def like_txt(k, x):
    """[דומה? 1/0, טקסט] לקובץ היומי"""
    a = like_of(k, x)
    if a[0] == 'like':
        n = [t for _, t in a[1]]
        return [1, 'דומה מאוד לשאלה ' + ('ממבחן: ' + ' וגם '.join(n) if n else 'ששמורה למבחנים המלאים בסוף הלוח')]
    if a[0] == 'topic': return [0, f'הנושא נשאל ב-{a[1]} מתוך {a[2]} מבחנים. השאלה הזאת היא תרגול של השיטה, לא שאלה בסגנון המבחן']
    if a[0] == 'base': return [0, 'לא נשאל ישירות במבחנים, אבל צריך לדעת את זה כדי לפתור שאלות מבחן']
    return [0, 'הנושא לא הופיע באף מבחן']


def inject_like(k, page):
    """בראש כל שאלה לדוגמה: האם היא דומה לשאלה ממבחן, ובאיזה שלב משתמשים בדף הנוסחאות (לפי הסימונים שכבר בתוך הפתרון)"""
    parts = re.split(r'(?=<div class="box box-q sample" id=")', page)
    for n, h in enumerate(parts):
        m = re.match(r'<div class="box box-q sample" id="(ex\d+-s\d+(?:-q\d+)?-sample)"><div class="box-title">.*?</div>', h, flags=re.S)
        if not m: continue
        x, a = m[1], like_of(k, m[1])
        if a[0] == 'like' and a[1]:
            r = '<div class="sx-r sx-like">🎓 <b>דומה מאוד לשאלה ממבחן:</b> ' + ' · '.join(f'<a href="#rv-{i}-sample">{esc(t)}</a>' for i, t in a[1]) + '</div>'
        else:
            t = like_txt(k, x)
            r = f'<div class="sx-r{" sx-like" if t[0] else ""}">{"🎓" if t[0] else {"topic": "📝", "base": "🧰"}.get(a[0], "⚪")} {t[1]}.</div>'
        nd, head = no_deck(k, x), h[:m.end()]
        if nd:
            r += f'<div class="sx-r"><b>לא מופיע במצגות.</b> {nd}.</div>'
            head = re.sub(r'(<span class="sample-num">[^<]*</span>)(</span><span class="sample-from">)', r'\1<span class="sample-num sample-nd">לא במצגות</span>\2', head, count=1)
            assert 'sample-nd' in head, x
        end = h.find('<div class="sol-ans', m.end())
        fs = [i for i, st in enumerate(h[m.end():end if end > 0 else len(h)].split('<div class="sol-step">')[1:], 1) if '<!--fu-->' in st]
        r += ('<div class="sx-r">📄 <b>בשאלה הזאת משתמשים בדף הנוסחאות</b> (' + ('שלב ' if len(fs) == 1 else 'שלבים ') + ', '.join(map(str, fs)) + ').</div>' if fs
              else '<div class="sx-r">📄 בשאלה הזאת אין נוסחה לקחת מדף הנוסחאות.</div>')
        parts[n] = head + '<!--sx--><div class="sx">' + r + '</div><!--/sx-->' + h[m.end():]
    return ''.join(parts)


# ---------------------------------------------------------------- HTML

# ---------------------------------------------------------------- לו"ז שעתי לכל יום (מתחיל ב-9:00)
DAY_START = 9 * 60
def day_start(i): return 8 * 60 if QUIZ_ON[0] and DAYS[i] >= D(2027, 1, 1) else DAY_START      # מ-1.1.2027 מתחילים ב-8:00. החלוקה הבסיסית לימים לא משתנה
BREAK, SWITCH, LUNCH, CHUNK = 10, 15, 45, 80      # הפסקה קצרה, מעבר בין קורסים, צהריים, הכי הרבה דקות למידה ברצף


def sum_titles():
    """שמות סיכומי הנושאים (tools/lessons/summary.py), לשורת הסיכום בלוח"""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lessons'))
    import summary as M
    return {f'{k}{u}': d['t'] for k in M.SUM for u, d in M.SUM[k].items()}


BALANCING = True


def sec_min(k, u, sid=None):
    """כמה דקות לסעיף: 10 דקות לקרוא את ההסבר + זמן לכל שאלה לדוגמה (בקובץ השאלות של היום).
    ביחידות הראשונות 10 דק׳ לשאלה, בהמשך - נגזרות, אינטגרלים, מרחבים - 15 דק׳ (הוגדל לבקשת הסטודנטית: לא היה מספיק זמן)."""
    per = (10 if u <= 4 else 15) if k == 'C' else (10 if u <= 2 else 15)
    if not sid:
        return 10 + per
    kinds = [opt_kind(k, sid, x) for x in samples_plan(k, sid)]
    if BALANCING:                                  # חלוקת הסעיפים לימים נקבעה לפי הזמנים הקודמים, ונשארת כמו שהיא
        n = kinds.count(None); return 10 + per * n if n else 15
    return 10 + per * len(kinds) if kinds else 15            # חובה וגם רשות. רשות שכבר תרגלת משהו כמוה (לפי מה שסומן) יורדת מהזמן בדפדפן - amSecMin


def sec_per(k, u): return (10 if u <= 4 else 15) if k == 'C' else (10 if u <= 2 else 15)


# כמה שאלות לדוגמה נכנסות לקובץ היומי: בנושאים שכמעט לא מופיעים במבחנים - פחות (השאר נשארות במדריך, לא חובה)
QCAP = {0: 3, 1: 99, 2: 99}


import plan_focus as PF   # noqa: E402  שאלות שחוזרות על מה שכבר תורגל - "לא חובה", עם הסבר


def why(text, label='למה לא חובה?'):
    """❗ קטן שנפתח בלחיצה ומסביר למה משהו לא חובה"""
    t = re.sub(r'\[\[ex(\d+)-s(\d+)\]\]', lambda m: f'סעיף {m.group(1)}.{m.group(2)}', text)
    return (f'<details class="pl-why"><summary aria-label="{label}" title="{label}">!</summary>'
            f'<span class="pl-why-t"><b>לא חובה.</b> {bdi(t)}</span></details>')


# שאלות החובה בלוח: אלה שהיו לפני שהושלמו כל שאלות הקבצים. השאר מופיעות באתר כתרגול נוסף, ולא מאריכות את הימים
_BASE_N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'samples', 'base_n.json')))


def samples_plan(k, sid):
    ids = samples_of(k, sid); num = lambda x: int((re.search(r'-q(\d+)-sample$', x) or [0, 1])[1])
    must = set(sorted((x for x in ids if num(x) <= _BASE_N[k].get(sid, 0)), key=num)[:2 if status(k, sid) == 'skip' else QCAP[prio_tier(k, sid)]])
    return [x for x in ids if x in must]


def r5(m): return -(-m // 5) * 5


def hm(m): return f'{m // 60}:{m % 60:02d}'


def test_min(t, items):
    if t['kind'] == 'old': return 30
    if t['kind'] == 'back': return 5      # + הזמן של השאלות שחזרו, מתווסף בלוח עצמו
    n_mc = sum(1 for i in t['items'] if items[i]['mc'])
    n_op = len(t['items']) - n_mc
    if t['kind'] == 'exam': return min(180, r5(n_mc * 5 + n_op * 18))
    return r5(n_mc * 4 + n_op * 15 + 5)       # + 5 דקות לצילום והגשה


_SAMP = {}


def samples_of(k, sid):
    """השאלות לדוגמה של סעיף, באותו סדר כמו בקובץ השאלות של היום (exam-img/index.json של האתר)"""
    if k not in _SAMP:
        p = os.path.join(ROOT, SUBJ[k]['site'], 'exam-img', 'index.json')
        _SAMP[k] = list(json.load(open(p, encoding='utf-8'))['q']) if os.path.exists(p) else []
    rx = re.compile('^' + re.escape(sid) + r'(-q(\d+))?-sample$')
    ids = [x for x in _SAMP[k] if rx.match(x)]
    return ids          # הסדר בעמוד: סעיף א לפני סעיף ב (samples.order)


_SRC = {}


def src_of(k):
    """{שאלה לדוגמה: המקור שלה}, כמו שכתוב באתר (samples.py רץ לפני הלוח)"""
    if k not in _SRC:
        page = open(os.path.join(ROOT, SUBJ[k]['site'], 'index.html'), encoding='utf-8').read()
        _SRC[k] = {}
        for part in re.split(r'(?=<div class="box box-q sample")', page)[1:]:
            i = re.search(r'id="(ex[\w-]+-sample)"', part[:200]); f = re.search(r'המקור:</b>(.*?)</span>(?:</span>|<a )', part[:3000], re.S)
            if i and f: _SRC[k][i.group(1)] = html.unescape(re.sub(r'<[^>]+>', '', f.group(1))).strip()
    return _SRC[k]


def sec_range(d):
    """'יחידה 3 (5 סעיפים) + יחידה 4 (2 סעיפים)'"""
    n = {}
    for u, *_ in d['secs']: n[u] = n.get(u, 0) + 1
    return ' + '.join(f'יחידה {u} ({"סעיף אחד" if c == 1 else f"{c} סעיפים"})' for u, c in n.items())


def schedule(i, units, items, tests, days):
    """הלו"ז של יום i: שורות לראש היום, זמנים למשימות (לפי data-id) ושעת התחלה לכל סעיף"""
    rows, task, sec = [], {}, {}
    t = [day_start(i)]
    lunch = [False]

    def add(kind, mins, text, tid=None, test=None):
        # הפסקת צהריים: בהפסקה הראשונה שמתחילה אחרי 12:45 (או לפני המשימה הראשונה שמתחילה אחרי 12:45)
        if kind != 'break' and not lunch[0] and t[0] >= 12 * 60 + 45:
            lunch[0] = True
            if rows and rows[-1][2] == 'break':
                b = rows.pop(); t[0] = b[0]
            rows.append((t[0], t[0] + LUNCH, 'break', '🍽️ הפסקת צהריים', None)); t[0] += LUNCH
        a = t[0]; t[0] += mins
        rows.append((a, t[0], kind, text, test))
        if tid:
            s0, _ = task.get(tid, (a, 0)); task[tid] = (s0, t[0])
        return a

    def pause(m, text='☕ הפסקה'):
        if rows and rows[-1][2] != 'break': add('break', m, text)

    def learn(k):
        d = days[k][i]
        if d['t'] != 'learn': return
        if d.get('warm'):
            add('do', 5, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: חימום', f'{k}-warm')
        run = 0
        for u, j, sid, title in d['secs']:
            m = sec_min(k, u, sid)
            if run and run + m > CHUNK:
                add('break', BREAK, '☕ הפסקה'); run = 0
            sec[(k, sid)] = add('learn', m, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: סעיף {u}.{j}', f'{k}-learn', ('sec', k, sid, f'{u}.{j}', title))
            run += m

    def tests_of(k):
        d = days[k][i]
        out = []
        if d['t'] in ('learn', 'exam', 'back') and d.get('test'):
            out.append((d['test'], 'test'))
        if d.get('weekly'): out.append((d['weekly'], 'weekly'))
        if d.get('quiz'): out.append((d['quiz'], 'test'))
        return out

    def do_tests(k):
        for key, kind in tests_of(k):
            tt = tests[key]
            pause(BREAK)
            add('test', test_min(tt, items), f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: {tt["title"]}', key, key)

    def after(k):
        d = days[k][i]
        key = f'{DAYS[i].isoformat()}-{k}'
        if d['t'] == 'exam':
            pause(BREAK); add('do', 45, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: לפתור שוב את מה שלא הצליח', f'{key}-redo')
            if d.get('sheet'): pause(BREAK); add('do', 30, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: דף הנוסחאות', f'{key}-sheet')
        if d['t'] in ('back', 'review', 'catchup'):
            if d['t'] == 'catchup':
                pause(BREAK); add('do', 120, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: השלמות', f'{key}-catch')
            if d['t'] == 'review':
                pause(BREAK); add('do', 60, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: סיכומי היחידות', f'{key}-keys')
            pause(BREAK); add('do', 30, f'{SUBJ[k]["icon"]} {SUBJ[k]["name"]}: דף הנוסחאות', f'{key}-sheet')

    # יום אחד מתחיל בחדו״א והיום הבא באלגברה (23.12 חדו״א, 24.12 אלגברה...). החלוקה לחלקים לסירוגין בתוך היום - interleave ב-plan_assets.html
    order = ['C', 'A'] if i < FREEZE or i % 2 else ['A', 'C']
    learning = [k for k in order if days[k][i]['t'] == 'learn' and days[k][i]['secs']]
    exams = [k for k in order if days[k][i]['t'] in ('exam', 'back')]
    # שיעורי בית שצריך להתחיל מהם את היום
    early = [h for h in HW.get(DAYS[i], []) if h.get('first')]
    for h in early:
        pause(BREAK); add('do', h['mins'], f'{SUBJ[h["k"]]["icon"]} {SUBJ[h["k"]]["name"]}: WeBWorK (שיעורי בית)', f'{DAYS[i].isoformat()}-{h["k"]}-hw-{h["id"]}')
    if early: pause(SWITCH)
    # בוקר: מבחן מלא (ראש צלול) או למידה
    for k in exams:
        if days[k][i]['t'] == 'exam':
            do_tests(k)
            pause(SWITCH)
    for n, k in enumerate(learning):
        if n: pause(SWITCH, '☕ הפסקה ומעבר לקורס השני')
        learn(k)
    if learning:
        pause(SWITCH)
    # אחר הצהריים: המבחנים היומיים, ומה שאחרי מבחן
    for k in learning: do_tests(k)
    for h in HW.get(DAYS[i], []):
        if h.get('first'): continue
        pause(BREAK)
        if h.get('kind') == 'topic':
            add('do', h['mins'], f'{SUBJ[h["k"]]["icon"]} {SUBJ[h["k"]]["name"]}: {h["title"]}', f'{DAYS[i].isoformat()}-{h["k"]}-hw-{h["id"]}'); continue
        if h.get('kind') == 'focus':
            add('do', h['mins'], f'{SUBJ[h["k"]]["icon"]} {SUBJ[h["k"]]["name"]}: 🎯 חזרה ממוקדת', f'{DAYS[i].isoformat()}-{h["k"]}-hw-{h["id"]}'); continue
        add('do', h['mins'], f'{SUBJ[h["k"]]["icon"]} {SUBJ[h["k"]]["name"]}: WeBWorK (שיעורי בית)', f'{DAYS[i].isoformat()}-{h["k"]}-hw-{h["id"]}')
    for k in order:
        if days[k][i]['t'] == 'back': do_tests(k)
    for k in order: after(k)
    while rows and rows[-1][2] == 'break': rows.pop()
    # מפתחות: k-warm / k-learn -> data-id האמיתי
    out = {}
    for tid, v in task.items():
        if tid[1:2] == '-' and tid[0] in SUBJ and tid[2:] in ('warm', 'learn'):
            out[f'{DAYS[i].isoformat()}-{tid}'] = v
        else:
            out[tid] = v
    return rows, out, sec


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
            nm = file_name(f) + ((' · חלק ב' if p == 'extra' else ' · חלק א') if k == 'C' else '')
            out.append(f'<li><b>{nm}:</b> {"שאלה" if len(ns) == 1 else "שאלות"} {", ".join(map(str, ns))} '
                       f'<span class="pl-fl"><a href="{b}files/{f}.pdf" target="_blank" rel="noopener">קובץ</a> · '
                       f'<a href="{b}files/{f}-solution.pdf" target="_blank" rel="noopener">פתרון</a></span></li>')
        return '<ul class="pl-flist">' + ''.join(out) + '</ul>'

    def test_line(k, key):
        t = tests[key]
        n_hw = sum(1 for i in t['items'] if items[i]['k'] == 'hw')
        n_ex = len(t['items']) - n_hw
        n_mc = sum(1 for i in t['items'] if items[i]['k'] == 'ex' and items[i]['mc'])
        if t['kind'] in ('back', 'old'):
            what = 'שאלות שחזרו ממבחנים קודמים'
        elif t['kind'] == 'exam':
            what = f'{len(t["items"])} שאלות ({n_mc} אמריקאיות) · בתנאי מבחן, עם דף הנוסחאות בלבד'
        else:
            what = ('שאלה אחת ממבחנים קודמים' if n_ex == 1 else f'{n_ex} שאלות ממבחנים קודמים') + (
                (' (אמריקאית)' if n_ex == 1 else f' ({n_mc} אמריקאיות)') if n_mc else '') + ' על מה שכבר למדת'
        btn = (f'<button type="button" class="pl-test-btn" data-test="{key}">לפתוח את המבחן ולהגיש</button>'
               f'<button type="button" class="pl-file" data-sol="{key}">📖 הפתרונות המלאים</button>' if k == here else
               f'<a class="pl-test-btn" href="{base(k)}?test={key}#plan-{key[:10]}">למבחן {SUBJ[k]["other"]} ↗</a>'
               f'<a class="pl-file" href="{base(k)}?sol={key}#plan-{key[:10]}">📖 הפתרונות המלאים ↗</a>')
        return (f'<li class="pl-task pl-test" data-id="{key}" data-test="{key}"><span class="pl-st" aria-hidden="true"></span><div class="pl-body">{tm(key)}'
                f'<span class="pl-t">📝 {esc(t["title"])}</span> <span class="pl-sub">· {what}</span>'
                f'{test_qs(k, key)}<div class="pl-res"></div><div class="pl-act">{btn}</div></div></li>')

    def tm(tid):
        v = SCH[0][1].get(tid)
        return f'<span class="pl-time">⏰ {hm(v[0])}-{hm(v[1])}</span>' if v else ''

    def sec_list(k, d, b):
        """הסעיפים של היום לפי השעות, עם ההפסקות שבאמצע ועם השאלות לדוגמה (באותו מספור כמו בקובץ השאלות של היום)"""
        rows = SCH[0][0]
        inner = {}                                    # sid -> הפסקות שלפניו (בתוך הלמידה של אותו קורס)
        for r, (a, z, kind, text, tk) in enumerate(rows):
            if kind != 'break': continue
            prv = next((x for x in reversed(rows[:r]) if x[2] != 'break'), None)
            nxt = next((x for x in rows[r + 1:] if x[2] != 'break'), None)
            if prv and nxt and prv[2] == nxt[2] == 'learn' and prv[4][1] == nxt[4][1] == k:
                inner.setdefault(nxt[4][2], []).append((a, z, text))
        qn, out = 0, []
        for u, j, sid, t in d['secs']:
            for a, z, text in inner.get(sid, []):
                out.append(f'<li class="pl-brk-in"><span class="pl-st-t">{hm(a)}-{hm(z)}</span> {esc(text)}</li>')
            ids = samples_plan(k, sid)
            extra = len(samples_of(k, sid)) - len(ids)
            qs = []
            for n, x in enumerate(ids, 1):
                qn += 1
                rs = opt_reason(k, sid, x)
                qs.append(f'<a class="pl-qc{" pl-qc-opt" if rs else ""}{" pl-qc-ex" if like_txt(k, x)[0] else ""}{" pl-qc-hot" if prio_tier(k, sid) and not rs else ""}" href="{b}#hl:{x}" data-ex="{ex_tag(k, x)}"{' data-nd="לא במצגות"' if no_deck(k, x) else ''}{f' data-refs="{"|".join(",".join(g) for g in opt_refs(k, x))}"' if rs and PF.reason(k, x) else ""} title="שאלה {qn} בקובץ השאלות = '
                          + (f'שאלה לדוגמה {n} מתוך {len(ids)} בסעיף' if len(ids) > 1 else 'השאלה לדוגמה בסעיף') + (' (לא חובה)' if rs else '') + f'">{qn}</a>'
                          + (why(rs) if rs else ''))
            out.append(f'<li class="pl-sec" data-sid="{sid}" data-min="{sec_min(k, u, sid)}"{' data-nv="1"' if status(k, sid) == 'skip' else ''}{f' data-per="{sec_per(k, u)}"' if ids else ''}><label class="pl-cb pl-cb-s"><input type="checkbox" aria-label="סיימתי את סעיף {u}.{j}"></label><div class="pl-sec-b"><a href="{b}#{sid}">' + (f'<span class="pl-st-t">{hm(SCH[0][2][(k, sid)])}</span>' if (k, sid) in SCH[0][2] else '')
                       + f'<span class="pl-sn">{u}.{j}</span> {bdi(t)}'
                       + (' <span class="pl-fs" title="משתמשים בדף הנוסחאות">📄</span>' if uses_fs(k, sid) else '')
                       + ({2: ' <span class="pl-sec-hot" title="חוזר הרבה במבחנים">🔥🔥</span>', 1: ' <span class="pl-sec-hot" title="חוזר במבחנים">🔥</span>'}.get(prio_tier(k, sid), '')) + '</a>'
                       + ('<span class="pl-never">⚪ לא הופיע באף מבחן</span>' if status(k, sid) == 'skip' else '<span class="pl-never pl-need">🧰 לא נשאל ישירות, אבל צריך לדעת למבחן</span>' if status(k, sid) == 'base' else f'<span class="pl-never pl-inx">📝 נשאל ב-{prio(k)[0][sid][0]} מתוך {prio(k)[1]} מבחנים</span>')
                       + (f'<div class="pl-qrow"><span>{"שאלות" if len(qs) > 1 else "שאלה"}</span>{"".join(qs)}'
                          + (f'<span class="pl-qx">{"יש במדריך עוד שאלה אחת, לא חובה" if extra == 1 else f"יש במדריך עוד {extra} שאלות, לא חובה"}{why(("הנושא לא הופיע באף מבחן, אז אף שאלה בו לא חובה. " if status(k, sid) == "skip" else "הנושא כמעט לא מופיע במבחנים, אז חובה לפתור רק את השאלות הממוספרות כאן. " if prio_tier(k, sid) == 0 else "השאלות הנוספות הן באותה שיטה כמו אלה שבקובץ. ") + "הן נמצאות במדריך, בסוף הסעיף, ואפשר לפתור אותן אם יש זמן.")}</span>' if extra > 0 else '') + '</div>' if qs else '<div class="pl-q0">אין בסעיף שאלה לדוגמה - רק לקרוא</div>') + '</div></li>')
        return ''.join(out)

    def test_qs(k, key):
        tt = tests[key]
        b = base(k)
        lis = ''.join(f'<li><b>שאלה {n}</b> · {esc(items[iid]["label"])}<span class="pl-qg">'
                      + ''.join(f'<a href="{b}#hl:{sid}~{iid}">📖 {num} {gmath(gt) or bdi(gt)}</a>' for num, sid, gt in items[iid]['guide'])
                      + (f'<a class="pl-ef" href="{b}{items[iid]["ef"]}" target="_blank" rel="noopener">📄 קובץ המבחן, עמ׳ {items[iid]["ep"]}{" (כולל פתרון)" if items[iid].get("es") else ""} ↗</a>' if items[iid].get('ef') else '') + '</span></li>'
                      for n, iid in enumerate(tt['items'], 1))
        return f'<details class="pl-tq"><summary>השאלות במבחן ואיפה לומדים אותן במדריך</summary><ol class="pl-qs">{lis}</ol></details>'

    def col(k, i, day):
        d = days[k][i]
        key = f'{day.isoformat()}-{k}'
        b = base(k)
        steps = []
        if d['t'] == 'learn':
            rng = sec_range(d)
            lis = sec_list(k, d, b)
            if d.get('warm'):
                wl = ''.join(f'<li><a href="{b}#{sid}"><span class="pl-sn">{u}.{j}</span> {esc(t)}</a> <span class="pl-sub">({when})</span></li>'
                             for when, (u, j, sid, t) in d['warm'])
                steps.append(f'<li class="pl-task" data-id="{key}-warm"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">{tm(key + "-warm")}'
                             f'<span class="pl-t">⏱️ חימום, 5 דקות</span>'
                             f'<div class="pl-how">בלי לפתוח את הסעיף: לכתוב על דף איך מזהים את סוג השאלה ומה הצעד הראשון. '
                             f'אחר כך לפתוח ולהשוות ל"איך מזהים" ול"שלבי הפתרון".</div><ul class="pl-secs">{wl}</ul></div></li>')
            if d['secs']: steps.append(f'<li class="pl-task" data-id="{key}-learn"><label class="pl-cb"><input type="checkbox" aria-label="סיימתי ללמוד"></label><div class="pl-body">{tm(key + "-learn")}'
                         f'<span class="pl-t">📖 ללמוד במדריך · {rng}</span>'
                         f'<ol class="pl-secs">{lis}</ol>'
                         f'<div class="pl-act"><button type="button" class="pl-file" data-file="learn" data-base="{b}" data-name="{esc(SUBJ[k]["name"])}" '
                         f'data-day="{day.isoformat()}" data-rng="{esc(rng)}" '
                         f'data-secs="{esc(json.dumps([[sid, f"{u}.{j}", t, steps_of(k, sid), [f"{w} · עמ׳ {p}" for p, w in FORMULAS[k].get(sid, [])], {str(q): v for q, v in _HL_ALL.get((k, sid), {}).items()}, sol_titles(k, sid), None, samples_plan(k, sid), [], {x: src_of(k).get(x, "") for x in samples_of(k, sid)}, {x: like_txt(k, x) for x in samples_of(k, sid)}] for u, j, sid, t in d["secs"]], ensure_ascii=False))}" '
                         f'data-warm="{esc(json.dumps([[sid, f"{u}.{j}", t, when] for when, (u, j, sid, t) in d.get("warm", [])], ensure_ascii=False))}">'
                         f'📄 קובץ השאלות של היום, עם מקום לפתרון</button></div></div></li>')
            if d['test']:
                steps.append(test_line(k, d['test']))
            elif not d.get('free'):
                steps.append('<li class="pl-none"><span class="pl-st pl-st-none" aria-hidden="true"></span><div class="pl-body">'
                             '<span class="pl-t">📝 אין היום מבחן</span>'
                             '<div class="pl-how">אין במבחנים הקודמים שאלות שמתאימות לסעיפים של היום. השאלות עליהם יופיעו במבחנים של הימים הבאים.</div></div></li>')
            if d.get('weekly'):
                steps.append(test_line(k, d['weekly']))
            if d.get('quiz'): steps.append(test_line(k, d['quiz']))
        elif d['t'] in ('exam', 'back'):
            steps.append(test_line(k, d['test']))
            if d['t'] == 'exam': steps.append(f'<li class="pl-task" data-id="{key}-redo"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">{tm(key + "-redo")}'
                         f'<span class="pl-t">✏️ אחרי הבדיקה: לפתור שוב לבד כל שאלה שלא הצליחה</span>'
                         f'<div class="pl-how">לפי המשוב, ואז להשוות לפתרון המלא.</div></div></li>')
            if d.get('quiz'): steps.append(test_line(k, d['quiz']))
            if d.get('sheet'): steps.append(sheet_task(k, key))
            if d['t'] == 'back':
                steps.append(sheet_task(k, key))
        elif d['t'] == 'catchup':
            steps.append(f'<li class="pl-task" data-id="{key}-catch"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">{tm(key + "-catch")}'
                         f'<span class="pl-t">🧩 יום השלמות</span>'
                         f'<div class="pl-how">כל משימה בלוח שעוד לא הושלמה. הכפתור "רק מה שנשאר" למעלה מראה אותן.</div></div></li>')
            steps.append(sheet_task(k, key))
        else:
            steps.append(sheet_task(k, key))
            last = max(units[k])
            links = ' · '.join(f'<a href="{b}#ex{n}">{n}</a>' for n in range(1, last + 1))
            steps.append(f'<li class="pl-task" data-id="{key}-keys"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">{tm(key + "-keys")}'
                         f'<span class="pl-t">🔁 הסיכום ונקודות המפתח בסוף כל יחידה</span>'
                         f'<div class="pl-files">יחידות {links}</div>'
                         f'<div class="pl-how">לכל סוג שאלה: איך מזהים אותו ומה הצעד הראשון.</div></div></li>')
        for h in HW.get(day, []):
            if h['k'] != k: continue
            hid = f'{key}-hw-{h["id"]}'
            if h.get('kind') == 'topic':
                m_ = review.data(SUBJ[k]['rv']); nm = {q['id']: dict(m_.EXAMS)[q['exam']] + ' · ' + q['num'] for q in m_.Q}
                lis = ''.join(row(f'../algebra-theory/#ex{(*x, 12)[2]}-s{x[0]}', f'{(*x, 12)[2]}.{x[0]}', esc(x[1]), 'בחומר הקורס', False) for x in h['th']) \
                    + ''.join(row(f'{b}#rv-{q}-sample', '', esc(nm[q]), 'שאלה ממבחן') for q in h['qs'])
                steps.append(f'<li class="pl-task" data-id="{hid}"><label class="pl-cb"><input type="checkbox" aria-label="סיימתי"></label><div class="pl-body">{tm(hid)}'
                             f'<span class="pl-t">🎯 {esc(h["title"])}</span><div class="pl-how">{esc(h["note"]) + " " if h["note"] else ""}'
                             f'{"פותרים לבד על דף, ורק אז פותחים את הפתרון." if h["qs"] else "קוראים ומסכמים את השיטה במשפט אחד לכל סעיף."}</div><ol class="pl-rows">{lis}</ol></div></li>')
                continue
            if h.get('kind') == 'focus':
                names = {sid: (f'{u}.{j}', t) for u in units[k] for j, (sid, t) in enumerate(units[k][u]['secs'], 1)}
                pp, tot = prio(k)
                lis = ''.join(row(f'{b}#hl:{sid}-sample', names[sid][0], bdi(names[sid][1]), f'הופיע ב-{pp[sid][0]} מתוך {tot} מבחנים') for sid in h['sids'] if sid in names)
                steps.append(f'<li class="pl-task" data-id="{hid}"><label class="pl-cb"><input type="checkbox" aria-label="סיימתי"></label><div class="pl-body">{tm(hid)}'
                             f'<span class="pl-t">{esc(h["title"])} ({h["n"]} סעיפים)</span>'
                             f'<div class="pl-how">לכל סעיף: פותחים את שאלת הדוגמה, פותרים אותה שוב על דף בלי להציץ, ורק אז בודקים מול הפתרון. '
                             f'הסעיפים נבחרו לפי כמה מבחנים הם הופיעו בהם.</div><ol class="pl-rows">{lis}</ol></div></li>')
                continue
            ud = next((DAYS[j] for j, dd in enumerate(days[k]) if dd['t'] == 'learn' and any(u == h['unit'] for u, _, _, _ in dd['secs'])), None)
            names = {sid: f'{u}.{j} {t}' for u in units[k] for j, (sid, t) in enumerate(units[k][u]['secs'], 1)}
            lis = ''.join(f'<li><b>שאלה {n}</b> · <span dir="ltr">{esc(lab)}</span><span class="pl-qg">'
                          f'<a href="{b}#hl:{smp}">📖 לשאלה במדריך - עם שלבי הפתרון</a>'
                          + ''.join(f'<a href="{b}#{sid}">סעיף {bdi(names[sid])}</a>' for sid in sids) + '</span></li>' for n, lab, sids, smp in h['items'])
            steps.append(f'<li class="pl-task" data-id="{hid}"><label class="pl-cb"><input type="checkbox" aria-label="הגשתי"></label><div class="pl-body">{tm(hid)}'
                         f'<span class="pl-t">📝 {esc(h["title"])} ({h["n"]} שאלות)</span>'
                         f'<div class="pl-how">' + ('מתחילים בזה את היום. ' if h.get('first') else '') + f'תוספת ליום - לא במקום הלמידה של יחידה {h["unit"]}'
                         + (f', שנשארת בלוח ב-{ud.day}.{ud.month}' if ud else '') + '. '
                         f'פותרים על דף לפי קובץ העבודה (שלבי הפתרון ומקום לכל שלב), בודקים את התשובה' + (' בגזירה' if k == 'C' else '') + ', ורק אז מקלידים ב-WeBWorK. '
                         f'את הפתרון המלא פותחים רק אחרי שניסית לבד.</div>'
                         f'<div class="pl-act pl-hw-act"><a class="pl-file" href="{b}files/{h["id"]}-work.pdf" target="_blank" rel="noopener">📄 קובץ העבודה: השאלות, שלבי הפתרון ומקום לפתור</a>'
                         f'<a class="pl-file pl-file-2" href="{esc(h["url"])}" target="_blank" rel="noopener">🌐 לפתוח ב-WeBWorK</a></div>'
                         f'<div class="pl-files">בקבצי הקורס: <a href="{b}files/{h["id"]}.pdf" target="_blank" rel="noopener">השאלות</a> · '
                         f'<a href="{b}files/{h["id"]}-solution.pdf" target="_blank" rel="noopener">הפתרון המלא</a></div>'
                         f'<details class="pl-tq"><summary>השאלות ואיפה לומדים אותן במדריך</summary><ol class="pl-qs">{lis}</ol></details></div></li>')
        if d.get('free') or day in SHELL[k]:
            steps.append(f'<li class="pl-task pl-shell" data-id="{key}-learn"><label class="pl-cb"><input type="checkbox" aria-label="סיימתי ללמוד"></label><div class="pl-body"><span class="pl-time">⏰ 8:00-8:01</span>'
                         f'<span class="pl-t">📖 ללמוד במדריך</span><ol class="pl-secs"></ol></div></li>')
        tag = f'<span class="pl-subj pl-subj-{k}">{SUBJ[k]["icon"]} {SUBJ[k]["name"]}</span>'
        out = []
        for x in steps:
            x = re.sub(r'^(<li class="pl-(?:task|none)[^"]*"(?: data-id="[^"]+")?(?: data-test="[^"]+")?)', lambda m_: m_.group(1) + f' data-s="{k}"', x)
            x = x.replace('<div class="pl-body">', '<div class="pl-body">' + tag, 1)
            mm = re.search(r'data-id="([^"]+)"', x)
            v = SCH[0][1].get(mm.group(1)) if mm else None
            if 'pl-shell' in x: t0 = 0 if k == ('A' if i % 2 == 0 else 'C') else 1      # הלמידה לפני המבחן המלא
            elif v: t0 = v[0]
            else:                                     # "אין היום מבחן" - מיד אחרי הלמידה של אותו קורס
                lv = SCH[0][1].get(f'{key}-learn'); t0 = (lv[1] if lv else 24 * 60) + 0.5
            out.append((t0, x))
        return out

    def row(href, num, title, meta, q=True):
        """שורה בחזרה ממוקדת / בשאלות ממבחנים - באותו עיצוב כמו סעיף רגיל בלוח"""
        return (f'<li class="pl-row"><label class="pl-cb pl-cb-s"><input type="checkbox" aria-label="סיימתי"></label><div class="pl-sec-b"><a href="{href}">'
                + (f'<span class="pl-sn">{num}</span> ' if num else '') + f'{title}</a><div class="pl-meta"><span>{meta}</span></div>'
                + (f'<div class="pl-qrow"><span>שאלה</span><span class="pl-qd"><input type="checkbox" aria-label="פתרתי את השאלה הזאת"><a class="pl-qc" href="{href}">1</a></span></div>' if q else '') + '</div></li>')

    def sheet_task(k, key):
        return (f'<li class="pl-task" data-id="{key}-sheet"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">{tm(key + "-sheet")}'
                f'<a class="pl-t pl-go" href="{base(k)}files/formulas.pdf" target="_blank" rel="noopener">📄 מעבר על דף הנוסחאות</a>'
                f'<div class="pl-how">זה הדף שיהיה במבחן. לכל נוסחה: באיזה סוג שאלה משתמשים בה.</div></div></li>')

    h = [f'\n    <!-- plan:start --><section class="plan-section" id="plan" aria-labelledby="planTitle" data-sums="{esc(json.dumps(sum_titles(), ensure_ascii=False))}">',
         '<h2 id="planTitle">🗓️ לוח למידה · 20.12-14.1</h2>',
         '<div class="pl-help">'
         '<section><h4>מה אומר כל סימון</h4><ul class="pl-key">'
         '<li><i class="pl-k ok"></i><span><b>בוצע</b>אפשר לסמן סעיף שלם, או כל שאלה לבד.</span></li>'
         '<li><i class="pl-k bad"></i><span><b>לא בוצע</b>עובר ליום הלמידה הבא, ונשאר רשום ביום המקורי.</span></li>'
         '<li><i class="pl-k opt"></i><span><b>רשות</b>לא הופיעה במבחנים, ועוד לא סימנת שעשית שאלה דומה. נספרת בזמן, ונכנסת לקובץ היומי.</span></li>'
         '<li><i class="pl-k opt dup"></i><span><b>רשות, כבר תרגלת</b>סימנת שעשית שאלה באותה שיטה, אז אפשר לדלג. לא נספרת בזמן ולא נכנסת לקובץ.</span></li>'
         '</ul><h4>מה כתוב ליד כל שאלה</h4><ul class="pl-key pl-key-t">'
         '<li><span><b>דומה למבחן</b>הייתה שאלה דומה מאוד במבחן.</span></li>'
         '<li><span><b>נושא מהמבחן</b>הנושא נשאל במבחנים, והשאלה מתרגלת את השיטה.</span></li>'
         '<li><span><b>בסיס למבחן</b>לא נשאל ישירות, אבל צריך את זה כדי לפתור שאלות מבחן.</span></li>'
         '<li><span><b>לא במבחן</b>הנושא לא הופיע באף מבחן.</span></li><li><span><b>לא במצגות</b>רק באלגברה: החומר של השאלה לא נלמד במצגות של הקורס.</span></li></ul></section>'
         '<section><h4>איך עובד יום</h4><ol class="pl-steps">'
         '<li>קוראים את ההסבר, ופותרים לבד את השאלות של הסעיף.</li>'
         '<li>רק אחרי שניסית, פותחים את הפתרון.</li>'
         '<li>בסוף היום, אם יש, מבחן יומי: פותרים על דף, מצלמים ומקבלים ציון ומשוב.</li>'
         '<li>שאלה עם ציון מתחת ל-70 חוזרת אחרי כמה ימים, במבחן של אותו היום.</li>'
         '<li>יום חדש מתחיל ב-6:00 בבוקר. מה שלא סומן עד אז עובר ליום הלמידה הבא.</li></ol></section></div>',
         '<div class="pl-top">'
         + ''.join(f'<div class="pl-prog" data-s="{k}"><div class="pl-prog-h">{SUBJ[k]["icon"]} {SUBJ[k]["name"]} <b class="pl-pc">0%</b></div>'
                   f'<div class="pl-bar"><i></i></div><div class="pl-pn"></div></div>' for k in ['C', 'A'])
         + '</div>',
         '<div class="pl-tools"><button type="button" class="pl-btn" id="plToday">📍 היום</button>'
         '<button type="button" class="pl-btn" id="plSave" title="שומר את הסימונים בדפדפן הזה">💾 שמירה</button>'
         '<button type="button" class="pl-btn" id="plPush" title="מסדר את הלוח לפי מה שסימנת">לשקלל מחדש</button>'
         '<span class="pl-saved" id="plSaved" aria-live="polite"></span>'
         '<label class="pl-chip"><input type="checkbox" id="plOpen"><span>רק מה שנשאר</span></label></div>'
         '<div class="pl-row pl-extra"><button type="button" class="pl-chip pl-more" id="plCal">📅 להוסיף ליומן</button>'
         '<button type="button" class="pl-chip pl-more" id="plBackup">💾 גיבוי / העברה למכשיר אחר</button></div>'
         '<div class="pl-panel" id="plSavePanel" hidden><b>💾 גיבוי ההתקדמות והעברה למכשיר אחר</b>'
         '<p class="pl-how">הסימונים והציונים נשמרים רק בדפדפן הזה. כדי להמשיך בטלפון אחרי המחשב (או להפך): מורידים כאן קובץ, ופותחים אותו בלוח שבמכשיר השני. '
         'שחזור לא מוחק כלום - הוא מוסיף את מה שבקובץ, ולכל מבחן נשמרת הבדיקה האחרונה.</p>'
         '<div class="pl-row"><button type="button" class="pl-btn" id="plExport">⬇️ הורדת קובץ גיבוי</button>'
         '<label class="pl-chip"><input type="file" accept=".json,application/json" id="plImport" hidden>⬆️ שחזור מקובץ</label></div>'
         '<p class="pl-how" id="plSaveMsg" aria-live="polite"></p></div>']
    # 📅 לוח שנה: לוחצים על תאריך ורואים רק את הלוז של אותו יום
    first_sun = DAYS[0] - dt.timedelta(days=(DAYS[0].weekday() + 1) % 7)
    last = DAYS[-1]
    plan_days = {d: i for i, d in enumerate(DAYS)}
    cg = ['<div class="pl-cal" id="plCalGrid" role="group" aria-label="לוח שנה - בחירת יום"><div class="pl-cal-h">'
          + ''.join(f'<span>{x}</span>' for x in ['א׳', 'ב׳', 'ג׳', 'ד׳', 'ה׳', 'ו׳', 'ש׳']) + '</div><div class="pl-cal-g">']
    d = first_sun
    while d <= last or d.weekday() != 6:
        if d in plan_days:
            i = plan_days[d]
            kinds = [days[k][i]['t'] for k in ['C', 'A']]
            has_test = any(r[2] == 'test' for r in schedule(i, units, items, tests, days)[0])
            has_hw = bool(HW.get(d))
            tag = ('🏁' if 'exam' in kinds else '📝' if has_test else '') + ('✏️' if has_hw else '')
            cg.append(f'<button type="button" class="pl-cd" data-date="{d.isoformat()}" aria-pressed="false" aria-label="יום {DAY_NAMES[d.weekday()]} {d.day}.{d.month}">'
                      f'<b>{d.day}.{d.month}</b><span class="pl-cd-dots"><i class="pl-cd-C"></i><i class="pl-cd-A"></i></span><small>{tag}</small></button>')
        else:
            cg.append(f'<span class="pl-cd pl-cd-off">{d.day}.{d.month}</span>')
        d += dt.timedelta(days=1)
    cg.append('</div><p class="pl-cal-k">📝 יש מבחן · 🏁 מבחן מלא · ✏️ שיעורי בית · ✓ יום שהושלם</p></div>')
    h.insert(2, ''.join(cg))
    SCH = [None]
    for i, day in enumerate(DAYS):
        SCH[0] = schedule(i, units, items, tests, days)
        if i % 5 == 0:
            if i: h.append('</div>')
            h.append(f'<div class="pl-week"><h3 class="pl-wh">שבוע {i // 5 + 1} <span>{WEEKS[i // 5]}</span></h3>')
        steps = col('C', i, day) + col('A', i, day)
        rows = SCH[0][0]
        for r, (a, z, kind, text, tk) in enumerate(rows):   # הפסקות בין משימות (הפסקות בתוך הלמידה - בתוך רשימת הסעיפים)
            if kind != 'break': continue
            prv = next((x for x in reversed(rows[:r]) if x[2] != 'break'), None)
            nxt = next((x for x in rows[r + 1:] if x[2] != 'break'), None)
            if prv and nxt and prv[2] == nxt[2] == 'learn' and prv[4][1] == nxt[4][1]: continue
            steps.append((a - 0.1, f'<li class="pl-brk"><span class="pl-time">⏰ {hm(a)}-{hm(z)}</span> {esc(text)}</li>'))
        steps.sort(key=lambda x: x[0])
        h.append(f'<article class="pl-day" id="plan-{day.isoformat()}" data-date="{day.isoformat()}">'
                 f'<header class="pl-dh"><span class="pl-dn">יום {DAY_NAMES[day.weekday()]}</span> <span class="pl-dd">{day.day}.{day.month}</span>'
                 f'<span class="pl-dt">{hm(rows[0][0])}-{hm(rows[-1][1])}</span><span class="pl-badge"></span></header>'
                 f'<ul class="pl-tasks pl-day-list">{"".join(x for _, x in steps)}</ul></article>')
    h.append('</div>')
    # רק מה שהמבחנים של האתר הזה צריכים
    mine = {key: t for key, t in tests.items() if t['subj'] == here}
    topic = {k: {q for hs in HW.values() for h in hs if h.get('kind') == 'topic' and h['k'] == k for q in h['qs']} for k in SUBJ}
    need = {i for t in mine.values() for i in t['items']} | topic[here]
    def summary(k, i):
        d = days[k][i]
        if d['t'] == 'learn':
            if d.get('free'): return 'למידה לפי הלוח'
            rng = sec_range(d)
            out = ['חימום 5 דקות'] if d.get('warm') else []
            out.append('ללמוד ' + rng)
            if d['test']: out.append(f'מבחן יומי ({len(tests[d["test"]]["items"])} שאלות)')
            return ', '.join(out)
        return {'exam': lambda: 'מבחן מלא: ' + d['title'], 'back': lambda: 'חזרה + דף הנוסחאות',
                'review': lambda: 'סיכומי היחידות + דף הנוסחאות', 'catchup': lambda: 'יום השלמות + דף הנוסחאות'}[d['t']]()
    cal = []
    for i, day in enumerate(DAYS):
        r = schedule(i, units, items, tests, days)[0]
        cal.append(dict(date=day.isoformat(), C=summary('C', i), A=summary('A', i), start=hm(r[0][0]), end=hm(r[-1][1])))
    from plan_hl import HL, HLX
    hl = {}
    for (k, sid), d in HL.items():
        if k == here: hl[sid] = {str(n): v for n, v in d.items()}
    hlx = {iid: d for iid, d in HLX.items() if (iid[:2].isdigit()) == (here == 'C')}
    pdata = dict(subj=here, name=SUBJ[here]['name'], hl=hl, hlx=hlx, tests=mine, items={i: items[i] for i in sorted(need)},
                 # המבחנים של הקורס השני - רק מה שצריך לקובץ היומי המשותף
                 xt=dict(tests={key: t for key, t in tests.items() if t['subj'] != here},
                         items={i: {x: items[i][x] for x in ('label', 'mc', 'subs', 'guide', 'ln', 'ef', 'ep', 'es') if x in items[i]} for i in {i for t in tests.values() if t['subj'] != here for i in t['items']} | {i for x in SUBJ if x != here for i in topic[x]}}), fsPages=FS_PAGES, cal=cal)
    h.append('<script type="application/json" id="planData">' + json.dumps(pdata, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    h.append('</section><!-- plan:end -->\n')
    return ''.join(h)


ASSETS = open(os.path.join(HERE, 'plan_assets.html'), encoding='utf-8').read().replace('{{PLAN_CORE}}', open(os.path.join(HERE, 'plan_core.js'), encoding='utf-8').read().strip()) if os.path.exists(os.path.join(HERE, 'plan_assets.html')) else ''


THEME_V = "20270101E"


def ver():
    """חתימה של קוד האתר. לשונית שנפתחה לפני עדכון מזהה לפיה שהיא ישנה (ver.json) ומתרעננת לפני הכנת קובץ"""
    import hashlib
    v = hashlib.md5((THEME_V + ASSETS + ''.join(open(os.path.join(os.path.dirname(HERE), f), encoding='utf-8').read() for f in ('layout.js', 'layout.css', 'site-fixes.js'))).encode()).hexdigest()[:10]
    open(os.path.join(os.path.dirname(HERE), 'ver.json'), 'w').write('{"v": "%s"}' % v); return v


def theme(page):
    """שכבת העיצוב החדשה + תיקונים משותפים - בכל שלושת האתרים"""
    page = re.sub(r'\s*<link rel="stylesheet" href="\.\./(?:redesign|site-fixes)\.css[^"]*">', '', page)
    page = re.sub(r'\s*<meta name="am-v"[^>]*>', '', page)
    page = re.sub(r'\s*<script src="\.\./site-fixes\.js[^"]*"(?: defer)?></script>', '', page)
    return page.replace('</head>', f'  <link rel="stylesheet" href="../redesign.css?v={THEME_V}">\n  <link rel="stylesheet" href="../site-fixes.css?v={THEME_V}">\n'
                        f'  <script src="../site-fixes.js?v={THEME_V}" defer></script>\n  <meta name="am-v" content="{ver()}">\n</head>', 1)


def apply(site, page, data):
    page = lessons.strip(fs_marks.strip(theme(page)))
    page = re.sub(r'<!--sx-->.*?<!--/sx-->', '', page, flags=re.S)
    page = re.sub(r'\n?\s*<!-- plan:start -->.*?<!-- plan:end -->\n?', '\n', page, flags=re.S)
    a = page.find('<!-- plan-assets:start -->')
    if a != -1:
        page = page[:a] + page[page.index('<!-- plan-assets:end -->') + len('<!-- plan-assets:end -->\n'):]
    page = inject_chips([k for k in SUBJ if SUBJ[k]['site'] == site][0], page)
    page = inject_prio([k for k in SUBJ if SUBJ[k]['site'] == site][0], page)
    page = fs_marks.mark([k for k in SUBJ if SUBJ[k]['site'] == site][0], page, site)
    page = inject_like([k for k in SUBJ if SUBJ[k]['site'] == site][0], page)
    page = lessons.inject([k for k in SUBJ if SUBJ[k]['site'] == site][0], page)      # ההסברים שלפני השאלות
    i = page.index('<!-- review:start -->')
    page = page[:i] + build(site, data).lstrip('\n') + '\n    ' + page[i:]
    i = page.rindex('</body>')
    return page[:i] + ASSETS + page[i:]


def main():
    global BALANCING
    data = drop_weekly(build_balanced())
    BALANCING = False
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
        if site == SITES[0]:
            write_hub_data(build(site, data), data)
    write_rich(data)


# נוסחאות שכתובות במילים בשמות הסעיפים -> כתיבה מתמטית (בקובץ היומי ובקישורי "איפה לומדים" של המבחנים)
GMATH = [('"אינסוף פחות אינסוף"', r'$\infty-\infty$'), ('"0 חלקי 0"', r'$\frac00$'), ('"1 בחזקת אינסוף"', r'$1^\infty$'), ('"0 כפול אינסוף"', r'$0\cdot\infty$'), ('"אינסוף כפול אינסוף"', r'$\infty\cdot\infty$'),
         ('z בחזקת n = w', '$z^n=w$'), ('(ביטוי ב-z) בחזקת n = מספר', r'$(\ \ )^n=$ מספר, כשבסוגריים ביטוי ב-$z$'), ('(1+u) בחזקת 1 חלקי u', r'$(1+u)^{\frac1u}$'), ('A בחזקת n', '$A^n$'),
         ('(A+I) בחזקת 3', '$(A+I)^3$'), ('A בריבוע = A', '$A^2=A$'), ('1 פחות קוסינוס', r'$1-\cos x$'), ('מספר שונה מ-0 חלקי 0', r'$\frac c0$ ($c\ne0$)'), ('x שואף למינוס אינסוף', r'$x\to-\infty$'),
         ('x שואף ל-0', r'$x\to0$'), ('z חלקי הצמוד שלו', r'$\frac z{\overline z}$'), ('|z|=1', '$|z|=1$'), ('|z|', '$|z|$'), ('Re(z)=Im(z)', r'$\operatorname{Re}(z)=\operatorname{Im}(z)$'), ('f(x)=a', '$f(x)=a$'), ('(x-a)', '$(x-a)$'),
         ('f∘g∘h', r'$f\circ g\circ h$'), ('f∘g', r'$f\circ g$'), ('g∘f', r'$g\circ f$'), ('det(kA)', r'$\det(kA)$'), ('det(A⁻¹)', r'$\det(A^{-1})$'), ('det(adj A)', r'$\det(\operatorname{adj}A)$'), ('BX=A, XB=A', '$BX=A$, $XB=A$')]


def gmath(t):
    """שם של סעיף עם נוסחאות אמיתיות (HTML), או None אם אין בו מה להמיר"""
    s = t
    for a, b in GMATH: s = ''.join(x if x.startswith('$') else x.replace(a, b) for x in re.split(r'(\$[^$]+\$)', s))
    if s == t: return None
    import samples
    return samples.mathify(s)


def write_rich(pdata):
    # שורת "איך פותרים" של שאלות מבחן, וכותרת הסעיף מעל כל שאלה
    for it in pdata[1].values():
        g = it.get('guide') or []
        if any(gmath(x[2]) for x in g):
            RICH['איך פותרים - במדריך: ' + '  ·  '.join(f'{x[0]} {x[2]}' for x in g)] = ['איך פותרים - במדריך: ' + ' &nbsp;·&nbsp; '.join(f'<bdi dir="rtl"><bdi>{x[0]}</bdi> <bdi dir="rtl">{gmath(x[2]) or esc(x[2])}</bdi></bdi>' for x in g), 'gd']
    for m in re.finditer(r'data-secs="([^"]*)"', open(os.path.join(ROOT, 'calculus-1', 'index.html'), encoding='utf-8').read()):
        for e in json.loads(html.unescape(m[1])):
            if gmath(e[2]): RICH[f'סעיף {e[1]} · {e[2]}'] = [f'סעיף {e[1]} · {gmath(e[2])}', 'hd']
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notebook', 'txt.json')
    json.dump(RICH, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)


def write_hub_data(section, pdata):
    """plan.json בתיקייה הראשית - לכרטיס "היום בלוח" בדף הבית: המשימות של כל יום בכל קורס (אותם מזהים כמו בלוח)"""
    out = []
    for m in re.finditer(r'<article class="pl-day" id="plan-([\d-]+)".*?<span class="pl-dn">(.*?)</span>.*?</article>', section, flags=re.S):
        day = dict(date=m.group(1), name=m.group(2))
        art = m.group(0)
        for k in SUBJ:
            tasks = []
            for li in re.finditer(r'<li class="pl-task[^"]*" data-id="([^"]+)"( data-test="[^"]+")? data-s="%s">.*?<(?:span class="pl-t"|a class="pl-t pl-go"[^>]*)>(.*?)</(?:span|a)>(?:\s*<span class="pl-sub">(.*?)</span>)?' % k, art, flags=re.S):
                t = re.sub(r'<[^>]+>', '', li.group(3)).strip()
                sub = html.unescape(re.sub(r'<[^>]+>', '', li.group(4) or '')).strip(' ·')
                tmm = re.search(r'<span class="pl-time">⏰ (.*?)</span>', li.group(0))
                tm_ = tmm.group(1) if tmm else ''
                hm = re.search(r'(\d+):(\d\d)[^0-9-]*-(\d+):(\d\d)', tm_); dur = (int(hm[3]) - int(hm[1])) * 60 + int(hm[4]) - int(hm[2]) if hm else 0      # הדקות, לאיזון הימים
                # למידה של שני הקורסים באותו יום היא לסירוגין - כאן רק מי מתחיל, והשעות המדויקות בלוח
                both = all(f'{m.group(1)}-{x}-learn' in art for x in SUBJ)
                if both and not li.group(1).endswith('-learn'): tm_ = ''      # השעה המדויקת נקבעת בלוח
                elif both:
                    tm_ = 'פותחים איתו את היום · לסירוגין' if art.index('-learn"') + 1 > art.index(li.group(1)) else 'לסירוגין עם הקורס השני'
                one = dict(id=li.group(1), test=bool(li.group(2)), t=html.unescape(t), sub=sub, time=tm_, m=dur)
                if li.group(1).endswith('-learn'):      # הסעיפים - כדי לספור משימות כמו בלוח
                    rest = art[li.start():]; one['secs'] = []
                    for x in rest[:rest.index('</ol>')].split('<li class="pl-sec"')[1:]:
                        sid, mn = re.search(r'data-sid="([^"]+)" data-min="(\d+)"', x).groups(); per = re.search(r'data-per="(\d+)"', x[:300]); refs = re.findall(r' data-refs="([^"]+)"', x)
                        one['secs'].append(dict(**({'per': int(per[1]), 'nq': len(re.findall(r'<a class="pl-qc', x)), 'refs': refs} if per and refs else {}), **({'nv': 1} if ' data-nv="1"' in x[:200] else {}), id=f'{k}-sec-{sid}', min=int(mn), n=re.search(r'class="pl-sn">([^<]+)<', x).group(1),
                                                q=[f'{k}-q-{h}' for h in re.findall(r'<a class="pl-qc(?![^"]*pl-qc-opt)[^"]*" href="[^"]*#hl:([^"]+)"', x)]))
                if one['test']:      # הסעיפים שהמבחן בודק - כדי לדעת אחרי מה הוא בא כשהוא עובר ליום אחר
                    row = art[li.start():]; row = row[:row.index('<div class="pl-res">')]
                    need = sorted({f'{k}-sec-{x}' for x in re.findall(r'#hl:([^"~]+)', row)})
                    if need: one['need'] = need
                    # הסעיפים של כל שאלה לחוד: שאלה שכבר נעשתה לא מעכבת את המבחן
                    if need: one['nq'] = [sorted({f'{k}-sec-{x}' for x in re.findall(r'#hl:([^"~]+)', q)}) for q in row.split('<li><b>')[1:]]
                    one['kind'] = pdata[2][one['id']]['kind']; one['items'] = pdata[2][one['id']]['items']      # לשאלות שחוזרות (amBack)
                tasks.append(one)
            none = re.search(r'<li class="pl-none" data-s="%s">.*?<span class="pl-t">(.*?)</span>' % k, art, flags=re.S)
            day[k] = dict(tasks=tasks, note=html.unescape(none.group(1)) if none else '')
        out.append(day)
    data = dict(v=1, sites={k: SUBJ[k]['site'] + '/' for k in SUBJ}, names={k: SUBJ[k]['name'] for k in SUBJ},
                icons={k: SUBJ[k]['icon'] for k in SUBJ}, mc=sorted(i for i, it in pdata[1].items() if it.get('mc')), days=out)
    txt = json.dumps(data, ensure_ascii=False, indent=0)
    p = os.path.join(ROOT, 'plan.json')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != txt:
        open(p, 'w', encoding='utf-8').write(txt)


if __name__ == '__main__':
    main()
    # האתר התיאורטי באלגברה: אותה שכבת עיצוב
    _p = os.path.join(ROOT, 'algebra-theory', 'index.html')
    _t = open(_p, encoding='utf-8').read(); _n = fs_marks.mark('A', theme(_t), 'algebra-theory')
    if _n != _t: open(_p, 'w', encoding='utf-8').write(_n)
    # פלטת הצבעים והגופן של מפרט העיצוב - תמיד אחרון, על כל הדפים
    import theme_colors
    theme_colors.main()
    # מסגרת העמוד (סרגל עליון, סרגל צד, פתיחת הקורס) - אחרי הצבעים, תמיד אחרון
    import layout
    layout.main(THEME_V)
    # הסברים לנוסחאות שהאתרים מפנים אליהן בדף הנוסחאות (נכשל אם יש הפניה בלי הסבר)
    import fs_explain
    _R = lambda s: open(os.path.join(ROOT, s, 'index.html'), encoding='utf-8').read()
    fs_explain.build({'C': [_R('calculus-1')], 'A': [_R('algebra-solutions'), _R('algebra-theory')]})
