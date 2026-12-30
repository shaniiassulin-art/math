#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
samples.py - "🎯 שאלה לדוגמה" בסוף כל סעיף בכל האתרים, עם פתרון שנפתח בלחיצה (שלבים בירוק),
ומקרא אחיד לכל האתרים.

התוכן נמצא ב-tools/samples/<site>.py. הכלי:
  * מכניס את השאלה לדוגמה בסוף כל סעיף (בין סמנים, אפשר להריץ שוב ושוב);
  * באתר החומר התיאורטי: מוחק את השאלות הישנות (box-q) ואת הדוגמאות הפתורות שהפכו לשאלה לדוגמה,
    ושאר הדוגמאות הקצרות מוצגות כ"למשל" בתוך ההסבר;
  * באתר האלגברה: מוחק את "דוגמה מהתרגיל" (היא עכשיו השאלה לדוגמה);
  * עוטף רשימות "שלב אחר שלב" שלא בתיבה בתיבת "שלבי הפתרון" הירוקה;
  * מחליף את המקרא באותו מקרא בכל האתרים.
שימוש: python3 tools/samples.py      (דורש latex2mathml)
"""
import html, importlib.util, os, re, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import reminders as R

_cs = importlib.util.spec_from_file_location('concepts', os.path.join(HERE, 'samples', 'concepts.py'))
_cm = importlib.util.module_from_spec(_cs); _cs.loader.exec_module(_cm)
CONCEPTS = _cm.C
_dspec = importlib.util.spec_from_file_location('diagrams_mod', os.path.join(HERE, 'samples', 'diagrams.py'))
DIA = importlib.util.module_from_spec(_dspec); _dspec.loader.exec_module(DIA)

SITES = {'algebra-solutions': 'algebra_solutions', 'algebra-theory': 'algebra_theory', 'calculus-1': 'calculus_1'}


def mathify(s):
    s = re.sub(r'\$\$(.+?)\$\$', lambda g: '\x00' + R.mwrap(g.group(1), True) + '\x01', s)
    return re.sub(r'\$(.+?)\$', lambda g: R.mwrap(g.group(1)), s)


REL_SPLIT = ('=', '\\Rightarrow', '\\iff', '\\Leftrightarrow')


def split_chain(latex):
    """a long chain 'A = B = C' (top level only) -> ['A', '= B', '= C']"""
    if 'begin' in latex:
        return [latex]
    parts, depth, i, start = [], 0, 0, 0
    while i < len(latex):
        ch = latex[i]
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
        elif depth == 0:
            for rel in REL_SPLIT:
                if latex.startswith(rel, i) and not (rel.startswith('\\') and latex[i + len(rel):i + len(rel) + 1].isalpha()):
                    if latex[start:i].strip():
                        parts.append(latex[start:i])
                    start = i
                    i += len(rel) - 1
                    break
        i += 1
    parts.append(latex[start:])
    return [x.strip() for x in parts if x.strip()]


def chain_flow(latex):
    """a long display formula that would scroll: one step per line, linked with arrows"""
    if R._visible(latex) <= 26:
        return None
    parts = split_chain(latex)
    if len(parts) < 2:
        return None
    # glue short pieces to the previous one, so each line is still meaningful
    lines = []
    for x in parts:
        if lines and R._visible(lines[-1]) + R._visible(x) <= 22:
            lines[-1] += ' ' + x
        else:
            lines.append(x)
    if len(lines) < 2:
        return None
    steps = ''.join('<div class="fl-step"><div class="fl-f">' + R.mwrap(x, True) + '</div></div>' for x in lines)
    return '<div class="flow">' + steps.replace('</div></div><div class="fl-step">', '</div></div><div class="fl-arr">↓</div><div class="fl-step">') + '</div><!--/flow-->'


def line(s):
    s = s.strip()
    sp = special_line(s)
    if sp is not None:
        return sp
    if s.startswith('$$') and s.endswith('$$') and s.count('$$') == 2 and '\\qquad' not in s:
        fl = chain_flow(s[2:-2])
        if fl:
            return fl
    if s.startswith('$$') and s.endswith('$$') and s.count('$$') == 2:
        # separate formulas written side by side (\qquad) go on separate lines; a single formula is never broken
        return ''.join('<div class="formula sol-formula">' + R.mwrap(f, True) + '</div>'
                       for f in s[2:-2].split('\\qquad') if f.strip())
    out = mathify(s)
    out = out.replace('\x00', '<span class="sol-disp">').replace('\x01', '</span>')
    return '<div class="sol-line">' + out + '</div>'


def tip_line(x):
    """a text line in an explanation: a long formula inside the sentence gets its own line (never broken)"""
    x = x.strip()
    if x.startswith('$$'):
        return line(x).replace('formula sol-formula', 'formula tip-f')
    parts = re.split(r'(\$[^$]+\$)', x)
    out, buf = [], ''
    for p in parts:
        if p.startswith('$') and R._visible(p[1:-1]) > 16:
            if buf.strip(' :,.-'):
                out.append('<div class="tip-t">' + mathify(buf) + '</div>')
            buf = ''
            out.append('<div class="formula tip-f">' + R.m(p[1:-1], True) + '</div>')
        else:
            buf += p
    if buf.strip(' :,.-') or not out:
        out.append('<div class="tip-t">' + mathify(buf) + '</div>')
    return ''.join(out)


def _has_heb(t):
    return bool(re.search(r'[\u0590-\u05FF]', re.sub(r'\$[^$]*\$', '', t)))


def _split(x):
    x = x[1:].strip()
    if x.startswith('| '):
        return '', x[2:]
    a, sep, b = x.partition(' | ')
    return (a, b) if sep else (a, '')


def _big(h, src=''):
    """formulas in rows and calculation steps: full display size (fractions not squeezed) - when it fits on a phone"""
    vis = sum(R._visible(m) for m in re.findall(r'\$([^$]+)\$', src))
    if src and vis > 20:
        return h
    return h.replace('<math dir="ltr" ', '<math dir="ltr" displaystyle="true" ')


def _kv(x):
    k, v = _split(x)
    if k.strip() and not _has_heb(k) and _has_heb(v):     # Hebrew always on the right, the formula on the left
        k, v = v, k
    cls = 'kv-v heb' if _has_heb(v) else 'kv-v'
    vis = sum(R._visible(m) for m in re.findall(r'\$([^$]+)\$', v)) + len(re.sub(r'\$[^$]*\$', '', v))
    kvis = len(re.sub(r'\$[^$]*\$', 'xx', k))
    if not k.strip():
        return f'<div class="{cls} wide solo">{_big(mathify(v.strip()), v)}</div>'
    if vis + kvis > 16:          # long: the label above, the formula on its own line below
        return f'<div class="kv-k wide">{mathify(k.strip())}</div><div class="{cls} wide">{_big(mathify(v.strip()), v)}</div>'
    return f'<div class="kv-k">{mathify(k.strip())}</div><div class="{cls}">{_big(mathify(v.strip()), v)}</div>'


def _fl(x):
    f, n = _split(x)
    cls = 'fl-f heb' if _has_heb(f) else 'fl-f'
    return (f'<div class="fl-step"><div class="{cls}">' + _big(mathify(f.strip()), f) + '</div>'
            + (f'<div class="fl-n">{mathify(n.strip())}</div>' if n.strip() else '') + '</div>')


def special_line(x):
    """one line of the visual formats, or None:
    '= label | $formula$'  - a row: a short Hebrew label and a formula next to it
    '↓ $formula$ | note'   - a step in a calculation, with an arrow to the next step
    'svg:name'             - a drawing with axes
    '@ text'               - a small tag (e.g. 'דוגמה')"""
    x = x.strip()
    if x.startswith('svg:'):
        return DIA.diagram(x[4:].strip())
    if x.startswith('sg:'): return SG.html(x[3:].strip())
    if x.startswith('cap:'):
        return f'<div class="dia-src">{mathify(x[4:])}</div>'
    if x.startswith('img:'):                  # גרף מקובץ הפתרון הרשמי: שם קובץ¦כותרת¦הערה
        f, cap, note = x[4:].split('¦', 2)
        with open(os.path.join(ROOT, SITE[0], 'files', 'graphs', f + '.png'), 'rb') as fh:
            w, h = struct.unpack('>II', fh.read(24)[16:24])
        return (f'<div class="dia dia-img"><img src="files/graphs/{f}.png" width="{w}" height="{h}" loading="lazy" alt="{note if "$" not in note else "גרף הפונקציה"}">'
                + (f'<div class="dia-cap">{mathify(cap)}</div>' if cap else '') + '</div><!--/dia-->'
                + f'<div class="dia-src">{mathify(note)}</div>')
    if x.startswith('• '):
        return f'<div class="sol-bul">{mathify(x[2:].strip())}</div>'
    if x.startswith('§§'):
        return f'<!--dt:{x[2:]}-->'
    if x.startswith('§'):
        return f'<div class="sol-sub">{mathify(x[1:].strip())}</div>'
    if x.startswith('@'):
        return f'<div class="ex-tag-row"><span class="ex-tag">{mathify(x[1:].strip())}</span></div>'
    if x.startswith('= '):
        return '<div class="kv">' + _kv(x) + '</div><!--/kv-->'
    if x.startswith('↓ '):
        return '<div class="flow">' + _fl(x) + '</div><!--/flow-->'
    return None


def render_lines(lines):
    """explanation lines: consecutive rows make one table, consecutive steps make one flow with arrows"""
    out, i = [], 0
    while i < len(lines):
        x = lines[i].strip()
        if x.startswith('= ') or x.startswith('↓ '):
            mark = x[:2]
            grp = []
            while i < len(lines) and lines[i].strip().startswith(mark):
                grp.append(lines[i].strip()); i += 1
            if mark == '= ':
                out.append('<div class="kv">' + ''.join(_kv(g) for g in grp) + '</div><!--/kv-->')
            else:
                out.append('<div class="flow">' + '<div class="fl-arr">↓</div>'.join(_fl(g) for g in grp) + '</div><!--/flow-->')
            continue
        sp = special_line(x)
        if sp is not None:
            out.append(sp)
        elif x.startswith('§'):
            out.append(f'<div class="tip-h">{mathify(x[1:])}</div>')
        else:
            out.append(tip_line(x))
        i += 1
    return ''.join(out)


def tip_html(pid, label, lines):
    body = render_lines(lines)
    if isinstance(label, tuple):          # (title, [concept names])
        title, names = label
        inner = (f'<span class="tb-title">{mathify(title)}</span><span class="tb-list">'
                 + ''.join(f'<span class="tb-item">{mathify(n)}</span>' for n in names) + '</span>')
    else:
        inner = mathify(label)
    btn = f'<button type="button" class="tip-btn" aria-expanded="false" aria-controls="{pid}">{inner}</button>'
    panel = f'<div class="tip-panel" id="{pid}" hidden>{body}</div>'
    return btn, panel


def tips_block(items):
    if not items:
        return ''
    btns, panels = zip(*items)
    return '<div class="tip-row">' + ''.join(btns) + '</div>' + ''.join(panels)


_os = importlib.util.spec_from_file_location('official_graphs', os.path.join(HERE, 'samples', 'official_graphs.py'))
OG = importlib.util.module_from_spec(_os); _os.loader.exec_module(OG)     # הגרפים מקובצי הפתרון הרשמיים
import sol_graphs as SG   # noqa: E402  הגרף בסוף הפתרון
import qgloss, qindex   # noqa: E402  📖 מה הכוונה: הסבר קצר לכל סימון ומושג שמופיע בשאלה
import sample_src   # noqa: E402  איזה תרגיל, שאלה וסעיף + קישור לקובץ
FULL = {'calculus-1': 'full_c', 'algebra-solutions': 'full_a'}
SITE = ['']          # האתר שנבנה עכשיו


def norm_src(src):
    """one uniform, short source line: '<file> · <where>'"""
    t = re.sub(r'^הנתונים של ', '', src.strip())
    t = re.sub(r'\$[^$]*\$', '', t)
    sl = re.search(r'\((שקפים? [\d\-,\s]+)\)', t)          # slides: '<file> · פרק N · שקפים a-b'
    if sl:
        t = t[:sl.start()].strip()
    m = re.match(r'(.+?)(?:, | - )(.*)$', t)
    head, rest = (m.group(1), m.group(2)) if m else (t, '')
    rest = rest.strip()
    mm = re.match(r'(פרק \d+)', rest)
    if mm:
        rest = mm.group(1)
    elif rest.startswith('תזכורת'):
        rest = 'תזכורת טריגונומטריה'
    elif rest.startswith('התרגיל בסוף'):
        rest = 'סוף המצגת'
    rest = re.sub(r'(שאלה \d+)\s*\(([א-ת]),\s*([א-ת])\)', lambda m: f'{m[1]}{m[2]}-{m[3]}' if 'אבגדהוזחטי'.find(m[3]) - 'אבגדהוזחטי'.find(m[2]) == 1 else m[0], rest)
    if sl:
        ch = re.search(r'פרק \d+', t)
        rest = (ch.group(0) + ' · ' if ch else '') + sl.group(1).strip()
    return head.strip() + (' · ' + rest if rest else '')


def order(d):
    """סדר השאלות בעמוד: סעיפים של אותה שאלה מאותו קובץ צמודים זה לזה ולפי הסדר א, ב, ג (ה-id נשאר לפי המקום ברשימה, כדי שהסימונים השמורים לא ישתנו)"""
    first, key = {}, []
    for k, q in enumerate(d):
        m = re.match(r'(.*?שאלה \d+)\s*(?:\(|·)?\s*(?:סעיפי?ם?\s*)?([א-ת])(?![א-ת])', q['src'])
        g = m[1] if m else k
        key.append((first.setdefault(g, k), 'אבגדהוזחטי'.find(m[2]) if m else 0, k))
    return [k for _, _, k in sorted(key)]


def render(sid, d, tips=()):
    """one sample question, or a list of them (all the questions on the topic from the course files)"""
    if isinstance(d, list):
        n = len(d)
        return ''.join(render_one(sid if k == 0 else f'{sid}-q{k + 1}', d[k], tips if k == 0 else (), (pos, n))
                       for pos, k in enumerate(order(d), 1))
    return render_one(sid, d, tips)


def rows(q):
    """כל סעיף בנוסח השאלה מתחיל בשורה חדשה: א. ב. ג. / 1. 2. 3. / שאלה 3: שאלה 4:"""
    ps, n = re.split(r'(\$\$.+?\$\$|\$[^$]*\$)', q), {'l': 0, 'd': 0}
    AB = 'אבגדהוזחטי'
    letters = re.findall(r'(?:^|\s)([א-י])\.(?=\s|$)', ' '.join(x for x in ps if not x.startswith('$')))
    digits = re.findall(r'(?:^|\s)(\d)\.(?=\s|$)', ' '.join(x for x in ps if not x.startswith('$')))
    ok_l, ok_d = len(letters) > 1 and [AB.index(x) for x in letters] == sorted(AB.index(x) for x in letters), digits[:2] == ['1', '2']
    if '§§OPTS§§' in q: return q
    def br(m):
        t = m[2]
        if t.startswith('שאלה') or (t[0] in AB and ok_l) or (t[0].isdigit() and ok_d): return '<br>' + t
        return m[0]
    out = ''.join(x if x.startswith('$') else re.sub(r'(^|\s)(שאלה \d+:|[א-י]\.|\d\.)(?=\s|$)', br, x) for x in ps)
    return re.sub(r'^\s*<br>', '', out)


def render_one(sid, d, tips=(), num=None):
    where = {}
    for k, (si, li, label, lines) in enumerate(tips):
        where.setdefault((si, li), []).append(tip_html(f'{sid}-tip{k + 1}', label, lines))
    used = set()
    steps = ''
    allsteps = [(t, list(ls)) for t, ls in d['steps']]
    for si, dname in OG.dia(SITE[0], sid, d.get('dia', [])):          # drawings with axes, added at the end of a step
        allsteps[si][1].append(dname)
    if SITE[0] == 'calculus-1' and sid in SG.S: allsteps[-1][1].append('sg:' + sid)      # הגרף של הפונקציה, בסוף הפתרון
    for n, (title, lines) in enumerate(allsteps, 1):
        title = re.sub(r'^שלב \d+( במצגת)?\s*[:\-]\s*', '', title)   # the step number is already on the green chip
        body = f'<div class="sol-title">{mathify(title)}</div>' + tips_block(where.get((n - 1, -1)))
        used.add((n - 1, -1))
        for j, x in enumerate(lines):
            body += line(x) + tips_block(where.get((n - 1, j)))
            used.add((n - 1, j))
        steps += f'<div class="sol-step"><div class="sol-n">שלב {n}</div><div class="sol-body">{body}</div></div>'
    lost = set(where) - used
    if lost:
        raise ValueError(f'{sid}: tips point to missing lines {sorted(lost)}')
    steps = steps.replace('</div><!--/flow--><div class="flow">', '<div class="fl-arr">↓</div>')   # consecutive calculation steps: one chain with arrows
    return (f'\n      <!-- sample:start --><div class="box box-q sample" id="{sid}-sample">'
            f'<div class="box-title">{sample_src.html(SITE[0], sid, norm_src(d["src"]), num, qindex.siblings(SITE[0], sid, d["src"], IX.get(SITE[0], {})))}</div>'
            f'{qgloss.html(SITE[0], d.get("gq", d["q"]), mathify)}<p class="sample-q">{mathify(rows(d["q"]))}</p>'
            f'<button type="button" class="sample-btn" aria-expanded="false" aria-controls="{sid}-sol">'
            f'<span class="sb-show">הצגת הפתרון</span><span class="sb-hide">הסתרת הפתרון</span></button>'
            f'<span class="sample-hint">כדאי לנסות לבד קודם</span>'
            f'<div class="sample-sol" id="{sid}-sol" hidden>{steps}'
            f'<div class="sol-ans{" ans-f" if re.fullmatch(r"[$][^$]+[$][.]?", d["ans"].strip()) else ""}"><span class="sol-ans-lbl">✅ התשובה</span> {mathify(d["ans"])}</div></div>'
            f'</div><!-- sample:end -->')


# ------------------------------------------------------------------ html helpers
def div_end(page, start):
    """index just after the </div> that closes the <div ...> starting at `start`"""
    depth, i = 0, start
    tag = re.compile(r'<(/?)div\b[^>]*>')
    for mm in tag.finditer(page, start):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            return mm.end()
    raise ValueError('unbalanced div at %d' % start)


def remove_divs(seg, opener, which=None):
    """remove <div class=...> blocks that start with `opener`; `which` = ordinals to remove (None = all)"""
    out, pos, k = [], 0, 0
    while True:
        a = seg.find(opener, pos)
        if a == -1:
            break
        b = div_end(seg, a)
        if which is None or k in which:
            a2 = a
            while a2 > 0 and seg[a2 - 1] in ' \t':
                a2 -= 1
            if a2 > 0 and seg[a2 - 1] == '\n':
                a2 -= 1
            out.append(seg[pos:a2])
        else:
            out.append(seg[pos:b])
        pos, k = b, k + 1
    out.append(seg[pos:])
    return ''.join(out)


def section_end(page, stop):
    """move back over whitespace and html comments so the sample goes right after the last content"""
    i = stop
    while True:
        j = i
        while j > 0 and page[j - 1].isspace():
            j -= 1
        if page[max(0, j - 3):j] == '-->':
            c = page.rfind('<!--', 0, j)
            if 'sample:end' in page[c:j] or 'rem:end' in page[c:j]:
                return j
            i = c
            continue
        return j


# ------------------------------------------------------------------ per-site cleanup
THEORY_DROP_EX = {'ex1-s1': [0], 'ex1-s2': [0, 1, 2], 'ex1-s6': [1], 'ex1-s7': [0], 'ex1-s8': [0],
                  'ex1-s9': [1], 'ex1-s11': [0], 'ex2-s1': [0], 'ex2-s3': [0], 'ex2-s4': [0],
                  'ex2-s5': [0], 'ex2-s7': [1]}


def per_section(page, fn):
    secs = R.sections(page)
    out, last = [], 0
    for hid, a, b, stop in secs:
        out.append(page[last:b])
        out.append(fn(hid, page[b:stop]))
        last = stop
    out.append(page[last:])
    return ''.join(out)


def eg(seg):
    """remaining short worked examples -> 'למשל' inside the explanation"""
    def conv(mm):
        t = mm.group(1).strip()
        t = re.sub(r'^דוגמאות\s*', '', t)
        return '<div class="eg"><div class="eg-title">למשל' + (': ' + t if t else '') + '</div>'
    return re.sub(r'<div class="box box-ex">\s*<div class="box-title">(.*?)</div>', conv, seg, flags=re.S)


def clean_theory(page):
    def fn(hid, seg):
        seg = remove_divs(seg, '<div class="box box-q">')
        if hid in THEORY_DROP_EX:
            seg = remove_divs(seg, '<div class="box box-ex">', set(THEORY_DROP_EX[hid]))
        return eg(seg)
    return per_section(page, fn)


def clean_algebra(page):
    def fn(hid, seg):
        mm = re.search(r'\n?[ \t]*<h4 class="sub"[^>]*>\s*דוגמה[^<]*</h4>', seg)
        if not mm:
            return seg
        a, b = mm.start(), mm.end()
        while True:
            p = re.match(r'\s*<p>.*?</p>', seg[b:], re.S)
            if not p:
                break
            b += p.end()
        return seg[:a] + seg[b:]
    return per_section(page, fn)


def clean_calculus(page):
    # תיקון באג תצוגה: בדוגמה של סעיף 11 הופיע 3 בחזקת x במקום 3x
    return page.replace('<msup><mn>3</mn><mi>x</mi></msup><mo>&#x0002B;</mo><mn>1</mn>',
                        '<mn>3</mn><mi>x</mi><mo>&#x0002B;</mo><mn>1</mn>')


def wrap_steps(page):
    def conv(mm):
        before = page[max(0, mm.start() - 120):mm.start()]
        if 'callout-steps' in before:
            return mm.group(0)
        return '<div class="callout callout-steps"><div class="callout-title"></div>' + mm.group(0) + '</div>'
    return re.sub(r'<ol class="steps">.*?</ol>', conv, page, flags=re.S)


# ------------------------------------------------------------------ legend (identical everywhere)
LEGEND = '''<details class="legend">
        <summary class="legend-title">מקרא: מה כל סוג תיבה מראה</summary>
        <div class="legend-grid">
          <div class="callout callout-id"><div class="callout-title"></div><p>איך יודעים שזה סוג השאלה הזה</p></div>
          <div class="box box-def"><div class="box-title"></div><p>מה המושג אומר בדיוק</p></div>
          <div class="box box-thm"><div class="box-title"></div><p>הנוסחה או הכלל שצריך לזכור</p></div>
          <div class="callout callout-sym"><div class="callout-title"></div><p>מה כל סימן ואות אומרים</p></div>
          <div class="callout callout-steps"><div class="callout-title"></div><p>מה עושים, שלב אחרי שלב</p></div>
          <div class="box box-q sample"><div class="box-title"></div><p>שאלה מהחומר. לחיצה על "הצגת הפתרון" פותחת פתרון מלא, שלב אחרי שלב</p></div>
          <div class="callout callout-star"><div class="callout-title"></div><p>כלל או טיפ שכדאי לזכור</p></div>
          <div class="callout callout-warn"><div class="callout-title"></div><p>טעות נפוצה שכדאי להיזהר ממנה</p></div>
          <div class="callout callout-check"><div class="callout-title"></div><p>איך מוודאים שהתשובה נכונה</p></div>
          <div class="callout callout-info"><div class="callout-title"></div><p>הבהרה או הרחבה קטנה</p></div>
          <div class="callout callout-proof"><div class="callout-title"></div><p>למה הנוסחה נכונה (נפתחת בלחיצה)</p></div>
          <div class="tip-legend"><span class="tip-btn">מה צריך לדעת לשלב הזה</span><p>כפתור בכל שלב ב"שלבי הפתרון": לחיצה מסבירה מההתחלה כל מה שצריך לדעת כדי לבצע את השלב, עם דוגמאות</p></div>
        </div>
      </details>'''


def set_legend(page):
    a = page.find('<details class="legend">')
    if a == -1:
        return page
    depth = 0
    for mm in re.finditer(r'<(/?)details\b[^>]*>', page[a:]):
        depth += -1 if mm.group(1) else 1
        if depth == 0:
            return page[:a] + LEGEND + page[a + mm.end():]
    raise ValueError('unbalanced legend')


ASSETS = '''<!-- samples-assets:start -->
<style>
  /* תוויות אחידות לכל סוגי התיבות - זהות בכל האתרים */
  .callout-id{ --c:#2C4A8C; --tint:#F3F6FC; --lbl:"🔎 איך מזהים את סוג השאלה"; }
  .callout-steps{ --c:#2A6F63; --tint:#EEF7F3; --lbl:"🪜 שלבי הפתרון"; }
  .callout-sym{ --c:#4A5578; --tint:#F1F3F8; --lbl:"🔤 מקרא סימנים"; }
  .callout-star{ --c:#B7790A; --tint:#FFF7E3; --lbl:"⭐ כלל או טיפ"; }
  .callout-warn{ --c:#A23F35; --tint:#FDF0EE; --lbl:"⚠️ שימי לב"; }
  .callout-check{ --c:#1B7A99; --tint:#EAF6FA; --lbl:"✅ בדיקה"; }
  .callout-info{ --c:#6A6E78; --tint:#F6F6F4; --lbl:"📌 הערה"; }
  .callout-proof{ --c:#6A6E78; --tint:#FAFAF7; --lbl:"🔍 הוכחה"; border-style:dashed; }
  .callout-steps .steps{ margin-top:4px; }

  /* 🎯 שאלה לדוגמה - סגול */
  .box-q{ --c:#6B3FA0; --tint:#FFFFFF; --lbl:"🎯 שאלה לדוגמה"; }
  .sample{ border:2.5px solid var(--c) !important; box-shadow:0 3px 0 rgba(107,63,160,.16); background:#FBF9FE; margin-top:28px; }
  .sample > .box-title::after{ content:none !important; }
  .sample > .box-title{ flex-direction:column; align-items:flex-start; gap:2px; }
  .sample > .box-title::before{ border:none !important; padding:0 !important; }
  .sample-num{ unicode-bidi:isolate; display:inline-block; margin-inline-end:8px; font-size:.78rem; background:rgba(255,255,255,.22); border-radius:100px; padding:1px 9px; font-weight:700; }
  .sample + .sample, .sample + * + .sample{ margin-top:14px; }
  /* פירוט בתוך שלב בפתרון: הסבר, דוגמה ותרשים */
  .step-more{ margin:8px 0 4px; }
  .step-learn{ margin:10px 0 6px; font-weight:400; }
  .callout .warn-list{ list-style:none !important; margin:6px 0 0 !important; padding:0 !important; }
  .callout .warn-list > li{ display:block !important; position:relative; margin:6px 0 !important; padding:0 22px 0 0 !important; line-height:1.7; list-style:none !important; }
  .callout .warn-list > li::before{ content:""; position:absolute; right:6px; top:.72em; width:7px; height:7px; border-radius:50%; background:#B5452F; }
  .step-learn .sl-h{ display:flex; flex-wrap:wrap; align-items:baseline; gap:6px; font-weight:800; color:#2C3A5E; margin:0 0 4px; }
  .step-learn .sl-h::before{ content:"📘"; }
  .steps > li .step-learn .kv, .steps > li .step-learn .flow, .steps > li .step-learn .dia, .steps > li .step-learn .ex-tag-row{ margin-right:-38px !important; }
  .tip-from{ font-size:.86rem; margin:0 0 8px; color:#5D6F9E; }
  .tip-from a{ color:#3F51B5; font-weight:700; }
  .step-more > .tip-t{ margin:6px 0; }
  .steps > li .step-more .kv, .steps > li .step-more .flow, .steps > li .step-more .dia, .steps > li .step-more .ex-tag-row{ margin-right:-38px !important; }
  .box-thm .kv{ background:rgba(255,255,255,.7); }
  .sample-src{ display:block; max-width:100%; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .sample-src{ font-weight:600; font-size:.86rem; opacity:.95; }
  .sample-q{ font-size:1.06rem; font-weight:600; color:#2E1F4A; line-height:1.9; margin:4px 0 12px; overflow-x:auto; }
  .sample-btn{ min-height:44px; padding:0 20px; border-radius:100px; border:2px solid #6B3FA0; background:#6B3FA0; color:#fff;
    font:inherit; font-weight:700; font-size:.97rem; cursor:pointer; display:inline-flex; align-items:center; gap:8px; }
  .sample-btn::before{ content:"▾"; }
  .sample-btn[aria-expanded="true"]{ background:#fff; color:#6B3FA0; }
  .sample-btn[aria-expanded="true"]::before{ content:"▴"; }
  .sample-btn .sb-hide{ display:none; }
  .sample-btn[aria-expanded="true"] .sb-show{ display:none; }
  .sample-btn[aria-expanded="true"] .sb-hide{ display:inline; }
  .sample-btn:focus-visible{ outline:3px solid #A8791E; outline-offset:3px; }
  .sample-hint{ margin-inline-start:12px; font-size:.86rem; color:#6B5A86; }
  .sample-sol{ margin:16px 0 8px; display:flex; flex-direction:column; gap:10px; }
  .sample-sol[hidden]{ display:none; }

  /* שלבי הפתרון - ירוק, כמו "שלבי הפתרון" */
  .sol-step{ display:flex; gap:12px; align-items:flex-start; background:#EEF7F3; border:1.5px solid #2A6F63;
    border-inline-start-width:5px; border-radius:10px; padding:10px 14px; }
  .sol-n{ flex:0 0 auto; background:#2A6F63; color:#fff; font-weight:700; font-size:.82rem; border-radius:100px; padding:3px 10px; margin-top:3px; white-space:nowrap; }
  .sol-body{ flex:1 1 auto; min-width:0; max-width:100%; }
  .sol-title{ font-weight:700; color:#1E5A4F; margin-bottom:4px; line-height:1.7; }
  .sol-line{ line-height:1.9; margin:3px 0; overflow-x:auto; }
  .sol-formula{ margin:6px 0 !important; padding:8px 10px !important; background:rgba(255,255,255,.75) !important;
    border:none !important; border-radius:8px; overflow-x:auto; text-align:center; }
  .sample math, .rem-panel math, .tip-panel math{ max-width:none !important; }
  /* נוסחה לא נשברת לשורות: בטלפון היא קטנה מעט, ואם עדיין רחבה - גוללים אותה הצידה */
  .sol-formula, .tip-f, .sol-line, .tip-t, .sol-ans, .sample-q{ -webkit-overflow-scrolling:touch; }
  .sol-formula math, .tip-f math{ white-space:nowrap; }
  .sol-formula, .tip-f{ direction:ltr; }   /* גלילה הצידה מתחילה מתחילת הנוסחה (משמאל) */
  @media (max-width:560px){ .sol-formula, .tip-f{ font-size:.9em; } }
  .sol-disp{ display:block; text-align:center; margin:6px 0; }
  .sol-ans{ background:#fff; border:2px solid #2A6F63; border-radius:10px; padding:10px 14px; line-height:1.9; overflow-x:auto; }
  .sol-ans-lbl{ font-weight:800; color:#1E5A4F; margin-inline-end:6px; }
  @media (max-width:560px){ .sol-step{ flex-direction:column; align-items:stretch; gap:6px; padding:10px 12px; } .sol-n{ align-self:flex-start; } .sample-hint{ display:block; margin:8px 0 0; } }


  /* 💡 תזכורת בתוך שלב בפתרון */
  .tip-row{ display:flex; flex-wrap:wrap; gap:6px; margin:6px 0 4px; }
  .steps .tip-panel{ font-weight:400; }
  .tip-btn{ min-height:38px; padding:4px 12px; border-radius:100px; border:1.5px solid #8A9BC4; background:#fff; color:#2C3A5E;
    font:inherit; font-size:.88rem; font-weight:600; line-height:1.5; cursor:pointer; display:inline-flex; align-items:center; gap:6px; text-align:start; }
  .tip-btn::before{ content:"💡"; }
  .tip-btn[aria-expanded="true"]{ background:#5D6F9E; border-color:#5D6F9E; color:#fff; }
  .tip-btn:focus-visible{ outline:3px solid #A8791E; outline-offset:2px; }
  .tip-panel{ margin:2px 0 10px; padding:10px 14px; background:#fff; border:1.5px solid #8A9BC4; border-inline-start-width:5px; border-radius:10px; }
  .tip-panel[hidden]{ display:none; }
  .tip-h{ font-weight:800; color:#2C3A5E; margin:14px 0 4px; padding-top:10px; border-top:1px solid #DCE2EF; font-size:1rem; }
  .tip-panel > .tip-h:first-child{ margin-top:0; padding-top:0; border-top:none; }
  .tip-ref{ color:#6A6E78; font-size:.88rem; }
  .tip-btn{ text-align:start; }

  .tip-t{ line-height:1.9; margin:4px 0; overflow-x:auto; }
  .tip-f{ margin:6px 0 !important; padding:6px 8px !important; background:#F3F5FA !important; border:none !important; border-radius:8px; text-align:center; overflow-x:auto; }
  .tip-panel math{ max-width:none !important; }
  .tip-legend{ border:1.5px dashed #8A9BC4; border-radius:12px; padding:12px 14px; background:#fff; }
  .tip-legend p{ margin:8px 0 0; }
  .tip-legend .tip-btn{ cursor:default; }
  .mwrap{ unicode-bidi:isolate; }
  .mfrag{ display:inline-block; margin:1px .12em; vertical-align:middle; }
  .mfrag.mgap{ margin-inline-start:1.2em; }

  /* כפתור "מה צריך לדעת" וההסבר - באותה מסגרת */
  .tip-wrap{ margin:10px auto 6px; max-width:100%; border:1.5px solid #8A9BC4; border-radius:14px; background:#fff; overflow:hidden; }
  .tip-wrap > .tip-btn{ width:100%; border:0; border-radius:0; align-items:center; justify-content:center; text-align:center; min-height:48px; }
  .tip-wrap > .tip-btn .tb-list{ justify-content:center; }
  .tip-wrap > .tip-btn[aria-expanded="true"]{ border-bottom:1px solid #DCE2EF; }
  .tip-wrap > .tip-panel{ margin:0 !important; border:0; border-radius:0; padding:12px 16px 14px; }
  .mcont{ color:#A8791E; font-weight:700; }
  /* שורות "תווית | נוסחה", שרשרת חישוב עם חיצים, ושרטוטים */
  .kv{ display:grid; grid-template-columns:max-content minmax(0,1fr); gap:6px 14px; align-items:center; background:#F4F6FB; border-radius:10px; padding:9px 14px; margin:8px 0; }
  .kv-k{ font-weight:700; color:#2C3A5E; font-size:.95rem; }
  .kv-v{ direction:ltr; text-align:left; overflow-x:auto; overflow-y:hidden; white-space:nowrap; }
  .kv-v math{ max-width:none !important; }
  .flow{ display:flex; flex-direction:column; align-items:center; margin:10px 0; }
  .fl-step{ background:#F4F6FB; border:1px solid #DCE2EF; border-radius:10px; padding:6px 14px; text-align:center; max-width:100%; overflow-x:auto; box-sizing:border-box; }
  .fl-f{ direction:ltr; white-space:nowrap; }
  .fl-f math{ max-width:none !important; }
  .kv-v.heb, .fl-f.heb{ direction:rtl; }
  .kv-k.wide, .kv-v.wide{ grid-column:1 / -1; }
  .kv-k.wide{ margin-bottom:-4px; }
  .kv-v.wide{ text-align:center; padding-bottom:4px; border-bottom:1px solid #E3E7F1; }
  .kv-v.wide:last-child{ border-bottom:0; }
  .kv-v.solo{ border-bottom:0; padding-bottom:0; }
  .fl-f.heb{ white-space:normal; }
  .kv-v.heb{ text-align:left; white-space:normal; }
  .kv-v.wide math{ font-size:.94em; }
  .fl-n{ font-size:.88rem; color:#5B5F6B; margin-top:2px; }
  .fl-arr{ color:#6B7FB0; font-size:1.15rem; line-height:1.3; font-weight:700; }
  .ex-tag-row{ margin:12px 0 2px; }
  .ex-tag{ display:inline-block; background:#EEE8F7; color:#6B3FA0; font-weight:700; font-size:.82rem; border-radius:100px; padding:1px 12px; }
  .dia{ margin:12px auto; max-width:330px; background:#fff; border:1px solid #DCE2EF; border-radius:12px; padding:8px 8px 6px; }
  .dia svg{ display:block; width:100%; height:auto; }
  .dia-cap{ font-size:.86rem; color:#5B5F6B; text-align:center; margin-top:4px; line-height:1.5; }
  .dia-img img{ display:block; width:100%; height:auto; }
  .dia-src{ font-size:.82rem; color:#5B5F6B; text-align:center; margin:-4px auto 12px; line-height:1.55; }
  .dia-legend{ display:flex; flex-wrap:wrap; justify-content:center; gap:3px 12px; font-size:.84rem; color:#3B3F4A; margin-top:4px; }
  .dia-legend i{ display:inline-block; width:14px; height:4px; border-radius:2px; margin-inline-end:5px; vertical-align:middle; }
  .dia bdi, .kv-k bdi{ unicode-bidi:isolate; white-space:nowrap; }
  .mpar{ white-space:nowrap; }
  .tline{ display:block; white-space:normal; }
  .tline math, .tip-t math, .sol-line math{ unicode-bidi:isolate; white-space:nowrap; }
  .mparline{ display:block; white-space:nowrap; }
  /* כל נוסחה שהיא ביטוי - בשורה משלה, משמאל לימין; העברית מימין לשמאל */
  .mline{ display:block; direction:ltr; text-align:center; margin:6px 0; padding:2px 0; overflow-x:auto; overflow-y:hidden; }
  .mline math{ max-width:none !important; white-space:nowrap; }
  .mjoin{ display:block; text-align:center; color:#5B5F6B; font-size:.92rem; }
  .steps li .mline{ text-align:center; }
  /* ריבועים בתוך שלב - על כל רוחב השלב (גם מתחת לעיגול), כך שהם במרכז המסגרת הירוקה */
  .steps > li .formula, .steps > li .sol-formula, .steps > li .tip-wrap, .steps > li .mline, .steps > li .mjoin{
    margin-right:-38px !important; margin-left:0 !important; width:auto; max-width:none; box-sizing:border-box; }
  .steps > li .tip-wrap .formula, .steps > li .tip-wrap .mline, .steps > li .tip-wrap .mjoin,
  .steps > li .tip-wrap .sol-formula{ margin-right:0 !important; }
  /* העיגול של מספר השלב - שלם */
  .steps > li{ padding-inline-start:38px; min-height:30px; }
  .steps > li::before{ inline-size:28px !important; block-size:28px !important; min-width:28px; box-sizing:border-box;
    top:1px !important; inset-inline-start:1px !important; line-height:1; border-radius:50% !important; z-index:1; }
  .callout-steps{ overflow:visible !important; }
  .tip-btn{ flex-direction:column; align-items:flex-start; gap:6px; padding:8px 14px; border-radius:14px; }
  .tip-btn::before{ display:none; }
  .tb-title{ font-weight:800; }
  .tb-title::before{ content:"💡 "; }
  .tb-list{ display:flex; flex-wrap:wrap; gap:6px; }
  .tb-item{ display:inline-block; unicode-bidi:isolate; background:#EEF1F8; color:#2C3A5E; border-radius:100px; padding:1px 10px; font-weight:600; font-size:.85rem; }
  .tip-btn[aria-expanded="true"] .tb-item{ background:rgba(255,255,255,.2); color:#fff; }
  .tip-t, .sol-line, .steps li{ line-height:1.9; }
  /* "למשל" - דוגמה קצרה בתוך ההסבר */
  .eg{ margin:12px 0 18px; padding:6px 14px; border-inline-start:3px solid #CFC6B2; max-width:80ch; overflow-x:auto; }
  .eg > p{ margin:4px 0; }
  .eg-title{ font-weight:700; color:#5B5F6B; font-size:.93rem; margin-bottom:2px; }
  .eg .formula{ background:transparent; border:none; padding:2px 0; margin:4px 0; }

  /* מקרא */
  .legend-grid .sample{ margin:0 !important; }
  .legend-grid .sample > p{ font-size:.92rem !important; font-weight:400 !important; }
  .legend-grid .rem-legend{ margin:0; }
  .legend-grid .rem-legend p{ padding:8px 14px 10px; }
  @media print{ .tip-panel[hidden]{ display:block !important; } .sample-sol[hidden]{ display:flex !important; } .sample-btn, .sample-hint{ display:none; } }
</style>
<script>
(function(){
  try {
    document.querySelectorAll('.sample-btn').forEach(function(b){
      var sol = document.getElementById(b.getAttribute('aria-controls'));
      if(!sol) return;
      b.addEventListener('click', function(){
        var open = b.getAttribute('aria-expanded') === 'true';
        b.setAttribute('aria-expanded', String(!open)); sol.hidden = open;
        if(!open){ var r = b.getBoundingClientRect(); if(r.top < 60) b.scrollIntoView({block:'center'}); }
      });
    });

    document.querySelectorAll('.tip-btn[aria-controls]').forEach(function(b){
      var p = document.getElementById(b.getAttribute('aria-controls'));
      if(!p) return;
      b.addEventListener('click', function(){
        var open = b.getAttribute('aria-expanded') === 'true';
        b.setAttribute('aria-expanded', String(!open)); p.hidden = open;
      });
    });
  } catch(err){}
})();
</script>
<!-- samples-assets:end -->
'''


TIP_RE = re.compile(r'<!-- tip:start -->.*?<!-- tip:end -->', re.S)
NEWSTEPS_RE = re.compile(r'\n?\s*<!-- newsteps:start -->.*?<!-- newsteps:end -->', re.S)


LEARN_RE = re.compile(r'<!-- learn:start -->.*?<!-- learn:end -->', re.S)


def learn_html(keys):
    """first time a concept is needed on the site: its explanation is part of the step itself"""
    out = ''
    for k in keys:
        c = CONCEPTS[k]
        out += (f'<div class="step-learn" id="learn-{k}"><div class="sl-h">{mathify(c["name"])}</div>'
                + render_lines(c['full']) + '</div>')
    return '<!-- learn:start -->' + out + '<!-- learn:end -->' if out else ''


def recall_html(pid, keys, where):
    """a concept already explained earlier on the site: a reminder button, with a link back to the explanation"""
    if not keys:
        return ''
    lines_html = ''
    for k in keys:
        c = CONCEPTS[k]
        hid, title = where[k]
        lines_html += (f'<div class="tip-h">{mathify(c["name"])}</div>'
                       f'<div class="tip-from">↩ הוסבר בסעיף <a href="#{hid}">{title}</a></div>'
                       + render_lines(c['full']))
    label = ('מה צריך לדעת לשלב הזה', [CONCEPTS[k]['name'] for k in keys])
    btn, _ = tip_html(pid, label, [])
    panel = f'<div class="tip-panel" id="{pid}" hidden>{lines_html}</div>'
    return '<!-- tip:start --><div class="tip-wrap">' + btn + panel + '</div><!-- tip:end -->'


def apply_steps(page, stm):
    page = TIP_RE.sub('', page)
    page = LEARN_RE.sub('', page)
    page = NEWSTEPS_RE.sub('', page)
    secs = R.sections(page)
    explained = {}                     # concept -> (section id, section title): the first place on the site that explains it
    out, last = [], 0
    for hid, a, b, stop in secs:
        seg = page[b:stop]
        title = re.sub(r'<[^>]+>', '', re.sub(r'<annotation[^>]*>.*?</annotation>', '', page[a:b], flags=re.S))
        title = re.sub(r'<math.*?</math>', '', title, flags=re.S).strip()
        h3 = re.search(r'<h3[^>]*>(.*?)</h3>', page[a:b], re.S).group(1)
        here = set()
        tips = dict(getattr(stm, 'STEP_CONCEPTS', {}).get(hid, {}))
        for k in tips.pop(-1, []):           # concepts this section itself defines (its 📘 definition box)
            here.add(k)
            explained.setdefault(k, (hid, h3))
        mm = re.search(r'<ol class="steps">(.*?)</ol>', seg, re.S)
        if tips:
            if not mm:
                raise ValueError(f'{hid}: no steps list')
            lis = list(re.finditer(r'<li>(.*?)</li>', mm.group(1), re.S))
            bad = [i for i in tips if i >= len(lis)]
            if bad:
                raise ValueError(f'{hid}: concepts for missing steps {bad}')
            body = mm.group(1)
            edits = []
            for i in sorted(tips):
                keys = [k for k in tips[i] if k not in here]
                here.update(keys)
                first = [k for k in keys if k not in explained]
                again = [k for k in keys if k in explained]
                for k in first:
                    explained[k] = ('learn-' + k, h3)
                li = lis[i]
                txt = li.group(1)
                j = txt.find('<div class="step-more">')
                pos = li.start(1) + (j if j != -1 else len(txt))
                edits.append((pos, learn_html(first)))
                edits.append((li.end(1), recall_html(f'{hid}-st{i + 1}', again, explained)))
            for pos, h in sorted(edits, key=lambda e: e[0], reverse=True):
                body = body[:pos] + h + body[pos:]
            seg = seg[:mm.start(1)] + body + seg[mm.end(1):]
        out.append(page[last:b]); out.append(seg); last = stop
    out.append(page[last:])
    return ''.join(out)


REL_CHARS = set('=<>≤≥⇒⇔≠≈∈')
OP_CHARS = set('+−-·×/√±')


def _mtext(mhtml):
    t = re.sub(r'<annotation[^>]*>.*?</annotation>', '', mhtml, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    return re.sub(r'\s+', '', t)



def _paren_lines(frag, fn):
    """find '( ... )' in text (skipping over formulas) without regex backtracking"""
    out, i, n = [], 0, len(frag)
    while i < n:
        j = frag.find('(', i)
        if j == -1:
            out.append(frag[i:]); break
        # is '(' inside a tag or a formula? then skip
        if frag.rfind('<math', 0, j) > frag.rfind('</math>', 0, j) or frag.rfind('<', 0, j) > frag.rfind('>', 0, j):
            out.append(frag[i:j + 1]); i = j + 1; continue
        k, ok = j + 1, False
        while k < n and k - j < 2000:
            ch = frag[k]
            if frag.startswith('<math', k):
                e = frag.find('</math>', k)
                if e == -1: break
                k = e + 7; continue
            if frag.startswith('<b>', k) or frag.startswith('</b>', k):
                k += 3 if frag[k + 1] == 'b' else 4; continue
            if ch in '(<':
                break
            if ch == ')':
                ok = True; break
            k += 1
        if ok:
            e = k + 1 + (1 if frag[k + 1:k + 2] == '.' else 0)
            out.append(frag[i:j]); out.append(fn_match(frag[j:e], fn)); i = e
        else:
            out.append(frag[i:j + 1]); i = j + 1
    return ''.join(out)


class _M:
    def __init__(self, t): self.t = t
    def group(self, k=0): return self.t


def fn_match(t, fn):
    return fn(_M(t))


def _glue_parens(frag):
    """short parentheses that belong to the sentence - never split from what is inside them"""
    def g(m):
        inner = m.group(0)
        vis = re.sub(r'<math\b.*?</math>', lambda q: _mtext(q.group(0)), inner, flags=re.S)
        vis = re.sub(r'<[^>]+>', '', vis)
        return '<span class="mpar">' + inner + '</span>' if len(vis) <= 18 else inner
    return _paren_lines(frag, g)


BOUND = re.compile(r'(\x02\d+\x03|\x07\d+\x08|<!--.*?-->|</?(?:li|ol|ul|div|p|br|button|h\d)\b[^>]*>)', re.S)
SPLIT_LINES = False   # text flows and wraps between words; a formula is never broken
LINE_MAX = 32      # about one line on a phone
SCROLL_MAX = 46    # a clause up to this length scrolls sideways instead of being split


def _vis_len(t):
    # a formula is wider on screen than its characters: count it a bit more
    t = re.sub(r'<math\b.*?</math>', lambda q: 'x' * round(len(_mtext(q.group(0))) * 1.5), t, flags=re.S)
    return len(html.unescape(re.sub(r'<[^>]+>', '', t)).strip())


def _split_points(t):
    """positions after '. ' ', ' '; ' outside tags, formulas, glued parentheses and bold"""
    pts, i, depth, n = [], 0, 0, len(t)
    while i < n:
        if t.startswith('<span class="mpar">', i):
            e = t.find('</math>', i)
            j = t.find('</span>', e if e != -1 else i)
            i = j + 7 if j != -1 else n; continue
        if t.startswith('<math', i):
            i = t.find('</math>', i) + 7; continue
        if t.startswith('<b>', i): depth += 1; i += 3; continue
        if t.startswith('</b>', i): depth -= 1; i += 4; continue
        if t[i] == '<':
            i = t.find('>', i) + 1; continue
        if depth == 0 and t[i] in '.,;' and t[i + 1:i + 2] == ' ':
            pts.append(i + 1)
        i += 1
    return pts


def _space_points(t):
    pts, i, depth, n = [], 0, 0, len(t)
    while i < n:
        if t.startswith('<span class="mpar">', i):
            e = t.find('</math>', i); j = t.find('</span>', e if e != -1 else i)
            i = j + 7 if j != -1 else n; continue
        if t.startswith('<math', i):
            i = t.find('</math>', i) + 7; continue
        if t.startswith('<b>', i): depth += 1; i += 3; continue
        if t.startswith('</b>', i): depth -= 1; i += 4; continue
        if t[i] == '<':
            i = t.find('>', i) + 1; continue
        if depth == 0 and t[i] == ' ':
            pts.append(i + 1)
        i += 1
    return pts


def _text_lines(frag):
    parts = BOUND.split(frag)
    out = []
    for k, p in enumerate(parts):
        if k % 2 == 1 or not p.strip() or not (HEB.search(p) or '<math' in p):
            out.append(p); continue
        lead = p[:len(p) - len(p.lstrip())]; trail = p[len(p.rstrip()):]
        body = p.strip()
        pieces = [body]
        if SPLIT_LINES and _vis_len(body) > LINE_MAX:
            pieces, start, last = [], 0, 0
            for q in _split_points(body) + [len(body)]:
                if _vis_len(body[start:q]) > LINE_MAX and last > start:
                    pieces.append(body[start:last]); start = last
                last = q
            pieces.append(body[start:])
            # a clause that is still very long: split at a space near its middle (outside formulas)
            fine = []
            for x in pieces:
                while _vis_len(x) > SCROLL_MAX:
                    sp = [i for i in _space_points(x) if 0.35 < _vis_len(x[:i]) / _vis_len(x) < 0.65]
                    if not sp:
                        break
                    i = min(sp, key=lambda i: abs(_vis_len(x[:i]) - _vis_len(x) / 2))
                    fine.append(x[:i]); x = x[i:]
                fine.append(x)
            pieces = fine
        out.append(lead + ''.join(f'<span class="tline">{x.strip()}</span><!--/t-->' for x in pieces if x.strip()) + trail)
    return ''.join(out)


_TOK = re.compile(r'<math\b.*?</math>|<[^>]+>|[\x02-\x05]', re.S)


def _before_marks(frag, fn):
    """for each formula mark: the text run right before it (no regex backtracking)"""
    out, last = [], 0
    for mk in re.finditer(r'\x06?\x04', frag):
        pos = mk.start()
        if pos < last:
            continue
        seg = frag[last:pos]
        start = 0
        for t in _TOK.finditer(seg):
            g = t.group(0)
            if g.startswith('<math') or g in ('<b>', '</b>'):
                continue
            start = t.end()
        run = seg[start:]
        body = run.rstrip()
        if body.strip():
            class M:
                def group(self, k):
                    return body if k == 1 else (mk.group(0) if k == 2 else body + run[len(body):] + mk.group(0))
            out.append(frag[last:last + start]); out.append(fn(M()))
        else:
            out.append(seg + mk.group(0))
        last = mk.end()
    out.append(frag[last:])
    return ''.join(out)


HEB = re.compile(r'[֐-׿]')


def separate_math(frag, solution=False):
    """Hebrew right-to-left, formulas left-to-right: an expression goes to a line of its own (never broken).
    The Hebrew line before it ends with ':' and a sentence that continues after it starts with '←',
    so it is clear that the lines belong together."""
    keep = {}
    def protect(mm):
        keep[len(keep)] = mm.group(0)
        return f'\x02{len(keep) - 1}\x03'
    frag = re.sub(r'<div class="(?:kv|flow|dia)">.*?<!--/(?:kv|flow|dia)-->|<div class="ex-tag-row">.*?</div>|<button\b.*?</button>|<div class="box-title">.*?</div>|<div class="tip-h">.*?</div>|<div class="formula[^"]*">.*?</div>|'
                  r'<span class="tline">.*?</span><!--/t-->|<span class="(?:mline|mjoin)">.*?</span>|<span class="mparline">.*?</math>[^<]*\)\.?</span>', protect, frag, flags=re.S)
    moved = []
    def conv(mm):
        t = _mtext(mm.group(0))
        before_txt = mm.string[max(0, mm.start() - 400):mm.start()]
        cut = max([x.end() for x in re.finditer(r'<(?:li|div|p|br)\b[^>]*>|\x02\d+\x03|\x04\d+\x05', before_txt)] or [0])
        plain = re.sub(r'<[^>]+>', '', re.sub(r'<math\b.*?</math>', 'M', before_txt[cut:], flags=re.S))
        after_txt = re.sub(r'<[^>]+>', '', mm.string[mm.end():mm.end() + 20]).lstrip()
        wraps = plain.rstrip().endswith('(') and after_txt.startswith(')')
        if plain.count('(') > plain.count(')') and not wraps:
            return mm.group(0)            # inside a remark in parentheses - it stays with its parentheses
        lead = plain.rstrip()
        after_moved = cut > 0 and before_txt[cut - 1] == '\x05'
        if not after_moved and re.search(r'(?:^|[^\u0590-\u05FF])[\u0590-\u05FF]{1,3}-$', lead) and len(t) <= 30:
            return mm.group(0)            # 'ל-', 'כש-', 'ב-': the formula is glued to the word
        is_example = lead.endswith(('דוגמה:', 'למשל:', 'דוגמאות:', 'לדוגמה:'))
        listed = lead.endswith(':') or (cut > 0 and before_txt[cut - 1] == '\x05' and plain.strip() in ('', ',', ';', 'ו-', 'וגם', 'או'))
        rel = sum(t.count(c) for c in REL_CHARS)
        derive = '⇒' in t or '⇔' in t
        sol_at = mm.string.find('<div class="sample-sol"')
        in_title = mm.string.rfind('<div class="sol-title">', 0, mm.start()) > mm.string.rfind('</div>', 0, mm.start())
        if solution and sol_at != -1 and mm.start() > sol_at and not in_title:
            # inside the worked solution: an equation or a computation is a step of the solution
            move = derive or is_example or len(t) > 14 or (rel >= 1 and len(t) >= 4)
        else:
            # a method explained in words: the formula is part of the sentence, unless it is a real computation
            move = derive or is_example or len(t) > 24 or (rel >= 2 and len(t) > 12) or (listed and rel >= 1)
        if move:
            moved.append(mm.group(0))
            return f'\x04{len(moved) - 1}\x05'
        return mm.group(0)
    frag = re.sub(r'<math\b[^>]*display="inline"[^>]*>.*?</math>', conv, frag, flags=re.S)
    # a moved formula that was inside parentheses takes them along
    frag = re.sub(r'\(\s*(\x04\d+\x05)\s*\)', lambda m: '\x06' + m.group(1), frag)
    # connectors between two formulas
    frag = re.sub(r'(\x05)\s*(?:,\s*)?(?:ו-?|וגם)\s*(\x06?\x04)', r'\1<span class="mjoin">וגם</span>\2', frag)
    frag = re.sub(r'(\x05)\s*(?:,\s*)?או\s*(\x06?\x04)', r'\1<span class="mjoin">או</span>\2', frag)
    frag = re.sub(r'(\x05)\s*[,;]?\s*(\x06?\x04)', r'\1\2', frag)
    # Hebrew sentence before a formula: ends with an arrow; the formula is on the next line
    def before(m):
        core = m.group(1).rstrip()
        if not HEB.search(core) and not core.endswith(('</b>', ')')):
            return m.group(0)
        core = core.rstrip(':,;').rstrip()
        core = re.sub(r'\s+[-–]\s*$', '', core).rstrip(':,;').rstrip()
        return core + '\u00a0←' + m.group(2)
    frag = _before_marks(frag, before)
    formula_keys = {k for k, v in keep.items() if v.startswith('<div class="formula')}
    def colon_arrow(m):
        return (m.group(1) + '\u00a0←' + m.group(2)) if int(m.group(3)) in formula_keys else m.group(0)
    frag = re.sub(r'([\u0590-\u05FF)"\w])\s*:\s*((?:</div>|</p>|</span>)?\s*(?:<div class="(?:tip-t|sol-line)">)?\s*\x02(\d+)\x03)', colon_arrow, frag)
    # text right after a formula: drop the punctuation that belonged to it
    def after(m):
        rest = m.group(2).lstrip('.,;:').lstrip()
        if rest.startswith('-'):
            rest = rest[1:].lstrip()
        return m.group(1) + rest
    frag = re.sub(r'(\x05)\s*([^<\x02\x04]+)', after, frag)
    def put(m):
        f = moved[int(m.group(2))]
        return '<span class="mline">' + ('(' + f + ')' if m.group(1) else f) + '</span>'
    frag = re.sub(r'(\x06)?\x04(\d+)\x05', put, frag)
    # a longer parenthetical remark with a formula: a line of its own; a short one stays in the sentence
    def paren_line(m):
        vis = re.sub(r'<math\b.*?</math>', lambda q: _mtext(q.group(0)), m.group(0), flags=re.S)
        vis = re.sub(r'<[^>]+>', '', vis)
        if '<math' in m.group(0) and len(vis) > 18:
            return '<span class="mparline">' + m.group(0) + '</span>'
        return m.group(0)
    # (no forced line for a long parenthetical: the text wraps between words, never inside the parentheses' formula)
    # hide finished lines, glue short parentheses, then make every Hebrew run a line that does not wrap
    hold = {}
    def hide(mm):
        hold[len(hold)] = mm.group(0)
        return f'\x07{len(hold) - 1}\x08'
    frag = re.sub(r'<span class="(?:mline|mjoin|mparline)">.*?</span>', hide, frag, flags=re.S)
    frag = _glue_parens(frag)
    frag = _text_lines(frag)
    for k in sorted(hold, reverse=True):
        frag = frag.replace(f'\x07{k}\x08', hold[k])
    # a Hebrew prefix glued to a formula (מ-, ל-, ב-) never stays alone at the end of a line
    frag = re.sub(r'(?<![\u0590-\u05FF])([\u0590-\u05FF]{1,3}-)(<math\b.*?</math>)', r'<span class="mpar">\1\2</span>', frag, flags=re.S)
    for k in sorted(keep, reverse=True):
        frag = frag.replace(f'\x02{k}\x03', keep[k])
    return frag


FENCE = re.compile(r'<mo(?![^>]*lspace)([^>]*)>(&#x00028;|&#x00029;|&#x0005B;|&#x0005D;|&#x0007C;|\(|\)|\[|\]|\|)</mo>')


def tight_fences(page):
    """no extra space inside parentheses and absolute-value bars"""
    page = FENCE.sub(r'<mo lspace="0" rspace="0"\1>\2</mo>', page)
    return re.sub(r'<mo>(&#x02026;|…)</mo>', r'<mo lspace="0.1em" rspace="0.1em">\1</mo>', page)


def separate_regions(page):
    out, pos = [], 0
    pat = re.compile(r'<div class="callout callout-steps">|<div class="box box-q sample"')
    while True:
        mm = pat.search(page, pos)
        if not mm:
            break
        e = div_end(page, mm.start())
        out.append(page[pos:mm.start()]); out.append(separate_math(page[mm.start():e], 'sample' in mm.group(0))); pos = e
    out.append(page[pos:])
    return ''.join(out)

SAMPLE_RE = re.compile(r'\n?\s*<!-- sample:start -->.*?<!-- sample:end -->', re.S)


IX = {}     # {אתר: qindex.index} - לשורה "כל הסעיפים של השאלה"


def load(site):
    """כל השאלות לדוגמה של האתר: {סעיף: שאלה או רשימת שאלות}. המקום ברשימה קובע את ה-id (לא משתנה), הסדר בעמוד נקבע ב-order"""
    spec = importlib.util.spec_from_file_location(SITES[site], os.path.join(HERE, 'samples', SITES[site] + '.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    data = mod.SAMPLES
    def sp(o):            # "\\ " לפני חץ או אחריו נשבר כשהשורה מתפצלת בטלפון - רווח רגיל של MathML במקומו
        if isinstance(o, str): return re.sub(r'\\mathbb ([A-Z])', r'\\mathbb{\1}', o).replace(r'\ \Rightarrow', r'\;\Rightarrow').replace(r'\Rightarrow\ ', r'\Rightarrow\;')
        return type(o)(map(sp, o)) if isinstance(o, (list, tuple)) else {k: sp(v) for k, v in o.items()} if isinstance(o, dict) else o
    import sys; sys.path.insert(0, os.path.join(HERE, 'samples')); import fix_letters
    data = sp(fix_letters.fix(site, dict(data)))
    if site in FULL:          # כל שאר השאלות שבקובצי התרגילים (full_*.py) - בסוף הנושא, כדי שהמספור הקיים לא ישתנה
        fm = importlib.util.spec_from_file_location(FULL[site], os.path.join(HERE, 'samples', FULL[site] + '.py'))
        full = importlib.util.module_from_spec(fm); fm.loader.exec_module(full)
        for sid, qs in sp(full.A).items():
            data[sid] = (data[sid] if isinstance(data[sid], list) else [data[sid]]) + qs
    return detail(site, data)


DET, ANS = {}, {}


def put_detail(site, page):
    """התוכן המפורק נכנס רק בסוף, באותו עיצוב של ההסברים שלפני השאלות (lessons.lines), בלי הפיצול האוטומטי של שורות"""
    page = re.sub(r'<!--sg:([\w:-]+)-->', lambda m: SG.html(m[1], mathify), page)
    if not any(s == site for s, _ in DET): return page
    import lessons
    for s, x in DET:      # התשובה הסופית של שאלה מפורקת: משפט רגיל, בלי לפצל נוסחאות לשורות (הפיצול ערבב את הסדר)
        if s != site or (s, x) not in ANS: continue
        a = page.index(f'<div class="sample-sol" id="{x}-sol"'); a = page.index('<div class="sol-ans', a); z = div_end(page, a)
        if not page[a:].startswith('<div class="sol-ans ans-f'):
            page = page[:a] + f'<div class="sol-ans"><span class="sol-ans-lbl">✅ התשובה</span> <div class="ls-ans">{mathify(ANS[site, x])}</div></div>' + page[z:]
    return re.sub(r'<!--dt:([\w-]+)#(\d+)-->', lambda m: '<div class="ls-d">' + lessons.lines(DET[site, m[1]][int(m[2])], m[2]) + '</div>', page)


def detail(site, data):
    """שלבים מפורקים לתתי שלבים (tools/lessons/solve_*.py): מחליף את תוכן השלב, בלי לשנות את מספר השלבים, הכותרות והתשובה"""
    p = os.path.join(HERE, 'lessons', {'calculus-1': 'solve_c', 'algebra-solutions': 'solve_a'}.get(site, '-') + '.py')
    if not os.path.exists(p): return data
    sp = importlib.util.spec_from_file_location('solve_' + site, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    # הפירוט המלא של החישובים (detail_*.txt): "#שאלה", "שלב.תת-שלב", ואחריו השורות של תת-השלב. מחליף רק את השורות, הכותרות והמספרים נשארים
    dp = p.replace('solve_', 'detail_').replace('.py', '.txt')
    if os.path.exists(dp):
        x = sub = None; seen = set()
        for ln in open(dp, encoding='utf-8').read().split('\n'):
            h = re.fullmatch(r'(\d+)\.(\d+)', ln)
            if ln.startswith('#'): x, sub = ln[1:], None; assert x in m.D, x
            elif h:
                assert (x, ln) not in seen, (x, ln); seen.add((x, ln))
                S = m.D[x][int(h[1])]; ix = [i for i, y in enumerate(S) if y[0] != 'alt'][int(h[2]) - 1]; sub = []; S[ix] = (S[ix][0], sub)
            elif ln.strip():
                sub.append(mats(ln))
    for x, steps in m.D.items():
        a = re.fullmatch(r'(ex\d+-s\d+)(?:-q(\d+))?', x); L = data[a[1]] if isinstance(data[a[1]], list) else [data[a[1]]]; n = int(a[2] or 1) - 1
        assert sorted(steps) == list(range(1, len(L[n]['steps']) + 1)), (x, 'מספר השלבים')
        L[n] = dict(L[n], steps=[(t, [f'§§{x}#{i}']) for i, (t, _) in enumerate(L[n]['steps'], 1)])
        DET[site, x] = steps; ANS[site, x] = L[n]['ans']
        data[a[1]] = L if isinstance(data[a[1]], list) else L[0]
    return data


def mats(ln):
    """@B(1 2;3 4) = מטריצה, @V(...) = דטרמיננטה"""
    mat = lambda q: r'\begin{%smatrix}' % q[1].lower() + r'\\'.join('&'.join(r.split()) for r in q[2].split(';')) + r'\end{%smatrix}' % q[1].lower()
    return re.sub(r'@([BV])\(((?:[^()]|\([^()]*\))*)\)', mat, ln)


def rv_detail(site, mod):
    """פתרונות של שאלות המבחן, מפורקים לתתי שלבים (tools/lessons/detail_rv*.txt): "#שאלה", מספר השלב, "> כותרת תת-שלב", ושורות. כותרות השלבים, המספר שלהם והתשובה נשארים מהקובץ של המבחנים"""
    import review
    review.STEPS.clear(); m = review.data(mod); Q = {q['id']: q for q in m.Q}
    p = os.path.join(HERE, 'lessons', {'calculus-1': 'detail_rvc'}.get(site, 'detail_rva') + '.txt'); x = n = None
    for ln in open(p, encoding='utf-8').read().split('\n'):
        if ln.startswith('#'): x = ln[1:]; assert x in Q and ('rv-' + x) not in [k for s, k in DET if s == site], x; DET[site, 'rv-' + x] = {}
        elif re.fullmatch(r'\d+', ln): n = int(ln); DET[site, 'rv-' + x][n] = []
        elif ln.startswith('> '): DET[site, 'rv-' + x][n].append((ln[2:], []))
        elif ln.strip(): DET[site, 'rv-' + x][n][-1][1].append(mats(ln))
    for q in Q.values():
        D = DET.get((site, 'rv-' + q['id']))
        if not D: continue
        assert sorted(D) == list(range(1, len(q['steps']) + 1)), (q['id'], 'מספר השלבים', len(q['steps']), sorted(D))
        review.STEPS[q['id']] = [(t, [f'§§rv-{q["id"]}#{i}']) for i, (t, _) in enumerate(q['steps'], 1)]


def apply(site, page):
    data = load(site)
    if site in sample_src.PART: IX[site] = qindex.index(site, data)
    tips = {}
    sp = os.path.join(HERE, 'samples', 'steps_' + SITES[site] + '.py')
    spec = importlib.util.spec_from_file_location('steps_' + SITES[site], sp)
    stm = importlib.util.module_from_spec(spec); spec.loader.exec_module(stm)
    page = SAMPLE_RE.sub('', page)
    page = R.REM_RE.sub('', page)
    a = page.find('<!-- rem-assets:start -->')
    if a != -1:
        page = page[:a] + page[page.index('<!-- rem-assets:end -->') + len('<!-- rem-assets:end -->\n'):]
    if site == 'algebra-theory':
        page = clean_theory(page)
    elif site == 'algebra-solutions':
        page = clean_algebra(page)
    else:
        page = clean_calculus(page)
    page = wrap_steps(page)
    page = apply_steps(page, stm)
    page = set_legend(page)
    missing = []
    secs = R.sections(page)
    out, last = [], 0
    for hid, a, b, stop in secs:
        if hid not in data:
            missing.append(hid)
            continue
        ins = section_end(page, stop)
        out.append(page[last:ins]); out.append(render(hid, data[hid], tips.get(hid, ()))); last = ins
    out.append(page[last:])
    page = ''.join(out)
    RV = {'algebra-solutions': 'review_algebra', 'algebra-theory': 'review_algebra', 'calculus-1': 'review_calculus'}
    if site in RV:          # מבחני חזרה: עמוד נפרד לפני קבצי הקורס
        import review
        page = re.sub(r'\n?\s*<!-- review:start -->.*?<!-- review:end -->\n?', '', page, flags=re.S)
        i = page.index('<section class="files-section"')
        rv_detail(site, RV[site])
        rv_html, rv_repl = review.section(render_one, mathify, RV[site])
        page = page[:i] + rv_html.lstrip('\n') + '\n    ' + page[i:]
        a = page.find('<!-- review-assets:start -->')
        if a != -1:
            page = page[:a] + page[page.index('<!-- review-assets:end -->') + len('<!-- review-assets:end -->\n'):]
        i = page.rindex('</body>')
        page = page[:i] + review.ASSETS + page[i:]
    page = separate_regions(page)
    if site in RV:
        for ph, x in rv_repl.items():
            page = page.replace(ph, x)
    page = tight_fences(page)
    a = page.find('<!-- samples-assets:start -->')
    if a != -1:
        page = page[:a] + page[page.index('<!-- samples-assets:end -->') + len('<!-- samples-assets:end -->\n'):]
    i = page.rindex('</body>')
    page = page[:i] + ASSETS + page[i:]
    page = re.sub(r'\n\s*<details class="fq">.*?</details>', '', page, flags=re.S)      # מתחת לכל קובץ תרגילים: איפה באתר כל שאלה וסעיף
    for fid in IX.get(site, {}):
        page = re.sub(rf'(<div class="file-doc"[^>]*id="file-{fid}".*?<div class="file-actions">.*?</div>)', lambda m: m[1] + qindex.filelist(site, fid, IX[site]), page, count=1, flags=re.S)
    return page, missing, len(secs) - len(missing)


def main():
    for site in SITES:
        p = os.path.join(ROOT, site, 'index.html')
        SITE[0] = site
        page, missing, n = apply(site, open(p, encoding='utf-8').read())
        page = R.fix_cols(R.fix_bars(put_detail(site, page)))
        import notebook; page = notebook.put(site, page)      # דף המחברת בסוף הפתרון
        open(p, 'w', encoding='utf-8').write(page)
        print(f'{site}: {n} sample questions' + (f'; missing: {missing}' if missing else ''))


if __name__ == '__main__':
    main()
