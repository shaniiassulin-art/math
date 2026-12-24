# -*- coding: utf-8 -*-
"""תרגיל 10, חלק ב: 72 אינטגרלים, 3-4 בכל כרטיס. מספור קובץ הפתרון שונה ממספור השאלות (שאלות 12 ו-45 לא מופיעות בו), לכן כתוב ליד כל שאלה גם מספרה שם."""


def sol(n):
    if n <= 11: return n
    if n in (12, 29): return 28
    if n in (30, 45): return 29
    return None if n > 70 else n - 1 if n < 45 else n - 2


def u(a, b, v='x'): return [rf'= $u({v})$ | ${a}$', rf"= $u'({v})$ | ${b}$"]
def P(f1, g, f, g1, v='x'): return [rf"= | $f'({v})={f1},\quad g({v})={g}$", rf"= | $f({v})={f},\quad g'({v})={g1}$"]


# n: (האינטגרנד, d, כותרת, שורות, תוצאה, נוסחאות)
Q = {
1: (r'\frac{(x+2)^2}{\sqrt[3]x}', 'x', 'פותחים ומחלקים', [r'$$\frac{x^2+4x+4}{x^{1/3}}=x^{\frac53}+4x^{\frac23}+4x^{-\frac13}$$'], r'\frac38x^{\frac83}+\frac{12}5x^{\frac53}+6x^{\frac23}', ''),
2: (r'\frac{\left(x+\frac1x\right)^3}{\sqrt[3]x}', 'x', 'פותחים ומחלקים', [r'$$\frac{x^3+3x+3x^{-1}+x^{-3}}{x^{1/3}}$$', r'$$=x^{\frac83}+3x^{\frac23}+3x^{-\frac43}+x^{-\frac{10}3}$$'], r'\frac3{11}x^{\frac{11}3}+\frac95x^{\frac53}-9x^{-\frac13}-\frac37x^{-\frac73}', ''),
3: (r'\frac{(x+4)(x+2)}{x\sqrt x}', 'x', 'פותחים ומחלקים', [r'$$\frac{x^2+6x+8}{x^{3/2}}=x^{\frac12}+6x^{-\frac12}+8x^{-\frac32}$$'], r'\frac23x^{\frac32}+12x^{\frac12}-16x^{-\frac12}', ''),
4: (r'\sqrt{2x+5}', 'x', 'חזקה, ובפנים לינארית', u('2x+5', '2') + [r'$$\frac12\int(2x+5)^{\frac12}\cdot2\,dx=\frac12\cdot\frac{(2x+5)^{\frac32}}{\frac32}+C$$'], r'\frac13(2x+5)^{\frac32}', 'subst'),
5: (r'\frac1{\left(\sqrt{2-3x}\right)^3}', 'x', 'כותבים כחזקה', u('2-3x', '-3') + [r'$$-\frac13\int(2-3x)^{-\frac32}\cdot(-3)\,dx=-\frac13\cdot\frac{(2-3x)^{-\frac12}}{-\frac12}+C$$'], r'\frac2{3\sqrt{2-3x}}', 'subst'),
6: (r'e^{-3x+2}', 'x', 'מעריכית, ובפנים לינארית', u('-3x+2', '-3') + [r'$$-\frac13\int e^{-3x+2}\cdot(-3)\,dx$$'], r'-\frac13e^{-3x+2}', 'subst'),
7: (r'e^{2a}', 'x', '$a$ קבוע', [r'לא תלוי ב-$x$, ולכן זה פשוט אינטגרל של מספר.'], r'e^{2a}x', ''),
8: (r'\frac{3^{2x}+5^{x+1}}{4^x}', 'x', 'חוקי חזקות', [r'$$\frac{9^x}{4^x}+5\cdot\frac{5^x}{4^x}=\left(\frac94\right)^x+5\left(\frac54\right)^x$$'], r'\frac{\left(\frac94\right)^x}{\ln\frac94}+\frac{5\left(\frac54\right)^x}{\ln\frac54}', ''),
9: (r'\frac x{x+1}', 'x', 'מוסיפים ומחסירים 1', [r'$$\frac{(x+1)-1}{x+1}=1-\frac1{x+1}$$'], r'x-\ln|x+1|', 'i_ln'),
10: (r'\frac{r^2+3}{1+r^2}', 'r', 'מפרקים את המונה', [r'$$\frac{(1+r^2)+2}{1+r^2}=1+\frac2{1+r^2}$$'], r'r+2\arctan r', 'i_atan'),
11: (r'\frac{r+3}{1+r}', 'r', 'מפרקים את המונה', [r'$$\frac{(1+r)+2}{1+r}=1+\frac2{1+r}$$'], r'r+2\ln|1+r|', 'i_ln'),
12: (r'\frac{r^2+2r}{1+r^2}', 'r', 'מפרקים לשלושה', [r'$$\frac{(1+r^2)-1+2r}{1+r^2}=1-\frac1{1+r^2}+\frac{2r}{1+r^2}$$', r'באיבר האחרון המונה הוא נגזרת המכנה.'], r'r-\arctan r+\ln(1+r^2)', 'i_atan subst'),
13: (r'\frac{x-1}{\sqrt x+1}', 'x', 'הפרש ריבועים', [r'$$\frac{(\sqrt x-1)(\sqrt x+1)}{\sqrt x+1}=x^{\frac12}-1$$'], r'\frac23x^{\frac32}-x', ''),
14: (r'\sin^2x', 'x', 'הורדת מעלה', [r'$$\sin^2x=\frac{1-\cos(2x)}2$$', r'$$\frac x2-\frac14\int\cos(2x)\cdot2\,dx$$'], r'\frac x2-\frac{\sin(2x)}4', 'sin2'),
15: (r'\frac1{\sin^2x}', 'x', 'מיידי', [r'$(\cot x)^{\prime}=-\frac1{\sin^2x}$'], r'-\cot x', ''),
16: (r'\frac{1}{x^2+2x+3}', 'x', 'השלמה לריבוע', [r'$$x^2+2x+3=(x+1)^2+\left(\sqrt2\right)^2$$', r'arctan עם $a=\sqrt2$.'], r'\frac1{\sqrt2}\arctan\left(\frac{x+1}{\sqrt2}\right)', 'i_atan'),
17: (r'\frac1{\sqrt x(1+\sqrt x)^7}', 'x', 'הצבה', u(r'1+\sqrt x', r'\frac1{2\sqrt x}') + [r'$$2\int(1+\sqrt x)^{-7}\cdot\frac1{2\sqrt x}dx=2\cdot\frac{(1+\sqrt x)^{-6}}{-6}+C$$'], r'-\frac1{3(1+\sqrt x)^6}', 'subst'),
18: (r'\frac{\sin(\sqrt x)}{\sqrt x}', 'x', 'הצבה', u(r'\sqrt x', r'\frac1{2\sqrt x}') + [r'$$2\int\sin(\sqrt x)\cdot\frac1{2\sqrt x}dx$$'], r'-2\cos(\sqrt x)', 'subst'),
19: (r'x\cos(x^2+1)', 'x', 'הצבה', u('x^2+1', '2x') + [r'$$\frac12\int\cos(x^2+1)\cdot2x\,dx$$'], r'\frac12\sin(x^2+1)', 'subst'),
20: (r'(2x^3-3x+5)^5(2x^2-1)', 'x', 'הצבה', u('2x^3-3x+5', '6x^2-3=3(2x^2-1)') + [r'$$\frac13\int(2x^3-3x+5)^5(6x^2-3)\,dx$$'], r'\frac1{18}(2x^3-3x+5)^6', 'subst'),
21: (r'xe^{2-x^2}', 'x', 'הצבה', u('2-x^2', '-2x') + [r'$$-\frac12\int e^{2-x^2}\cdot(-2x)\,dx$$'], r'-\frac12e^{2-x^2}', 'subst'),
22: (r'(x+\sin^2x)^{15}(1+2\sin x\cos x)', 'x', 'הנגזרת הפנימית כבר שם', u(r'x+\sin^2x', r'1+2\sin x\cos x'), r'\frac{(x+\sin^2x)^{16}}{16}', 'subst'),
23: (r'te^{t^2}', 't', 'הצבה', u('t^2', '2t', 't') + [r'$$\frac12\int e^{t^2}\cdot2t\,dt$$'], r'\frac12e^{t^2}', 'subst'),
24: (r'\frac{e^{\sqrt x}}{\sqrt x}', 'x', 'הצבה', u(r'\sqrt x', r'\frac1{2\sqrt x}') + [r'$$2\int e^{\sqrt x}\cdot\frac1{2\sqrt x}dx$$'], r'2e^{\sqrt x}', 'subst'),
25: (r'x^3e^{x^4}', 'x', 'הצבה', u('x^4', '4x^3') + [r'$$\frac14\int e^{x^4}\cdot4x^3\,dx$$'], r'\frac14e^{x^4}', 'subst'),
26: (r'\sin(2x)e^{\sin^2x}', 'x', 'הצבה', u(r'\sin^2x', r'2\sin x\cos x=\sin(2x)') + ['הנגזרת הפנימית כבר מופיעה.'], r'e^{\sin^2x}', 'dsin subst'),
27: (r'\frac r{1+r^2}', 'r', 'המונה הוא (כמעט) נגזרת המכנה', u('1+r^2', '2r', 'r') + [r'$$\frac12\int\frac{2r}{1+r^2}dr$$'], r'\frac12\ln(1+r^2)', 'subst'),
28: (r'\frac{r+3}{1+r^2}', 'r', 'מפצלים לשניים', [r'$$\frac12\int\frac{2r}{1+r^2}dr+3\int\frac1{1+r^2}dr$$', r'הראשון: $u=1+r^2$. השני: arctan.'], r'\frac12\ln(1+r^2)+3\arctan r', 'subst i_atan'),
29: (r'\frac{r^2+2r}{1+r^2}', 'r', 'מפצלים לשלושה', [r'(אותו אינטגרל כמו בשאלה 12 בקובץ.)', r'$$\frac{(1+r^2)-1+2r}{1+r^2}=1-\frac1{1+r^2}+\frac{2r}{1+r^2}$$'], r'r-\arctan r+\ln(1+r^2)', 'i_atan subst'),
30: (r'\frac{t^3}{1+t^4}', 't', 'הצבה', u('1+t^4', '4t^3', 't') + [r'$$\frac14\int\frac{4t^3}{1+t^4}dt$$'], r'\frac14\ln(1+t^4)', 'subst'),
31: (r'\frac{\cos x}{5+\sin x}', 'x', 'הצבה', u(r'5+\sin x', r'\cos x') + [r'$5+\sin x>0$ תמיד, ולכן אין צורך בערך מוחלט.'], r'\ln(5+\sin x)', 'subst'),
32: (r'\frac{e^{2x}}{1+e^{4x}}', 'x', 'הצבה ואז arctan', [r'$e^{4x}=(e^{2x})^2$'] + u('e^{2x}', '2e^{2x}') + [r'$$\frac12\int\frac{2e^{2x}}{1+(e^{2x})^2}dx$$'], r'\frac12\arctan(e^{2x})', 'subst i_atan'),
33: (r'\frac{\ln t}t', 't', 'הצבה', u(r'\ln t', r'\frac1t', 't'), r'\frac12(\ln t)^2', 'subst'),
34: (r'\frac1{x\ln^2x}', 'x', 'הצבה', u(r'\ln x', r'\frac1x') + [r'$$\int(\ln x)^{-2}\cdot\frac1xdx=\frac{(\ln x)^{-1}}{-1}+C$$'], r'-\frac1{\ln x}', 'subst'),
35: (r'\frac{\ln^2x}x', 'x', 'הצבה', u(r'\ln x', r'\frac1x'), r'\frac13(\ln x)^3', 'subst'),
36: (r'\frac{\ln(t-1)}{t-1}', 't', 'הצבה', u(r'\ln(t-1)', r'\frac1{t-1}', 't'), r'\frac12\ln^2(t-1)', 'subst'),
37: (r'\frac1{x\sqrt[5]{\ln^2x}}', 'x', 'הצבה', u(r'\ln x', r'\frac1x') + [r'$$\int(\ln x)^{-\frac25}\cdot\frac1xdx=\frac{(\ln x)^{\frac35}}{\frac35}+C$$'], r'\frac53\sqrt[5]{\ln^3x}', 'subst'),
38: (r'\frac{x^2}{x^6+1}', 'x', 'הצבה ואז arctan', [r'$x^6=(x^3)^2$'] + u('x^3', '3x^2') + [r'$$\frac13\int\frac{3x^2}{(x^3)^2+1}dx$$'], r'\frac13\arctan(x^3)', 'subst i_atan'),
39: (r'\frac{(2+5\arctan x)^3}{1+x^2}', 'x', 'הצבה', u(r'2+5\arctan x', r'\frac5{1+x^2}') + [r'$$\frac15\int(2+5\arctan x)^3\cdot\frac5{1+x^2}dx$$'], r'\frac1{20}(2+5\arctan x)^4', 'subst'),
40: (r'\frac{\arcsin^3t}{\sqrt{1-t^2}}', 't', 'הצבה', u(r'\arcsin t', r'\frac1{\sqrt{1-t^2}}', 't'), r'\frac14(\arcsin t)^4', 'subst'),
41: (r'x\sqrt{1-x^2}', 'x', 'הצבה', u('1-x^2', '-2x') + [r'$$-\frac12\int(1-x^2)^{\frac12}\cdot(-2x)\,dx=-\frac12\cdot\frac{(1-x^2)^{\frac32}}{\frac32}+C$$'], r'-\frac13(1-x^2)^{\frac32}', 'subst'),
42: (r'\frac{x^2}{\sqrt{x^3-3}}', 'x', 'הצבה', u('x^3-3', '3x^2') + [r'$$\frac13\int(x^3-3)^{-\frac12}\cdot3x^2\,dx=\frac13\cdot\frac{(x^3-3)^{\frac12}}{\frac12}+C$$'], r'\frac23\sqrt{x^3-3}', 'subst'),
43: (r'\tan x', 'x', 'כותבים כמנה', [r'$$\tan x=\frac{\sin x}{\cos x}$$'] + u(r'\cos x', r'-\sin x') + [r'$$-\int\frac{-\sin x}{\cos x}dx$$'], r'-\ln|\cos x|', 'tg subst'),
44: (r'\tanh x', 'x', 'כותבים כמנה', [r'$$\tanh x=\frac{\sinh x}{\cosh x}$$'] + u(r'\cosh x', r'\sinh x') + [r'$\cosh x>0$ תמיד.'], r'\ln(\cosh x)', 'subst'),
45: (r'\frac{t^3}{1+t^4}', 't', 'הצבה', [r'(אותו אינטגרל כמו בשאלה 30 בקובץ.)'] + u('1+t^4', '4t^3', 't') + [r'$$\frac14\int\frac{4t^3}{1+t^4}dt$$'], r'\frac14\ln(1+t^4)', 'subst'),
46: (r'\frac{\cos(1+\sqrt y)}{\sqrt y}', 'y', 'הצבה', u(r'1+\sqrt y', r'\frac1{2\sqrt y}', 'y') + [r'$$2\int\cos(1+\sqrt y)\cdot\frac1{2\sqrt y}dy$$'], r'2\sin(1+\sqrt y)', 'subst'),
47: (r'\frac{e^x}{1+e^{2x}}', 'x', 'הצבה ואז arctan', [r'$e^{2x}=(e^x)^2$'] + u('e^x', 'e^x'), r'\arctan(e^x)', 'subst i_atan'),
48: (r'\sin^3x\cos x', 'x', 'הצבה', u(r'\sin x', r'\cos x'), r'\frac14\sin^4x', 'subst'),
49: (r'\frac{\cos x}{1+\sin^2x}', 'x', 'הצבה ואז arctan', u(r'\sin x', r'\cos x'), r'\arctan(\sin x)', 'subst i_atan'),
50: (r'\frac{\cos x}{1+\sin x}', 'x', 'הצבה', u(r'1+\sin x', r'\cos x'), r'\ln|1+\sin x|', 'subst'),
51: (r'xe^{5x}', 'x', 'בחלקים', P('e^{5x}', 'x', r'\frac15e^{5x}', '1') + [r'$$\frac15xe^{5x}-\frac15\int e^{5x}dx$$'], r'\frac15xe^{5x}-\frac1{25}e^{5x}', 'parts'),
52: (r'x\sin(x+2)', 'x', 'בחלקים', P(r'\sin(x+2)', 'x', r'-\cos(x+2)', '1') + [r'$$-x\cos(x+2)+\int\cos(x+2)\,dx$$'], r'-x\cos(x+2)+\sin(x+2)', 'parts'),
53: (r'(x^2+2x)\cos(2x)', 'x', 'בחלקים פעמיים', ['פעם ראשונה:'] + P(r'\cos(2x)', 'x^2+2x', r'\frac12\sin(2x)', '2x+2') + [r'$$\frac12(x^2+2x)\sin(2x)-\int(x+1)\sin(2x)\,dx$$', 'פעם שנייה, על האינטגרל שנשאר:'] + P(r'\sin(2x)', 'x+1', r'-\frac12\cos(2x)', '1') + [r'$$-\frac12(x+1)\cos(2x)+\frac12\int\cos(2x)\,dx$$'], r'\frac12(x^2+2x)\sin(2x)+\frac12(x+1)\cos(2x)-\frac14\sin(2x)', 'parts'),
54: (r'\frac{x^2}{e^{2x}}', 'x', 'בחלקים פעמיים', [r'$\frac{x^2}{e^{2x}}=x^2e^{-2x}$. פעם ראשונה:'] + P('e^{-2x}', 'x^2', r'-\frac12e^{-2x}', '2x') + [r'$$-\frac12x^2e^{-2x}+\int xe^{-2x}dx$$', 'פעם שנייה:'] + P('e^{-2x}', 'x', r'-\frac12e^{-2x}', '1') + [r'$$-\frac12x^2e^{-2x}-\frac12xe^{-2x}+\frac12\int e^{-2x}dx$$'], r'-e^{-2x}\left(\frac{x^2}2+\frac x2+\frac14\right)', 'parts'),
55: (r'x^3e^{x^2}', 'x', 'בחלקים', [r'מפרקים $x^3e^{x^2}=x^2\cdot(xe^{x^2})$, כי את $xe^{x^2}$ יודעים לעשות בהצבה $u=x^2$:'] + P('xe^{x^2}', 'x^2', r'\frac12e^{x^2}', '2x') + [r'$$\frac12x^2e^{x^2}-\int xe^{x^2}dx$$', r'(להשוואה: $\int xe^{x^2}dx=\frac12e^{x^2}+C$ נפתר מיד בהצבה, בלי חלקים.)'], r'\frac12(x^2-1)e^{x^2}', 'parts subst'),
56: (r'x^5\cos(x^3)', 'x', 'בחלקים', [r'מפרקים $x^5\cos(x^3)=x^3\cdot x^2\cos(x^3)$:'] + P(r'x^2\cos(x^3)', 'x^3', r'\frac13\sin(x^3)', '3x^2') + [r'$$\frac13x^3\sin(x^3)-\frac13\int\sin(x^3)\cdot3x^2\,dx$$'], r'\frac13x^3\sin(x^3)+\frac13\cos(x^3)', 'parts subst'),
57: (r'\ln x', 'x', r"בחלקים עם $f'=1$", P('1', r'\ln x', 'x', r'\frac1x') + [r'$$x\ln x-\int x\cdot\frac1xdx$$'], r'x\ln x-x', 'parts'),
58: (r'\sqrt x\ln x', 'x', 'בחלקים', P(r'x^{\frac12}', r'\ln x', r'\frac23x^{\frac32}', r'\frac1x') + [r'$$\frac23x^{\frac32}\ln x-\frac23\int x^{\frac12}dx$$'], r'\frac23x^{\frac32}\ln x-\frac49x^{\frac32}', 'parts'),
59: (r'\frac{\ln x}{\sqrt x}', 'x', 'בחלקים', P(r'x^{-\frac12}', r'\ln x', r'2x^{\frac12}', r'\frac1x') + [r'$$2\sqrt x\ln x-2\int x^{-\frac12}dx$$'], r'2\sqrt x\ln x-4\sqrt x', 'parts'),
60: (r'x^k\ln x', 'x', r'בחלקים ($k\neq-1$)', P('x^k', r'\ln x', r'\frac{x^{k+1}}{k+1}', r'\frac1x') + [r'$$\frac{x^{k+1}}{k+1}\ln x-\frac1{k+1}\int x^kdx$$'], r'\frac{x^{k+1}}{k+1}\ln x-\frac{x^{k+1}}{(k+1)^2}', 'parts'),
61: (r'\arctan x', 'x', r"בחלקים עם $f'=1$", P('1', r'\arctan x', 'x', r'\frac1{1+x^2}') + [r'$$x\arctan x-\frac12\int\frac{2x}{1+x^2}dx$$', r'ואז $u=1+x^2$.'], r'x\arctan x-\frac12\ln(1+x^2)', 'parts subst'),
62: (r'x\arctan x', 'x', 'בחלקים', P('x', r'\arctan x', r'\frac{x^2}2', r'\frac1{1+x^2}') + [r'$$\frac{x^2}2\arctan x-\frac12\int\frac{x^2}{1+x^2}dx$$', r'$$\frac{x^2}{1+x^2}=1-\frac1{1+x^2}$$'], r'\frac{x^2+1}2\arctan x-\frac x2', 'parts i_atan'),
63: (r'\arcsin x', 'x', r"בחלקים עם $f'=1$", P('1', r'\arcsin x', 'x', r'\frac1{\sqrt{1-x^2}}') + [r'$$x\arcsin x+\frac12\int(1-x^2)^{-\frac12}\cdot(-2x)\,dx$$', r'ואז $u=1-x^2$.'], r'x\arcsin x+\sqrt{1-x^2}', 'parts subst'),
64: (r'e^x\ln(1+e^x)', 'x', 'הצבה ואז חלקים', [r'= הצבה | $u=1+e^x,\quad du=e^xdx$', r'$$\int\ln u\,du$$', r"בחלקים, עם $f'(u)=1$ ו-$g(u)=\ln u$:", r'$$u\ln u-\int u\cdot\frac1udu=u\ln u-u+C_1$$', r'חוזרים ל-$x$, וה-1 נבלע בקבוע.'], r'(1+e^x)\ln(1+e^x)-e^x', 'subst parts'),
65: (r'e^{\sqrt x}', 'x', 'הצבה ואז חלקים', [r'= הצבה | $t=\sqrt x,\ x=t^2,\ dx=2t\,dt$', r'$$2\int te^tdt$$'] + P('e^t', 't', 'e^t', '1', 't') + [r'$$2\left(te^t-\int e^tdt\right)=2(t-1)e^t+C$$'], r'2(\sqrt x-1)e^{\sqrt x}', 'subst parts'),
66: (r'\sin(\sqrt x)', 'x', 'הצבה ואז חלקים', [r'= הצבה | $t=\sqrt x,\ x=t^2,\ dx=2t\,dt$', r'$$2\int t\sin t\,dt$$'] + P(r'\sin t', 't', r'-\cos t', '1', 't') + [r'$$2\left(-t\cos t+\int\cos t\,dt\right)$$'], r'-2\sqrt x\cos(\sqrt x)+2\sin(\sqrt x)', 'subst parts'),
67: (r'e^{3x}\cos(7x)', 'x', 'חלקים פעמיים, והאינטגרל חוזר', ['פעם ראשונה:'] + P('e^{3x}', r'\cos(7x)', r'\frac13e^{3x}', r'-7\sin(7x)') + [r'$$\frac13e^{3x}\cos(7x)+\frac73\int e^{3x}\sin(7x)\,dx$$', 'פעם שנייה:'] + P('e^{3x}', r'\sin(7x)', r'\frac13e^{3x}', r'7\cos(7x)') + [r'$$\frac13e^{3x}\cos(7x)+\frac79e^{3x}\sin(7x)-\frac{49}9\int e^{3x}\cos(7x)\,dx$$', 'האינטגרל המקורי חזר. מעבירים אותו לצד שמאל:', r'$$\frac{58}9\int e^{3x}\cos(7x)\,dx=\frac{e^{3x}}9(3\cos(7x)+7\sin(7x))$$'], r'e^{3x}\,\frac{3\cos(7x)+7\sin(7x)}{58}', 'parts'),
68: (r'e^{-x}\sin(2x)', 'x', 'חלקים פעמיים, והאינטגרל חוזר', ['פעם ראשונה:'] + P('e^{-x}', r'\sin(2x)', '-e^{-x}', r'2\cos(2x)') + [r'$$-e^{-x}\sin(2x)+2\int e^{-x}\cos(2x)\,dx$$', 'פעם שנייה:'] + P('e^{-x}', r'\cos(2x)', '-e^{-x}', r'-2\sin(2x)') + [r'$$-e^{-x}(\sin(2x)+2\cos(2x))-4\int e^{-x}\sin(2x)\,dx$$', 'מעבירים אגפים:', r'$$5\int e^{-x}\sin(2x)\,dx=-e^{-x}(\sin(2x)+2\cos(2x))$$'], r'-e^{-x}\,\frac{\sin(2x)+2\cos(2x)}5', 'parts'),
69: (r'\sin(\ln x)', 'x', 'חלקים פעמיים, והאינטגרל חוזר', ['פעם ראשונה:'] + P('1', r'\sin(\ln x)', 'x', r'\frac{\cos(\ln x)}x') + [r'$$x\sin(\ln x)-\int\cos(\ln x)\,dx$$', 'פעם שנייה:'] + P('1', r'\cos(\ln x)', 'x', r'-\frac{\sin(\ln x)}x') + [r'$$x(\sin(\ln x)-\cos(\ln x))-\int\sin(\ln x)\,dx$$', 'מעבירים אגפים:', r'$$2\int\sin(\ln x)\,dx=x(\sin(\ln x)-\cos(\ln x))$$'], r'\frac x2(\sin(\ln x)-\cos(\ln x))', 'parts'),
70: (r'\cos(\ln x)', 'x', 'חלקים פעמיים, והאינטגרל חוזר', ['פעם ראשונה:'] + P('1', r'\cos(\ln x)', 'x', r'-\frac{\sin(\ln x)}x') + [r'$$x\cos(\ln x)+\int\sin(\ln x)\,dx$$', 'פעם שנייה:'] + P('1', r'\sin(\ln x)', 'x', r'\frac{\cos(\ln x)}x') + [r'$$x(\cos(\ln x)+\sin(\ln x))-\int\cos(\ln x)\,dx$$', 'מעבירים אגפים:', r'$$2\int\cos(\ln x)\,dx=x(\cos(\ln x)+\sin(\ln x))$$'], r'\frac x2(\cos(\ln x)+\sin(\ln x))', 'parts'),
}
GR = {'ex10-s1': [(4, 5, 6, 7)], 'ex10-s2': [(1, 2, 3), (8, 9, 10), (11, 12, 13), (14, 15, 16)],
      'ex10-s3': [(17, 18, 19), (20, 21, 22), (23, 24, 25, 26), (27, 28, 29), (30, 31, 32), (33, 34, 35), (36, 37, 38), (39, 40, 41, 42), (43, 44, 45), (46, 47, 48), (49, 50)],
      'ex10-s4': [(51, 52), (53, 54), (55, 56), (57, 58, 59, 60), (61, 62, 63), (64, 65, 66), (67, 68), (69, 70)]}


def card(g):
    st, fs = [], {}
    for i, n in enumerate(g, 1):
        f, d, t, ls, r, ids = Q[n]; s = sol(n)
        st.append((f'שאלה {n} - {t}', [rf'$$\int {f}\,d{d}$$'] + ls + [rf'$$={r}+C$$'] + ([f'בקובץ הפתרון זו שאלה {s}.'] if s != n else [])))
        fs[i] = ids
    return dict(src='תרגול נוסף לתרגיל 10, שאלות ' + ', '.join(map(str, g)), q='חשבו: ' + ' '.join(rf'שאלה {n}: $\int {Q[n][0]}\,d{Q[n][1]}$.' for n in g), steps=st,
                ans=' '.join(rf'שאלה {n}: ${Q[n][4]}+C$.' for n in g), fs=fs)


A = {k: [card(g) for g in v] for k, v in GR.items()}
A['ex10-s4'].append(dict(src='תרגול נוסף לתרגיל 10, שאלות 71, 72', q=r'הראו: $\int e^{ax}\sin bx\,dx=e^{ax}\frac{a\sin bx-b\cos bx}{a^2+b^2}+C$, $\ \int e^{ax}\cos bx\,dx=e^{ax}\frac{a\cos bx+b\sin bx}{a^2+b^2}+C$.',
    steps=[('הדרך הקצרה: גוזרים את הצד הימני', ['אם הנגזרת היא האינטגרנד, הנוסחה נכונה. $a,b$ קבועים, לא שניהם 0.']),
      ('שאלה 71', [r'גוזרים את המונה לפי כלל המכפלה:', r'$$ae^{ax}(a\sin bx-b\cos bx)+e^{ax}(ab\cos bx+b^2\sin bx)$$', r'$ab\cos bx$ מצטמצם:', r'$$=e^{ax}(a^2+b^2)\sin bx$$', r'מחלקים ב-$a^2+b^2$ ומקבלים $e^{ax}\sin bx$ ✓']),
      ('שאלה 72', [r'$$ae^{ax}(a\cos bx+b\sin bx)+e^{ax}(-ab\sin bx+b^2\cos bx)$$', r'$ab\sin bx$ מצטמצם:', r'$$=e^{ax}(a^2+b^2)\cos bx$$', r'מחלקים ב-$a^2+b^2$ ומקבלים $e^{ax}\cos bx$ ✓', 'לשאלות 71 ו-72 אין פתרון בקובץ הפתרון.'])],
    fs={2: 'dp', 3: 'dp'}, ans='מ.ש.ל. (הפתרון נכתב כאן, כי בקובץ הפתרון אין פתרון לשתי השאלות האלה.)'))
assert sorted(n for v in GR.values() for g in v for n in g) == list(range(1, 71))
