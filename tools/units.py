# -*- coding: utf-8 -*-
"""Adds explanation units (built from tools/units/<site>.py) to a site page, between markers.
   Run before tools/samples.py:  python3 tools/units.py"""
import html, importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import reminders as R
import selfcheck
import topic_graphs
import sample_src

_d = importlib.util.spec_from_file_location('diagrams_u', os.path.join(HERE, 'samples', 'diagrams.py'))
DIA = importlib.util.module_from_spec(_d); _d.loader.exec_module(DIA)

_s = importlib.util.spec_from_file_location('samples_u', os.path.join(HERE, 'samples.py'))
S = importlib.util.module_from_spec(_s); _s.loader.exec_module(S)

SITES = {'calculus-1': ['calculus_12', 'calculus_34', 'calculus_510', 'calculus_1113'], 'algebra-solutions': ['algebra_solutions_u', 'algebra_solutions_u2', 'algebra_solutions_u3'],
         'algebra-theory': ['algebra_theory_u', 'algebra_theory_u2', 'algebra_theory_u3', 'algebra_theory_u4', 'algebra_theory_u5', 'algebra_theory_u6']}


def step_li(st):
    """a step: text, or dict(t=text, more=[explanation lines in the visual formats])"""
    if isinstance(st, str):
        return f'        <li>{mathify(st)}</li>\n'
    more = S.render_lines(st.get('more', []))
    more = more.replace('</div><!--/flow--><div class="flow">', '<div class="fl-arr">↓</div>')
    return f'        <li>{mathify(st["t"])}<div class="step-more">{more}</div></li>\n'


def thm_box(title, ls):
    return (f'      <div class="box box-thm"><div class="box-title">{mathify(title)}</div>'
            + S.render_lines(ls) + '</div>\n')


def mathify(s):
    return re.sub(r'\$(.+?)\$', lambda g: R.mwrap(g.group(1)), s)


def disp(latex):
    return '<div class="formula">' + R.mwrap(latex, True) + '</div>'


def lines(ls):
    out = ''
    for x in ls:
        x = x.strip()
        if x.startswith('$$') and x.endswith('$$'):
            out += disp(x[2:-2])
        else:
            out += f'<p>{mathify(x)}</p>'
    return out


def warn_items(w):
    """the common mistakes as separate bullets: split on ';' (outside formulas), and on a sentence that starts a new mistake ('ול...', 'וב...', 'וגם:')"""
    if isinstance(w, (list, tuple)):
        return list(w)
    parts, buf, inm = [], '', False
    for ch in w:
        if ch == '$':
            inm = not inm
        if ch == ';' and not inm:
            parts.append(buf); buf = ''
        else:
            buf += ch
    parts.append(buf)
    out = []
    for p in parts:
        for q in re.split(r'(?<=\.) (?=ול|וב|וגם: )', p.strip()):
            q = q.strip()
            q = re.sub(r'^וגם:\s*', '', q)
            q = re.sub(r'^ו(?=ל|ב)', '', q)
            if q:
                out.append(q[:-1] if q.endswith('.') and q.count('.') == 1 and not q.endswith('..') else q)
    return out


def section(n, num, d, site=''):
    sid = f'ex{n}-{d["id"]}'
    h = f'\n      <h3 class="q" id="{sid}">{num}. {mathify(d["title"])}</h3>\n'
    h += f'      <div class="src-tag">📍 {html.escape(sample_src.topic_src(site, d["src"]))}</div>\n'
    h += f'      <div class="callout callout-id"><div class="callout-title"></div><p>{mathify(d["ident"])}</p></div>\n'
    h += topic_graphs.render(site, sid, mathify)      # 📈 גרף הרעיון
    for title, ls in d.get('defs', []):        # 📘 the definition itself (theory site)
        h += (f'      <div class="box box-def"><div class="box-title">{mathify(title)}</div>'
              + S.render_lines(ls) + '</div>\n')
    h += '      <div class="callout callout-steps"><div class="callout-title"></div><ol class="steps">\n'
    h += ''.join(step_li(st) for st in d['steps'])
    h += '      </ol></div>\n'
    for title, ls in d.get('thm', []):
        h += thm_box(title, ls)
    for title, ls in d.get('proofs', []):      # 🔍 why it is true - opens on click
        h += (f'      <details class="proof"><summary><span class="proof-name">{mathify(title)}</span></summary>'
              + S.render_lines(ls) + '</details>\n')
    for f in d.get('formula', []):
        for part in f.split('\\qquad'):
            if part.strip():
                h += '      ' + disp(part) + '\n'
    if d.get('table'):
        h += '      <table>\n        <tr><th scope="col">סוג</th><th scope="col">מתי</th></tr>\n'
        h += ''.join(f'        <tr><td><b>{a}</b></td><td>{mathify(b)}</td></tr>\n' for a, b in d['table'])
        h += '      </table>\n'
    if d.get('dia'):
        dg = DIA.diagram(d['dia'][4:] if d['dia'].startswith('svg:') else d['dia'])
        if d.get('dia_cap'):
            dg = dg.replace('</div><!--/dia-->', f'<div class="dia-cap">{mathify(d["dia_cap"])}</div></div><!--/dia-->', 1)
        h += '      ' + dg + '\n'
    if d.get('ex'):
        h += '      ' + lines(d['ex']) + '\n'
    items = ''.join(f'<li>{mathify(w)}</li>' for w in warn_items(d['warn']))
    h += f'      <div class="callout callout-warn">\n        <div class="callout-title">טעויות נפוצות</div>\n        <ul class="warn-list">{items}</ul>\n      </div>\n'
    h += f'      <div class="callout callout-check"><div class="callout-title"></div><p>{mathify(d["check"])}</p></div>\n'
    return h


HOME_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linejoin="round"><path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/></svg>')
COURSE = {'calculus-1': 'חדו״א 1', 'algebra-solutions': 'אלגברה לינארית · תרגול', 'algebra-theory': 'אלגברה לינארית · חומר'}


def unit(u, site='', prev=None, nxt=None, total=0):
    """יחידה: כותרת עריכתית (פירורי לחם, "יחידה N מתוך M", כותרת, מה לומדים, מפת החלקים), החלקים ברצף, ובסוף מעבר ליחידה הקודמת/הבאה"""
    n = u['n']
    b = u.get('badge', n)
    dt = f' data-toc="{html.escape(u["toc"])}"' if u.get('toc') else ''
    course = html.escape(COURSE.get(site, ''))
    of = f' מתוך {total}' if total else ''
    h = (f'\n    <section class="exercise" id="ex{n}"{dt}>\n'
         f'      <header class="ex-header unit-head">\n'
         f'        <nav class="crumbs" aria-label="מיקום בקורס"><a href="../" class="crumb-home" aria-label="AllMath - דף הבית">{HOME_SVG}</a><span aria-hidden="true">‹</span>'
         f'<a href="#intro">{course}</a><span aria-hidden="true">‹</span><span aria-current="location">יחידה {b}</span></nav>\n'
         f'        <p class="unit-kicker"><span class="ex-badge">{b}</span><span class="unit-of">יחידה {b}{of}</span></p>\n'
         f'        <h2 class="ex-title">{html.escape(u["title"])}</h2>\n      </header>\n'
         f'      <div class="unit-goal"><p class="unit-goal-h">מטרת היחידה</p><p class="ex-intro">{html.escape(u["intro"])}</p></div>\n')
    if len(u['parts']) > 1:
        h += '      <nav class="unit-map" aria-label="מבט כללי על היחידה"><p class="unit-map-h">מבט כללי</p><ol>'
        for pi, (pt, sc) in enumerate(u['parts'], 1):
            m = re.match(r'^(חלק\s*\d+)\s*[-–:]\s*(.+)$', pt)
            lab, ttl = (m.group(1), m.group(2)) if m else (f'חלק {pi}', pt)
            h += (f'<li class="um-{(pi - 1) % 4}"><a href="#ex{n}-p{pi}"><span class="um-n">{html.escape(lab)}</span>'
                  f'<span class="um-t">{html.escape(ttl)}</span><span class="um-c">{"נושא אחד" if len(sc) == 1 else f"{len(sc)} נושאים"}</span></a></li>')
        h += '</ol></nav>\n'
    toc = (f'<li class="toc-group"><details class="toc-details" id="details-{n}"><summary><a href="#ex{n}" class="top-link" data-ex="{n}">'
           f'<span class="num">{u.get("badge", n)}</span><span>{html.escape(u["short"])}</span></a></summary><ul class="sub-toc">\n')
    num = 0
    for pi, (ptitle, secs) in enumerate(u['parts'], 1):
        h += f'\n      <h2 class="part-title" id="ex{n}-p{pi}">{html.escape(ptitle)}</h2>\n'
        toc += f'<li class="toc-part-li"><a href="#ex{n}-p{pi}" class="toc-part-link" data-ex="{n}">{html.escape(ptitle)}</a></li>\n'
        for d in secs:
            num += 1
            h += section(n, num, d, site)
            toc += f'<li><a href="#ex{n}-{d["id"]}" data-ex="{n}">{num}. {mathify(d["title"])}</a></li>\n'
    h += f'\n      <div class="summary-sheet">\n        <div class="summary-sheet-title">{u.get("sum_title", f"✅ סיכום תרגיל {n} - דף נוסחאות מחשבתי")}</div>\n'
    h += ''.join(f'        <p><b>{mathify(a)}:</b> {mathify(b)}</p>\n' for a, b in u['summary'])
    h += '      </div>\n'
    h += (f'\n      <div class="key-idea">\n        <h4>{u.get("key_title", f"💡 הדבר שהכי חשוב להבין מכל תרגיל {n}")}</h4>\n        <p>{mathify(u["key"])}</p>\n      </div>\n'
          + selfcheck.render(site, n, mathify) + pager(prev, nxt) +
          '      <div class="end-of-exercise"></div>\n    </section>\n')
    toc += '</ul></details></li>\n'
    return h, toc


def pager(prev, nxt):
    def a(u, rel, arrow):
        if not u: return '<span></span>'
        b = u.get('badge', u['n'])
        return (f'<a href="#ex{u["n"]}" rel="{rel}" class="pager-{rel}"><span class="pager-k">{arrow}</span>'
                f'<span class="pager-t">{html.escape(u.get("short") or u["title"])}</span></a>')
    return ('      <nav class="unit-pager" aria-label="מעבר בין יחידות">' + a(prev, 'prev', '→ היחידה הקודמת')
            + a(nxt, 'next', 'היחידה הבאה ←') + '</nav>\n')


def put(page, start, end, block, anchor):
    if start in page:
        a = page.index(start); b = page.index(end) + len(end)
        return page[:a] + start + block + end + page[b:]
    i = page.index(anchor)
    return page[:i] + start + block + end + '\n' + page[i:]


def _drop_old(page, n):
    """remove a unit that is written directly in the page (outside the markers) - it is rebuilt from the data"""
    a0 = page.find('<!-- units:start -->')
    m = re.search(rf'\n?\s*<section class="exercise" id="ex{n}"[^>]*>', page)
    if m and (a0 == -1 or m.start() < a0):
        end = page.index('</section>', m.start()) + len('</section>')
        # the section may contain nested <section>? (no) - but make sure we stop at its own end
        page = page[:m.start()] + page[end:]
    t0 = page.find('<!-- units-toc:start -->')
    m = re.search(rf'<li class="toc-group">\s*<details class="toc-details" id="details-{n}">.*?</details>\s*</li>\n?', page, re.S)
    if m and (t0 == -1 or m.start() < t0):
        page = page[:m.start()] + page[m.end():]
    return page


def apply(site, page):
    units = []
    for name in SITES[site]:
        spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, 'units', name + '.py'))
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        units += mod.UNITS
    units.sort(key=lambda u: u['n'])
    for u in units:
        page = _drop_old(page, u['n'])
    body, toc = '', ''
    for i, u in enumerate(units):
        h, t = unit(u, site, units[i - 1] if i else None, units[i + 1] if i + 1 < len(units) else None, len(units))
        body += h; toc += t
    page = put(page, '<!-- units:start -->', '<!-- units:end -->', body + '\n    ', '<!-- files-section:start -->')
    page = put(page, '<!-- units-toc:start -->\n', '<!-- units-toc:end -->', toc, '    <!-- files-toc:start -->')
    return page


def main():
    for site in SITES:
        p = os.path.join(ROOT, site, 'index.html')
        page = open(p, encoding='utf-8').read()
        new = apply(site, page)
        if new != page:
            open(p, 'w', encoding='utf-8').write(new)
        print(site, 'units:', len(re.findall(r'<section class="exercise"', new)))


if __name__ == '__main__':
    main()
