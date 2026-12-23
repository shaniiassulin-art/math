# -*- coding: utf-8 -*-
"""גרף רעיון לכל נושא שבו ציור עוזר להבין. מוצג אחרי "איך מזהים", לפני שלבי הפתרון (tools/units.py).
G['<אתר>']['ex5-s1'] = (פונקציה שמחזירה SVG, כיתוב עם $נוסחאות$, תיאור לקורא מסך)"""
import importlib.util, math, os

_s = importlib.util.spec_from_file_location('diagrams_g', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'samples', 'diagrams.py'))
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
INK, BLUE, PURPLE, GREEN, ORANGE, RED, GREY = D.INK, D.BLUE, D.PURPLE, D.GREEN, D.ORANGE, D.RED, D.GREY
E = math.e
G = {'calculus-1': {}, 'algebra-solutions': {}, 'algebra-theory': {}}


class P(D.Plot):
    """מערכת צירים + תוויות עם הילה לבנה (קריאות גם מעל קו) + שטח צבוע"""
    def lab(self, x, y, s, dx=0, dy=0, anchor='middle', size=13, color=INK, heb=False, it=True):
        n = len(self.el); self.txt(x, y, s, dx, dy, anchor, size, color, it and not heb, heb, heb)
        self.el[n] = self.el[n].replace('<text ', '<text paint-order="stroke" stroke="#FFFFFF" stroke-width="3.5" stroke-linejoin="round" ', 1)

    def area(self, f, a, b, color=BLUE, g=lambda x: 0, o=.18, n=120):
        c = lambda y: max(self.y0, min(self.y1, y))
        xs = [a + (b - a) * k / n for k in range(n + 1)]
        pts = [(x, c(f(x))) for x in xs] + [(x, c(g(x))) for x in reversed(xs)]
        self.add('<path d="M' + ' L'.join(f'{self.X(x):.1f},{self.Y(y):.1f}' for x, y in pts) + f' Z" fill="{color}" fill-opacity="{o}" stroke="none"/>')

    def drop(self, x, y, color=GREY):
        self.seg((x, 0), (x, y), color, 1.2, True)

    def left(self, x, y, color=GREY):
        self.seg((0, y), (x, y), color, 1.2, True)

    def poly(self, pts, color=BLUE, o=.18):
        self.add('<path d="M' + ' L'.join(f'{self.X(x):.1f},{self.Y(y):.1f}' for x, y in pts) + f' Z" fill="{color}" fill-opacity="{o}" stroke="{color}" stroke-width="1.4"/>')


def ax(x0, x1, y0, y1, w=320, h=210, ticks=None, yticks=None, xl='x', yl='y', pad=22):
    """מידות קבועות בפיקסלים: הציר האנכי נמתח לפי h"""
    s = (w - 2 * pad) / (x1 - x0)
    p = P(x0, x1, y0, y1, w=w, pad=pad, ys=(h - 2 * pad) / (y1 - y0) / s)
    p.axes(xl, yl, ticks, yticks)
    return p


def side(*ps):
    """כמה מערכות צירים זו לצד זו. הראשונה - מימין (כיוון הקריאה)"""
    gap, x, out, h = 14, 0, '', max(q.h for q in ps)
    for q in reversed(ps):
        s = q.svg('')
        out += f'<g transform="translate({x},0)">' + s[s.index('>') + 1:-6] + '</g>'
        x += q.w + gap
    return f'<svg viewBox="0 0 {x - gap} {h:.0f}" role="img" aria-label="" direction="ltr" xmlns="http://www.w3.org/2000/svg">{out}</svg>'


def one(p): return p.svg('')


def g(site, sid, cap, leg=None):
    def deco(fn):
        G[site][sid] = (fn, cap, leg)
        return fn
    return deco


C, AS, AT = 'calculus-1', 'algebra-solutions', 'algebra-theory'


# ================= חדו״א: יחידות 1-3 =================
@g(C, 'ex1-s16', 'הזמן שמחפשים הוא שיעור ה-$x$ של נקודת החיתוך בין גרף המודל לקו האופקי של הערך הנתון. לכן פותרים $f(t)=K$.')
def _():
    p = ax(-.4, 6, -.5, 5, ticks=[(3.3, 't₀')], yticks=[(3, 'K')], xl='t'); f = lambda t: 4.3 * (1 - math.exp(-.363 * t))
    p.curve(f, 0, 5.7); p.seg((0, 3), (5.7, 3), ORANGE, 1.6, True); p.drop(3.3, 3); p.dot(3.3, 3, ORANGE); p.lab(5.2, f(5.2), 'f(t)', dy=-9, color=BLUE)
    return one(p)


@g(C, 'ex2-s6', 'עולה ממש: כל שתי נקודות עם $x_1<x_2$ נותנות $f(x_1)<f(x_2)$. ההוכחה היא בדיוק המעבר הזה, לנקודות כלליות ולא למספרים.')
def _():
    p = ax(-.6, 6, -.6, 5, ticks=[(1.5, 'x₁'), (4, 'x₂')]); f = lambda x: .12 * x * x + .4 * x + .3
    p.curve(f, 0, 5.6)
    for x, n in ((1.5, 'f(x₁)'), (4, 'f(x₂)')):
        p.drop(x, f(x)); p.left(x, f(x)); p.dot(x, f(x), PURPLE); p.lab(0, f(x), n, dx=6, dy=-6, anchor='start', color=PURPLE)
    return one(p)


@g(C, 'ex3-s2', 'הגרף של $\\frac{x^2-4}{x-2}$ הוא הישר $x+2$ עם חור ב-$x=2$. הצמצום לא משנה את הגבול, כי הגבול לא תלוי בנקודה עצמה: הוא 4.')
def _():
    p = ax(-2.6, 4.4, -1, 6.4, ticks=[(2, '2')], yticks=[(4, '4')]); p.curve(lambda x: x + 2, -2.5, 4.2)
    p.drop(2, 4); p.left(2, 4); p.seg((.7, 3.35), (1.7, 4.35), ORANGE, 2, arrow=True); p.seg((3.5, 4.85), (2.45, 3.8), ORANGE, 2, arrow=True); p.dot(2, 4, BLUE, 5, True)
    return one(p)


@g(C, 'ex3-s9', 'שלושת המקרים לפי החזקות: מונה קטן יותר - הגבול 0; חזקות שוות - יחס המקדמים המובילים; מונה גדול יותר - אינסוף.',
   [(GREEN, D.L('x/(x²+1) → 0')), (BLUE, D.L('2x²/(x²+1) → 2')), (RED, D.L('x³/(x²+1) → ∞'))])
def _():
    p = ax(-.6, 9, -.6, 5, yticks=[(2, '2')]); p.seg((0, 2), (8.7, 2), GREY, 1.2, True)
    p.curve(lambda x: x / (x * x + 1), 0, 8.7, GREEN); p.curve(lambda x: 2 * x * x / (x * x + 1), 0, 8.7, BLUE); p.curve(lambda x: x ** 3 / (x * x + 1), 0, 8.7, RED)
    return one(p)


@g(C, 'ex3-s10', '$\\sqrt{x^2+4x}$ ו-$x$ שואפים שניהם לאינסוף, אבל המרחק האנכי ביניהם מתקרב ל-2. את המרחק הזה מוצאים בכפל בצמוד.')
def _():
    p = ax(-.6, 8, -.6, 10); f = lambda x: math.sqrt(x * x + 4 * x)
    p.curve(f, 0, 7.8, BLUE); p.curve(lambda x: x, 0, 7.8, PURPLE)
    for x in (2, 4, 6): p.seg((x, x), (x, f(x)), ORANGE, 2)
    p.lab(6, 7, '≈ 2', dx=8, dy=2, anchor='start', color=ORANGE); p.lab(3.4, f(3.4), '√(x²+4x)', dx=-6, dy=-8, anchor='end', color=BLUE); p.lab(4.7, 4.7, 'x', dx=10, dy=12, color=PURPLE)
    return one(p)


@g(C, 'ex3-s11', 'בגרף של $\\frac{x}{\\sqrt{x^2+1}}$ הגבול באינסוף הוא 1, ובמינוס אינסוף $-1$. הסימן מתהפך כי $\\sqrt{x^2}=-x$ כש-$x$ שלילי.')
def _():
    p = ax(-6, 6, -1.6, 1.6, h=170); p.lab(0, 1, '1', dx=-7, dy=-5, anchor='end', size=12, color=GREY, it=False); p.seg((-6, 1), (5.8, 1), GREY, 1.2, True); p.seg((-6, -1), (5.8, -1), GREY, 1.2, True)
    p.lab(0, -1, '−1', dx=8, dy=15, anchor='start', size=12, color=GREY, it=False); p.curve(lambda x: x / math.sqrt(x * x + 1), -5.9, 5.7); return one(p)


@g(C, 'ex3-s12', 'הבסיס הגדול מנצח: $3^x$ גדל הרבה יותר מהר מ-$2^x$, ולכן מחלקים בו. מה שנשאר, $\\left(\\frac{2}{3}\\right)^x$, שואף ל-0.',
   [(RED, D.L('3ˣ')), (BLUE, D.L('2ˣ')), (GREEN, D.L('(2/3)ˣ'))])
def _():
    p = ax(-2, 3.4, -1, 14); p.curve(lambda x: 3 ** x, -1.9, 3.3, RED); p.curve(lambda x: 2 ** x, -1.9, 3.3, BLUE); p.curve(lambda x: (2 / 3) ** x, -1.9, 3.3, GREEN); return one(p)


@g(C, 'ex3-s14', 'הגרף מתקרב לקו $y=L$ כמה שרוצים, ולא מגיע אליו באף זמן סופי. $L$ הוא ערך הגבול של המודל, לא ערך שמתקבל.')
def _():
    p = ax(-.5, 8, -.5, 5, yticks=[(4, 'L')], xl='t'); f = lambda t: 4 - 3 * math.exp(-.55 * t)
    p.seg((0, 4), (7.7, 4), ORANGE, 1.6, True); p.curve(f, 0, 7.6); p.lab(1.6, f(1.6), 'f(t)', dx=12, dy=14, color=BLUE); return one(p)


# ================= יחידה 5 =================
@g(C, 'ex5-s1', 'הפונקציה רציפה, מתחילה מתחת לציר ומסתיימת מעליו - ולכן היא חייבת לחתוך אותו לפחות פעם אחת. הנקודה $c$ היא הפתרון.')
def _():
    p = ax(-.5, 6, -3, 3.4, ticks=[(5, 'b')]); p.lab(1, 0, 'a', dy=-7, size=12, color=GREY, it=False); f = lambda x: .06 * (x - 3.1) ** 3 + .9 * (x - 3.1)
    p.curve(f, 1, 5); p.drop(1, f(1)); p.drop(5, f(5)); p.dot(1, f(1), RED); p.dot(5, f(5), GREEN); p.dot(3.1, 0, ORANGE)
    p.lab(3.1, 0, 'c', dx=9, dy=17, color=ORANGE); p.lab(1, f(1), 'f(a) &lt; 0', dx=9, dy=8, anchor='start', color=RED); p.lab(5, f(5), 'f(b) &gt; 0', dx=-9, dy=2, anchor='end', color=GREEN); return one(p)


@g(C, 'ex5-s2', 'בכל שלב בודקים את האמצע $m$ ושומרים את החצי שבקצותיו סימנים מנוגדים. אורך הקטע מתחלק ב-2, והשורש תמיד בפנים.')
def _():
    p = ax(-.4, 6, -4.6, 3.4, h=240, ticks=[]); f = lambda x: .5 * (x - 2.2) * (x + 1) / 2.2
    p.curve(f, .4, 5.4); p.dot(2.2, 0, ORANGE)
    for k, (a, b) in enumerate(((1, 5), (1, 3), (2, 3))):
        y = -1.7 - k * .95; p.seg((a, y), (b, y), PURPLE, 5); m = (a + b) / 2
        p.dot(m, y, ORANGE, 3.5); p.lab(m, y, 'm', dx=0, dy=-7, size=12, color=ORANGE); p.lab(5.3, y, str(k + 1), dx=8, dy=5, color=GREY, it=False)
    p.seg((2.2, 0), (2.2, -4.2), GREY, 1.1, True); return one(p)


@g(C, 'ex5-s3', 'מימין: בקטע סגור יש תמיד מקסימום ומינימום. משמאל: בקטע פתוח הפונקציה מתקרבת לערך בקצה, אבל אין נקודה שמקבלת אותו.')
def _():
    f = lambda x: 1 + .5 * x + .9 * math.sin(1.5 * x); a = ax(-.4, 5.3, -.5, 4.2, 170, 180, ticks=[(.6, 'a'), (4.1, 'b')], pad=16)
    a.curve(f, .6, 4.1); mx, mn = max((f(.6 + k * .01), .6 + k * .01) for k in range(351)), min((f(.6 + k * .01), .6 + k * .01) for k in range(351))
    a.dot(.6, f(.6), BLUE, 3.5); a.dot(4.1, f(4.1), BLUE, 3.5); a.dot(mx[1], mx[0], GREEN); a.dot(mn[1], mn[0], RED); a.lab(mx[1], mx[0], 'max', dy=-9, color=GREEN, size=12); a.lab(mn[1], mn[0], 'min', dy=18, color=RED, size=12)
    b = ax(-.4, 5.3, -.5, 4.2, 170, 180, ticks=[(.6, 'a'), (4.1, 'b')], pad=16); h = lambda x: .5 + .75 * x; b.curve(h, .6, 4.1, BLUE); b.dot(.6, h(.6), BLUE, 4.5, True); b.dot(4.1, h(4.1), BLUE, 4.5, True)
    a.lab(2.2, 4.2, '[a, b]', dy=6, size=12, color=GREY, it=False); b.lab(2.2, 4.2, '(a, b)', dy=6, size=12, color=GREY, it=False); return side(a, b)


@g(C, 'ex5-s4', 'השיפוע של הישר החותך הוא $\\frac{f(x+h)-f(x)}{h}$. כש-$h\\to 0$ הנקודה השנייה מתקרבת, והחותך הופך למשיק - שהשיפוע שלו הוא $f\'(x)$.',
   [(ORANGE, 'משיק'), (PURPLE, 'חותך')])
def _():
    p = ax(-.5, 5, -1, 6.4, h=230, ticks=[(1.5, 'x'), (3.7, 'x+h')]); f = lambda x: .35 * x * x + .4
    p.curve(f, 0, 4.1); a, b = 1.5, 3.7; m = (f(b) - f(a)) / (b - a); p.curve(lambda x: f(a) + m * (x - a), .6, 4.4, PURPLE, 1.8); m2 = .7 * a; p.curve(lambda x: f(a) + m2 * (x - a), .2, 4.6, ORANGE, 2)
    p.seg((a, f(a)), (b, f(a)), GREY, 1.2, True); p.seg((b, 0), (b, f(b)), GREY, 1.2, True); p.drop(a, f(a)); p.lab(2.6, f(a), 'h', dy=15, color=GREY); p.dot(a, f(a), BLUE); p.dot(b, f(b), BLUE); return one(p)


@g(C, 'ex5-s5', 'מימין: מעבר חלק, שיפוע אחד משני הצדדים - גזירה. משמאל: "שפיץ", השיפוע משמאל $-1$ ומימין $1$ - רציפה ולא גזירה.')
def _():
    a = ax(-2.2, 2.2, -.7, 3, 170, 170, pad=14); a.curve(lambda x: .6 * x * x, -2.1, 2.1); a.seg((-1.5, 0), (1.5, 0), ORANGE, 3); a.dot(0, 0, GREEN)
    b = ax(-2.2, 2.2, -.7, 3, 170, 170, pad=14); b.curve(abs, -2.1, 2.1); b.dot(0, 0, RED); b.lab(-1.2, 1.2, '−1', dx=-6, dy=16, color=RED, it=False, anchor='end'); b.lab(1.2, 1.2, '1', dx=8, dy=16, color=RED, it=False, anchor='start'); return side(a, b)


# ================= יחידה 6 =================
@g(C, 'ex6-s1', 'המשיק עובר דרך נקודת ההשקה $(x_0,f(x_0))$, והשיפוע שלו הוא $f\'(x_0)$. שני הנתונים האלה מספיקים למשוואת הישר.')
def _():
    p = ax(-.6, 5.4, -1, 5, ticks=[(3, 'x₀')]); f = lambda x: 3.4 - .5 * (x - 1.4) ** 2 + .16 * (x - 1.4) ** 3 + .4; d = lambda x: -(x - 1.4) + .48 * (x - 1.4) ** 2
    p.curve(f, -.4, 5); p.curve(lambda x: f(3) + d(3) * (x - 3), 1.1, 5, ORANGE); p.drop(3, f(3)); p.left(3, f(3)); p.dot(3, f(3), PURPLE); p.lab(0, f(3), 'f(x₀)', dx=6, dy=-6, anchor='start', color=PURPLE); return one(p)


@g(C, 'ex6-s4', 'הגרף של $\\arctan x$: תלול ליד 0 (שיפוע 1) ומשתטח בקצוות - בדיוק מה שאומרת הנגזרת $\\frac{1}{1+x^2}$.',
   [(BLUE, D.L('arctan x')), (ORANGE, D.L('1/(1+x²)'))])
def _():
    p = ax(-6, 6, -2, 2, h=180); p.lab(0, math.pi / 2, 'π/2', dx=-7, dy=-5, anchor='end', size=12, color=GREY, it=False); p.seg((-6, math.pi / 2), (5.7, math.pi / 2), GREY, 1.1, True); p.seg((-6, -math.pi / 2), (5.7, -math.pi / 2), GREY, 1.1, True)
    p.curve(math.atan, -5.9, 5.7); p.curve(lambda x: 1 / (1 + x * x), -5.9, 5.7, ORANGE, 1.8, dash=True); return one(p)


@g(C, 'ex6-s5', 'הנגזרת היא קצב השינוי ברגע מסוים: משיק תלול - הגודל משתנה מהר, משיק כמעט אופקי - משתנה לאט, ומשיק יורד - קצב שלילי.')
def _():
    p = ax(-.4, 7, -.6, 5, xl='t'); f = lambda t: 1.9 * t * math.exp(-.0) * math.exp(-.42 * t) * 1.75; d = lambda t: (f(t + 1e-4) - f(t - 1e-4)) / 2e-4
    p.curve(f, 0, 6.7)
    for t, c, w in ((.55, GREEN, .55), (2.38, ORANGE, 1), (4.6, RED, 1)): p.seg((t - w, f(t) - d(t) * w), (t + w, f(t) + d(t) * w), c, 2.4); p.dot(t, f(t), c, 4)
    p.lab(.55, f(.55), 'f′ &gt; 0', dx=12, dy=12, anchor='start', color=GREEN); p.lab(2.38, f(2.38), 'f′ = 0', dy=-9, color=ORANGE); p.lab(4.6, f(4.6), 'f′ &lt; 0', dx=10, dy=-10, anchor='start', color=RED); return one(p)


@g(C, 'ex6-s6', 'הגרף של $f^{-1}$ הוא השיקוף של $f$ בישר $y=x$. השיקוף מחליף בין האופקי לאנכי, ולכן השיפוע הופך מ-$m$ ל-$\\frac{1}{m}$.',
   [(BLUE, D.L('f')), (GREEN, D.L('f⁻¹'))])
def _():
    p = ax(-1.2, 5, -1.2, 5, w=260, h=260); f = lambda x: .3 * x * x + .5; p.curve(lambda x: x, -1.1, 4.8, GREY, 1.2, dash=True)
    p.curve(f, 0, 3.8); p.curve(lambda y: math.sqrt((y - .5) / .3), .5, 4.8, GREEN); a = 3.35; m = .6 * a; b = f(a)
    p.seg((a - .5, b - .5 * m), (a + .5, b + .5 * m), ORANGE, 2); p.seg((b - .5 * m, a - .5), (b + .5 * m, a + .5), ORANGE, 2); p.dot(a, b, BLUE); p.dot(b, a, GREEN); p.lab(a, b, 'm', dx=-12, dy=-6, color=ORANGE); p.lab(b, a, '1/m', dx=4, dy=20, color=ORANGE); return one(p)


# ================= יחידה 7 =================
@g(C, 'ex7-s1', 'המקסימום והמינימום נמצאים בנקודה קריטית או בקצה. כאן המקסימום בקצה $b$ והמינימום בנקודה קריטית - לכן בודקים את כולם.')
def _():
    p = ax(-.4, 5.6, -.6, 5, ticks=[(.6, 'a'), (5, 'b')]); f = lambda x: .3 * (x - 1.4) ** 3 - 1.05 * (x - 1.4) ** 2 + 3; h = lambda x: f(x)
    p.curve(f, .6, 5); q = 1.4 + 2.1 / .9; p.dot(.6, f(.6), GREY); p.dot(1.4, 3, ORANGE); p.dot(q, f(q), RED); p.dot(5, f(5), GREEN)
    p.lab(5, f(5), 'max', dx=-10, dy=-4, anchor='end', color=GREEN); p.lab(q, f(q), 'min', dy=19, color=RED); p.lab(1.4, 3, 'f′ = 0', dy=-10, color=ORANGE); p.drop(.6, f(.6)); p.drop(5, f(5)); return one(p)


@g(C, 'ex7-s2', 'הפונקציה יוצאת מגובה מסוים וחוזרת אליו. בדרך היא חייבת להסתובב, ובנקודת הסיבוב $c$ המשיק אופקי: $f\'(c)=0$.')
def _():
    p = ax(-.4, 5.6, -.6, 4.6, ticks=[(.8, 'a'), (2.8, 'c'), (4.8, 'b')]); f = lambda x: 3.6 - .55 * (x - 2.8) ** 2
    p.seg((.8, f(.8)), (4.8, f(4.8)), GREY, 1.3, True); p.curve(f, .8, 4.8); p.seg((1.6, 3.6), (4, 3.6), ORANGE, 2.4); p.drop(2.8, 3.6)
    for x, c in ((.8, PURPLE), (4.8, PURPLE), (2.8, ORANGE)): p.drop(x, f(x)); p.dot(x, f(x), c)
    p.lab(1.9, f(4.8), 'f(a) = f(b)', dx=0, dy=16, anchor='middle', color=PURPLE, size=12); return one(p)


def _lag(tl, t0, xl):
    p = ax(-.4, 5.6, -.6, 5, ticks=tl, xl=xl); f = lambda x: 2.1 * math.sqrt(x); a, b = .5, 5; m = (f(b) - f(a)) / (b - a); c = (1.05 / m) ** 2
    p.curve(f, a, b); p.seg((a, f(a)), (b, f(b)), PURPLE, 2); p.seg((c - 1.5, f(c) - 1.5 * m), (c + 1.5, f(c) + 1.5 * m), ORANGE, 2.2); p.drop(c, f(c)); p.dot(a, f(a), PURPLE); p.dot(b, f(b), PURPLE); p.dot(c, f(c), ORANGE); p.lab(c, 0, 'c', dy=17, color=ORANGE); return one(p)


G[C]['ex7-s3'] = (lambda: _lag([(.5, 'a'), (5, 'b')], 0, 'x'), 'יש נקודה $c$ שבה המשיק מקביל למיתר שמחבר את הקצוות: $f\'(c)=\\frac{f(b)-f(a)}{b-a}$. אם חוסמים את $f\'$, חוסמים גם את ההפרש.', [(PURPLE, 'מיתר'), (ORANGE, 'משיק מקביל')])
G[C]['ex7-s4'] = (lambda: _lag([(.5, 't₁'), (5, 't₂')], 0, 't'), 'גרף של דרך לפי זמן: שיפוע המיתר הוא המהירות הממוצעת, ושיפוע המשיק הוא המהירות ברגע. ברגע $c$ כלשהו השתיים שוות.', [(PURPLE, 'מהירות ממוצעת'), (ORANGE, 'מהירות רגעית')])


@g(C, 'ex7-s5', 'למעלה $f$ ולמטה $f\'$: כש-$f\'$ מעל הציר $f$ עולה, וכש-$f\'$ מתחתיו $f$ יורדת. במקום שבו $f\'$ מחליפה סימן יש ל-$f$ קיצון.',
   [(BLUE, D.L('f')), (ORANGE, D.L('f′'))])
def _():
    f = lambda x: (x ** 3 / 3 - x) * 1.6; d = lambda x: x * x - 1; a = ax(-2.4, 2.4, -2, 2, 300, 150, pad=14); b = ax(-2.4, 2.4, -1.8, 2.6, 300, 140, ticks=[(-1, '−1'), (1, '1')], pad=14)
    a.curve(f, -2.2, 2.2); a.dot(-1, f(-1), GREEN); a.dot(1, f(1), RED); a.lab(-1, f(-1), 'max', dy=-9, color=GREEN, size=12); a.lab(1, f(1), 'min', dy=18, color=RED, size=12)
    b.area(d, -2, -1, GREEN); b.area(d, -1, 1, RED); b.area(d, 1, 2, GREEN); b.curve(d, -1.95, 1.95, ORANGE)
    A, B = a.svg(''), b.svg(''); A, B = A[A.index('>') + 1:-6], B[B.index('>') + 1:-6]
    v = ''.join(f'<line x1="{a.X(x):.1f}" y1="{a.Y(f(x)):.1f}" x2="{a.X(x):.1f}" y2="{a.h + b.Y(0):.1f}" stroke="{GREY}" stroke-dasharray="4 4"/>' for x in (-1, 1))
    return f'<svg viewBox="0 0 300 {a.h + b.h:.0f}" role="img" aria-label="" direction="ltr" xmlns="http://www.w3.org/2000/svg">{v}{A}<g transform="translate(0,{a.h:.0f})">{B}</g></svg>'


@g(C, 'ex7-s6', 'מעבירים הכול לצד אחד: $g=0$. אם המינימום של $g$ מעל הציר - אין פתרון; על הציר - אחד; ומתחתיו (כשהגרף עולה משני הצדדים) - שניים.',
   [(RED, 'אין פתרון'), (ORANGE, 'פתרון אחד'), (GREEN, 'שני פתרונות')])
def _():
    p = ax(-.6, 5.4, -1.6, 4); q = lambda c: (lambda x: .8 * (x - 2.4) ** 2 + c)
    for c, col in ((1, RED), (0, ORANGE), (-1, GREEN)): p.curve(q(c), .5, 4.7, col); p.dot(2.4, c, col, 3.5)
    r = math.sqrt(1 / .8); p.dot(2.4 - r, 0, GREEN); p.dot(2.4 + r, 0, GREEN); return one(p)


@g(C, 'ex7-s7', 'דוגמה: $e^x\\ge 1+x$. ההפרש $g(x)=e^x-1-x$ הוא המרחק בין הגרפים. המינימום שלו הוא 0 (ב-$x=0$), ולכן הוא אף פעם לא שלילי.',
   [(BLUE, D.L('eˣ')), (PURPLE, D.L('1+x'))])
def _():
    p = ax(-2.4, 2, -1.6, 5); p.area(math.exp, -2.3, 1.55, ORANGE, lambda x: 1 + x, .16); p.curve(math.exp, -2.3, 1.6); p.curve(lambda x: 1 + x, -2.3, 1.9, PURPLE); p.dot(0, 1, ORANGE); return one(p)


# ================= יחידה 8 =================
@g(C, 'ex8-s1', 'שלוש נקודות קריטיות, מימין לשמאל: מינימום עם $f\'=0$; "שפיץ" שבו הנגזרת לא קיימת ועדיין יש מינימום; ו-$f\'=0$ בלי קיצון, כי הסימן לא מתחלף.')
def _():
    out = []
    for f, c in ((lambda x: x * x, GREEN), (lambda x: 1.3 * abs(x), GREEN), (lambda x: x ** 3, RED)):
        a = ax(-1.6, 1.6, -1.6, 2.4, 112, 150, pad=8, xl='', yl=''); a.curve(f, -1.5, 1.5); a.dot(0, 0, c, 4); out.append(a)
    return side(*out)


@g(C, 'ex8-s2', 'שתי הפונקציות מתאפסות באותה נקודה. קרוב אליה כל אחת כמעט ישר, ולכן היחס בין הגבהים הוא היחס בין השיפועים: $\\frac{f}{g}\\to\\frac{f\'}{g\'}$.',
   [(BLUE, D.L('f')), (GREEN, D.L('g'))])
def _():
    p = ax(-.8, 4.4, -.8, 4.4, ticks=[(1, 'a')]); f = lambda x: 1.5 * (x - 1) - .12 * (x - 1) ** 2; h = lambda x: .6 * (x - 1) + .06 * (x - 1) ** 2
    p.curve(f, .5, 4); p.curve(h, .2, 4.2, GREEN); p.curve(lambda x: 1.5 * (x - 1), .5, 3.9, GREY, 1.2, dash=True); p.curve(lambda x: .6 * (x - 1), .2, 4.2, GREY, 1.2, dash=True)
    x = 2.6; p.seg((x, 0), (x, h(x)), GREEN, 2.4); p.seg((x + .08, 0), (x + .08, f(x)), BLUE, 2.4); p.dot(1, 0, ORANGE); return one(p)


@g(C, 'ex8-s3', '$\\frac{x+\\sin x}{x}$ מתנדנדת ומתכנסת ל-1, למרות שמנת הנגזרות $1+\\cos x$ מתנדנדת לנצח בין 0 ל-2. כאן פשוט מחלקים ב-$x$.',
   [(BLUE, D.L('(x + sin x)/x')), (RED, D.L('1 + cos x'))])
def _():
    p = ax(-1, 26, -.35, 2.5, h=180, yticks=[(1, '1'), (2, '2')]); p.seg((0, 1), (25.4, 1), GREY, 1.1, True); p.curve(lambda x: 1 + math.cos(x), 0, 25.3, RED, 1.3, n=500, dash=True); p.curve(lambda x: 1 + math.sin(x) / x, .05, 25.3, BLUE, n=500); return one(p)


@g(C, 'ex8-s4', 'משמאל לפיתול הגרף "עצוב" ($f\'\'<0$) והמשיק מעליו. מימין הוא "שמח" ($f\'\'>0$) והמשיק מתחתיו. בפיתול עצמו מתחלף הסימן.')
def _():
    p = ax(-.4, 6, -.6, 5); f = lambda x: .22 * (x - 3) ** 3 - .7 * (x - 3) + 2.3; d = lambda x: .66 * (x - 3) ** 2 - .7
    p.curve(f, .8, 3, RED); p.curve(f, 3, 5.2, GREEN)
    for x in (1.7, 4.3): p.seg((x - .8, f(x) - .8 * d(x)), (x + .8, f(x) + .8 * d(x)), GREY, 1.6)
    p.dot(3, 2.3, ORANGE); p.lab(3, 2.3, 'פיתול', dx=8, dy=-9, anchor='end', color=ORANGE, heb=True, size=12); p.lab(1.2, 1, 'f″ &lt; 0', color=RED); p.lab(4.9, .7, 'f″ &gt; 0', color=GREEN); return one(p)


@g(C, 'ex8-s5', 'ריכוז לפי זמן: עולה עד המקסימום ($f\'=0$), יורד הכי מהר בנקודת הפיתול ($f\'\'=0$), ושואף ל-0 בזמן ארוך.')
def _():
    p = ax(-.4, 7, -.5, 4.6, xl='t', yl='C', ticks=[(1.2, 't₁'), (2.4, 't₂')]); f = lambda t: 8.6 * t * math.exp(-t / 1.2); p.curve(f, 0, 6.8)
    for t, n, c in ((1.2, 'מקסימום', GREEN), (2.4, 'פיתול', ORANGE)): p.drop(t, f(t)); p.dot(t, f(t), c); p.lab(t, f(t), n, dx=9, dy=-6, anchor='end', color=c, heb=True, size=12)
    return one(p)


@g(C, 'ex8-s6', 'דוגמה: $f(x)=x+\\frac{1}{x-1}$. האסימפטוטה האנכית $x=1$ היא המקום שבו הפונקציה בורחת לאינסוף, והמשופעת $y=x$ היא הישר שהגרף נצמד אליו רחוק מהראשית.')
def _():
    p = ax(-3.4, 5, -4, 6, h=240); p.lab(1, 0, '1', dx=6, dy=16, anchor='start', size=12, color=GREY, it=False); f = lambda x: x + 1 / (x - 1); p.curve(lambda x: x, -3.3, 4.9, ORANGE, 1.6, dash=True); p.seg((1, -3.9), (1, 5.8), PURPLE, 1.6, True); p.curve(f, -3.3, .9, BLUE); p.curve(f, 1.1, 4.8, BLUE); p.lab(4, 4, 'y = x', dx=6, dy=18, color=ORANGE); return one(p)


# ================= יחידה 9 =================
@g(C, 'ex9-s1', 'סקיצה של $\\frac{x^2}{x^2-1}$ מרכזת את כל השלבים: אסימפטוטות אנכיות ב-$\\pm 1$, אופקית $y=1$, זוגיות (סימטריה), ומקסימום מקומי ב-$(0,0)$.')
def _():
    p = ax(-4, 4, -3.4, 4.4, h=230); f = lambda x: x * x / (x * x - 1)
    for a in (-1, 1): p.seg((a, -3.3), (a, 4.2), PURPLE, 1.4, True)
    p.seg((-4, 1), (3.8, 1), ORANGE, 1.4, True); p.curve(f, -3.9, -1.05); p.curve(f, -.95, .95); p.curve(f, 1.05, 3.8); p.dot(0, 0, GREEN); p.lab(-1, 0, '−1', dx=-6, dy=16, anchor='end', size=12, color=GREY, it=False); p.lab(1, 0, '1', dx=6, dy=16, anchor='start', size=12, color=GREY, it=False); return one(p)


@g(C, 'ex9-s2', 'מזיזים את הקו $y=a$ למעלה ולמטה וסופרים חיתוכים. המספר משתנה בדיוק כשהקו עובר בערכי הקיצון.',
   [(GREEN, 'שלושה פתרונות'), (ORANGE, 'שניים (בגובה הקיצון)'), (RED, 'אחד')])
def _():
    p = ax(-2.6, 2.6, -3.6, 4, h=230); f = lambda x: x ** 3 - 3 * x + .2
    p.curve(f, -2.2, 2.2)
    for y, c, xs in ((.8, GREEN, None), (2.2, ORANGE, None), (3.3, RED, None)):
        p.seg((-2.5, y), (2.4, y), c, 1.5, True); prev = None
        for k in range(-2300, 2300):
            x = k / 1000; s = f(x) - y
            if prev is not None and (s == 0 or s * prev < 0): p.dot(x, y, c, 3.8)
            prev = s
    p.dot(-1, 2.2, ORANGE, 3.8); return one(p)


@g(C, 'ex9-s3', '$\\frac{1}{x}$ יורדת בכל אחד משני הקטעים, ובכל זאת $f(-1)<f(1)$. לכן כותבים "יורדת בכל קטע בנפרד", ולא "יורדת בכל התחום".')
def _():
    p = ax(-3.4, 3.4, -3.4, 3.4, h=230, ticks=[(1, '1')]); f = lambda x: 1 / x; p.curve(f, -3.3, -.28); p.curve(f, .34, 3.2); p.dot(-1, -1, RED); p.dot(1, 1, GREEN); p.lab(-1, 0, '−1', dy=-8, size=12, color=GREY, it=False)
    p.lab(1, 1, 'f(1) = 1', dx=9, dy=-6, anchor='start', color=GREEN); p.lab(-1, -1, 'f(−1) = −1', dx=-8, dy=16, anchor='end', color=RED); return one(p)


# ================= יחידות 10-11 =================
@g(C, 'ex10-s1', 'לאותה פונקציה יש אינסוף פונקציות קדומות, שנבדלות רק בהזזה אנכית. לכולן אותו שיפוע בכל $x$ - ולכן כותבים $+C$.')
def _():
    p = ax(-2.2, 2.4, -1.8, 4.6, ticks=[(1, '1')])
    for c, col in ((-1.2, PURPLE), (0, BLUE), (1.3, GREEN)):
        f = lambda x, c=c: .7 * x * x + c; p.curve(f, -2.1, 2.1, col); p.seg((.5, f(1) - .7), (1.5, f(1) + .7), ORANGE, 2.2); p.dot(1, f(1), col, 3.5)
    p.seg((1, -1.7), (1, 4.3), GREY, 1.1, True); return one(p)


@g(C, 'ex11-s9', 'הכמות שהצטברה בין $t_1$ ל-$t_2$ היא השטח שמתחת לגרף הקצב. לכן עושים אינטגרל על המהירות או על הספיקה.')
def _():
    p = ax(-.4, 6, -.5, 4.4, xl='t', yl='v', ticks=[(1, 't₁'), (4.6, 't₂')]); f = lambda t: 1.2 + 1.5 * math.sin(.75 * t) + .15 * t
    p.area(f, 1, 4.6, GREEN); p.curve(f, 0, 5.7); p.drop(1, f(1)); p.drop(4.6, f(4.6)); p.lab(2.8, 1.2, 'הדרך / הכמות', color=GREEN, heb=True); return one(p)


# ================= יחידה 12 =================
@g(C, 'ex12-s3', 'הערך המוחלט הופך את החלק שמתחת לציר כלפי מעלה. לכן מפצלים בנקודת האפס $c$, ובחלק השלילי מחליפים סימן.',
   [(BLUE, D.L('|f|')), (GREY, D.L('f'))])
def _():
    p = ax(-.4, 5, -2.8, 3.4, ticks=[(.5, 'a'), (2.2, 'c'), (4.4, 'b')]); f = lambda x: 1.15 * (x - 2.2); p.area(lambda x: abs(f(x)), .5, 2.2, RED); p.area(f, 2.2, 4.4, GREEN); p.curve(f, .5, 2.2, GREY, 1.8, dash=True); p.curve(lambda x: abs(f(x)), .5, 4.4); p.dot(2.2, 0, ORANGE); return one(p)


@g(C, 'ex12-s4', 'מימין פונקציה זוגית: שני החצאים שווים, ולכן מכפילים חצי אחד ב-2. משמאל אי-זוגית: החצאים שווים בסימנים הפוכים, והסכום 0.')
def _():
    a = ax(-2.6, 2.7, -1.9, 2.4, 170, 170, pad=14, ticks=[(-1.8, '−a'), (1.8, 'a')]); f = lambda x: 2 - .4 * x * x; a.area(f, -1.8, 0, GREEN); a.area(f, 0, 1.8, GREEN, o=.32); a.curve(f, -1.8, 1.8)
    b = ax(-2.2, 2.2, -1.9, 2.4, 170, 170, pad=14); h = lambda x: 1.5 * math.sin(1.4 * x); b.area(h, -1.8, 0, RED); b.area(h, 0, 1.8, GREEN); b.curve(h, -1.8, 1.8); b.lab(.95, .55, '+', color=GREEN, it=False, size=16); b.lab(-.95, -.8, '−', color=RED, it=False, size=16); return side(a, b)


@g(C, 'ex12-s5', 'הערך הממוצע הוא הגובה של מלבן ששטחו שווה לשטח שמתחת לגרף. פונקציה רציפה מגיעה לגובה הזה בנקודה $c$ כלשהי.')
def _():
    p = ax(-.4, 5.4, -.5, 4.6, ticks=[(.6, 'a'), (4.8, 'b')]); f = lambda x: 1 + .16 * x * x - .35 * (x > 9); a, b = .6, 4.8; m = 1 + .16 * (b ** 3 - a ** 3) / 3 / (b - a); c = math.sqrt((m - 1) / .16)
    p.area(f, a, b, BLUE); p.poly([(a, 0), (b, 0), (b, m), (a, m)], ORANGE, .12); p.curve(f, a, b); p.dot(c, m, ORANGE); p.drop(c, m); p.lab(c, 0, 'c', dy=17, color=ORANGE); p.lab(a, m, 'f(c)', dx=6, dy=-7, anchor='start', color=ORANGE); return one(p)


@g(C, 'ex12-s6', '$F(x)$ היא השטח שנצבר עד $x$. כשמזיזים את $x$ קצת ימינה נוסף פס דק בגובה $f(x)$ - ולכן $F\'(x)=f(x)$.')
def _():
    p = ax(-.4, 5.6, -.5, 4.4, ticks=[(.6, 'a'), (3.4, 'x')], xl='t'); f = lambda t: 2 + 1.1 * math.sin(.9 * t) + .08 * t; p.area(f, .6, 3.4, BLUE); p.area(f, 3.4, 3.75, ORANGE, o=.6); p.curve(f, 0, 5.2); p.drop(.6, f(.6)); p.drop(3.4, f(3.4))
    p.lab(2, 1.2, 'F(x)', color=BLUE, size=15); p.lab(3.6, f(3.6), 'f(x)', dx=8, dy=-9, anchor='start', color=ORANGE); return one(p)


@g(C, 'ex12-s8', 'בכל $x$ הגובה של הפס הוא העליונה פחות התחתונה. סוכמים את הפסים בין נקודות החיתוך $a$ ו-$b$.',
   [(BLUE, 'העליונה'), (PURPLE, 'התחתונה')])
def _():
    p = ax(-.6, 5, -.6, 4.8); u = lambda x: 4 - .8 * (x - 2.4) ** 2; l = lambda x: .9 + .35 * x; A, B, K = .8, .35 - 3.84, .9 - 4 + .8 * 5.76; q = math.sqrt(B * B - 4 * A * K); a, b = (-B - q) / 2 / A, (-B + q) / 2 / A
    p.area(u, a, b, GREEN, l); p.curve(u, .2, 4.5); p.curve(l, 0, 4.7, PURPLE); p.seg((2.4, l(2.4)), (2.4, u(2.4)), ORANGE, 4)
    for x, n in ((a, 'a'), (b, 'b')): p.drop(x, u(x)); p.dot(x, u(x), ORANGE, 4); p.lab(x, 0, n, dy=17, color=GREY)
    return one(p)


@g(C, 'ex12-s9', 'שטח החתך הוא השטח שבין הקשת לקרקע. מכפילים אותו באורך (העומק) ומקבלים נפח.')
def _():
    p = ax(-4, 4, -.6, 4.8, h=180, ticks=[(-3.3, '−a'), (3.3, 'a')]); f = lambda x: 3.2 * (1 - (x / 3.3) ** 2); p.area(f, -3.3, 3.3, GREEN); p.curve(f, -3.3, 3.3); p.lab(-1.2, 1.1, 'שטח החתך', color=GREEN, heb=True); p.lab(0, 3.2, 'h', dx=9, dy=-6, color=BLUE); return one(p)


@g(C, 'ex12-s10', 'ל-$\\frac{1}{x^2}$ יש אסימפטוטה בתוך הקטע $[-1,1]$. השטח משני הצדדים אינסופי, ולכן אסור להציב את הגבולות בפונקציה הקדומה.')
def _():
    p = ax(-2.4, 2.4, -.5, 6, ticks=[(-1, '−1'), (1, '1')]); f = lambda x: 1 / x / x if abs(x) > .02 else 99; p.area(f, -1, -.02, RED); p.area(f, .02, 1, RED); p.curve(f, -2.3, -.41); p.curve(f, .41, 2.2); p.lab(.35, 5, '∞', dx=14, color=RED, size=18, it=False); return one(p)


@g(C, 'ex12-s11', 'מחלקים את העקומה לקטעים ישרים קצרים. לפי פיתגורס אורך כל קטע הוא $\\sqrt{1+(f\')^2}\\,dx$, והאינטגרל סוכם את כולם.')
def _():
    p = ax(-.4, 5.6, -.5, 4.4, ticks=[(.5, 'a'), (5, 'b')]); f = lambda x: 1.2 + 1.9 * math.sin(.62 * x); p.curve(f, .5, 5); xs = [.5 + 1.125 * k for k in range(5)]
    for u, v in zip(xs, xs[1:]): p.seg((u, f(u)), (v, f(v)), ORANGE, 1.8)
    u, v = xs[0], xs[1]; p.seg((u, f(u)), (v, f(u)), GREY, 1.3, True); p.seg((v, f(u)), (v, f(v)), GREY, 1.3, True); p.lab(1.06, f(u), 'dx', dy=15, color=GREY, size=12); p.lab(v, (f(u) + f(v)) / 2, 'dy', dx=11, dy=5, color=GREY, size=12)
    for x in xs: p.dot(x, f(x), PURPLE, 3.5)
    return one(p)


# ================= יחידה 13 =================
@g(C, 'ex13-s1', 'מחשבים את השטח עד $k$, ואז מזיזים את $k$ ימינה עד אינסוף. אם השטח מתייצב על מספר - האינטגרל מתכנס.')
def _():
    p = ax(-.4, 7, -.5, 4, ticks=[(.8, 'a'), (3.8, 'k')]); f = lambda x: 2.4 / x ** 1.3; p.area(f, .8, 3.8, GREEN); p.area(f, 3.8, 6.8, GREEN, o=.07); p.curve(f, .62, 6.8); p.drop(.8, f(.8)); p.drop(3.8, f(3.8), ORANGE); p.seg((3.9, 1.5), (5.4, 1.5), ORANGE, 2, arrow=True); p.lab(4.6, 1.5, 'k → ∞', dy=-9, color=ORANGE); return one(p)


@g(C, 'ex13-s2', 'מפצלים בנקודה כלשהי (למשל 0) לשני זנבות. האינטגרל מתכנס רק אם כל אחד מהם מתכנס בנפרד.')
def _():
    p = ax(-5, 5, -.3, 1.4, h=160); f = lambda x: 1.1 / (1 + x * x); p.area(f, -4.8, 0, PURPLE); p.area(f, 0, 4.7, GREEN); p.curve(f, -4.8, 4.7); p.seg((-2.6, .55), (-4.4, .55), PURPLE, 2, arrow=True); p.seg((2.6, .55), (4.4, .55), GREEN, 2, arrow=True); return one(p)


@g(C, 'ex13-s3', 'הקטנה כלואה מתחת לגדולה. אם לשטח של הגדולה יש ערך סופי - גם לקטנה. ואם כבר לקטנה יש שטח אינסופי - גם לגדולה.',
   [(BLUE, D.L('g')), (GREEN, D.L('f'))])
def _():
    p = ax(-.4, 7, -.5, 4, ticks=[(1, '1')]); u = lambda x: 3 / x ** 1.2; l = lambda x: u(x) * (.55 + .25 * math.sin(2.3 * x)); p.area(u, 1, 6.8, BLUE, l, .1); p.area(l, 1, 6.8, GREEN, o=.28); p.curve(u, .82, 6.8); p.curve(l, 1, 6.8, GREEN); p.drop(1, u(1)); return one(p)


@g(C, 'ex13-s4', 'רחוק מהראשית $\\frac{x+3}{x^3+1}$ כמעט מתלכדת עם $\\frac{1}{x^2}$. היחס ביניהן שואף ל-1, ולכן שתיהן מתכנסות יחד.',
   [(BLUE, D.L('(x+3)/(x³+1)')), (ORANGE, D.L('1/x²'))])
def _():
    p = ax(-.3, 8, -.15, 1.5, h=180, ticks=[(1, '1')]); p.curve(lambda x: (x + 3) / (x ** 3 + 1), 1, 7.7); p.curve(lambda x: 1 / x / x, .85, 7.7, ORANGE, dash=True); return one(p)


@g(C, 'ex13-s5', 'החשיפה הכוללת לתרופה (AUC) היא כל השטח שמתחת לעקומת הריכוז, עד אינסוף. הזנב נעשה דק כל כך מהר שהשטח סופי.')
def _():
    p = ax(-.4, 7, -.5, 4.2, xl='t', yl='C'); f = lambda t: 3.6 * math.exp(-.7 * t); p.area(f, 0, 6.8, GREEN); p.curve(f, 0, 6.8); p.lab(1.1, .8, 'AUC', color=GREEN, size=15); return one(p)


@g(C, 'ex13-s6', '$f(x)=x$ אי-זוגית, אבל כל חצי שלה הוא שטח אינסופי. "אינסוף פחות אינסוף" הוא לא 0 - ולכן קודם בודקים שכל חצי מתכנס.')
def _():
    p = ax(-3.4, 3.4, -2.6, 2.6, h=190); f = lambda x: .75 * x; p.area(f, -3.3, 0, RED); p.area(f, 0, 3.1, GREEN); p.curve(f, -3.3, 3.2); p.lab(2.4, .7, '+∞', color=GREEN, it=False, size=16); p.lab(-2.4, -.95, '−∞', color=RED, it=False, size=16); return one(p)


# ================= אלגברה: עזרים =================
def vp(x0, x1, y0, y1, w=300, pad=16):
    p = P(x0, x1, y0, y1, w=w, pad=pad); p.grid(); p.axes(); return p


def vec(p, v, c, n='', o=(0, 0), dx=8, dy=-6, w=2.4):
    p.seg(o, (o[0] + v[0], o[1] + v[1]), c, w, arrow=True)
    if n: p.lab(o[0] + v[0], o[1] + v[1], n, dx=dx, dy=dy, color=c, size=14)


def lines3():
    out = []
    for ls, dots in ((((.6, .6), (-1, 3.2)), [(1.625, 1.575)]), (((.6, .4), (.6, 2)), []), (((.6, 1.1), (.6, 1.1)), [])):
        p = ax(-.4, 3.6, -.4, 3.6, 112, 120, pad=8, xl='', yl='')
        for k, (m, n) in enumerate(ls): p.curve(lambda x: m * x + n, -.3, 3.5, (BLUE, ORANGE)[k], (4.5 if len(set(ls)) == 1 and k == 0 else 2.2), dash=len(set(ls)) == 1 and k == 1)
        for q in dots: p.dot(q[0], q[1], GREEN, 4)
        out.append(p)
    return side(*out)


CAP3 = 'כל משוואה בשני נעלמים היא ישר. מימין לשמאל: נחתכים - פתרון יחיד; מקבילים - אין פתרון; מתלכדים - אינסוף פתרונות.'
G[AS]['ex5-s4'] = (lines3, CAP3, None)
G[AT]['ex3-s1'] = (lines3, CAP3, None)


def lincomb():
    p = vp(-.6, 6, -.6, 4.6); u, v = (2, .5), (.5, 1.5); a = (2 * u[0], 2 * u[1]); vec(p, a, GREY, '', w=1.6); vec(p, (2 * v[0], 2 * v[1]), GREY, '', a, w=1.6)
    vec(p, u, BLUE, 'u', dy=16); vec(p, v, GREEN, 'v', dx=-8); vec(p, (5, 4), ORANGE, '2u + 2v', dx=-14, dy=-6); return one(p)


G[AS]['ex9-s1'] = (lincomb, 'צירוף לינארי: הולכים פעמיים בכיוון $u$ ופעמיים בכיוון $v$. לבדוק אם $w$ הוא צירוף = לחפש את המקדמים שמגיעים בדיוק אליו.', None)
G[AT]['ex7-s1'] = (lincomb, 'צירוף לינארי: מותחים כל וקטור במקדם שלו ומחברים "ראש לזנב". כאן $2u+2v$.', None)


def spans():
    a = vp(-2.4, 2.4, -2.4, 2.4, 160, 10); a.seg((-2.4, -1.2), (2.4, 1.2), BLUE, 5); vec(a, (1, .5), ORANGE); vec(a, (2, 1), ORANGE)
    b = vp(-2.4, 2.4, -2.4, 2.4, 160, 10); b.poly([(-2.4, -2.4), (2.4, -2.4), (2.4, 2.4), (-2.4, 2.4)], BLUE, .16); vec(b, (1.6, .5), ORANGE); vec(b, (-.5, 1.5), ORANGE); return side(a, b)


G[AT]['ex7-s3'] = (spans, 'הכחול הוא כל מה שאפשר להגיע אליו. מימין: שני וקטורים על אותו ישר פורשים רק את הישר. משמאל: שני כיוונים שונים פורשים את כל המישור.', None)
G[AS]['ex9-s5'] = (spans, 'מימין: שני וקטורים באותו כיוון פורשים רק ישר, ולא את $\\mathbb{R}^2$. משמאל: שני כיוונים שונים מגיעים לכל המישור.', None)


def dep():
    a = vp(-.6, 3.4, -.6, 3.4, 160, 10); vec(a, (2.6, .8), BLUE, 'u', dy=20, dx=-2); vec(a, (.8, 2.4), GREEN, 'v')
    b = vp(-.6, 3.4, -.6, 3.4, 160, 10); vec(b, (3, 2.25), GREEN, 'v', dx=-6, dy=-8); vec(b, (1.6, 1.2), BLUE, 'u', dx=6, dy=16, w=3.4); return side(a, b)


G[AT]['ex8-s1'] = (dep, 'מימין: שני כיוונים שונים - בת"ל. משמאל: אחד הוא כפולה של השני, $v=\\lambda u$ - ת"ל, כי $\\lambda u-v=0$.', None)
G[AS]['ex9-s6'] = (dep, 'מימין: שני כיוונים שונים - בת"ל. משמאל: שניהם על אותו ישר - ת"ל. עם פרמטר מחפשים את הערכים שבהם הווקטורים "נופלים" זה על זה.', None)


@g(AT, 'ex8-s3', 'אם $w=u+v$, השלושה סוגרים משולש: $u+v-w=0$. זה צירוף עם מקדמים שאינם 0 שנותן את וקטור האפס, ולכן הם ת"ל.')
def _():
    p = vp(-.6, 5, -.6, 3.6, 280); vec(p, (3, .6), BLUE, 'u', dx=-20, dy=16); vec(p, (1, 2.2), GREEN, 'v', (3, .6), dx=12, dy=16); vec(p, (4, 2.8), ORANGE, 'w = u + v', dx=-46, dy=-8); return one(p)


@g(AT, 'ex8-s5', 'במישור שני כיוונים שונים כבר מגיעים לכל נקודה. לכן הווקטור השלישי תמיד צירוף שלהם, ושלושה וקטורים ב-$\\mathbb{R}^2$ הם ת"ל.')
def _():
    p = vp(-2.4, 3.6, -.8, 3.4, 280); u, v = (2.4, .4), (-1.2, 1.6); a, b = (3 * 1.6 + 1.2 * 2.8 - 0) / (2.4 * 1.6 + .4 * 1.2) * .5, 0
    w = (1.6 * u[0] * .5 + v[0] * 1.2, 1.6 * u[1] * .5 + v[1] * 1.2); s, t = (.8 * u[0], .8 * u[1]), (1.2 * v[0], 1.2 * v[1])
    p.seg(s, w, GREY, 1.4, True); p.seg(t, w, GREY, 1.4, True); vec(p, u, BLUE, 'u', dy=16, dx=0); vec(p, v, GREEN, 'v', dx=-10); vec(p, w, ORANGE, 'w'); return one(p)


def coords():
    p = P(-1.4, 5.4, -.8, 4.8, w=290, pad=14); b1, b2 = (2, .5), (.5, 1.5)
    for k in range(-3, 6):
        for d, e in ((b1, b2), (b2, b1)):
            q = lambda t: (k * e[0] + t * d[0], k * e[1] + t * d[1]); ts = [t / 20 for t in range(-80, 121) if p.x0 <= q(t / 20)[0] <= p.x1 and p.y0 <= q(t / 20)[1] <= p.y1]
            if ts: p.seg(q(ts[0]), q(ts[-1]), D.GRID, 1.2)
    p.axes(); w = (5, 2.5 + .5 * 0 + 0); w = (2 * b1[0] + 1 * b2[0], 2 * b1[1] + 1 * b2[1]); p.seg((0, 0), (4, 1), GREY, 1.6, True); p.seg((4, 1), w, GREY, 1.6, True); p.seg(b2, w, GREY, 1.6, True); vec(p, b1, BLUE, 'b₁', dy=16, dx=0); vec(p, b2, GREEN, 'b₂', dx=-10); vec(p, w, ORANGE, 'w', dx=6, dy=-6); return one(p)


G[AT]['ex9-s4'] = (coords, 'הבסיס קובע "רשת משבצות" משלו. $w$ נמצא שני צעדים בכיוון $b_1$ וצעד אחד בכיוון $b_2$, ולכן $[w]_B=(2,1)$.', None)
G[AS]['ex10-s4'] = (coords, 'הקואורדינטות אומרות כמה צעדים עושים לאורך כל וקטור בסיס. כאן $w=2b_1+1\\cdot b_2$, ולכן $[w]_B=(2,1)$. בסדר הפוך של הבסיס יתקבל $(1,2)$.', None)


@g(AS, 'ex1-s8', 'ממשי = על הציר האופקי, ושם $\\omega=\\overline{\\omega}$. מדומה טהור = על הציר האנכי, ושם $\\overline{\\omega}=-\\omega$. לכן מספיק להשוות את $\\omega$ לצמוד שלו.')
def _():
    p = P(-3.2, 3.6, -2.6, 2.8, w=290, pad=16); p.grid(); p.axes('Re', 'Im'); p.dot(2.2, 0, GREEN); p.dot(0, 1.8, ORANGE); p.dot(0, -1.8, ORANGE, hollow=True); p.dot(-2, 1.4, BLUE); p.dot(-2, -1.4, BLUE, hollow=True)
    p.seg((-2, 1.4), (-2, -1.4), GREY, 1.2, True); p.lab(2.2, 0, 'ω = ω̄', dy=-10, color=GREEN); p.lab(0, 1.8, 'ω', dx=12, dy=5, color=ORANGE); p.lab(0, -1.8, 'ω̄ = −ω', dx=12, dy=5, anchor='start', color=ORANGE); p.lab(-2, 1.4, 'ω', dy=-9, color=BLUE); p.lab(-2, -1.4, 'ω̄', dy=20, color=BLUE); return one(p)


@g(AS, 'ex2-s8', 'כל הפתרונות של $z^n=w$ נמצאים על מעגל אחד סביב הראשית, כי לכולם אותו מרחק $|z|=\\sqrt[n]{|w|}$. ההבדל ביניהם הוא רק הזווית. כאן $n=5$.')
def _():
    p = P(-1.6, 1.7, -1.6, 1.6, w=240, pad=14); p.axes('Re', 'Im'); p.circle(1.2)
    for k in range(5): t = .4 + 2 * math.pi * k / 5; z = (1.2 * math.cos(t), 1.2 * math.sin(t)); p.seg((0, 0), z, GREY, 1.2); p.dot(z[0], z[1], PURPLE)
    p.lab(.55, .24, 'r', dy=-6, color=GREY); return one(p)


@g(AS, 'ex3-s2', 'שורש הוא מקום שבו הגרף פוגש את ציר $x$. לכל שורש $a$ מתאים גורם $(x-a)$. כאן $P(x)=(x+1)(x-1)(x-2)$.')
def _():
    p = ax(-2, 3.2, -2.6, 3.6, ticks=[]); f = lambda x: (x + 1) * (x - 1) * (x - 2); p.curve(f, -1.5, 2.8)
    for a, n in ((-1, '−1'), (1, '1'), (2, '2')): p.dot(a, 0, ORANGE); p.lab(a, 0, n, dx=9 if a != 1 else -8, dy=18, size=12, color=GREY, it=False)
    return one(p)


@g(AT, 'ex3-s5', 'משתנה חופשי אחד = ישר של פתרונות: יוצאים מפתרון אחד $p$ ומתקדמים בכיוון $v$. כל ערך של $t$ נותן נקודה אחרת על הישר.')
def _():
    p = vp(-1.4, 5, -.8, 4, 290); q, v = (1, 1), (1.5, .75); f = lambda x: 1 + .5 * (x - 1); p.curve(f, -1.3, 4.9, BLUE, 2); vec(p, v, ORANGE, 'v', q, dx=-4, dy=-10, w=3); p.dot(1, 1, GREEN)
    p.lab(1, 1, 't = 0', dy=19, color=GREEN, size=12)
    for t in (-1, 2): x, y = 1 + 1.5 * t, 1 + .75 * t; p.dot(x, y, PURPLE, 4); p.lab(x, y, f't = {str(t).replace("-", "−")}', dy=19, color=PURPLE, size=12)
    return one(p)


@g(AT, 'ex5-s3', 'הדטרמיננטה היא השטח (עם סימן) של המקבילית שהשורות יוצרות. הוספת כפולה של שורה אחת לשנייה רק "מטה" אותה: הבסיס והגובה נשארים, ולכן השטח לא משתנה.')
def _():
    p = vp(-.5, 6, -.5, 3, 300); p.poly([(0, 0), (3, 0), (3.5, 2), (.5, 2)], BLUE); p.poly([(0, 0), (3, 0), (5.3, 2), (2.3, 2)], ORANGE, .14); vec(p, (3, 0), INK, ''); vec(p, (.5, 2), BLUE, 'v', dx=-6); vec(p, (2.3, 2), ORANGE, 'v + ku', dx=20, dy=-8); p.lab(1.5, 0, 'u', dy=17); return one(p)


@g(AT, 'ex5-s4', 'כופלים את כל המטריצה ב-2 (סדר $2\\times 2$): כל צלע מוכפלת ב-2, והשטח ב-$2^2=4$. מכאן $\\det(\\lambda A)=\\lambda^n\\det A$.')
def _():
    p = vp(-.4, 6.6, -.4, 4.4, 300); u, v = (2.2, .4), (.8, 1.6); q = lambda k: [(0, 0), (k * u[0], k * u[1]), (k * (u[0] + v[0]), k * (u[1] + v[1])), (k * v[0], k * v[1])]; p.poly(q(2), ORANGE, .12); p.poly(q(1), BLUE, .3)
    p.lab(1.5, 1, 'S', color=BLUE, size=15, dy=4); p.lab(4.2, 2.7, '4S', color=ORANGE, size=15, dy=4); return one(p)


@g(AT, 'ex6-s5', 'מימין: ישר דרך הראשית - סכום וכפולה נשארים עליו, תת-מרחב. משמאל: ישר שלא עובר בראשית - וקטור האפס לא עליו, ולכן לא תת-מרחב.')
def _():
    a = vp(-2.4, 2.4, -2.4, 2.4, 160, 10); a.seg((-2.4, -1.6), (2.4, 1.6), GREEN, 3); a.dot(0, 0, GREEN); b = vp(-2.4, 2.4, -2.4, 2.4, 160, 10); b.seg((-2.4, -.4), (1.8, 2.4), RED, 3); b.dot(0, 0, RED, hollow=True); return side(a, b)


@g(AT, 'ex6-s6', 'הרבע הראשון $x,y\\ge 0$ סגור לחיבור, אבל לא לכפל בסקלר: $u$ בפנים, ו-$-u$ כבר בחוץ. לכן הוא לא תת-מרחב.')
def _():
    p = vp(-2.6, 3, -2, 2.8, 270); p.poly([(0, 0), (3, 0), (3, 2.8), (0, 2.8)], GREEN, .18); vec(p, (2, 1.4), GREEN, 'u'); vec(p, (-2, -1.4), RED, '−u', dx=-4, dy=18); return one(p)


@g(AT, 'ex6-s8', 'ב-$\\mathbb{R}^2$ יש רק שלושה סוגים: הראשית לבדה (מימד 0), ישר דרך הראשית (מימד 1), וכל המישור (מימד 2).')
def _():
    r = lambda: vp(-2, 2, -2, 2, 112, 6); a, b, c = r(), r(), r(); a.dot(0, 0, PURPLE, 5); b.seg((-2, -1.2), (2, 1.2), PURPLE, 3); c.poly([(-2, -2), (2, -2), (2, 2), (-2, 2)], PURPLE, .25); return side(a, b, c)


@g(AT, 'ex10-s5', 'דוגמה: $A=\\begin{pmatrix}1&2\\\\2&4\\end{pmatrix}$. הדרגה 1, ולכן $\\mathrm{Null}(A)$ הוא ישר ($2-1=1$): כל הווקטורים שעליו עוברים ל-0. מרחב השורות מאונך לו.',
   [(ORANGE, D.L('Null(A)')), (BLUE, D.L('Row(A)'))])
def _():
    p = vp(-3, 3, -2.6, 2.6, 270); p.seg((-3, 1.5), (3, -1.5), ORANGE, 3); p.seg((-1.3, -2.6), (1.3, 2.6), BLUE, 2.4); vec(p, (2, -1), ORANGE, '(2, −1)', dx=6, dy=-10); vec(p, (1, 2), BLUE, '(1, 2)', dx=24, dy=6); return one(p)


@g(AT, 'ex11-s1', 'דוגמה: $A=\\begin{pmatrix}2&1\\\\1&2\\end{pmatrix}$. $v=(1,1)$ נשאר על אותו ישר ורק נמתח פי 3 - וקטור עצמי. $u=(1,0)$ משנה כיוון - לא וקטור עצמי.')
def _():
    p = vp(-.5, 4, -.5, 3.8, 280); p.seg((-.5, -.5), (3.7, 3.7), GREY, 1.2, True); vec(p, (3, 3), GREEN, 'Av = 3v', dx=-34, dy=2); vec(p, (1, 1), ORANGE, 'v', dx=-10, dy=-2, w=3.4); vec(p, (2, 1), RED, 'Au', dx=16, dy=4); vec(p, (1, 0), BLUE, 'u', dx=0, dy=17, w=3); return one(p)


@g(AT, 'ex11-s8', 'מימין לשמאל: שיקוף בציר $x$ (ערכים עצמיים $1,-1$), הטלה על ציר $x$ ($1,0$), הומותטיה פי 1.8 (כל וקטור עצמי), וסיבוב ב-$90^\\circ$ (אין וקטור עצמי ממשי).',
   [(BLUE, D.L('v')), (ORANGE, D.L('Av'))])
def _():
    out = []
    for v, w in (((1.2, 1), (1.2, -1)), ((1.2, 1), (1.2, 0)), ((.9, .8), (1.62, 1.44)), ((1.2, 1), (-1, 1.2))):
        p = vp(-1.8, 1.8, -1.8, 1.8, 84, 4); p.el = [e for e in p.el if '<text' not in e]; vec(p, w, ORANGE); vec(p, v, BLUE)
        if w != (1.62, 1.44) and w[0] > 0: p.seg(v, w, GREY, 1, True)
        out.append(p)
    return side(*out)


def render(site, sid, mathify):
    r = G.get(site, {}).get(sid)
    if not r: return ''
    fn, cap, leg = r
    alt = D.re.sub(r'[$\\{}"]', '', cap)
    return ('      ' + D.box(fn().replace('aria-label=""', f'aria-label="{alt}"', 1), mathify(cap), leg) + '\n')
