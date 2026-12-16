# -*- coding: utf-8 -*-
"""לוח למידה (#plan) - חדו״א 1 ואלגברה לינארית במקביל, 20.12.2026 עד 15.1.2027.

אותו לוח מופיע בשני האתרים (calculus-1, algebra-solutions), כעמוד נפרד כמו מבחני החזרה.
כל יום: משימה בחדו״א ומשימה באלגברה - סעיפים מהמדריך, תרגילי הבית/הכיתה, ושאלות ממבחנים לפי נושא.
מה שמסומן כ"בוצע" נשמר בדפדפן (localStorage, אותו מפתח בשני האתרים - הם באותו דומיין).

שימוש:  python3 tools/plan.py     (אחרי samples.py ו-build_hub.py; אפשר להריץ שוב - מחליף את הלוח הקודם)
"""
import datetime as dt
import html
import importlib.util
import json
import os
import re
import sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import review  # noqa: E402

SITES = ['calculus-1', 'algebra-solutions']
SUBJ = {'C': dict(site='calculus-1', name='חדו״א 1', icon='📈', units=['calculus_12', 'calculus_34', 'calculus_510'], rv='review_calculus'),
        'A': dict(site='algebra-solutions', name='אלגברה לינארית', icon='🧮', units=['algebra_solutions_u', 'algebra_solutions_u2'], rv='review_algebra')}

# ---------------------------------------------------------------- הקבצים של כל יחידה
FILES = {
    'C': {n: [f'hw{n}'] for n in range(1, 11)},
    'A': {1: ['class-1', 'home-1'], 2: ['class-2', 'home-2'], 3: ['intro'], 4: ['class-3', 'home-3'], 5: ['class-4', 'home-4'],
          6: ['class-5', 'home-5'], 7: ['class-6', 'home-6'], 9: ['class-7', 'home-7', 'home-8']},
}
FILE_NAME = {'intro': 'תרגיל ההקדמה'}
for n in range(1, 11): FILE_NAME[f'hw{n}'] = f'תרגיל בית {n}'
for n in range(1, 9): FILE_NAME[f'class-{n}'] = f'תרגיל כיתה {n}'; FILE_NAME[f'home-{n}'] = f'תרגיל בית {n}'


# ---------------------------------------------------------------- סוגי משימות
def learn(u, a=None, b=None): return dict(t='learn', u=u, a=a, b=b)
def files(u, which=None): return dict(t='files', u=u, which=which)
def exam(text, note='', **o): return dict(t='exam', text=text, note=note, o=o)
def mock(): return dict(t='exam', text='🎯 מבחן חזרה מלא בתנאי מבחן', note='לחיצה בונה מבחן מהנושאים שכבר למדנו. 3 שעות, עם דף הנוסחאות בלבד, בלי להציץ בפתרונות.', o=dict(mock=True))
def check(): return dict(t='exam', text='🔍 בדיקת המבחן מאתמול', note='המבחן שנבנה אתמול נשמר בעמוד. עברי על כל שאלה מול הפתרון המלא, סמני טעויות, ופתרי שוב לבד כל שאלה שטעית בה.', o=dict(keep=True))
def keys(units): return dict(t='keys', units=units)
def sheet(): return dict(t='sheet')
def catchup(): return dict(t='catchup')


D = dt.date
PLAN = [
    # ---------------------------------------------------------------- שבוע 1
    (D(2026, 12, 20), [learn(1, 1, 9)], [learn(1, 1, 4)]),
    (D(2026, 12, 21), [learn(1, 10, 19), files(1)], [learn(1, 5, 9)]),
    (D(2026, 12, 22), [learn(2, 1, 8)], [learn(1, 10, 14), files(1)]),
    (D(2026, 12, 23), [learn(2, 9, 14), files(2)], [learn(2, 1, 5)]),
    (D(2026, 12, 24), [learn(3, 1, 8)], [learn(2, 6, 8), files(2), exam('📝 שאלות ממבחנים: מספרים מרוכבים', topic=['complex'])]),
    (D(2026, 12, 25), [learn(3, 9, 15), files(3)], [learn(3), files(3)]),
    (D(2026, 12, 26), [catchup(), keys([1, 2, 3])], [catchup(), keys([1, 2, 3])]),
    # ---------------------------------------------------------------- שבוע 2
    (D(2026, 12, 27), [learn(4, 1, 7)], [learn(4, 1, 4)]),
    (D(2026, 12, 28), [learn(4, 8, 15), files(4), exam('📝 שאלות ממבחנים: גבולות', topic=['limits'])], [learn(4, 5, 7), files(4)]),
    (D(2026, 12, 29), [learn(5), files(5)], [learn(5, 1, 3)]),
    (D(2026, 12, 30), [exam('📝 שאלות ממבחנים: רציפות ומשפט ערך הביניים', topic=['cont'])],
                      [learn(5, 4, 5), files(5), exam('📝 שאלות ממבחנים: מערכות לינאריות', topic=['systems'])]),
    (D(2026, 12, 31), [learn(6, 1, 4)], [learn(6, 1, 3)]),
    (D(2027, 1, 1), [learn(6, 5, 7), files(6), exam('📝 שאלות ממבחנים: נגזרות וישר משיק', topic=['deriv'])],
                    [learn(6, 4, 6), files(6), exam('📝 שאלות ממבחנים: מטריצות והופכית', topic=['matrices'])]),
    (D(2027, 1, 2), [catchup(), keys([4, 5, 6])], [catchup(), keys([4, 5, 6])]),
    # ---------------------------------------------------------------- שבוע 3
    (D(2027, 1, 3), [learn(7, 1, 4)], [learn(7, 1, 3)]),
    (D(2027, 1, 4), [learn(7, 5, 7), files(7), exam('📝 שאלות ממבחנים: רול, לגרנז׳ ואי-שוויונות', topic=['mvt'])],
                    [learn(7, 4, 6), files(7), exam('📝 שאלות ממבחנים: דטרמיננטות', topic=['det'])]),
    (D(2027, 1, 5), [learn(8, 1, 3)], [learn(8)]),
    (D(2027, 1, 6), [learn(8, 4, 6), files(8)], [learn(9, 1, 4)]),
    (D(2027, 1, 7), [learn(9), files(9), exam('📝 שאלות ממבחנים: חקירת פונקציה', topic=['analysis'])], [learn(9, 5, 7), files(9)]),
    (D(2027, 1, 8), [learn(10), files(10), exam('📝 שאלות ממבחנים: אינטגרל לא מסוים', 'יש כאן גם שאלות על שברים חלקיים, שלא מופיעים בתרגילים - אפשר לדלג עליהן.', topic=['indef'], only=False)],
                    [exam('📝 שאלות ממבחנים: תת-מרחב, Span ותלות', topic=['spaces']), keys([7, 8, 9])]),
    (D(2027, 1, 9), [catchup(), keys([7, 8, 9, 10]), sheet()], [catchup(), sheet()]),
    # ---------------------------------------------------------------- שבוע 4: מבחנים
    (D(2027, 1, 10), [mock()], [exam('📝 מועד א - כל השאלות מנושאים שלמדנו', exam=['A'])]),
    (D(2027, 1, 11), [check(), exam('📝 בוחן אמצע תשפ״ו', 'שמונה שאלות אמריקאיות, כ-75 דקות.', exam=['26Q'], only=False)], [mock()]),
    (D(2027, 1, 12), [exam('📝 בוחן אמצע לדוגמה תשפ״ז', 'שמונה שאלות אמריקאיות, כ-75 דקות.', exam=['27Q'], only=False),
                      exam('✍️ שאלות פתוחות מכל המבחנים', 'החלק הפתוח של המבחן - לבחור כמה שאלות ולכתוב פתרון מלא ומנומק.', kind='open')],
                     [check(), exam('📝 מועד ב - כל השאלות מנושאים שלמדנו', exam=['B'])]),
    (D(2027, 1, 13), [mock()], [exam('📝 מבחן הדוגמה - כל השאלות מנושאים שלמדנו', exam=['S'])]),
    (D(2027, 1, 14), [check(), exam('📝 אינטגרל לא מסוים - עוד תרגול', topic=['indef'], only=False)], [mock()]),
    (D(2027, 1, 15), [sheet(), keys(list(range(1, 11)))], [check(), sheet(), keys(list(range(1, 10)))]),
]
WEEKS = [('שבוע 1', 'פונקציות וגבולות · מספרים מרוכבים ופולינומים'),
         ('שבוע 2', 'רציפות ונגזרות · מטריצות, מערכות והופכית'),
         ('שבוע 3', 'משפטי הנגזרת, חקירה ואינטגרל · דטרמיננטות ומרחבים וקטוריים'),
         ('שבוע 4', 'מבחנים לדוגמה בשני הקורסים')]
DAYS = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def unit_data(subj):
    out = {}
    for mod in SUBJ[subj]['units']:
        for u in load(os.path.join(HERE, 'units', mod + '.py'), mod).UNITS:
            secs = [(s['id'], s['title']) for _, ss in u['parts'] for s in ss]
            out[u['n']] = dict(short=u['short'], secs=secs)
    return out


def esc(s): return html.escape(s, quote=True)


def build(site):
    here = [k for k in SUBJ if SUBJ[k]['site'] == site][0]
    U = {k: unit_data(k) for k in SUBJ}
    RV = {k: review.data(SUBJ[k]['rv']) for k in SUBJ}
    total = {k: 0 for k in SUBJ}

    def base(k): return '' if k == here else f'../{SUBJ[k]["site"]}/'

    def ext(k): return '' if k == here else ' <span class="pl-ext">באתר ה{}</span>'.format('אלגברה' if k == 'A' else 'חדו״א')

    def rv_count(k, o):
        m = RV[k]
        if o.get('mock') or o.get('keep'): return None
        n = 0
        for q in m.Q:
            if o.get('exam') and not set(o['exam']) & set([q['exam']] + q.get('also', [])): continue
            if o.get('topic') and not set(o['topic']) & set(q['topics']): continue
            if o.get('level') and q['level'] != o['level']: continue
            if o.get('kind') and o['kind'] != 'all' and o['kind'] != ('mc' if q.get('mc') else 'open'): continue
            if o.get('only', True) and review.unit(m, q) > m.STAGE: continue
            n += 1
        return n

    def task(k, day, i, t):
        tid = f'{day.isoformat()}-{k}{i}'
        total[k] += 1
        b = base(k)
        if t['t'] == 'learn':
            u = U[k][t['u']]; secs = u['secs']
            a, z = (t['a'] or 1), (t['b'] or len(secs))
            part = secs[a - 1:z]
            whole = a == 1 and z == len(secs)
            title = f'📖 יחידה {t["u"]}: {u["short"]}'
            sub = 'כל היחידה' if whole else (f'סעיפים {a}–{z}' if z > a else f'סעיף {a}')
            href = f'{b}#ex{t["u"]}' if a == 1 else f'{b}#{part[0][0]}'
            body = (f'<a class="pl-go" href="{href}">{esc(title)}<span class="pl-sub"> · {sub}</span></a>{ext(k)}'
                    f'<details class="pl-secs"><summary>{len(part)} סעיפים - מה לומדים</summary><ol>'
                    + ''.join(f'<li value="{a + j}"><a href="{b}#{sid}">{esc(st)}</a></li>' for j, (sid, st) in enumerate(part))
                    + '</ol></details>'
                    '<div class="pl-how">קראי את ההסבר, פתרי לבד את שאלת הדוגמה של כל סעיף, ורק אז פתחי את הפתרון.</div>')
        elif t['t'] == 'files':
            ids = FILES[k][t['u']]
            links = ' · '.join(f'<a href="{b}files/{f}.pdf" target="_blank" rel="noopener">{FILE_NAME[f]}</a> '
                               f'(<a href="{b}files/{f}-solution.pdf" target="_blank" rel="noopener">פתרון</a>)' for f in ids)
            body = (f'<span class="pl-t">✏️ לפתור לבד את התרגילים של יחידה {t["u"]}</span>{ext(k)}'
                    f'<div class="pl-files">{links}</div>'
                    '<div class="pl-how">קודם בלי לפתוח את הפתרון. אחר כך בודקים, ומסמנים את מה שצריך לחזור עליו.</div>')
        elif t['t'] == 'exam':
            o = dict(t['o'])
            n = rv_count(k, o)
            cnt = f'<span class="pl-sub"> · {n} שאלות</span>' if n else ''
            data = esc(json.dumps(o, ensure_ascii=False))
            href = (f'{b}?rv={quote(json.dumps(o, ensure_ascii=False))}#review' if b else '#review')
            body = (f'<a class="pl-go pl-rv" href="{href}" data-rv="{data}">{esc(t["text"])}{cnt}</a>{ext(k)}'
                    + (f'<div class="pl-how">{esc(t["note"])}</div>' if t['note'] else ''))
        elif t['t'] == 'keys':
            us = t['units']
            links = ' · '.join(f'<a href="{b}#ex{n}">{n}</a>' for n in us)
            body = (f'<span class="pl-t">🔁 חזרה מהירה: הסיכום ונקודות המפתח בסוף כל יחידה</span>{ext(k)}'
                    f'<div class="pl-files">יחידות {links}</div>'
                    '<div class="pl-how">בלי לפתור מחדש - רק לוודא שאת זוכרת איך מזהים כל סוג שאלה ומה הצעד הראשון.</div>')
        elif t['t'] == 'sheet':
            body = (f'<a class="pl-go" href="{b}files/formulas.pdf" target="_blank" rel="noopener">📄 מעבר על דף הנוסחאות</a>{ext(k)}'
                    '<div class="pl-how">זה הדף שיהיה במבחן. לכל נוסחה: איפה השתמשנו בה ובאיזה סוג שאלה.</div>')
        else:  # catchup
            body = ('<span class="pl-t">🧩 יום השלמות</span>'
                    '<div class="pl-how">משימות מהשבוע שעוד לא סומנו - עכשיו. הכפתור "רק מה שעוד לא עשיתי" למעלה מראה אותן.</div>')
        return f'<li class="pl-task" data-id="{tid}"><label class="pl-cb"><input type="checkbox" aria-label="בוצע"></label><div class="pl-body">{body}</div></li>'

    order = ['C', 'A']
    h = ['\n    <!-- plan:start --><section class="plan-section" id="plan" aria-labelledby="planTitle">',
         '<h2 id="planTitle">🗓️ לוח למידה · 20.12–15.1</h2>',
         '<p class="pl-intro">חדו״א 1 ואלגברה לינארית במקביל: בכל יום משימה אחת או שתיים בכל קורס. '
         'שלושה שבועות על כל החומר מהקבצים - הסעיפים במדריך, התרגילים ושאלות ממבחנים לפי נושא, ובשבת יום השלמות. '
         'בשבוע האחרון מבחנים לדוגמה בשני הקורסים. מה שמסמנים כאן נשמר, ומופיע גם באתר השני.</p>',
         '<div class="pl-top">'
         + ''.join(f'<div class="pl-prog" data-s="{k}"><div class="pl-prog-h">{SUBJ[k]["icon"]} {SUBJ[k]["name"]} <b class="pl-pc">0%</b></div>'
                   f'<div class="pl-bar"><i></i></div><div class="pl-pn"></div></div>' for k in order)
         + '</div>',
         '<div class="pl-tools"><button type="button" class="pl-btn" id="plToday">📍 היום</button>'
         '<label class="pl-chip"><input type="checkbox" id="plOpen"><span>רק מה שעוד לא עשיתי</span></label></div>']
    wk = -1
    for day, c, a in PLAN:
        w = (day - PLAN[0][0]).days // 7
        if w != wk:
            if wk >= 0: h.append('</div>')
            wk = w
            h.append(f'<div class="pl-week"><h3 class="pl-wh">{WEEKS[w][0]} <span>{WEEKS[w][1]}</span></h3>')
        name = DAYS[day.weekday()]
        light = ' pl-light' if day.weekday() == 5 else ''
        cols = ''
        for k in order:
            ts = c if k == 'C' else a
            cols += (f'<div class="pl-col{" pl-here" if k == here else ""}" data-s="{k}"><div class="pl-ch">{SUBJ[k]["icon"]} {SUBJ[k]["name"]}</div>'
                     '<ul class="pl-tasks">' + ''.join(task(k, day, i, t) for i, t in enumerate(ts)) + '</ul></div>')
        h.append(f'<article class="pl-day{light}" id="plan-{day.isoformat()}" data-date="{day.isoformat()}">'
                 f'<header class="pl-dh"><span class="pl-dn">יום {name}</span> <span class="pl-dd">{day.day}.{day.month}</span>'
                 f'<span class="pl-badge"></span></header><div class="pl-cols">{cols}</div></article>')
    h.append('</div>')
    h.append(f'<p class="pl-foot">סה״כ {total["C"]} משימות בחדו״א ו-{total["A"]} באלגברה.</p>')
    h.append('</section><!-- plan:end -->\n')
    return ''.join(h)


ASSETS = r"""<!-- plan-assets:start -->
<style>
  /* ===== לוח למידה (#plan) ===== */
  body:not(.plan-mode) .plan-section{ display:none; }
  body.plan-mode .plan-host > *:not(.plan-section){ display:none !important; }
  .plan-section{ --pl:#2A6F63; --pl-soft:#E7F3F0; --pl-line:#BFDCD4; }
  .plan-section h2{ margin-top:0; }
  .pl-intro{ color:var(--ink-soft, #5B5F6B); }
  .pl-back{ display:inline-flex; align-items:center; min-height:44px; margin:0 0 18px; padding:0 16px; border-radius:100px;
    border:1.5px solid var(--line, #E4DECF); background:#fff; color:var(--indigo-2, #1F2A47); font-family:inherit; font-weight:800; font-size:.95rem; cursor:pointer; }
  .pl-top{ display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:10px; margin:16px 0 10px; }
  .pl-prog{ padding:12px 14px; border-radius:14px; background:#fff; border:1.5px solid var(--line, #E4DECF); }
  .pl-prog-h{ display:flex; align-items:center; gap:6px; font-weight:800; }
  .pl-pc{ margin-inline-start:auto; color:var(--pl); }
  .pl-bar{ height:10px; margin:8px 0 6px; border-radius:100px; background:#EEE9DE; overflow:hidden; }
  .pl-bar i{ display:block; height:100%; width:0; border-radius:inherit; background:var(--pl); transition:width .3s; }
  .pl-pn{ font-size:.85rem; color:var(--ink-soft, #5B5F6B); }
  .pl-tools{ position:sticky; top:0; z-index:5; display:flex; flex-wrap:wrap; align-items:center; gap:8px; padding:10px 0; background:var(--bg, #FAF6EE); }
  .pl-btn{ min-height:44px; padding:0 16px; border-radius:100px; border:1.5px solid var(--pl); background:var(--pl); color:#fff; font-family:inherit; font-weight:800; cursor:pointer; }
  .pl-chip{ display:inline-flex; align-items:center; gap:8px; min-height:44px; padding:0 14px; border-radius:100px; border:1.5px solid var(--pl-line); background:#fff; cursor:pointer; font-weight:700; }
  .pl-chip input{ width:18px; height:18px; accent-color:var(--pl); margin:0; }
  .pl-week{ margin:18px 0 0; }
  .pl-wh{ margin:0 0 10px; font-size:1.1rem; }
  .pl-wh span{ font-weight:600; font-size:.9rem; color:var(--ink-soft, #5B5F6B); }
  .pl-day{ margin:0 0 12px; border-radius:16px; background:#fff; border:1.5px solid var(--line, #E4DECF); overflow:hidden; scroll-margin-top:72px; }
  .pl-day.pl-light{ background:#FCFAF5; }
  .pl-dh{ display:flex; align-items:baseline; gap:8px; padding:10px 14px; border-bottom:1px solid var(--line, #E4DECF); }
  .pl-dn{ font-weight:800; }
  .pl-dd{ color:var(--ink-soft, #5B5F6B); font-variant-numeric:tabular-nums; }
  .pl-badge{ margin-inline-start:auto; font-size:.8rem; font-weight:800; padding:2px 10px; border-radius:100px; }
  .pl-badge:empty{ display:none; }
  .pl-day.is-today{ border-color:var(--pl); box-shadow:0 0 0 3px var(--pl-soft); }
  .pl-day.is-today .pl-badge{ background:var(--pl); color:#fff; }
  .pl-day.is-done .pl-badge{ background:#E3F4E8; color:#1E6B3A; }
  .pl-day.is-late .pl-badge{ background:#FFF1D6; color:#8A5A00; }
  .pl-cols{ display:grid; grid-template-columns:1fr 1fr; }
  .pl-col{ padding:10px 14px 12px; min-width:0; }
  .pl-col + .pl-col{ border-inline-start:1px solid var(--line, #E4DECF); }
  .pl-ch{ font-size:.8rem; font-weight:800; color:var(--ink-soft, #5B5F6B); margin:0 0 6px; }
  .pl-col.pl-here .pl-ch{ color:var(--pl); }
  .pl-tasks{ list-style:none; margin:0; padding:0; display:grid; gap:10px; }
  .pl-task{ display:flex; gap:10px; align-items:flex-start; }
  .pl-cb{ flex:none; display:flex; align-items:center; justify-content:center; width:32px; height:32px; margin:-4px -6px 0 0; cursor:pointer; }
  .pl-cb input{ width:20px; height:20px; accent-color:var(--pl); margin:0; cursor:pointer; }
  .pl-body{ min-width:0; flex:1; line-height:1.5; }
  .pl-go, .pl-t{ font-weight:800; color:var(--indigo-2, #1F2A47); }
  .pl-go{ text-decoration:none; border-bottom:1.5px solid var(--pl-line); }
  .pl-go:hover{ border-bottom-color:var(--pl); }
  .pl-sub{ font-weight:600; color:var(--ink-soft, #5B5F6B); }
  .pl-ext{ display:inline-block; margin-inline-start:4px; padding:0 8px; border-radius:100px; background:#EEF1F8; color:#2B3A67; font-size:.72rem; font-weight:700; vertical-align:2px; }
  .pl-how{ font-size:.85rem; color:var(--ink-soft, #5B5F6B); margin-top:2px; }
  .pl-files{ font-size:.9rem; margin-top:2px; }
  .pl-files a{ color:var(--pl); font-weight:700; }
  .pl-secs{ margin-top:4px; font-size:.85rem; }
  .pl-secs summary{ cursor:pointer; color:var(--pl); font-weight:700; min-height:28px; }
  .pl-secs ol{ margin:4px 0 0; padding-inline-start:22px; }
  .pl-secs a{ color:inherit; }
  .pl-task.done .pl-go, .pl-task.done .pl-t{ color:#8A8F99; text-decoration:line-through; border-bottom-color:transparent; }
  .plan-section.only-open .pl-task.done{ display:none; }
  .plan-section.only-open .pl-day.is-done{ display:none; }
  .plan-section.only-open .pl-day.is-future{ display:none; }
  .plan-section.only-open .pl-week:not(:has(.pl-day:not(.is-done):not(.is-future))){ display:none; }
  .pl-foot{ color:var(--ink-soft, #5B5F6B); font-size:.85rem; }
  .pl-empty{ padding:16px; border-radius:14px; background:#E3F4E8; color:#1E6B3A; font-weight:700; text-align:center; }
  .pl-empty[hidden]{ display:none; }
  @media (max-width:640px){
    .pl-cols{ grid-template-columns:1fr; }
    .pl-col + .pl-col{ border-inline-start:0; border-top:1px solid var(--line, #E4DECF); }
  }
  .sidebar .plan-open-btn{ display:flex; align-items:center; justify-content:center; width:100%; min-height:46px; margin:0 0 10px !important; border-radius:12px; box-sizing:border-box;
    padding:8px 12px; border:1.5px solid rgba(255,255,255,.3); background:rgba(255,255,255,.1); color:#fff; font-weight:800; font-size:.95rem; text-decoration:none; }
  .sidebar .plan-open-btn:hover{ background:rgba(255,255,255,.18); }
  .pl-hero-link{ display:inline-flex; align-items:center; gap:8px; min-height:44px; margin:6px 0 0; padding:0 16px; border-radius:100px;
    background:#2A6F63; color:#fff !important; font-weight:800; text-decoration:none; }
</style>
<script>
(function(){
  try {
  var sec = document.getElementById('plan'); if(!sec) return;
  var host = sec.parentElement; host.classList.add('plan-host');
  var KEY = 'studyPlan_v1', OPEN = 'studyPlan_v1:open';
  var done = {};
  try { done = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch(e){}
  function save(){ try { localStorage.setItem(KEY, JSON.stringify(done)); } catch(e){} }
  var pad = function(n){ return (n < 10 ? '0' : '') + n; };
  var d0 = new Date(), today = d0.getFullYear() + '-' + pad(d0.getMonth() + 1) + '-' + pad(d0.getDate());
  var days = [].slice.call(sec.querySelectorAll('.pl-day'));
  var tasks = [].slice.call(sec.querySelectorAll('.pl-task'));

  // ---------- עמוד נפרד ----------
  var back = document.createElement('button'); back.type = 'button'; back.className = 'pl-back'; back.textContent = '→ חזרה למדריך';
  sec.insertBefore(back, sec.firstChild);
  var anchor = document.querySelector('.sidebar .review-open-btn') || document.querySelector('.sidebar .exam-open-btn') || document.querySelector('.sidebar .ai-open-btn');
  if(anchor){ var b = document.createElement('a'); b.className = 'plan-open-btn'; b.href = '#plan'; b.textContent = '🗓️ לוח למידה';
    anchor.parentNode.insertBefore(b, anchor); }
  var hero = document.querySelector('.hero');
  if(hero){ var hl = document.createElement('a'); hl.className = 'pl-hero-link'; hl.href = '#plan'; hl.textContent = '🗓️ לוח למידה · 20.12–15.1';
    var hp = hero.querySelector('p'); (hp || hero).insertAdjacentElement(hp ? 'afterend' : 'beforeend', hl); }
  var mode = null, lastY = 0, cameIn = false, first = true;
  function target(){ var h = location.hash.slice(1); return h ? document.getElementById(decodeURIComponent(h)) : null; }
  function isOn(){ var t = target(); return !!t && (t === sec || sec.contains(t)); }
  function update(){
    var on = isOn(); if(on === mode) return;
    if(on){ if(mode === false){ lastY = window.scrollY; cameIn = true; }
      document.body.classList.add('plan-mode');
      var mt = document.getElementById('menuToggle'); if(mt) mt.checked = false;
      var t = target();
      setTimeout(function(){ if(t && t !== sec) t.scrollIntoView();
        else if(today >= days[0].dataset.date && today <= days[days.length - 1].dataset.date) goToday(); else window.scrollTo(0, 0); }, first ? 500 : 0);
      first = false;
    } else {
      document.body.classList.remove('plan-mode');
      var t2 = target();
      if(mode === true) setTimeout(function(){ if(t2 && t2.scrollIntoView) t2.scrollIntoView(); else window.scrollTo(0, lastY); }, 0);
    }
    mode = on;
  }
  back.addEventListener('click', function(){
    var was = cameIn;
    try { history.replaceState(null, '', location.pathname + location.search); } catch(e){}
    update(); if(!was) window.scrollTo(0, 0);
  });
  window.addEventListener('hashchange', function(){ first = false; update(); });
  window.addEventListener('popstate', update);
  document.addEventListener('click', function(e){ var a = e.target.closest && e.target.closest('a[href="#plan"]'); if(a){ first = false; setTimeout(update, 0); } });

  // ---------- סימון משימות ----------
  function paint(){
    var tot = {C: 0, A: 0}, ok = {C: 0, A: 0};
    tasks.forEach(function(li){
      var id = li.dataset.id, s = id.slice(11, 12), on = !!done[id];
      li.classList.toggle('done', on); li.querySelector('input').checked = on;
      tot[s]++; if(on) ok[s]++;
    });
    var late = 0;
    days.forEach(function(d){
      var all = [].slice.call(d.querySelectorAll('.pl-task')), n = all.filter(function(li){ return done[li.dataset.id]; }).length;
      var isDone = n === all.length, past = d.dataset.date < today, now = d.dataset.date === today;
      d.classList.toggle('is-done', isDone); d.classList.toggle('is-today', now);
      d.classList.toggle('is-future', d.dataset.date > today);
      d.classList.toggle('is-late', past && !isDone);
      if(past && !isDone) late += all.length - n;
      d.querySelector('.pl-badge').textContent = isDone ? '✓ הושלם' : now ? 'היום' : past ? (all.length - n) + ' לא סומנו' : '';
    });
    sec.querySelectorAll('.pl-prog').forEach(function(p){
      var s = p.dataset.s, pc = tot[s] ? Math.round(100 * ok[s] / tot[s]) : 0;
      p.querySelector('.pl-pc').textContent = pc + '%';
      p.querySelector('.pl-bar i').style.width = pc + '%';
      p.querySelector('.pl-pn').textContent = ok[s] + ' מתוך ' + tot[s] + ' משימות';
    });
    var only = sec.classList.contains('only-open');
    var vis = days.some(function(d){ return !d.classList.contains('is-done') && !d.classList.contains('is-future'); });
    empty.hidden = !(only && !vis);
    empty.textContent = today < days[0].dataset.date ? 'הלוח מתחיל ב-20.12. אין עדיין משימות פתוחות.' : 'אין משימות פתוחות עד היום. כל הכבוד! 🎉';
  }
  var empty = document.createElement('p'); empty.className = 'pl-empty'; empty.hidden = true;
  sec.querySelector('.pl-tools').insertAdjacentElement('afterend', empty);
  tasks.forEach(function(li){
    li.querySelector('input').addEventListener('change', function(){
      if(this.checked) done[li.dataset.id] = 1; else delete done[li.dataset.id];
      save(); paint();
    });
  });
  var openBox = document.getElementById('plOpen');
  try { openBox.checked = localStorage.getItem(OPEN) === '1'; } catch(e){}
  function setOpen(){ sec.classList.toggle('only-open', openBox.checked); try { localStorage.setItem(OPEN, openBox.checked ? '1' : '0'); } catch(e){} paint(); }
  openBox.addEventListener('change', setOpen);
  window.addEventListener('storage', function(e){ if(e.key === KEY){ try { done = JSON.parse(e.newValue || '{}') || {}; } catch(x){} paint(); } });

  function goToday(){
    var d = days.filter(function(x){ return x.dataset.date === today; })[0]
      || days.filter(function(x){ return x.dataset.date > today; })[0] || days[days.length - 1];
    if(today > days[days.length - 1].dataset.date) d = days[days.length - 1];
    if(d && !d.offsetParent){ openBox.checked = false; setOpen(); }
    if(d) d.scrollIntoView({block: 'start'});
  }
  document.getElementById('plToday').addEventListener('click', goToday);

  // ---------- קישורים לשאלות ממבחנים ----------
  function rvApply(o){
    var rv = document.getElementById('review'); if(!rv || o.keep) return;
    var fire = function(el){ if(el) el.dispatchEvent(new Event('change', {bubbles: true})); };
    rv.querySelectorAll('input[data-f="exam"]').forEach(function(c){ c.checked = !o.exam || o.exam.indexOf(c.value) >= 0; });
    rv.querySelectorAll('input[data-f="topic"]').forEach(function(c){ c.checked = !o.topic || o.topic.indexOf(c.value) >= 0; });
    var only = document.getElementById('rvOnly'), stg = document.getElementById('rvStage');
    if(stg && stg.dataset && stageDef !== null){ stg.value = String(stageDef); fire(stg); }
    if(only){ only.checked = o.only !== false; fire(only); }
    var lv = rv.querySelector('[data-level="' + (o.level || 0) + '"]'); if(lv) lv.click();
    var kd = rv.querySelector('[data-kind="' + (o.kind || 'all') + '"]'); if(kd) kd.click();
    fire(rv.querySelector('input[data-f="topic"]'));
    if(o.mock){ var mk = document.getElementById('rvMock'); if(mk) mk.click(); }
  }
  var sb = document.querySelector('#review .rv-stage'), stageDef = sb ? +sb.dataset.default : null;
  sec.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a.pl-rv'); if(!a || !a.hasAttribute('data-rv')) return;
    if(a.getAttribute('href') !== '#review') return;   // באתר השני: הקישור עצמו מעביר את ההגדרות
    try { rvApply(JSON.parse(a.getAttribute('data-rv'))); } catch(x){}
  });
  var m = /[?&]rv=([^&#]*)/.exec(location.search);
  if(m){
    try { rvApply(JSON.parse(decodeURIComponent(m[1]))); } catch(x){}
    try { history.replaceState(null, '', location.pathname + location.hash); } catch(x){}
  }

  setOpen();
  update();
  } catch(err){ if(window.console) console.error('plan', err); }
})();
</script>
<!-- plan-assets:end -->
"""


def apply(site, page):
    page = re.sub(r'\n?\s*<!-- plan:start -->.*?<!-- plan:end -->\n?', '\n', page, flags=re.S)
    a = page.find('<!-- plan-assets:start -->')
    if a != -1:
        page = page[:a] + page[page.index('<!-- plan-assets:end -->') + len('<!-- plan-assets:end -->\n'):]
    i = page.index('<!-- review:start -->')
    page = page[:i] + build(site).lstrip('\n') + '\n    ' + page[i:]
    i = page.rindex('</body>')
    return page[:i] + ASSETS + page[i:]


def main():
    for site in SITES:
        p = os.path.join(ROOT, site, 'index.html')
        page = apply(site, open(p, encoding='utf-8').read())
        open(p, 'w', encoding='utf-8').write(page)
        print(f'{site}: study plan {len(PLAN)} days')


if __name__ == '__main__':
    main()
