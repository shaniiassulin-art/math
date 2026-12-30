# -*- coding: utf-8 -*-
"""דף המחברת: בסוף כל פתרון - תמונה של הפתרון כמו שכותבים אותו במחברת ובמבחן.
התוכן: tools/notebook/{c,a}.txt.  "#שאלה", ואחריה שורות: טקסט עם $נוסחה$, "$$נוסחה$$" בשורה משלה,
"÷מחולק ; מחלק" (חילוק ארוך, מחושב כאן), "! תשובה" (במסגרת).
שימוש:  python3 tools/notebook.py  (כותב notebook/pages.json) ואז  node tools/notebook_images.js [regex]   -> <אתר>/nb-img/<שאלה>.webp + index.json"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SITE = {'calculus-1': 'c', 'algebra-solutions': 'a'}


def parse(site):
    out, k = {}, None
    for ln in open(os.path.join(HERE, 'notebook', SITE[site] + '.txt'), encoding='utf-8').read().split('\n'):
        if ln.startswith('#'):
            k = ln[1:].strip(); assert k not in out, k; out[k] = []
        elif ln.strip(): out[k].append(ln.strip())
    return out


def longdiv(a, b):
    """חילוק ארוך כמו בפתרונות של הקורס: המנה למעלה, המחלק מימין לקו, וכל חזקה בעמודה שלה"""
    import sympy as sp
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
        if x.startswith('!'): ans.append(re.sub(r'\$([^$]+)\$', r'$\\displaystyle \1$', x[1:].strip())); continue
        flush()
        if x.startswith('÷'): h += re.sub(r'\$[^$]+\$', lambda m: mathify(m[0]), longdiv(*x[1:].split(';')))
        elif re.fullmatch(r'\$\$.+\$\$', x): h += f'<div class="m">{mathify("$" + chr(92) + "displaystyle " + x[2:-2] + "$")}</div>'
        else:
            x = re.sub(r'(?<![\w$])([א-ת]{1,2}-\$[^$]+\$[.,]?)', r'<span class="nw">\1</span>', x)
            m = re.match(r'([א-ת])\.\s*(.*)$', x)
            h += f'<p class="sec"><b>{m[1]}.</b> {mathify(m[2])}</p>' if m else f'<p>{mathify(x)}</p>'
    flush(); return h


def put(site, page):
    """התמונה נכנסת אחרי התשובה, בתוך הפתרון"""
    page = re.sub(r'<!--nb-->.*?<!--/nb-->', '', page, flags=re.S)
    p = os.path.join(ROOT, site, 'nb-img', 'index.json')
    if site not in SITE or not os.path.exists(p): return page
    ix = json.load(open(p, encoding='utf-8')); from samples import div_end
    for k, (w, h) in ix['q'].items():
        i = page.find(f'<div class="sample-sol" id="{k}-sol"')
        assert i >= 0, k
        j = div_end(page, i) - len('</div>')
        page = page[:j] + (f'<!--nb--><figure class="nb"><figcaption>כך כותבים את זה במחברת ובמבחן</figcaption>'
                           f'<img src="nb-img/{k}.webp?v={ix["v"]}" width="{w // 2}" height="{h // 2}" loading="lazy" decoding="async" alt="דף מחברת עם הפתרון המלא, כמו שכותבים אותו במבחן"></figure><!--/nb-->') + page[j:]
    return page


if __name__ == '__main__':
    sys.path.insert(0, HERE); import samples as S
    json.dump({s: {k: html(v, S.mathify) for k, v in parse(s).items()} for s in SITE}, open(os.path.join(HERE, 'notebook', 'pages.json'), 'w', encoding='utf-8'), ensure_ascii=False)
