# -*- coding: utf-8 -*-
# מבחני חזרה - חשבון דיפרנציאלי ואינטגרלי 1 (96002): 13 מבחנים, תשפ"א-תשפ"ז, ושלושה בחני אמצע (תשפ"ו, לדוגמה תשפ"ז, ותשפ"ז מ-18.12.2026).
# שאלה שהופיעה בכמה מבחנים מופיעה פעם אחת, ו-also מפרט את שאר המבחנים שבהם הופיעה.
# שאלה שכתוב בה "אין קשר בין הסעיפים" מפוצלת לפריטים נפרדים, כדי שאפשר יהיה לסנן לפי נושא.
# כל החישובים נבדקו (sympy).

SUBJECT = 'חדו״א 1'

EXAMS = [('21A', 'מועד א תשפ״א'), ('22A', 'מועד א תשפ״ב'), ('22B', 'מועד ב תשפ״ב'), ('23A', 'מועד א תשפ״ג'),
         ('23B', 'מועד ב תשפ״ג'), ('24A', 'מועד א תשפ״ד'), ('24S', 'מבחן דוגמה תשפ״ד'), ('25A', 'מועד א תשפ״ה'), ('25B', 'מועד ב תשפ״ה'),
         ('25S', 'מבחן דוגמה תשפ״ה'), ('26Q', 'בוחן אמצע תשפ״ו'), ('26A', 'מועד א תשפ״ו'), ('26B', 'מועד ב תשפ״ו'), ('27Q', 'בוחן אמצע לדוגמה תשפ״ז'), ('27M', 'בוחן אמצע תשפ״ז (18.12.26)'), ('27S', 'בחינה לדוגמה תשפ״ז')]

TOPICS = [
    ('func', 'פונקציות: חח״ע, על, תחום וטווח'),
    ('limits', 'גבולות'),
    ('cont', 'רציפות ומשפט ערך הביניים'),
    ('deriv', 'נגזרות, גזירות וישר משיק'),
    ('mvt', 'משפטי רול ולגראנז׳ ואי-שוויונות'),
    ('analysis', 'חקירת פונקציה: עלייה, קיצון, קמירות, אסימפטוטות'),
    ('indef', 'אינטגרל לא מסוים: הצבה, חלקים, שברים חלקיים'),
    ('definite', 'אינטגרל מסוים, שטח ופונקציה צוברת'),
    ('improper', 'אינטגרל מוכלל'),
]


def opts(*xs):
    return '§§OPTS§§' + '|||'.join(xs)


Q = [
# ============================================================== מועד א תשפ"א
dict(id='21A-m1', exam='21A', num='שאלה 1 (אמריקאית)', pts=8, topics=['analysis'], level=2, mc=True,
  q=r'נתונה $f(x)=x^2a^x$, $\ a>1$ פרמטר. מי מהטענות נכונה? '
    + opts(r'אם $a=e$ אז לכל $x<0$ מתקיים $f(x)\leq\frac4{e^2}$', r'לכל $a>1$, $f$ חד-חד ערכית בקטע $(-\infty,0)$',
           r'$g(x)=\frac1{f(x)}$ יורדת בקטע $\left(\frac{-2}{\ln a},0\right)$', r'$f$ עולה בקטע $\left[\frac{-2}{\ln a},0\right]$', r'$f$ לא גזירה ב-$x=0$'),
  steps=[
    (r'הנגזרת', [
      r'$$f^{\prime}(x)=2xa^x+x^2a^x\ln a=xa^x(2+x\ln a)$$',
      r'= | $f^{\prime}=0$ ב-$x=0$ וב-$x=-\frac2{\ln a}$',
      r'= עולה | $\left(-\infty,-\frac2{\ln a}\right)$ ו-$(0,\infty)$',
      r'= יורדת | $\left(-\frac2{\ln a},0\right)$']),
    (r'בודקים את א ($a=e$)', [
      r'בתחום $x<0$ המקסימום הוא ב-$x=-2$: $f(-2)=4e^{-2}$, וכש-$x\to-\infty$ $f\to0$. לכן $f(x)\leq\frac4{e^2}$ ✓']),
    (r'שאר הטענות', [
      r'= ב | עולה ואז יורדת ב-$(-\infty,0)$ - לא חח"ע ✗',
      r'= ג | $f$ יורדת שם ⇒ $\frac1f$ עולה ✗',
      r'= ד | שם $f$ יורדת ✗',
      r'= ה | $f$ גזירה בכל מקום ✗']),
  ],
  ans=r'א'),

dict(id='21A-m2', exam='21A', num='שאלה 2 (אמריקאית)', pts=8, topics=['limits'], level=2, mc=True,
  q=r'$a,b>0$. מהו $\lim_{x\to a}\left(\frac xa\right)^{\frac b{x-a}}$? '
    + opts(r'$e^{b/a}$ לכל $a,b>0$', r'$e^{-b/a}$ לכל $a,b>0$', r'הגבול קיים רק אם $a\neq1$', r'$\infty$ לכל $a,b>0$', r'$0$ לכל $a,b>0$'),
  steps=[
    (r'גבול מסוג $1^\infty$ - דרך $e^{\ln}$', [
      r'↓ $\left(\frac xa\right)^{\frac b{x-a}}=e^{\frac{b\ln(x/a)}{x-a}}$',
      r'↓ $\lim_{x\to a}\frac{\ln x-\ln a}{x-a}=(\ln x)^{\prime}\big|_{x=a}=\frac1a$ | הגדרת הנגזרת',
      r'↓ הגבול $=e^{b/a}$']),
  ],
  ans=r'א'),

dict(id='21A-m3', exam='21A', num='שאלה 3 (אמריקאית)', pts=8, topics=['definite', 'deriv'], level=2, mc=True,
  q=r'$f(x)=(\cos\pi x)\cdot\int_1^{x^3}\frac{\cos\left(\frac\pi4t\right)}{t^2+1}\,dt$. הערך של $f^{\prime}(1)$ הוא: '
    + opts(r'$-\frac34\sqrt2$', r'$0$', r'$f$ לא גזירה ב-1', r'$-\frac12$', r'$\frac12$'),
  steps=[
    (r'כלל המכפלה והמשפט היסודי', [
      r'$$f^{\prime}(x)=-\pi\sin(\pi x)\int_1^{x^3}\dots\,dt+\cos(\pi x)\cdot\frac{\cos\left(\frac\pi4x^3\right)}{x^6+1}\cdot3x^2$$']),
    (r'מציבים $x=1$', [
      r'האינטגרל מ-1 עד 1 הוא 0, ו-$\cos\pi=-1$:',
      r'$$f^{\prime}(1)=-1\cdot\frac{\cos\frac\pi4}{2}\cdot3=-\frac{3\sqrt2}{4}$$']),
  ],
  ans=r'א'),

dict(id='21A-m4', exam='21A', num='שאלה 4 (אמריקאית)', pts=8, topics=['analysis'], level=2, mc=True,
  q=r'$f(x)=\frac{e^x}{\ln^2x+e^{2x}}$. מי מהטענות נכונה? '
    + opts(r'$y=0$ אסימפטוטה אופקית של $f$', r'$f$ מוגדרת לכל $x$', r'$x=0$ אסימפטוטה אנכית', r'$x=1$ אסימפטוטה אנכית', r'$y=3$ אסימפטוטה אופקית'),
  steps=[
    (r'תחום', [
      r'$\ln x$ מוגדר רק ל-$x>0$, והמכנה חיובי שם - תחום $x>0$.']),
    (r'קצוות התחום', [
      r'= $x\to0^+$ | $\ln^2x\to\infty$ ⇒ $f\to0$: אין אסימפטוטה אנכית',
      r'= $x\to\infty$ | $f\approx\frac{e^x}{e^{2x}}=e^{-x}\to0$ ⇒ $y=0$ אופקית ✓']),
  ],
  ans=r'א'),

dict(id='21A-m5', exam='21A', num='שאלה 5 (אמריקאית)', pts=8, topics=['improper'], level=1, mc=True,
  q=r'$\int_4^\infty\frac{ax^2+bx}{x^3+2}\,dx$, $\ a,b\geq0$. מי מהטענות נכונה? '
    + opts(r'אם $a=0,b=5$ האינטגרל מתכנס', r'אם $a=5,b=1$ מתכנס', r'אם $a=5,b=0$ מתכנס', r'אם $a=0,b=1$ מתבדר', r'אם $a=0,b=0$ מתבדר'),
  steps=[
    (r'השוואה גבולית', [
      r'= $a>0$ | $\frac{ax^2+bx}{x^3+2}\sim\frac ax$ ⇒ מתבדר',
      r'= $a=0,\ b>0$ | $\sim\frac b{x^2}$ ⇒ מתכנס',
      r'= $a=b=0$ | האינטגרנד 0 ⇒ מתכנס (ל-0)']),
  ],
  ans=r'א'),

dict(id='21A-m6', exam='21A', num='שאלה 6 (אמריקאית)', pts=8, topics=['cont', 'limits'], level=2, mc=True,
  q=r'$f(x)=\frac{\arcsin(bx)}x$ ל-$0<x\leq\frac1b$, $\ f(0)=a$, $\ f(x)=\frac{e^{-x}-e^x}{\ln(1-x)}$ ל-$x<0$; $a,b>0$. מי מהטענות נכונה? '
    + opts(r'לא יתכן ש-$x=0$ נקודת אי-רציפות מסוג שני', r'אם $a=2,b=2$ אז $x=0$ אי-רציפות סליקה', r'אם $a=2,b=1$ אז $f$ רציפה ב-0',
           r'אם $a=1,b=2$ אז $x=0$ אי-רציפות מסוג ראשון', r'אם $a=2,b=2$ אז $x=0$ אי-רציפות מסוג ראשון'),
  steps=[
    (r'הגבולות החד-צדדיים', [
      r'= $x\to0^+$ | $\frac{\arcsin bx}x\to b$',
      r'= $x\to0^-$ | $\frac{e^{-x}-e^x}{\ln(1-x)}\approx\frac{-2x}{-x}=2$']),
    (r'מסקנות', [
      r'שני הגבולות תמיד סופיים ⇒ אף פעם לא מסוג שני ✓ (א).',
      r'= $a=b=2$ | רציפה (ב, ה ✗)',
      r'= $a=2,b=1$ | קפיצה (ג ✗)',
      r'= $a=1,b=2$ | הגבולות שווים ל-2 ≠ 1: סליקה (ד ✗)']),
  ],
  ans=r'א'),

dict(id='21A-8', exam='21A', num='שאלה 8', pts=18, topics=['analysis'], level=2,
  q=r'נתונה $f(x)=\left(\sqrt[3]{x^2}-4\right)^2$. (8.1) מצאו תחומי עלייה, ירידה ונקודות קיצון מקומיות. (8.2) מצאו את כל ערכי $m$ שעבורם למשוואה $f(x)=m$ יש בדיוק 2 פתרונות.',
  steps=[
    (r'הנגזרת', [
      r'$$f^{\prime}(x)=2\left(x^{\frac23}-4\right)\cdot\frac23x^{-\frac13}=\frac{4\left(x^{\frac23}-4\right)}{3\sqrt[3]x}$$',
      r'= | $f^{\prime}=0$ ב-$x^{\frac23}=4$, כלומר $x=\pm8$',
      r'= | $f^{\prime}$ לא מוגדרת ב-$x=0$ (אבל $f$ רציפה שם)']),
    (r'טבלת סימנים', [
      r'= $x<-8$ | $f^{\prime}<0$ - יורדת',
      r'= $-8<x<0$ | $f^{\prime}>0$ - עולה',
      r'= $0<x<8$ | $f^{\prime}<0$ - יורדת',
      r'= $x>8$ | $f^{\prime}>0$ - עולה']),
    (r'קיצון', [
      r'= מינימום | $(\pm8,\ 0)$',
      r'= מקסימום מקומי | $(0,\ 16)$ - נקודה שבה $f$ לא גזירה']),
    (r'(8.2) לפי הגרף ($f$ זוגית, $f\to\infty$ באינסוף)', [
      r'= $m<0$ | אין פתרון',
      r'= $m=0$ | 2 פתרונות ($\pm8$) ✓',
      r'= $0<m<16$ | 4 פתרונות',
      r'= $m=16$ | 3 פתרונות',
      r'= $m>16$ | 2 פתרונות ✓']),
  ],
  ans=r'עולה ב-$(-8,0)\cup(8,\infty)$, יורדת ב-$(-\infty,-8)\cup(0,8)$; מינימום $(\pm8,0)$, מקסימום $(0,16)$; $\ m=0$ או $m>16$'),

dict(id='21A-9', exam='21A', num='שאלה 9', pts=18, topics=['cont'], level=1,
  q=r'תהי $f$ רציפה ב-$\mathbb{R}$. הוכיחו כי למשוואה $x+2\sin f(x)=1$ יש פתרון בקטע $[-2,3]$.',
  steps=[
    (r'פונקציית עזר', [
      r'$g(x)=x+2\sin f(x)-1$ - רציפה (הרכבה וסכום של רציפות).']),
    (r'סימנים בקצוות', [
      r'= | $g(-2)=-3+2\sin f(-2)\leq-1<0$',
      r'= | $g(3)=2+2\sin f(3)\geq0$']),
    (r'משפט ערך הביניים', [
      r'אם $g(3)=0$ - סיימנו. אחרת $g(3)>0>g(-2)$, ולפי משפט ערך הביניים יש $c\in(-2,3)$ עם $g(c)=0$.']),
  ],
  ans=r'יש $c\in[-2,3]$ עם $c+2\sin f(c)=1$'),

dict(id='21A-10', exam='21A', num='שאלה 10', pts=18, topics=['improper', 'indef'], level=2,
  q=r'הוכיחו שהאינטגרל המוכלל $\int_e^\infty\frac{\ln x}{x^2}\,dx$ מתכנס וחשבו את ערכו.',
  steps=[
    (r'גבול במקום האינסוף', [
      r'$$\int_e^\infty\frac{\ln x}{x^2}dx=\lim_{k\to\infty}\int_e^k\frac{\ln x}{x^2}dx$$']),
    (r'אינטגרציה בחלקים', [
      r'= | $f(x)=\ln x$, $\ g^{\prime}(x)=\frac1{x^2}$',
      r'= | $f^{\prime}(x)=\frac1x$, $\ g(x)=-\frac1x$',
      r'$$\int_e^k\frac{\ln x}{x^2}dx=\left[-\frac{\ln x}x\right]_e^k+\int_e^k\frac1{x^2}dx$$',
      r'$$=\frac1e-\frac{\ln k}k-\frac1k+\frac1e$$']),
    (r'הגבול', [
      r'↓ $k\to\infty$: $\frac{\ln k}k\to0$ | לופיטל',
      r'↓ האינטגרל מתכנס ל-$\frac2e$']),
  ],
  ans=r'$\frac2e$'),

dict(id='21A-11', exam='21A', num='שאלה 11', pts=18, topics=['definite', 'indef'], level=2,
  q=r'חשבו את $\int_1^3\frac{x}{x^2-6x+13}\,dx$.',
  steps=[
    (r'השלמה לריבוע והצבה', [
      r'↓ $x^2-6x+13=(x-3)^2+4$',
      r'= הצבה | $t=x-3$, $\ x=t+3$, $\ dt=dx$',
      r'= גבולות | $x=1\Rightarrow t=-2$, $\ x=3\Rightarrow t=0$',
      r'$$\int_{-2}^0\frac{t+3}{t^2+4}dt$$']),
    (r'שני אינטגרלים', [
      r'= | $\int\frac{t}{t^2+4}dt=\frac12\ln(t^2+4)$',
      r'= | $\int\frac3{t^2+4}dt=\frac32\arctan\frac t2$']),
    (r'מציבים גבולות', [
      r'↓ $\frac12(\ln4-\ln8)+\frac32\left(0-\arctan(-1)\right)$',
      r'↓ $=-\frac12\ln2+\frac{3\pi}8$']),
  ],
  ans=r'$\frac{3\pi}8-\frac12\ln2$'),

# ============================================================== מועד א תשפ"ב
dict(id='22A-m1', exam='22A', num='שאלה 1 (אמריקאית)', pts=8, topics=['cont', 'definite'], level=3, mc=True,
  q=r'$f(x)=\frac{\int_0^{x^2}4\sin(t^3)dt}{x^8}$ ל-$x>0$, $\ f(0)=a$, $\ f(x)=\frac{\ln(1+2x)}x+b$ ל-$x<0$. '
    r'(A) אם $a\neq1,b=-1$ אז $x=0$ סליקה. (B) אין $a,b$ שעבורם $f$ רציפה ב-0. (C) אם $b\neq-1$ אז $x=0$ קפיצה. מי נכונה? '
    + opts(r'נכונות: A, C; שגויה: B', r'נכונה: A; שגויות: B, C', r'נכונות: A, B; שגויה: C', r'כולן שגויות', r'כולן נכונות'),
  steps=[
    (r'הגבול מימין - לופיטל והמשפט היסודי', [
      r'$$\lim_{x\to0^+}\frac{4\sin(x^6)\cdot2x}{8x^7}=\lim\frac{\sin(x^6)}{x^6}=1$$']),
    (r'הגבול משמאל', [
      r'$\frac{\ln(1+2x)}x\to2$, ולכן הגבול $2+b$.']),
    (r'בודקים', [
      r'= A | $b=-1$: שני הגבולות 1, $f(0)=a\neq1$ ⇒ סליקה ✓',
      r'= B | $a=1,b=-1$ - רציפה ✗',
      r'= C | $b\neq-1$: גבולות סופיים ושונים ⇒ קפיצה ✓']),
  ],
  ans=r'א'),

dict(id='22A-m2', exam='22A', num='שאלה 2 (אמריקאית)', pts=8, topics=['deriv'], level=1, mc=True, also=['24S', '25S'],
  q=r'$f$ גזירה, $f(3)=3$, $f^{\prime}(3)=2$, ו-$g(x)=\sqrt{xf(x)-5}$. אז $g^{\prime}(3)$ שווה ל: '
    + opts(r'$\frac94$', r'$\frac32$', r'$0$', r'$\frac49$', r'$\frac23$'),
  steps=[
    (r'כלל השרשרת והמכפלה', [
      r'$$g^{\prime}(x)=\frac{f(x)+xf^{\prime}(x)}{2\sqrt{xf(x)-5}}$$',
      r'↓ $g^{\prime}(3)=\frac{3+3\cdot2}{2\sqrt{9-5}}=\frac94$']),
  ],
  ans=r'א'),

dict(id='22A-m3', exam='22A', num='שאלה 3 (אמריקאית)', pts=8, topics=['deriv'], level=1, mc=True, also=['24S'],
  q=r'הישר $y=x-3$ משיק לגרף $f(x)=x^4-ax^3+b$ ב-$x=1$. הערך של $a+b$: ' + opts(r'$-1$', r'$0$', r'$1$', r'$2$', r'$-2$'),
  steps=[
    (r'שני תנאים', [
      r'= שיפוע | $f^{\prime}(1)=4-3a=1\Rightarrow a=1$',
      r'= נקודה | $f(1)=1-a+b=-2\Rightarrow b=-2$',
      r'$a+b=-1$.']),
  ],
  ans=r'א'),

dict(id='22A-m4', exam='22A', num='שאלה 4 (אמריקאית)', pts=8, topics=['limits'], level=2, mc=True, also=['24S'],
  q=r'$f$ גזירה, $\lim_{x\to\infty}f(x)=\infty$, $\lim_{x\to\infty}f^{\prime}(x)=7$. אז $\lim_{x\to\infty}\left(1+\frac1{f(x)}\right)^x$ שווה ל: '
    + opts(r'$e^{1/7}$', r'$1$', r'$0$', r'$\infty$', r'$e^7$'),
  steps=[
    (r'גבול מסוג $1^\infty$', [
      r'↓ $\left(1+\frac1f\right)^x=\left[\left(1+\frac1f\right)^f\right]^{x/f}$',
      r'↓ $\lim\frac x{f(x)}=\lim\frac1{f^{\prime}(x)}=\frac17$ | לופיטל ($\frac\infty\infty$)',
      r'↓ הגבול $=e^{1/7}$']),
  ],
  ans=r'א'),

dict(id='22A-m5', exam='22A', num='שאלה 5 (אמריקאית)', pts=8, topics=['analysis'], level=2, mc=True,
  q=r'$f(x)=x+x\arctan x$. (A) $y=\left(1+\frac\pi2\right)x-1$ אסימפטוטה משופעת באינסוף. (B) $f$ קמורה (מחייכת) ב-$(0,\infty)$ וקעורה (עצובה) ב-$(-\infty,0)$. (C) $f$ קעורה ב-$(0,\infty)$ וקמורה ב-$(-\infty,0)$. מי נכונה? '
    + opts(r'נכונה: A; שגויות: B, C', r'נכונות: A, B; שגויה: C', r'נכונות: A, C; שגויה: B', r'כולן שגויות', r'נכונה: B; שגויות: A, C'),
  steps=[
    (r'(A) אסימפטוטה $y=ax+b$', [
      r'↓ $a=\lim_{x\to\infty}\frac{f(x)}x=\lim(1+\arctan x)=1+\frac\pi2$',
      r'↓ $b=\lim_{x\to\infty}(f(x)-ax)=\lim x\left(\arctan x-\frac\pi2\right)$',
      r'↓ $=\lim\frac{\arctan x-\frac\pi2}{1/x}=-1$ | לופיטל',
      r'A נכונה.']),
    (r'(B), (C)', [
      r'$$f^{\prime\prime}(x)=\frac{2}{(1+x^2)^2}>0$$',
      r'$f$ קמורה (מחייכת) בכל הישר - B ו-C שגויות.']),
  ],
  ans=r'א'),

dict(id='22A-m6', exam='22A', num='שאלה 6 (אמריקאית)', pts=8, topics=['definite'], level=1, mc=True,
  q=r'מחשבים את $\int_1^8x\sqrt{3x+1}\,dx$ בהצבה $u=\sqrt{3x+1}$. מתקבל: '
    + opts(r'$\frac29\int_2^5(u^2-1)u^2\,du$', r'$\frac13\int_2^5(u^2-1)u\,du$', r'$\frac29\int_1^8(u^2-1)u\,du$', r'$\frac13\int_1^8(u^2-1)u^2\,du$', r'אף תשובה לא נכונה'),
  steps=[
    (r'ההצבה', [
      r'= | $x=\frac{u^2-1}3,\ \ dx=\frac{2u}3du$',
      r'= גבולות | $x=1\to u=2$, $\ x=8\to u=5$',
      r'↓ $x\sqrt{3x+1}\,dx=\frac{u^2-1}3\cdot u\cdot\frac{2u}3du=\frac29(u^2-1)u^2du$']),
  ],
  ans=r'א'),

dict(id='22A-7', exam='22A', num='שאלה 7', pts=18, topics=['cont', 'analysis'], level=2,
  q=r'$f(x)=x^{\frac1x}$ ל-$x>0$, $\ f(0)=0$. (א) הוכיחו ש-$f$ רציפה מימין ב-0. (ב) מצאו תחומי עלייה וירידה. (ג) האם יש ל-$f$ אסימפטוטה אופקית? אם כן, מהי?',
  steps=[
    (r'(א)', [
      r'↓ $x^{1/x}=e^{\frac{\ln x}x}$',
      r'↓ $x\to0^+$: $\frac{\ln x}x\to-\infty$ | $\ln x\to-\infty$, $\frac1x\to\infty$',
      r'↓ $f(x)\to0=f(0)$ ✓']),
    (r'(ב)', [
      r'$$f^{\prime}(x)=x^{\frac1x}\cdot\frac{1-\ln x}{x^2}$$',
      r'= עולה | $(0,e)$',
      r'= יורדת | $(e,\infty)$, מקסימום $e^{1/e}$ ב-$x=e$']),
    (r'(ג)', [
      r'$\frac{\ln x}x\to0$ כש-$x\to\infty$, ולכן $f\to e^0=1$: אסימפטוטה אופקית $y=1$ (ב-$+\infty$; התחום $x\geq0$).']),
  ],
  ans=r'עולה ב-$(0,e)$, יורדת ב-$(e,\infty)$; $\ y=1$'),

dict(id='22A-8', exam='22A', num='שאלה 8', pts=18, topics=['mvt'], level=2,
  q=r'$f$ גזירה ב-$\mathbb{R}$, $-2<f^{\prime}(x)<2$ לכל $x$, ו-$f(1)=3$. מצאו שני מספרים $a,b$ כך ש-$a<f(5)<b$.',
  steps=[
    (r'לגראנז׳ בקטע $[1,5]$', [
      r'יש $c\in(1,5)$ עם $f^{\prime}(c)=\frac{f(5)-f(1)}{5-1}=\frac{f(5)-3}4$.']),
    (r'חוסמים', [
      r'↓ $-2<\frac{f(5)-3}4<2$',
      r'↓ $-8<f(5)-3<8\Rightarrow-5<f(5)<11$']),
  ],
  ans=r'$a=-5,\ b=11$'),

dict(id='22A-9', exam='22A', num='שאלה 9', pts=18, topics=['indef', 'improper'], level=2,
  q=r'(א) חשבו $\int\frac{x-4}{(x+1)(x^2+4)}dx$. (ב) קבעו אם $\int_5^\infty\frac{x-4}{(x+1)(x^2+4)}dx$ מתכנס או מתבדר.',
  steps=[
    (r'(א) שברים חלקיים', [
      r'$$\frac{x-4}{(x+1)(x^2+4)}=\frac A{x+1}+\frac{Bx+C}{x^2+4}$$',
      r'= $x=-1$ | $-5=5A\Rightarrow A=-1$',
      r'= מקדם $x^2$ | $0=A+B\Rightarrow B=1$',
      r'= מקדם חופשי | $-4=4A+C\Rightarrow C=0$']),
    (r'האינטגרל', [
      r'$$-\ln|x+1|+\frac12\ln(x^2+4)+C=\ln\frac{\sqrt{x^2+4}}{|x+1|}+C$$']),
    (r'(ב)', [
      r'$$\lim_{k\to\infty}\left[\ln\frac{\sqrt{x^2+4}}{|x+1|}\right]_5^k$$',
      r'↓ $\ln\frac{\sqrt{k^2+4}}{k+1}\to\ln1=0$ כש-$k\to\infty$',
      r'↓ $\int_5^\infty=0-\ln\frac{\sqrt{29}}6=\ln\frac6{\sqrt{29}}$',
      r'מתכנס (גם בהשוואה גבולית עם $g(x)=\frac1{x^2}$).']),
  ],
  ans=r'(א) $-\ln|x+1|+\frac12\ln(x^2+4)+C$; (ב) מתכנס, $\ln\frac6{\sqrt{29}}$'),

dict(id='22A-10', exam='22A', num='שאלה 10', pts=18, topics=['indef'], level=2,
  q=r'חשבו $\int\sin^4(2x)\,dx$.',
  steps=[
    (r'הורדת חזקה', [
      r'הזהויות: $\sin^2\alpha=\frac12(1-\cos2\alpha)$, $\ \cos^2\alpha=\frac12(1+\cos2\alpha)$',
      r'↓ $\sin^4(2x)=\left(\frac{1-\cos4x}2\right)^2=\frac14(1-2\cos4x+\cos^24x)$',
      r'↓ $\cos^24x=\frac12(1+\cos8x)$',
      r'↓ $\sin^4(2x)=\frac{3-4\cos4x+\cos8x}8$']),
    (r'מבצעים אינטגרל', [
      r'$$\frac{3x}8-\frac{\sin4x}8+\frac{\sin8x}{64}+C$$']),
  ],
  ans=r'$\frac{3x}8-\frac{\sin4x}8+\frac{\sin8x}{64}+C$'),

# ============================================================== מועד ב תשפ"ב
dict(id='22B-m1', exam='22B', num='שאלה 1 (אמריקאית)', pts=8, topics=['cont', 'limits'], level=2, mc=True, also=['25S'],
  q=r'$f(x)=\frac{(x+5)\sin(x^2)}{1-\cos x}$ ל-$0<x<\frac\pi2$, $\ f(0)=a$, $\ f(x)=-\frac{\ln(1-10x)}x$ ל-$x<0$. (A) אם $a=10$, $f$ רציפה ב-0. (B) אם $a=8$, $x=0$ סליקה. (C) $x=0$ קפיצה. מי נכונה? '
    + opts(r'נכונות: A, B; שגויה: C', r'נכונה: A; שגויות: B, C', r'נכונה: B; שגויות: A, C', r'כולן שגויות', r'נכונה: C; שגויות: A, B'),
  steps=[
    (r'הגבולות', [
      r'= $x\to0^+$ | $1-\cos x\approx\frac{x^2}2$ ⇒ $\frac{5x^2}{x^2/2}=10$',
      r'= $x\to0^-$ | $-\frac{-10x}x=10$']),
    (r'מסקנה', [
      r'הגבול 10 משני הצדדים: $a=10$ רציפה (A ✓), $a\neq10$ סליקה (B ✓), אף פעם לא קפיצה (C ✗).']),
  ],
  ans=r'א'),

dict(id='22B-m2', exam='22B', num='שאלה 2 (אמריקאית)', pts=8, topics=['mvt', 'cont'], level=2, mc=True, also=['25S'],
  q=r'$f$ רציפה ב-$[0,\pi]$, גזירה ב-$(0,\pi)$, $f(0)=f(\pi)=0$, $g(x)=\sin x+f(x)$. (A) יש $c\in(0,\pi)$ עם $g^{\prime}(c)=0$ (רול). (B) יש $c\in(0,\pi)$ עם $g(c)=0$ (ערך הביניים). (C) $g(x)>f(x)$ לכל $x\in(0,\pi)$. מי נכונה? '
    + opts(r'נכונות: A, C; שגויה: B', r'נכונה: A; שגויות: B, C', r'נכונה: B; שגויות: A, C', r'כולן נכונות', r'נכונה: C; שגויות: A, B'),
  steps=[
    (r'בודקים', [
      r'= A | $g(0)=g(\pi)=0$, רציפה וגזירה ⇒ רול ✓',
      r'= B | דוגמה נגדית: $f\equiv0$, אז $g=\sin x>0$ ב-$(0,\pi)$ ✗',
      r'= C | $g-f=\sin x>0$ ✓']),
  ],
  ans=r'א'),

dict(id='22B-m3', exam='22B', num='שאלה 3 (אמריקאית)', pts=8, topics=['deriv'], level=2, mc=True,
  q=r'$f(x)=x^2\sin\frac1x$ ל-$x\neq0$, $f(0)=0$. הערך של $f^{\prime}(0)+f^{\prime}\left(\frac1\pi\right)$: '
    + opts(r'$1$', r'$0$', r'לא קיים, $f$ לא גזירה ב-0', r'$\pi$', r'$\frac1\pi$'),
  steps=[
    (r'$f^{\prime}(0)$ לפי ההגדרה', [
      r'$$f^{\prime}(0)=\lim_{\Delta x\to0}\frac{(\Delta x)^2\sin\frac1{\Delta x}-0}{\Delta x}=\lim_{\Delta x\to0}\Delta x\sin\frac1{\Delta x}=0$$']),
    (r'$f^{\prime}\left(\frac1\pi\right)$', [
      r'↓ $f^{\prime}(x)=2x\sin\frac1x-\cos\frac1x$',
      r'↓ $f^{\prime}\left(\frac1\pi\right)=\frac2\pi\sin\pi-\cos\pi=1$']),
  ],
  ans=r'א'),

dict(id='22B-m4', exam='22B', num='שאלה 4 (אמריקאית)', pts=8, topics=['deriv'], level=2, mc=True, also=['25S'],
  q=r'$f(x)=(2+\cos x)^{x^2+x}$, ו-$y=ax+b$ משיק לגרף בנקודה $(0,1)$. $y(2)$ שווה ל: '
    + opts(r'$1+2\ln3$', r'$2+3\ln3$', r'$2+4\ln3$', r'$\ln3$', r'$4\ln3$'),
  steps=[
    (r'גזירה לוגריתמית', [
      r'$$\frac{f^{\prime}}f=(2x+1)\ln(2+\cos x)-\frac{(x^2+x)\sin x}{2+\cos x}$$',
      r'↓ $f^{\prime}(0)=1\cdot\ln3=\ln3$',
      r'↓ $y=x\ln3+1\Rightarrow y(2)=1+2\ln3$']),
  ],
  ans=r'א'),

dict(id='22B-m5', exam='22B', num='שאלה 5 (אמריקאית)', pts=8, topics=['definite', 'analysis'], level=2, mc=True, also=['25S'],
  q=r'$f(x)=\int_0^{x^2-3x}e^{t^2}dt$. מי נכונה? '
    + opts(r'$\lim_{x\to0}\frac{f(x)}x=-3$', r'$x=\frac32$ מקסימום מקומי', r'$x=\frac32$ נקודת פיתול', r'$f$ מתאפסת רק ב-$x=0$', r'ציר $y$ אסימפטוטה אנכית'),
  steps=[
    (r'הנגזרת', [
      r'$$f^{\prime}(x)=e^{(x^2-3x)^2}(2x-3)$$']),
    (r'בודקים', [
      r'= א | $\lim\frac{f(x)}x=f^{\prime}(0)=-3$ ✓ (כי $f(0)=0$)',
      r'= ב | $f^{\prime}$ עוברת מ-$-$ ל-$+$ ב-$\frac32$: מינימום ✗',
      r'= ד | $f=0$ גם ב-$x=3$ ✗']),
  ],
  ans=r'א'),

dict(id='22B-m6', exam='22B', num='שאלה 6 (אמריקאית)', pts=8, topics=['improper'], level=1, mc=True, also=['25S'],
  q=r'$\int_0^\infty\frac{x}{(3x^2+1)^4}dx$: ' + opts(r'מתכנס ל-$\frac1{18}$', r'מתכנס ל-0', r'מתכנס ל-$-\frac13$', r'מתכנס ל-1', r'מתבדר'),
  steps=[
    (r'גבול והצבה', [
      r'$$\int_0^\infty\frac{x}{(3x^2+1)^4}dx=\lim_{k\to\infty}\int_0^k\frac{x}{(3x^2+1)^4}dx$$',
      r'= הצבה | $t=3x^2+1$, $\ dt=6x\,dx$',
      r'= גבולות | $x=0\Rightarrow t=1$, $\ x=k\Rightarrow t=3k^2+1$']),
    (r'מחשבים', [
      r'$$\frac16\int_1^{3k^2+1}\frac{dt}{t^4}=\left[-\frac1{18t^3}\right]_1^{3k^2+1}$$',
      r'↓ $=\frac1{18}-\frac1{18(3k^2+1)^3}\to\frac1{18}$']),
  ],
  ans=r'א'),

dict(id='22B-7', exam='22B', num='שאלה 7', pts=18, topics=['analysis'], level=2, also=['25S'],
  q=r'$f(x)=\frac{\ln x}x$. (א) מצאו תחומי עלייה/ירידה ונקודות קיצון. (ב) מצאו תחומי קמירות/קעירות ונקודות פיתול.',
  steps=[
    (r'(א)', [
      r'$$f^{\prime}(x)=\frac{1-\ln x}{x^2}$$',
      r'= עולה | $(0,e)$',
      r'= יורדת | $(e,\infty)$',
      r'= מקסימום | $\left(e,\frac1e\right)$']),
    (r'(ב)', [
      r'$$f^{\prime\prime}(x)=\frac{2\ln x-3}{x^3}$$',
      r'= קעורה | $\left(0,e^{3/2}\right)$',
      r'= קמורה | $\left(e^{3/2},\infty\right)$',
      r'= פיתול | $\left(e^{3/2},\ \frac3{2e^{3/2}}\right)$']),
  ],
  ans=r'מקסימום $\left(e,\frac1e\right)$; פיתול ב-$x=e^{3/2}$'),

dict(id='22B-8', exam='22B', num='שאלה 8', pts=18, topics=['cont'], level=1, also=['25S'],
  q=r'$f:[0,1]\to[0,2]$ רציפה. הוכיחו שיש $a\in[0,1]$ עם $f(a)=2a^2$. (הדרכה: $g(x)=f(x)-2x^2$.)',
  steps=[
    (r'הקצוות', [
      r'= | $g(0)=f(0)\geq0$',
      r'= | $g(1)=f(1)-2\leq0$ (כי $f(1)\leq2$)']),
    (r'ערך הביניים', [
      r'$g$ רציפה. אם אחד הקצוות 0 - סיימנו; אחרת $g(0)>0>g(1)$ ויש $a$ עם $g(a)=0$, כלומר $f(a)=2a^2$.']),
  ],
  ans=r'קיימת (משפט ערך הביניים על $g$)'),

dict(id='22B-9', exam='22B', num='שאלה 9', pts=18, topics=['limits'], level=2, also=['25S'],
  q=r'חשבו $\lim_{x\to\infty}\left(\frac{x^2+x+3}{x^2+9}\right)^{2x}$.',
  steps=[
    (r'כותבים כ-$1+$משהו', [
      r'↓ $\frac{x^2+x+3}{x^2+9}=1+\frac{x-6}{x^2+9}$',
      r'↓ $\lim2x\cdot\frac{x-6}{x^2+9}=2$',
      r'↓ הגבול $=e^2$']),
  ],
  ans=r'$e^2$'),

dict(id='22B-10', exam='22B', num='שאלה 10', pts=18, topics=['definite'], level=2, also=['25S'],
  q=r'חשבו $\int_{\ln\frac\pi2}^{\ln\pi}e^{2x}\sin(e^x)\,dx$.',
  steps=[
    (r'הצבה $u=e^x$', [
      r'= | $du=e^xdx$, $\ e^{2x}dx=u\,du$',
      r'= גבולות | $\frac\pi2\to\pi$',
      r'$$\int_{\pi/2}^\pi u\sin u\,du$$']),
    (r'בחלקים', [
      r'= | $f=u$, $\ g^{\prime}=\sin u$',
      r'= | $f^{\prime}=1$, $\ g=-\cos u$',
      r'↓ $\left[-u\cos u\right]_{\pi/2}^{\pi}+\int_{\pi/2}^\pi\cos u\,du$',
      r'↓ $=\pi+\left[\sin u\right]_{\pi/2}^\pi=\pi-1$']),
  ],
  ans=r'$\pi-1$'),

# ============================================================== מועד א תשפ"ג
dict(id='23A-m1', exam='23A', num='שאלה 1 (אמריקאית)', pts=8, topics=['cont', 'limits'], level=2, mc=True,
  q=r'$f(x)=x^2\arctan\frac1x+\frac{a^2\sin2x}x$ ל-$x>0$, $\ f(x)=\frac{|ax|\ln(x^2+1)}{ax}+2$ ל-$x<0$. מי נכונה? '
    + opts(r'לא קיים $a$ שעבורו $x=0$ אי-רציפות ממין 2', r'לכל $a$ יש ב-0 אי-רציפות ממין ראשון', r'אם $a=0.5$, $f$ רציפה ב-0', r'אם $a=-0.5$, $x=0$ סליקה'),
  steps=[
    (r'הגבולות', [
      r'= $x\to0^+$ | $0+2a^2$',
      r'= $x\to0^-$ | $\pm\ln(x^2+1)+2\to2$']),
    (r'מסקנה', [
      r'שני הגבולות תמיד סופיים - אף פעם לא ממין 2 ✓. ($f$ לא מוגדרת ב-0, ולכן ג ✗; עם $a=\pm1$ הגבולות שווים - ב ✗; $a=-0.5$: $0.5\neq2$ - ד ✗.)']),
  ],
  ans=r'א'),

dict(id='23A-m2', exam='23A', num='שאלה 2 (אמריקאית)', pts=8, topics=['definite', 'deriv'], level=1, mc=True,
  q=r'$f(x)=\int_1^{x^3}\frac1{1+\ln t}dt$ בתחום $[1,\infty)$. ' + opts(r'$f^{\prime}(2)=\frac{12}{1+\ln8}$', r'$f^{\prime}(2)=\frac1{1+\ln8}$', r'$f^{\prime}(2)=\frac1{1+\ln2}$', r'$f^{\prime}(2)=\frac{12}{1+\ln2}$'),
  steps=[
    (r'המשפט היסודי וכלל השרשרת', [
      r'↓ $f^{\prime}(x)=\frac{3x^2}{1+\ln x^3}$',
      r'↓ $f^{\prime}(2)=\frac{12}{1+\ln8}$']),
  ],
  ans=r'א'),

dict(id='23A-m3', exam='23A', num='שאלה 3 (אמריקאית)', pts=8, topics=['deriv'], level=2, mc=True,
  q=r'משוואת המשיק ל-$f(x)=x^{x\ln x}$ בנקודה $x=1$ היא: ' + opts(r'$y=1$', r'$y=x+1$', r'$y=x-1$', r'$y=0$'),
  steps=[
    (r'גזירה לוגריתמית', [
      r'↓ $\ln f=x\ln^2x$',
      r'↓ $\frac{f^{\prime}}f=\ln^2x+2\ln x$',
      r'↓ $f(1)=1,\ \ f^{\prime}(1)=1\cdot0=0$ | המשיק $y=1$']),
  ],
  ans=r'א'),

dict(id='23A-m4', exam='23A', num='שאלה 4 (אמריקאית)', pts=8, topics=['limits'], level=2, mc=True,
  q=r'נתון $\lim_{x\to0}\left(\frac{2-x}{a+x}\right)^{\frac3x}=e^b$. אז בהכרח: ' + opts(r'$a=2,\ b=-3$', r'$a=0,\ b=3$', r'$a=2,\ b=3$', r'$a=0,\ b=0$'),
  steps=[
    (r'הבסיס חייב לשאוף ל-1', [
      r'אחרת הגבול 0 או $\infty$ - לכן $a=2$.']),
    (r'גבול $1^\infty$', [
      r'↓ $\frac{2-x}{2+x}=1-\frac{2x}{2+x}$',
      r'↓ $\frac3x\cdot\left(-\frac{2x}{2+x}\right)\to-3$ | $b=-3$']),
  ],
  ans=r'א'),

dict(id='23A-m5', exam='23A', num='שאלה 5 (אמריקאית)', pts=8, topics=['deriv'], level=3, mc=True,
  q=r'$g(x)=\frac{f^2(\sqrt x)}{\sqrt{f(x^2)+1}}$, $\ f(1)=3$, $f^{\prime}(1)=3$. $g^{\prime}(1)$ הוא: ' + opts(r'$\frac98$', r'$6$', r'$-\frac98$', r'$\frac{16}5$'),
  steps=[
    (r'כלל המנה', [
      r'= מונה בנקודה | $f^2(1)=9$, נגזרתו $2f(1)f^{\prime}(1)\cdot\frac1{2\sqrt1}=9$',
      r'= מכנה בנקודה | $\sqrt{4}=2$, נגזרתו $\frac{f^{\prime}(1)\cdot2}{2\cdot2}=\frac32$']),
    (r'מציבים', [
      r'$$g^{\prime}(1)=\frac{9\cdot2-9\cdot\frac32}{4}=\frac{4.5}4=\frac98$$']),
  ],
  ans=r'א'),

dict(id='23A-m6', exam='23A', num='שאלה 6 (אמריקאית)', pts=8, topics=['definite'], level=2, mc=True,
  q=r'מחשבים $\int_{-6}^1\frac x{\sqrt[3]{2-x}}dx$ בהצבה $u=\sqrt[3]{2-x}$ ומקבלים $\int_a^bg(u)du$. $g(u)$ הוא: '
    + opts(r'$-3u(2-u^3)$', r'$6u(2-u^3)$', r'$3u\sqrt[3]{2-u}$', r'$-6u\sqrt[3]{2-u}$'),
  steps=[
    (r'ההצבה', [
      r'= | $x=2-u^3$, $\ dx=-3u^2du$',
      r'↓ $\frac x{u}\cdot(-3u^2)=-3u(2-u^3)$']),
  ],
  ans=r'א'),

dict(id='23A-7a', exam='23A', num='שאלה 7א', pts=9, topics=['analysis'], level=1,
  q=r'האם ל-$f(x)=\frac{\ln x}x$ יש מינימום ומקסימום מוחלטים בקטע $[1,e^2]$? אם כן, מצאו אותם.',
  steps=[
    (r'ויירשטראס', [
      r'$f$ רציפה בקטע סגור - יש מינימום ומקסימום.']),
    (r'נקודות חשודות', [
      r'$f^{\prime}=\frac{1-\ln x}{x^2}=0\Rightarrow x=e$:',
      r'= | $f(1)=0$',
      r'= | $f(e)=\frac1e$',
      r'= | $f(e^2)=\frac2{e^2}<\frac1e$']),
  ],
  ans=r'מינימום 0 ב-$x=1$, מקסימום $\frac1e$ ב-$x=e$'),

dict(id='23A-7b', exam='23A', num='שאלה 7ב', pts=9, topics=['analysis', 'limits'], level=2,
  q=r'האם ל-$f(x)=x\ln\left(e+\frac1x\right)$ יש אסימפטוטה משופעת/אופקית באינסוף? אם כן מצאו אותה.',
  steps=[
    (r'השיפוע $a$ באסימפטוטה $y=ax+b$', [
      r'$$a=\lim_{x\to\infty}\frac{f(x)}x=\lim_{x\to\infty}\ln\left(e+\frac1x\right)=\ln e=1$$']),
    (r'החיתוך $b$', [
      r'↓ $b=\lim_{x\to\infty}(f(x)-x)=\lim x\left(\ln\left(e+\frac1x\right)-1\right)$',
      r'↓ $=\lim\frac{\ln\left(e+\frac1x\right)-1}{\frac1x}$ | מצב $\frac00$',
      r'↓ $=\lim\frac{\frac1{e+\frac1x}\cdot\left(-\frac1{x^2}\right)}{-\frac1{x^2}}=\frac1e$ | לופיטל']),
  ],
  ans=r'$y=x+\frac1e$'),

dict(id='23A-8', exam='23A', num='שאלה 8', pts=18, topics=['cont', 'mvt'], level=2,
  q=r'הוכיחו כי למשוואה $e^x-x-3=0$ יש בדיוק שני פתרונות ממשיים.',
  steps=[
    (r'לפחות שניים - ערך הביניים', [
      r'$f(x)=e^x-x-3$ רציפה:',
      r'= | $f(-10)=e^{-10}+7>0$',
      r'= | $f(0)=-2<0$',
      r'= | $f(10)=e^{10}-13>0$',
      r'יש $x_1\in(-10,0)$ ו-$x_2\in(0,10)$ עם $f(x_1)=f(x_2)=0$.']),
    (r'לכל היותר שניים - רול', [
      r'נניח בשלילה שיש שלושה פתרונות $c_1<c_2<c_3$.',
      r'לפי רול יש $d_1\in(c_1,c_2)$ ו-$d_2\in(c_2,c_3)$ עם $f^{\prime}(d_1)=f^{\prime}(d_2)=0$.',
      r'אבל $f^{\prime}(x)=e^x-1=0$ רק ב-$x=0$ - סתירה.']),
  ],
  ans=r'בדיוק שני פתרונות'),

dict(id='23A-9a', exam='23A', num='שאלה 9א', pts=9, topics=['mvt'], level=1,
  q=r'הוכיחו שלכל $0<a<b<\frac\pi2$: $\ \arctan b-\arctan a\leq b-a$.',
  steps=[
    (r'לגראנז׳ על $\arctan$ ב-$[a,b]$', [
      r'↓ $\frac{\arctan b-\arctan a}{b-a}=\frac1{1+c^2}$ | $c\in(a,b)$',
      r'↓ $\frac1{1+c^2}\leq1$',
      r'↓ כופלים ב-$b-a>0$']),
  ],
  ans=r'$\arctan b-\arctan a\leq b-a$'),

dict(id='23A-9b', exam='23A', num='שאלה 9ב', pts=9, topics=['improper'], level=2,
  q=r'הוכיחו ש-$\int_0^\infty\frac1{(1+\sqrt x)^{2.4}}dx$ מתכנס.',
  steps=[
    (r'מפצלים', [
      r'ב-$[0,1]$ הפונקציה רציפה וחסומה - אינטגרל רגיל.']),
    (r'ב-$[1,\infty)$ - השוואה', [
      r'↓ $0<\frac1{(1+\sqrt x)^{2.4}}<\frac1{(\sqrt x)^{2.4}}=\frac1{x^{1.2}}$',
      r'↓ $\int_1^\infty\frac{dx}{x^{1.2}}$ מתכנס | $p=1.2>1$']),
  ],
  ans=r'מתכנס'),

dict(id='23A-10', exam='23A', num='שאלה 10', pts=18, topics=['indef'], level=2,
  q=r'חשבו $\int\frac{2x^2+x+5}{(x-3)(x^2+4)}dx$.',
  steps=[
    (r'שברים חלקיים', [
      r'$$\frac{2x^2+x+5}{(x-3)(x^2+4)}=\frac A{x-3}+\frac{Bx+C}{x^2+4}$$',
      r'= $x=3$ | $26=13A\Rightarrow A=2$',
      r'= $x=0$ | $5=8-3C\Rightarrow C=1$',
      r'= $x=1$ | $8=10-2(B+1)\Rightarrow B=0$']),
    (r'האינטגרל', [
      r'$$2\ln|x-3|+\frac12\arctan\frac x2+C$$']),
  ],
  ans=r'$2\ln|x-3|+\frac12\arctan\frac x2+C$'),

# ============================================================== מועד ב תשפ"ג
dict(id='23B-m1', exam='23B', num='שאלה 1 (אמריקאית)', pts=8, topics=['definite', 'limits'], level=2, mc=True,
  q=r'חשבו $\lim_{x\to1}\frac{2\int_1^{x^4}\frac{\ln t}tdt}{(x-1)^2}$. ' + opts(r'$16$', r'$9$', r'$4$', r'$25$'),
  steps=[
    (r'מחשבים את האינטגרל', [
      r'↓ $\int_1^{x^4}\frac{\ln t}tdt=\frac{\ln^2(x^4)}2=8\ln^2x$',
      r'↓ $\frac{16\ln^2x}{(x-1)^2}=16\left(\frac{\ln x}{x-1}\right)^2\to16$']),
  ],
  ans=r'א'),

dict(id='23B-m2', exam='23B', num='שאלה 2 (אמריקאית)', pts=8, topics=['limits'], level=1, mc=True,
  q=r'חשבו $\lim_{x\to\infty}\left(e^{3x}+x^2\right)^{\frac1x}$. ' + opts(r'$e^3$', r'$\infty$', r'$e$', r'$1$'),
  steps=[
    (r'$e^{\ln}$', [
      r'↓ $\frac{\ln(e^{3x}+x^2)}x=\frac{3x+\ln(1+x^2e^{-3x})}x\to3$',
      r'↓ הגבול $e^3$']),
  ],
  ans=r'א'),

dict(id='23B-m3', exam='23B', num='שאלה 3 (אמריקאית)', pts=8, topics=['analysis'], level=1, mc=True,
  q=r'$f(x)=x^3+3x^2$. כמה פתרונות יש למשוואה $f(x)=4$? ' + opts(r'2', r'1', r'0', r'3'),
  steps=[
    (r'פירוק', [
      r'$$x^3+3x^2-4=(x-1)(x+2)^2$$',
      r'שני פתרונות שונים: $x=1$, $x=-2$.']),
  ],
  ans=r'א'),

dict(id='23B-m4', exam='23B', num='שאלה 4 (אמריקאית)', pts=8, topics=['definite'], level=1, mc=True,
  q=r'השטח בין $y=\frac94x^8$ ל-$y=\frac94x^2$: ' + opts(r'1', r'2', r'3', r'4'),
  steps=[
    (r'נקודות חיתוך', [
      r'$x^8=x^2\Rightarrow x=0,\pm1$; ב-$[-1,1]$: $x^2\geq x^8$.']),
    (r'האינטגרל (סימטריה)', [
      r'$$2\int_0^1\frac94(x^2-x^8)dx=\frac92\left(\frac13-\frac19\right)=1$$']),
  ],
  ans=r'א'),

dict(id='23B-m5', exam='23B', num='שאלה 5 (אמריקאית)', pts=8, topics=['definite'], level=1, mc=True,
  q=r'$\int_0^{\pi/2}3\sin^3x\,dx=$ ' + opts(r'2', r'1', r'3', r'4'),
  steps=[
    (r'הצבה $t=\cos x$', [
      r'= | $dt=-\sin x\,dx$, גבולות $1\to0$',
      r'↓ $\sin^3x=(1-\cos^2x)\sin x$',
      r'↓ $\int_1^0-3(1-t^2)dt=\int_0^1(3-3t^2)dt$',
      r'↓ $=\left[3t-t^3\right]_0^1=2$']),
  ],
  ans=r'א'),

dict(id='23B-m6', exam='23B', num='שאלה 6 (אמריקאית)', pts=8, topics=['improper'], level=2, mc=True,
  q=r'$\int_1^\infty\frac{\ln x}{x^4}dx$: ' + opts(r'מתכנס ל-$\frac19$', r'מתכנס ל-$\frac14$', r'מתכנס ל-1', r'מתכנס ל-$\frac1{16}$'),
  steps=[
    (r'הצבה $t=\ln x$', [
      r'= | $x=e^t$, $\ dt=\frac1xdx$',
      r'$$\int\frac{\ln x}{x^4}dx=\int te^{-3t}dt$$']),
    (r'בחלקים', [
      r'= | $u=t$, $\ v^{\prime}=e^{-3t}$',
      r'= | $u^{\prime}=1$, $\ v=-\frac{e^{-3t}}3$',
      r'$$-\frac13te^{-3t}-\frac19e^{-3t}+C=-\frac{\ln x}{3x^3}-\frac1{9x^3}+C$$']),
    (r'האינטגרל המוכלל', [
      r'$$\lim_{k\to\infty}\left[-\frac{\ln x}{3x^3}-\frac1{9x^3}\right]_1^k=0+\frac19=\frac19$$']),
  ],
  ans=r'א'),

dict(id='23B-7', exam='23B', num='שאלה 7', pts=18, topics=['analysis', 'limits'], level=2,
  q=r'$f(x)=x\arctan x+\frac{\arctan x}x$. (א) הראו ש-$f$ זוגית. (ב) מהו סוג אי-הרציפות ב-$x_0=0$? האם יש אסימפטוטה אנכית שם? (ג) מצאו את האסימפטוטה של $f$ במינוס אינסוף.',
  steps=[
    (r'(א)', [
      r'$$f(-x)=-x\arctan(-x)+\frac{\arctan(-x)}{-x}$$',
      r'$$=x\arctan x+\frac{\arctan x}x=f(x)$$']),
    (r'(ב)', [
      r'↓ $\lim_{x\to0}f(x)=0+1=1$',
      r'$f$ לא מוגדרת ב-0 והגבול סופי: אי-רציפות סליקה, אין אסימפטוטה אנכית.']),
    (r'(ג) אסימפטוטה $y=ax+b$ ב-$-\infty$', [
      r'↓ $a=\lim_{x\to-\infty}\frac{f(x)}x=\lim\left(\arctan x+\frac{\arctan x}{x^2}\right)=-\frac\pi2$',
      r'↓ $b=\lim_{x\to-\infty}\left(f(x)+\frac\pi2x\right)=\lim x\left(\arctan x+\frac\pi2\right)$',
      r'↓ $=\lim\frac{\arctan x+\frac\pi2}{\frac1x}=\lim\left(-\frac{x^2}{1+x^2}\right)=-1$ | לופיטל',
      r'↓ $y=-\frac\pi2x-1$']),
  ],
  ans=r'סליקה, אין אסימפטוטה אנכית; ב-$-\infty$: $y=-\frac\pi2x-1$'),

dict(id='23B-8a', exam='23B', num='שאלה 8א', pts=9, topics=['cont'], level=2,
  q=r'$g$ רציפה בקטע $[0,1]$ ו-$g\left(\frac49\right)<g\left(\frac13\right)<g\left(\frac29\right)$. הוכיחו שיש $c$ בקטע כך ש-$g(c)=\frac{g\left(\frac49\right)+g\left(\frac13\right)+g\left(\frac29\right)}3$.',
  steps=[
    (r'הממוצע בין הקטן לגדול', [
      r'אם מחליפים את שלושת המחוברים בקטן ביותר - הסכום קטן, ואם בגדול ביותר - הסכום גדל:',
      r'$$g\left(\tfrac49\right)<\frac{g\left(\frac49\right)+g\left(\frac13\right)+g\left(\frac29\right)}3<g\left(\tfrac29\right)$$']),
    (r'ערך הביניים בקטע $\left[\frac29,\frac49\right]$', [
      r'$g$ רציפה בקטע ומקבלת את שני הערכים שבקצוות. לכן יש $\frac29<c<\frac49$ שבו $g(c)$ שווה לממוצע.']),
  ],
  ans=r'קיים $c$ (משפט ערך הביניים)'),

dict(id='23B-8b', exam='23B', num='שאלה 8ב', pts=9, topics=['indef'], level=2,
  q=r'חשבו $\int\frac{4x-1}{4x^2-12x+25}dx$.',
  steps=[
    (r'מפרקים לפי נגזרת המכנה ($8x-12$)', [
      r'↓ $4x-1=\frac12(8x-12)+5$',
      r'↓ $4x^2-12x+25=(2x-3)^2+16$']),
    (r'שני אינטגרלים', [
      r'= | $\frac12\int\frac{8x-12}{4x^2-12x+25}=\frac12\ln(4x^2-12x+25)$',
      r'= | $5\int\frac{dx}{(2x-3)^2+16}=\frac58\arctan\frac{2x-3}4$']),
  ],
  ans=r'$\frac12\ln(4x^2-12x+25)+\frac58\arctan\frac{2x-3}4+C$'),

dict(id='23B-9', exam='23B', num='שאלה 9', pts=18, topics=['deriv', 'definite'], level=2,
  q=r'$f(x)=\frac{\sin x}x$ ל-$x\neq0$, $f(0)=1$. (א) מצאו $f^{\prime}(x)$ ל-$x\neq0$. (ב) מצאו $f^{\prime}(0)$. (ג) נתון ש-$f$ יורדת ב-$\left[0,\frac\pi6\right]$. הראו ש-$\frac12\leq\int_0^{\pi/6}f(x)dx\leq\frac\pi6$.',
  steps=[
    (r'(א)', [
      r'$$f^{\prime}(x)=\frac{x\cos x-\sin x}{x^2}$$']),
    (r'(ב) לפי ההגדרה', [
      r'$$f^{\prime}(0)=\lim\frac{\frac{\sin h}h-1}h=\lim\frac{\sin h-h}{h^2}=\lim\frac{\cos h-1}{2h}=0$$']),
    (r'(ג) מונוטוניות', [
      r'= | $f\left(\frac\pi6\right)=\frac{1/2}{\pi/6}=\frac3\pi\leq f(x)\leq f(0)=1$',
      r'↓ $\frac\pi6\cdot\frac3\pi\leq\int_0^{\pi/6}f\leq\frac\pi6\cdot1$ | אורך הקטע $\frac\pi6$',
      r'↓ $\frac12\leq\int\leq\frac\pi6$']),
  ],
  ans=r'$f^{\prime}(0)=0$; האי-שוויון מתקיים'),

dict(id='23B-10', exam='23B', num='שאלה 10', pts=18, topics=['cont', 'limits'], level=2,
  q=r'$f(x)=\frac{a+\ln(1+3x^2)}{1-\cos2x}$ ל-$x<0$, $\ f(0)=b$, $\ f(x)=(1-2x)^{\frac1x}$ ל-$x>0$. (א) חשבו $\lim_{x\to0^+}f$. (ב) חשבו $\lim_{x\to0^-}f$. (ג) לאילו $a,b$ יש אי-רציפות סליקה ב-0? (ד) לאילו - אי-רציפות מסוג שני?',
  steps=[
    (r'(א)', [
      r'$$(1-2x)^{\frac1x}\to e^{-2}$$']),
    (r'(ב)', [
      r'המכנה $1-\cos2x\approx2x^2\to0^+$:',
      r'= $a>0$ | $+\infty$',
      r'= $a<0$ | $-\infty$',
      r'= $a=0$ | $\frac{3x^2}{2x^2}=\frac32$']),
    (r'(ג), (ד)', [
      r'סליקה דורשת גבולות שווים: אבל גם כש-$a=0$, $\frac32\neq e^{-2}$ - אין ערכים.',
      r'מסוג שני: $a\neq0$ (גבול אינסופי משמאל), לכל $b$.']),
  ],
  ans=r'$e^{-2}$; $\frac32$ אם $a=0$ ו-$\pm\infty$ אחרת; סליקה - אף פעם; מסוג שני - $a\neq0$'),

# ============================================================== מועד א תשפ"ד
dict(id='24A-1', exam='24A', num='שאלה 1', pts=20, topics=['cont', 'limits'], level=2,
  q=r'$f(x)=\frac{\sin bx}{x+\sin2x}$ ל-$x<0$, $\ f(0)=2a-7$, $\ f(x)=x\ln x$ ל-$x>0$. מצאו (אם קיימים) $a,b$ כך ש-$x=0$: (i) נקודת רציפות; (ii) אי-רציפות סליקה; (iii) אי-רציפות מסוג ראשון; (iv) אי-רציפות מסוג שני.',
  steps=[
    (r'הגבולות', [
      r'= $x\to0^-$ | $\frac{\frac{\sin bx}x}{1+\frac{\sin2x}x}\to\frac b3$',
      r'= $x\to0^+$ | $x\ln x=\frac{\ln x}{1/x}\to0$ (לופיטל)']),
    (r'ארבעת המקרים', [
      r'= (i) רציפה | $b=0$, $\ 2a-7=0\Rightarrow a=\frac72$',
      r'= (ii) סליקה | $b=0$, $\ a\neq\frac72$',
      r'= (iii) קפיצה | $b\neq0$, $a$ כלשהו',
      r'= (iv) סוג שני | אין - שני הגבולות תמיד סופיים']),
  ],
  ans=r'(i) $a=\frac72,b=0$; (ii) $b=0,a\neq\frac72$; (iii) $b\neq0$; (iv) אין'),

dict(id='24A-2a', exam='24A', num='שאלה 2א', pts=10, topics=['cont', 'analysis'], level=1,
  q=r'הוכיחו כי למשוואה $x^5+5\arctan x-8=0$ יש פתרון ממשי אחד בלבד.',
  steps=[
    (r'קיום', [
      r'$f(x)=x^5+5\arctan x-8$ רציפה; $f(0)=-8<0$, $f(2)=24+5\arctan2>0$ ⇒ שורש ב-$(0,2)$.']),
    (r'יחידות', [
      r'$f^{\prime}(x)=5x^4+\frac5{1+x^2}>0$ - עולה ממש, ולכן חותכת את ציר $x$ פעם אחת לכל היותר.']),
  ],
  ans=r'פתרון יחיד'),

dict(id='24A-2b', exam='24A', num='שאלה 2ב', pts=10, topics=['indef'], level=1,
  q=r'חשבו $\int\frac{dx}{x^3-x^2-2x}$.',
  steps=[
    (r'פירוק', [
      r'$$\frac1{x(x+1)(x-2)}=\frac Ax+\frac B{x+1}+\frac C{x-2}$$',
      r'= $x=0$ | $1=-2A\Rightarrow A=-\frac12$',
      r'= $x=-1$ | $1=3B\Rightarrow B=\frac13$',
      r'= $x=2$ | $1=6C\Rightarrow C=\frac16$']),
  ],
  ans=r'$-\frac12\ln|x|+\frac13\ln|x+1|+\frac16\ln|x-2|+C$'),

dict(id='24A-3a', exam='24A', num='שאלה 3א', pts=10, topics=['analysis'], level=1,
  q=r'הוכיחו כי $0\leq x-\sin^2x$ לכל $x\in[0,\infty)$.',
  steps=[
    (r'פונקציית עזר', [
      r'= | $f(x)=x-\sin^2x$, $\ f(0)=0$',
      r'= | $f^{\prime}(x)=1-2\sin x\cos x=1-\sin2x\geq0$',
      r'$f$ עולה ב-$[0,\infty)$, ולכן $f(x)\geq f(0)=0$.']),
  ],
  ans=r'מתקיים'),

dict(id='24A-3b', exam='24A', num='שאלה 3ב', pts=10, topics=['definite'], level=2,
  q=r'חשבו $\int_0^{\ln2}\frac{e^{2x}}{e^x+1}dx$.',
  steps=[
    (r'הצבה $t=e^x$', [
      r'= | $dt=e^xdx$, גבולות $1\to2$',
      r'$$\int_1^2\frac t{t+1}dt=\int_1^2\left(1-\frac1{t+1}\right)dt$$']),
    (r'מחשבים', [
      r'$$\left[t-\ln(t+1)\right]_1^2=1-\ln3+\ln2=1+\ln\frac23$$']),
  ],
  ans=r'$1+\ln\frac23$'),

dict(id='24A-4a', exam='24A', num='שאלה 4א', pts=10, topics=['indef'], level=1,
  q=r'חשבו $\int(x^2+1)\sin x\,dx$.',
  steps=[
    (r'בחלקים - פעם ראשונה', [
      r'= | $u=x^2+1$, $\ v^{\prime}=\sin x$',
      r'= | $u^{\prime}=2x$, $\ v=-\cos x$',
      r'$$-(x^2+1)\cos x+2\int x\cos x\,dx$$']),
    (r'בחלקים - פעם שנייה', [
      r'= | $u=x$, $\ v^{\prime}=\cos x$',
      r'= | $u^{\prime}=1$, $\ v=\sin x$',
      r'$$-(x^2+1)\cos x+2\left[x\sin x+\cos x\right]+C$$']),
  ],
  ans=r'$(1-x^2)\cos x+2x\sin x+C$'),

dict(id='24A-4b', exam='24A', num='שאלה 4ב', pts=10, topics=['deriv'], level=2,
  q=r'$f(x)=x^3\sin\frac1x+\sin x$ ל-$x\neq0$, $f(0)=0$. האם $f$ גזירה ב-0? אם כן מצאו $f^{\prime}(0)$.',
  steps=[
    (r'הגדרת הנגזרת', [
      r'$$f^{\prime}(0)=\lim_{h\to0}\left(h^2\sin\frac1h+\frac{\sin h}h\right)=0+1=1$$',
      r'($h^2\sin\frac1h\to0$: חסומה כפול שואפת ל-0.)']),
  ],
  ans=r'גזירה, $f^{\prime}(0)=1$'),

dict(id='24A-m1', exam='24A', num='שאלה 1 (אמריקאית)', pts=8, topics=['deriv'], level=1, mc=True,
  q=r'$f(x)=e^{ax}+x+b$, והישר $y=2$ משיק לגרף ב-$x_0=0$. אז: ' + opts(r'$a=-1,\ b=1$', r'$a=-1,\ b=-1$', r'$a=1,\ b=-1$', r'$a=1,\ b=1$', r'אף אחת'),
  steps=[
    (r'תנאים', [
      r'= | $f(0)=1+b=2\Rightarrow b=1$',
      r'= | $f^{\prime}(0)=a+1=0\Rightarrow a=-1$']),
  ],
  ans=r'א'),

dict(id='24A-m2', exam='24A', num='שאלה 2 (אמריקאית)', pts=8, topics=['limits'], level=2, mc=True,
  q=r'$f(x)=\frac{x+2^x}{2^x+3\cdot2^x}$. נסמן $a=\lim_{x\to\infty}f(x)$, $\ b=\lim_{x\to-\infty}f(x)$. אז $a+b=$ (בקובץ הסריקה הסימונים ותשובה א כתובים ביד, ולכן זה הנוסח שאפשר לקרוא ממנו.) ' + opts(r'$b$ אינסופי: $\lim_{x\to-\infty}f(x)=-\infty$', r'$\frac16$', r'$\frac56$', r'$\frac12$', r'אף אחת'),
  steps=[
    (r'מפשטים את המכנה', [r'$$2^x+3\cdot2^x=4\cdot2^x$$', r'$$f(x)=\frac{x}{4\cdot2^x}+\frac14$$']),
    (r'הגבול ב-$\infty$', [r'$2^x$ גדל מהר יותר מ-$x$, ולכן $\frac x{2^x}\to0$:', r'$$a=\frac14$$']),
    (r'הגבול ב-$-\infty$', [r'המונה $x\to-\infty$, והמכנה $4\cdot2^x\to0^+$:', r'$$b=-\infty$$', r'לכן גם הסכום $a+b$ לא סופי, ואף אחד מהמספרים לא מתאים.']),
  ],
  ans=r'א. הגבול ב-$-\infty$ הוא $-\infty$'),

dict(id='24A-m3', exam='24A', num='שאלה 3 (אמריקאית)', pts=8, topics=['deriv'], level=2, mc=True,
  q=r'$g(x)=e^{\sqrt{x^2+b}}$, $f(x)=\sqrt{x+a}$, $h(x)=g(f(x))$. נתון $h^{\prime}(a)=e^{\sqrt{2a+b}}$. אז $2a+b=$ ' + opts(r'$\frac12$', r'$\frac14$', r'1', r'חסרים נתונים', r'אף אחת'),
  steps=[
    (r'ההרכבה', [
      r'↓ $h(x)=e^{\sqrt{(\sqrt{x+a})^2+b}}=e^{\sqrt{x+a+b}}$',
      r'↓ $h^{\prime}(x)=e^{\sqrt{x+a+b}}\cdot\frac1{2\sqrt{x+a+b}}$']),
    (r'מציבים $x=a$', [
      r'↓ $h^{\prime}(a)=e^{\sqrt{2a+b}}\cdot\frac1{2\sqrt{2a+b}}=e^{\sqrt{2a+b}}$',
      r'↓ $2\sqrt{2a+b}=1\Rightarrow2a+b=\frac14$']),
  ],
  ans=r'ב. $\frac14$'),

dict(id='24A-m4', exam='24A', num='שאלה 4 (אמריקאית)', pts=8, topics=['limits'], level=2, mc=True,
  q=r'$f$ גזירה, $\lim_{x\to2}f(x)=0$, $\lim_{x\to2}f^{\prime}(x)=7$. אז $\lim_{x\to2}(1+f(x))^{\frac1{x-2}}=$ ' + opts(r'$e^7$', r'1', r'$e^{1/7}$', r'0', r'אף אחת'),
  steps=[
    (r'$e^{\ln}$ ולופיטל', [
      r'$$\lim\frac{\ln(1+f(x))}{x-2}=\lim\frac{f^{\prime}(x)}{1+f(x)}=7$$',
      r'הגבול $e^7$.']),
  ],
  ans=r'א'),

dict(id='24A-m5', exam='24A', num='שאלה 5 (אמריקאית)', pts=8, topics=['deriv', 'cont'], level=1, mc=True,
  q=r'בחרו את הטענה הנכונה: ' + opts(r'אם $f$ גזירה ב-$a$, אז היא רציפה ב-$a$', r'אם $f$ רציפה ב-$a$, אז היא גזירה ב-$a$', r'אם $f$ לא גזירה ב-$a$, אז היא לא רציפה ב-$a$',
                                       r'אם $f,g$ לא גזירות ב-$a$, אז $f+g$ לא גזירה ב-$a$', r'יש יותר מטענה אחת נכונה'),
  steps=[
    (r'משפט ודוגמאות נגדיות', [
      r'= א | משפט: גזירה ⇒ רציפה ✓',
      r'= ב, ג | $f(x)=|x|$ ב-0: רציפה ולא גזירה ✗',
      r'= ד | $f(x)=|x|$, $g(x)=-|x|$ לא גזירות ב-0, אבל $h(x)=f(x)+g(x)=0$ גזירה ✗']),
  ],
  ans=r'א'),

dict(id='24A-bonus', exam='24A', num='שאלת בונוס', pts=10, topics=['cont'], level=1,
  q=r'$f,g,h$ רציפות ב-$[1,2]$, $f(2)=5,\ g(2)=4,\ h(2)=12,\ f(1)=1,\ g(1)=2,\ h(1)=6$. הוכיחו שיש $1<c<2$ עם $f(c)g(c)=h(c)$.',
  steps=[
    (r'פונקציית עזר', [
      r'= | $M(x)=f(x)g(x)-h(x)$ רציפה',
      r'= | $M(1)=2-6=-4<0$',
      r'= | $M(2)=20-12=8>0$',
      r'לפי ערך הביניים יש $c\in(1,2)$ עם $M(c)=0$.']),
  ],
  ans=r'קיים $c$'),

# ============================================================== מבחן דוגמה תשפ"ד
dict(id='24S-1', exam='24S', num='שאלה 1', pts=20, topics=['limits', 'deriv'], level=2,
  q=r'$f,g$ גזירות 3 פעמים, $f^{\prime}(3)=4$, $g^{\prime}(3)=5$, $f(3)=g(3)=0$. חשבו $\lim_{x\to3}\frac{f(x)g(x)}{(x-3)^2}$.',
  steps=[
    (r'מפרקים לשני גבולות', [
      r'= | $\frac{f(x)}{x-3}=\frac{f(x)-f(3)}{x-3}\to f^{\prime}(3)=4$',
      r'= | $\frac{g(x)}{x-3}\to g^{\prime}(3)=5$',
      r'הגבול $4\cdot5=20$.']),
  ],
  ans=r'20'),

dict(id='24S-2', exam='24S', num='שאלה 2', pts=20, topics=['analysis', 'mvt'], level=1,
  q=r'הוכיחו כי לכל $x\in\left(0,\frac\pi2\right]$: $\ 1-x<\cos x$.',
  steps=[
    (r'פונקציית עזר', [
      r'= | $f(x)=x+\cos x-1$, $\ f(0)=0$',
      r'= | $f^{\prime}(x)=1-\sin x>0$ ב-$\left(0,\frac\pi2\right)$',
      r'$f$ עולה ממש ב-$\left[0,\frac\pi2\right]$, ולכן $f(x)>f(0)=0$ ל-$x>0$.']),
  ],
  ans=r'מתקיים'),

dict(id='24S-3a', exam='24S', num='שאלה 3א', pts=10, topics=['indef'], level=2, also=['25S'],
  q=r'חשבו $\int\frac{x+7}{(x+2)(x^2+2x+5)}dx$.',
  steps=[
    (r'שברים חלקיים', [
      r'$$\frac{x+7}{(x+2)(x^2+2x+5)}=\frac A{x+2}+\frac{Bx+C}{x^2+2x+5}$$',
      r'= $x=-2$ | $5=5A\Rightarrow A=1$',
      r'= $x=0$ | $7=5+2C\Rightarrow C=1$',
      r'= מקדם $x^2$ | $0=A+B\Rightarrow B=-1$']),
    (r'החלק השני', [
      r'↓ $x^2+2x+5=(x+1)^2+4$',
      r'= הצבה | $u=x+1$, $\ du=dx$',
      r'$$\int\frac{-x+1}{(x+1)^2+4}dx=\int\frac{-u+2}{u^2+4}du$$',
      r'$$=-\frac12\ln(u^2+4)+\arctan\frac u2$$',
      r'ומחזירים $u=x+1$.']),
  ],
  ans=r'$\ln|x+2|-\frac12\ln(x^2+2x+5)+\arctan\frac{x+1}2+C$'),

dict(id='24S-3b', exam='24S', num='שאלה 3ב', pts=10, topics=['analysis', 'limits'], level=1,
  q=r'מצאו את האסימפטוטות של $f(x)=\arctan\frac x{x-2}$.',
  steps=[
    (r'אנכית?', [
      r'ב-$x=2$: $f(x)\to\pm\frac\pi2$ - גבולות סופיים, אין אסימפטוטה אנכית.']),
    (r'משופעת או אופקית: $y=m_1x+n_1$ ב-$\infty$, $y=m_2x+n_2$ ב-$-\infty$', [
      r'↓ $\frac x{x-2}\to1$, ולכן $f(x)\to\arctan1=\frac\pi4$ בשני הכיוונים',
      r'= | $m_1=m_2=\lim\frac{f(x)}x=0$',
      r'= | $n_1=n_2=\lim f(x)=\frac\pi4$',
      r'אסימפטוטה אופקית $y=\frac\pi4$ ב-$\pm\infty$.']),
  ],
  ans=r'$y=\frac\pi4$ בלבד'),

dict(id='24S-4a', exam='24S', num='שאלה 4א', pts=10, topics=['indef'], level=2,
  q=r'חשבו $\int\cos(\ln x)\,dx$.',
  steps=[
    (r'בחלקים - פעם ראשונה', [
      r'= | $u(x)=\cos(\ln x)$, $\ u^{\prime}(x)=-\frac{\sin(\ln x)}x$',
      r'= | $v^{\prime}(x)=1$, $\ v(x)=x$',
      r'$$\int\cos(\ln x)dx=x\cos(\ln x)+\int\sin(\ln x)dx$$']),
    (r'בחלקים - פעם שנייה', [
      r'= | $u(x)=\sin(\ln x)$, $\ v^{\prime}(x)=1$',
      r'$$\int\sin(\ln x)dx=x\sin(\ln x)-\int\cos(\ln x)dx$$']),
    (r'אותו אינטגרל בשני האגפים', [
      r'$$2\int\cos(\ln x)dx=x\cos(\ln x)+x\sin(\ln x)$$']),
  ],
  ans=r'$\frac x2\left(\cos\ln x+\sin\ln x\right)+C$'),

dict(id='24S-4b', exam='24S', num='שאלה 4ב', pts=10, topics=['limits'], level=1,
  q=r'חשבו $\lim_{x\to\infty}\frac{3x-\cos2x}{4x+\sin x}$.',
  steps=[
    (r'מחלקים ב-$x$', [
      r'$$\frac{3-\frac{\cos2x}x}{4+\frac{\sin x}x}\to\frac34$$',
      r'(חסומה חלקי $x$ שואפת ל-0. לופיטל לא מתאים כאן - הגבול של מנת הנגזרות לא קיים.)']),
  ],
  ans=r'$\frac34$'),

dict(id='24S-m1', exam='24S', num='שאלה 1 (אמריקאית)', pts=8, topics=['cont'], level=1, mc=True,
  q=r'$f(x)=\frac{\sin2x}{ax}$ ל-$x>0$, $f(0)=2$, $f(x)=\frac{\cos2x}{2+x}$ ל-$x<0$. אם $x_0=0$ אי-רציפות סליקה אז: ' + opts(r'$a=0$', r'$a=1$', r'$a=2$', r'$a=4$'),
  steps=[
    (r'הגבולות', [
      r'= $x\to0^-$ | $\frac12$',
      r'= $x\to0^+$ | $\frac2a$',
      r'סליקה: שווים זה לזה (ושונים מ-$f(0)=2$): $\frac2a=\frac12\Rightarrow a=4$.']),
  ],
  ans=r'ד. $a=4$'),

dict(id='24S-m5', exam='24S', num='שאלה 5 (אמריקאית)', pts=8, topics=['cont', 'analysis'], level=1, mc=True,
  q=r'למשוואה $x^3+e^x+100=0$: ' + opts(r'יש פתרון יחיד', r'יש שני פתרונות', r'יש שלושה פתרונות', r'אין פתרון ממשי'),
  steps=[
    (r'קיום ויחידות', [
      r'= | $f^{\prime}(x)=3x^2+e^x>0$ - עולה ממש',
      r'= | $f(-10)=-900+e^{-10}<0$, $\ f(0)=101>0$',
      r'בדיוק פתרון אחד.']),
  ],
  ans=r'א'),

dict(id='24S-bonus', exam='24S', num='שאלת בונוס', pts=10, topics=['deriv', 'analysis'], level=2,
  q=r'$y=(ax^2+bx+1)e^{-x}$ משיקה לציר $x$ בנקודה $x=-1$. מצאו את $a,b$ ואת נקודות הקיצון.',
  steps=[
    (r'שני תנאים', [
      r'= $y(-1)=0$ | $a-b+1=0$',
      r'= $y^{\prime}(-1)=0$ | $y^{\prime}=e^{-x}\left(-ax^2+(2a-b)x+b-1\right)$ ⇒ $-3a+2b-1=0$',
      r'↓ $a=1,\ b=2$ | $y=(x+1)^2e^{-x}$']),
    (r'קיצון', [
      r'$y^{\prime}=e^{-x}(1-x^2)$:',
      r'= מינימום | $(-1,\ 0)$',
      r'= מקסימום | $\left(1,\ \frac4e\right)$']),
  ],
  ans=r'$a=1,b=2$; מינימום $(-1,0)$, מקסימום $\left(1,\frac4e\right)$'),

# ============================================================== מועד א תשפ"ה
dict(id='25A-1a', exam='25A', num='שאלה 1א', pts=15, topics=['cont', 'limits'], level=2,
  q=r'$f(x)=\frac{\sqrt{1-ax}-\cos x}x$ ל-$x<0$, $\ f(0)=-1$, $\ f(x)=-1+b\sin\frac1x$ ל-$x>0$; $a>0$. (i) חשבו את הגבולות החד-צדדיים, ואם יש $a,b$ שעבורם $f$ רציפה. (ii) האם יש ערכים שעבורם 0 קפיצה? אי-רציפות עיקרית (סוג שני)?',
  steps=[
    (r'משמאל', [
      r'↓ $\frac{\sqrt{1-ax}-1}x+\frac{1-\cos x}x$',
      r'↓ $\to-\frac a2+0$ | $\sqrt{1-ax}\approx1-\frac{ax}2$']),
    (r'מימין', [
      r'$b\sin\frac1x$ - קיים גבול רק אם $b=0$, ואז הגבול $-1$.']),
    (r'מקרים', [
      r'= רציפה | $b=0$ ו-$-\frac a2=-1$: $\ a=2$',
      r'= קפיצה | $b=0$, $\ a\neq2$',
      r'= סוג שני | $b\neq0$ (אין גבול מימין), כל $a>0$']),
  ],
  ans=r'רציפה: $a=2,b=0$; קפיצה: $b=0,a\neq2$; סוג שני: $b\neq0$'),

dict(id='25A-1b', exam='25A', num='שאלה 1ב', pts=15, topics=['indef'], level=2,
  q=r'חשבו $\int\frac{x^3-1}{x(x^2+1)}dx$.',
  steps=[
    (r'חילוק', [
      r'$$\frac{x^3-1}{x^3+x}=1-\frac{x+1}{x(x^2+1)}$$']),
    (r'שברים חלקיים', [
      r'$$\frac{x+1}{x(x^2+1)}=\frac Ax+\frac{Bx+C}{x^2+1}$$',
      r'= $x=0$ | $A=1$',
      r'= מקדם $x^2$ | $0=A+B\Rightarrow B=-1$',
      r'= מקדם $x$ | $C=1$']),
    (r'מצרפים', [
      r'$$\int\left[1-\left(\frac1x+\frac{1-x}{x^2+1}\right)\right]dx$$',
      r'$$x-\ln|x|-\arctan x+\frac12\ln(x^2+1)+C$$']),
  ],
  ans=r'$x-\ln|x|-\arctan x+\frac12\ln(x^2+1)+C$'),

dict(id='25A-2a', exam='25A', num='שאלה 2א', pts=15, topics=['cont'], level=2,
  q=r'(i) הוכיחו שלמשוואה $x^3-2\arctan x=0$ יש פתרון בקטע $[1,2]$. (ii) הוכיחו שיש לה לפחות 3 פתרונות ממשיים. (מותר: $3<\pi<4$, $\arctan1=\frac\pi4$.)',
  steps=[
    (r'(i) ערך הביניים', [
      r'נגדיר $f(x)=x^3-2\arctan x$, רציפה ב-$[1,2]$.',
      r'= | $f(1)=1-\frac\pi2<0$ (כי $\pi>3$)',
      r'= | $f(2)=8-2\arctan2>8-\pi>0$',
      r'לכן יש $c\in(1,2)$ עם $f(c)=0$.']),
    (r'(ii)', [
      r'$f$ אי-זוגית: $f(0)=0$, וגם $f(-c)=-f(c)=0$. שלושה פתרונות: $0,\ c,\ -c$.']),
  ],
  ans=r'הוכחה בפתרון'),

dict(id='25A-2b', exam='25A', num='שאלה 2ב', pts=15, topics=['definite'], level=2,
  q=r'חשבו $\int_0^9e^{\sqrt{4x}}dx$.',
  steps=[
    (r'הצבה $t=\sqrt{4x}$', [
      r'= | $x=\frac14t^2$, $\ dx=\frac12t\,dt$, גבולות $0\to6$',
      r'$$\frac12\int_0^6te^tdt$$']),
    (r'בחלקים', [
      r'= | $f=t$, $\ g^{\prime}=e^t$',
      r'= | $f^{\prime}=1$, $\ g=e^t$',
      r'↓ $\frac12\left(\left[te^t\right]_0^6-\int_0^6e^tdt\right)$',
      r'↓ $=\frac12(6e^6-e^6+1)=\frac12(5e^6+1)$']),
  ],
  ans=r'$\frac{5e^6+1}2$'),

dict(id='25A-3a', exam='25A', num='שאלה 3א', pts=15, topics=['deriv', 'limits'], level=3,
  q=r'$f(x)=\frac{\sin x-x+\frac{x^3}6}{x^4}$ ל-$x\neq0$, $f(0)=0$. הוכיחו בעזרת הגדרת הנגזרת ש-$f$ גזירה ב-0 וחשבו $f^{\prime}(0)$.',
  steps=[
    (r'הגדרה', [
      r'$$f^{\prime}(0)=\lim_{x\to0}\frac{\sin x-x+\frac{x^3}6}{x^5}$$']),
    (r'לופיטל חמש פעמים (כל פעם $\frac00$)', [
      r'↓ $\frac{\cos x-1+\frac{x^2}2}{5x^4}$',
      r'↓ $\frac{-\sin x+x}{20x^3}$',
      r'↓ $\frac{-\cos x+1}{60x^2}$',
      r'↓ $\frac{\sin x}{120x}\to\frac1{120}$']),
  ],
  ans=r'$f^{\prime}(0)=\frac1{120}$'),

dict(id='25A-3b', exam='25A', num='שאלה 3ב', pts=15, topics=['improper'], level=2,
  q=r'בדקו את התכנסות $\int_1^\infty\frac{x+\cos^2x}{\sqrt{7x^6+x^2+5}}dx$.',
  steps=[
    (r'השוואה גבולית', [
      r'= | $f(x)=\frac{x+\cos^2x}{\sqrt{7x^6+x^2+5}}$',
      r'= | $g(x)=\frac1{x^2}$',
      r'שתיהן חיוביות ורציפות ב-$[1,\infty)$.',
      r'$$\lim_{x\to\infty}\frac{f(x)}{g(x)}=\lim_{x\to\infty}\frac{x^3+x^2\cos^2x}{\sqrt{7x^6+x^2+5}}=\frac1{\sqrt7}$$',
      r'הגבול חיובי וסופי, ו-$\int_1^\infty\frac{dx}{x^2}$ מתכנס - לכן גם האינטגרל מתכנס.']),
  ],
  ans=r'מתכנס'),

dict(id='25A-m1', exam='25A', num='שאלה 1 (אמריקאית)', pts=7, topics=['analysis'], level=2, mc=True,
  q=r'גרף הנגזרת $f^{\prime}$: שלילית עד סביב 0, חיובית עד 2 (מקסימום ב-1), שלילית בין 2 ל-4 (מינימום ב-3), חיובית אחרי 4. (A) $x_0=3$ נקודת פיתול של $f$. (B) $f$ קמורה (מחייכת) ב-$[0,1]$. (C) $f$ עולה ב-$[3,4]$. מי נכונה? '
    + opts(r'נכונות: A, B; שגויה: C', r'נכונה: A; שגויות: B, C', r'נכונה: B; שגויות: A, C', r'כולן שגויות', r'נכונה: C; שגויות: A, B'),
  steps=[
    (r'מקריאים מהגרף של $f^{\prime}$', [
      r'= A | $f^{\prime}$ מחליפה כיוון (מינימום) ב-3 ⇒ $f^{\prime\prime}$ מחליפה סימן ⇒ פיתול ✓',
      r'= B | $f^{\prime}$ עולה ב-$[0,1]$ ⇒ $f^{\prime\prime}>0$ ⇒ קמורה ✓',
      r'= C | $f^{\prime}<0$ ב-$(2,4)$ ⇒ $f$ יורדת ✗']),
  ],
  ans=r'א'),

dict(id='25A-m2', exam='25A', num='שאלה 2 (אמריקאית)', pts=7, topics=['deriv'], level=1, mc=True,
  q=r'$f(g(x))=4x^2$, $g(2)=1$, $g^{\prime}(2)=\frac12$. מהו $f^{\prime}(1)$? ' + opts(r'32', r'8', r'16', r'4', r'2'),
  steps=[
    (r'גוזרים את שני האגפים', [
      r'↓ $f^{\prime}(g(x))g^{\prime}(x)=8x$',
      r'↓ $x=2$: $f^{\prime}(1)\cdot\frac12=16$ | $f^{\prime}(1)=32$']),
  ],
  ans=r'א'),

dict(id='25A-m3', exam='25A', num='שאלה 3 (אמריקאית)', pts=7, topics=['analysis'], level=2, mc=True,
  q=r'$f(x)=\sqrt[x]{2x}=(2x)^{\frac1x}$, $x>0$. מי נכונה? '
    + opts(r'נקודת קיצון אחת בלבד: $x=\frac e2$, מקסימום', r'נקודת קיצון אחת בלבד: $x=\frac e2$, מינימום', r'שתי נקודות קיצון',
           r'נקודת קיצון אחת: $x=\frac{\sqrt e}2$, מקסימום', r'נקודת קיצון אחת: $x=\frac{\sqrt e}2$, מינימום'),
  steps=[
    (r'גזירה לוגריתמית', [
      r'↓ $\ln f=\frac{\ln2x}x$',
      r'↓ $\frac{f^{\prime}}f=\frac{1-\ln2x}{x^2}$',
      r'↓ $f^{\prime}=0\iff2x=e$ | $x=\frac e2$',
      r'לפני: $f^{\prime}>0$, אחרי: $f^{\prime}<0$ - מקסימום.']),
  ],
  ans=r'א'),

dict(id='25A-m4', exam='25A', num='שאלה 4 (אמריקאית)', pts=7, topics=['definite', 'limits'], level=2, mc=True,
  q=r'חשבו $\lim_{x\to1}\frac{\int_1^{x^2}t\ln t\,dt}{(x-1)^2}$. ' + opts(r'2', r'1', r'3', r'4', r'$\infty$'),
  steps=[
    (r'לופיטל והמשפט היסודי', [
      r'↓ $\frac{x^2\ln(x^2)\cdot2x}{2(x-1)}=\frac{2x^3\ln x}{x-1}$',
      r'↓ $\frac{\ln x}{x-1}\to1$ | הגבול $2$']),
  ],
  ans=r'א'),

dict(id='25A-m5', exam='25A', num='שאלה 5 (אמריקאית)', pts=7, topics=['definite'], level=1, mc=True,
  q=r'חשבו $\int_1^4\frac{(1+\sqrt x)^3}{\sqrt x}dx$. ' + opts(r'$\frac{65}2$', r'$\frac{27}2$', r'$\frac{27}4$', r'46', r'$\frac{65}4$'),
  steps=[
    (r'הצבה $t=\sqrt x$', [
      r'= | $x=t^2$, $\ dx=2t\,dt$, גבולות $1\to2$',
      r'$$\int_1^2\frac{(1+t)^3}t\cdot2t\,dt=2\int_1^2(1+t)^3dt$$',
      r'$$=\left[\frac{(1+t)^4}2\right]_1^2=\frac{81-16}2=\frac{65}2$$']),
  ],
  ans=r'א'),

dict(id='25A-m6', exam='25A', num='שאלה 6 (אמריקאית)', pts=7, topics=['analysis', 'limits'], level=2, mc=True,
  q=r'$f(x)=x\arctan\frac1x$, $f(0)=0$. מי נכונה? '
    + opts(r'$y=1$ אופקית ב-$\infty$ וב-$-\infty$; אין אנכית', r'$y=1$ אופקית בשני הכיוונים; $x=0$ אנכית', r'$y=\frac\pi2x$ ב-$\infty$, $y=-\frac\pi2x$ ב-$-\infty$; אין אנכית',
           r'כמו ג, ועם אנכית $x=0$', r'$y=\frac\pi2x+1$ משופעת בשני הכיוונים; אין אנכית'),
  steps=[
    (r'באינסוף: אסימפטוטה $y=ax+b$', [
      r'↓ $a=\lim_{x\to\pm\infty}\frac{f(x)}x=\lim\arctan\frac1x=0$',
      r'↓ $b=\lim_{x\to\pm\infty}(f(x)-0\cdot x)=\lim\frac{\arctan\frac1x}{\frac1x}=1$ | לופיטל',
      r'↓ $y=1$ בשני הכיוונים']),
    (r'ליד 0', [
      r'$|f(x)|\leq\frac\pi2|x|\to0$ - אין אסימפטוטה אנכית.']),
  ],
  ans=r'א'),

dict(id='25A-x', exam='25A', num='שאלה פתוחה נוספת (מילואים)', pts=30, topics=['analysis', 'definite'], level=2,
  q=r'$f(x)=x\ln x$ ל-$x>0$, $f(0)=0$. (א) הוכיחו ש-$f$ רציפה מימין ב-0. (ב) מצאו תחומי עלייה/ירידה וקמירות/קעירות. (ג) מצאו ערכי קיצון גלובליים ב-$[0,e]$. (ד) מצאו את השטח בין הגרף לציר $x$ ב-$1\leq x\leq e$.',
  steps=[
    (r'(א)', [
      r'$x\ln x=\frac{\ln x}{1/x}\to\lim\frac{1/x}{-1/x^2}=\lim(-x)=0$ ✓']),
    (r'(ב)', [
      r'= | $f^{\prime}=\ln x+1$: יורדת ב-$\left(0,\frac1e\right)$, עולה ב-$\left(\frac1e,\infty\right)$',
      r'= | $f^{\prime\prime}=\frac1x>0$: קמורה בכל התחום']),
    (r'(ג)', [
      r'= | $f(0)=0,\ f\left(\frac1e\right)=-\frac1e,\ f(e)=e$',
      r'מינימום $-\frac1e$ ב-$\frac1e$, מקסימום $e$ ב-$e$.']),
    (r'(ד)', [
      r'$$\int_1^ex\ln x\,dx=\left[\frac{x^2\ln x}2-\frac{x^2}4\right]_1^e=\frac{e^2+1}4$$']),
  ],
  ans=r'מינימום $-\frac1e$, מקסימום $e$; שטח $\frac{e^2+1}4$'),

dict(id='25A-m7', exam='25A', num='שאלה אמריקאית נוספת (מילואים)', pts=6, topics=['limits'], level=1, mc=True,
  q=r'חשבו $\lim_{x\to\infty}\left(\sqrt{x^2+4x+1}-\sqrt{x^2-x}\right)$. ' + opts(r'$\frac14$', r'3', r'$\frac52$', r'0', r'$\infty$'),
  steps=[
    (r'כפל בצמוד', [
      r'$$\frac{5x+1}{\sqrt{x^2+4x+1}+\sqrt{x^2-x}}\to\frac52$$']),
  ],
  ans=r'ג. $\frac52$'),

# ============================================================== מבחן דוגמה תשפ"ה
dict(id='25S-m3', exam='25S', num='שאלה 3 (אמריקאית)', pts=7, topics=['definite'], level=1, mc=True,
  q=r'מהו $\int_0^{\pi/2}\sin^4x\cos^3x\,dx$? ' + opts(r'$\frac2{35}$', r'1', r'$\infty$', r'$\pi$', r'$\frac27$'),
  steps=[
    (r'מפרידים $\cos x$ אחד', [
      r'↓ $\cos^3x=(1-\sin^2x)\cos x$',
      r'$$\int_0^{\pi/2}\left(\sin^4x-\sin^6x\right)\cos x\,dx$$']),
    (r'מחשבים', [
      r'$\cos x$ הוא הנגזרת של $\sin x$, ולכן:',
      r'$$\left[\frac{\sin^5x}5-\frac{\sin^7x}7\right]_0^{\pi/2}=\frac15-\frac17=\frac2{35}$$']),
  ],
  ans=r'א'),

# ============================================================== בוחן אמצע תשפ"ו
dict(id='26Q-m1', exam='26Q', num='שאלה 1 (אמריקאית)', pts=13, topics=['cont', 'limits'], level=2, mc=True,
  q=r'$f(x)=\frac{\sin(a(x-1))}{x-1}$ ל-$x<1$, $\ f(1)=2$, $\ f(x)=\frac{4\sqrt x-4}{x^2-1}$ ל-$x>1$. בנקודה $x=1$ יש אי-רציפות סליקה אם ורק אם $a$ שווה ל: '
    + opts(r'$1$', r'$0$', r'$2$', r'$4$', r'$\frac12$'),
  steps=[
    (r'אי-רציפות סליקה: הגבול קיים, אבל שונה מ-$f(1)$', [
      r'= משמאל | $\lim_{x\to1^-}\frac{\sin(a(x-1))}{a(x-1)}\cdot a=a$',
      r'= מימין | $\frac{4(\sqrt x-1)}{(x-1)(x+1)}=\frac{4}{(\sqrt x+1)(x+1)}\to\frac44=1$']),
    (r'משווים', [
      r'הגבולות החד-צדדיים שווים רק כש-$a=1$, והגבול $1\neq2=f(1)$ - אי-רציפות סליקה.']),
  ],
  ans=r'א. $a=1$'),

dict(id='26Q-m2', exam='26Q', num='שאלה 2 (אמריקאית)', pts=13, topics=['deriv'], level=1, mc=True,
  q=r'$f$ מקיימת $f(0)=f^{\prime}(0)=2$, ו-$g(x)=f^2(\sin 2x)$ (כלומר $f(\sin2x)\cdot f(\sin2x)$). הערך של $g^{\prime}(0)$ הוא: '
    + opts(r'$16$', r'$8$', r'$4$', r'$2$', r'$0$'),
  steps=[
    (r'כלל השרשרת (פעמיים)', [
      r'$$g^{\prime}(x)=2f(\sin2x)\cdot f^{\prime}(\sin2x)\cdot2\cos2x$$']),
    (r'מציבים $x=0$', [
      r'$$g^{\prime}(0)=2\cdot f(0)\cdot f^{\prime}(0)\cdot2=2\cdot2\cdot2\cdot2=16$$']),
  ],
  ans=r'א. $16$'),

dict(id='26Q-m3', exam='26Q', num='שאלה 3 (אמריקאית)', pts=13, topics=['limits'], level=2, mc=True,
  q=r'הגבול $\lim_{x\to\infty}\left(\frac{x^2+3}{x^2+9}\right)^{2x^2}$ הוא: '
    + opts(r'$e^{-12}$', r'$e^{-6}$', r'$e$', r'$1$', r'$\infty$'),
  steps=[
    (r'גבול מסוג $1^\infty$', [
      r'↓ $\frac{x^2+3}{x^2+9}=1-\frac6{x^2+9}$',
      r'↓ $\left[\left(1-\frac6{x^2+9}\right)^{x^2+9}\right]^{\frac{2x^2}{x^2+9}}$ | הסוגריים $\to e^{-6}$, המעריך $\to2$',
      r'↓ $\left(e^{-6}\right)^2=e^{-12}$']),
  ],
  ans=r'א. $e^{-12}$'),

dict(id='26Q-m4', exam='26Q', num='שאלה 4 (אמריקאית)', pts=13, topics=['mvt', 'cont', 'limits'], level=2, mc=True,
  q=r'$g(x)=\cos\left(\frac{\pi x}2\right)+(x-1)(x-3)$. (A) קיימת $c\in(1,3)$ כך ש-$g^{\prime}(c)=0$ (כי מתקיימים תנאי משפט רול ב-$[1,3]$). (B) הגבול $\lim_{x\to\infty}g(x)$ לא קיים אפילו במובן הרחב. (C) קיימת $c\in(2,4)$ כך ש-$g(c)=0$ (כי מתקיימים תנאי משפט ערך הביניים ב-$[2,4]$). מי נכונה? '
    + opts(r'הנכונות: (A),(C); השגויה: (B)', r'הנכונה: (A); השגויות: (B),(C)', r'הנכונה: (B); השגויות: (A),(C)',
           r'(A),(B),(C) כולן נכונות', r'הנכונה: (C); השגויות: (A),(B)'),
  steps=[
    (r'(A) - משפט רול', [
      r'= | $g(1)=\cos\frac\pi2+0=0,\quad g(3)=\cos\frac{3\pi}2+0=0$',
      r'$g$ רציפה וגזירה, $g(1)=g(3)$ ⇒ קיימת $c\in(1,3)$ עם $g^{\prime}(c)=0$ ✓']),
    (r'(B) - הגבול באינסוף', [
      r'$\cos$ חסומה ו-$(x-1)(x-3)\to\infty$, לכן $g\to\infty$ - הגבול קיים במובן הרחב ✗']),
    (r'(C) - ערך הביניים', [
      r'= | $g(2)=\cos\pi+1\cdot(-1)=-2<0,\quad g(4)=\cos2\pi+3\cdot1=4>0$',
      r'$g$ רציפה ומחליפה סימן ⇒ יש $c\in(2,4)$ עם $g(c)=0$ ✓']),
  ],
  ans=r'א'),

dict(id='26Q-m5', exam='26Q', num='שאלה 5 (אמריקאית)', pts=13, topics=['deriv'], level=2, mc=True,
  q=r'משוואת הישר המשיק ל-$f(x)=x^{\sin(\pi x)}$ בנקודה $x=\frac12$ היא: '
    + opts(r'$y=x$', r'$y=x+1$', r'$y=x-1$', r'$y=x+\frac12$', r'$y=\frac12x$'),
  steps=[
    (r'ערך הפונקציה', [
      r'$f\left(\frac12\right)=\left(\frac12\right)^{\sin\frac\pi2}=\frac12$']),
    (r'גזירה לוגריתמית', [
      r'↓ $\ln f=\sin(\pi x)\ln x$',
      r'↓ $\frac{f^{\prime}}f=\pi\cos(\pi x)\ln x+\frac{\sin(\pi x)}x$',
      r'↓ ב-$x=\frac12$: $\ \frac{f^{\prime}}f=0+\frac1{1/2}=2$ | $f^{\prime}\left(\frac12\right)=\frac12\cdot2=1$']),
    (r'הישר', [
      r'$$y=\tfrac12+1\cdot\left(x-\tfrac12\right)=x$$']),
  ],
  ans=r'א. $y=x$'),

dict(id='26Q-m6', exam='26Q', num='שאלה 6 (אמריקאית)', pts=13, topics=['limits'], level=1, mc=True,
  q=r'ערך הגבול $\lim_{x\to0}\frac{e^x-1-x}{x\sin x}$ הוא: '
    + opts(r'$\frac12$', r'$1$', r'$0$', r'$2$', r'$\infty$'),
  steps=[
    (r'לופיטל (מצב $\frac00$)', [
      r'↓ $\frac{e^x-1}{\sin x+x\cos x}$ | עדיין $\frac00$',
      r'↓ $\frac{e^x}{2\cos x-x\sin x}\to\frac{1}{2}$']),
  ],
  ans=r'א. $\frac12$'),

dict(id='26Q-m7', exam='26Q', num='שאלה 7 (אמריקאית)', pts=13, topics=['deriv'], level=2, mc=True,
  q=r'$f(x)=x^2\cos\frac1x$ ל-$x\neq0$, $f(0)=0$. הערך של $f^{\prime}(0)+f^{\prime}\left(\frac1\pi\right)$ הוא: '
    + opts(r'$-\frac2\pi$', r'$-\pi$', r'לא קיים, כי $f$ לא גזירה ב-0', r'$\frac2\pi$', r'$\pi$'),
  steps=[
    (r'$f^{\prime}(0)$ - לפי ההגדרה', [
      r'$$f^{\prime}(0)=\lim_{\Delta x\to0}\frac{(\Delta x)^2\cos\frac1{\Delta x}-0}{\Delta x}=\lim_{\Delta x\to0}\Delta x\cos\frac1{\Delta x}=0$$',
      r'(חסומה כפול שואפת ל-0)']),
    (r'$f^{\prime}\left(\frac1\pi\right)$ - לפי כללי הגזירה', [
      r'↓ $f^{\prime}(x)=2x\cos\frac1x+\sin\frac1x$',
      r'↓ $f^{\prime}\left(\frac1\pi\right)=\frac2\pi\cos\pi+\sin\pi=-\frac2\pi$']),
  ],
  ans=r'א. $-\frac2\pi$'),

dict(id='26Q-m8', exam='26Q', num='שאלה 8 (אמריקאית)', pts=13, topics=['analysis'], level=1, mc=True,
  q=r'$f(x)=x^2\ln x$, $x>0$. מי מהטענות נכונה? '
    + opts(r'יורדת ב-$\left(0,e^{-\frac12}\right]$ ועולה ב-$\left[e^{-\frac12},\infty\right)$', r'יורדת ב-$\left(0,e^{-1}\right]$ ועולה ב-$\left[e^{-1},\infty\right)$',
           r'$x_0=e^{-\frac12}$ נקודת מקסימום מקומי', r'$x_0=e^{-1}$ נקודת מקסימום מקומי', r'הפונקציה עולה ממש בכל התחום'),
  steps=[
    (r'הנגזרת', [
      r'$$f^{\prime}(x)=2x\ln x+x=x(2\ln x+1)$$',
      r'↓ $f^{\prime}>0\iff\ln x>-\frac12\iff x>e^{-\frac12}$']),
    (r'מסקנה', [
      r'יורדת ב-$\left(0,e^{-\frac12}\right]$, עולה ב-$\left[e^{-\frac12},\infty\right)$, ו-$e^{-\frac12}$ היא נקודת <b>מינימום</b> (לכן ג שגויה).']),
  ],
  ans=r'א'),

# ============================================================== בוחן אמצע לדוגמה תשפ"ז
dict(id='27Q-m1', exam='27Q', num='שאלה 1 (אמריקאית)', pts=13, topics=['cont', 'limits'], level=1, mc=True,
  q=r'$f(x)=\frac{\sin 2x}x$ ל-$x<0$, $\ f(0)=c_1$, $\ f(x)=\frac{\ln(1+c_2x)}x$ ל-$x>0$. נתון ש-$f$ רציפה ב-$x=0$. אז $c_1+c_2$ שווה ל: '
    + opts(r'$-\frac12$', r'$\frac14$', r'$4$', r'$2$', r'אף תשובה לא נכונה'),
  steps=[
    (r'רציפות: שני הגבולות החד-צדדיים שווים ל-$f(0)$', [
      r'= משמאל | $\frac{\sin2x}{2x}\cdot2\to2$, לכן $c_1=2$',
      r'= מימין | $\frac{\ln(1+c_2x)}{c_2x}\cdot c_2\to c_2$, לכן $c_2=2$']),
    (r'סכום', [
      r'$c_1+c_2=4$']),
  ],
  ans=r'ג. $4$'),

dict(id='27Q-m2', exam='27Q', num='שאלה 2 (אמריקאית)', pts=13, topics=['deriv'], level=1, mc=True,
  q=r'$f$ מקיימת $f^{\prime}(x)=\frac1{x^2+1}$ לכל $x$, ו-$g(x)=f(x)+f\left(\frac1x\right)$. $g^{\prime}(1)$ שווה ל: '
    + opts(r'$0$', r'$1$', r'$\frac12$', r'$-\frac12$', r'$\frac14$'),
  steps=[
    (r'כלל השרשרת', [
      r'$$g^{\prime}(x)=f^{\prime}(x)+f^{\prime}\left(\tfrac1x\right)\cdot\left(-\tfrac1{x^2}\right)$$',
      r'↓ $g^{\prime}(1)=\frac12+\frac12\cdot(-1)=0$']),
  ],
  ans=r'א. $0$'),

dict(id='27Q-m3', exam='27Q', num='שאלה 3 (אמריקאית)', pts=13, topics=['analysis'], level=1, mc=True,
  q=r'$f(x)=\frac{x^2+1}2-x^2\ln x$. מי מהטענות נכונה? '
    + opts(r'$f$ עולה ב-$(0,1]$ ויורדת ב-$[1,\infty)$', r'$f$ יורדת ב-$(0,1]$ ועולה ב-$[1,\infty)$',
           r'$f$ עולה ב-$(0,e]$ ויורדת ב-$[e,\infty)$', r'$f$ יורדת ב-$(0,e]$ ועולה ב-$[e,\infty)$', r'$\lim_{x\to\infty}f(x)=\infty$'),
  steps=[
    (r'הנגזרת', [
      r'$$f^{\prime}(x)=x-\left(2x\ln x+x\right)=-2x\ln x$$',
      r'= $0<x<1$ | $\ln x<0$ ⇒ $f^{\prime}>0$, עולה',
      r'= $x>1$ | $\ln x>0$ ⇒ $f^{\prime}<0$, יורדת']),
    (r'ה שגויה', [
      r'$f=x^2\left(\frac12-\ln x\right)+\frac12\to-\infty$']),
  ],
  ans=r'א'),

dict(id='27Q-m4', exam='27Q', num='שאלה 4 (אמריקאית)', pts=13, topics=['func'], level=2, mc=True,
  q=r'מנגנון בחממה פותח חלון הזזה לפי הטמפרטורה $T$ (במעלות, $0\leq T\leq50$). רוחב הפתח (בס"מ) נתון על ידי: $W(T)=\begin{cases}0, & 0\leq T\leq20\\4(T-20), & 20<T<30\\40, & 30\leq T\leq50\end{cases}$. מי מהטענות נכונה? '
    + opts(r'אם $T(t)=19+3t$ (בשעות, $0\leq t\leq5$), אז בזמן $t=2$ רוחב הפתח 25 ס"מ', r'$W$ לא "על", כי יש טמפרטורות שונות שעבורן רוחב הפתח זהה',
           r'אם נמדד פתח של 24 ס"מ, אפשר לקבוע בוודאות שהטמפרטורה 26 מעלות', r'אם נמדד פתח של 40 ס"מ, אפשר לקבוע בוודאות שהטמפרטורה 30 מעלות',
           r'$W$ לא חח"ע, ולכן לשום רוחב פתח אי אפשר לקבוע את הטמפרטורה בוודאות'),
  steps=[
    (r'בודקים כל טענה', [
      r'= א | $T(2)=25$ ⇒ $W(25)=4\cdot5=20\neq25$ ✗',
      r'= ב | הטווח הוא כל $[0,40]$ (הקטע האמצעי עובר מ-0 עד 40), לכן $W$ <b>כן</b> על. ערכים חוזרים זו שאלה של חח"ע, לא של "על" ✗',
      r'= ג | רוחב 24 מתקבל רק בקטע האמצעי: $4(T-20)=24\iff T=26$ - יחיד ✓',
      r'= ד | רוחב 40 מתקבל לכל $T\in[30,50]$ ✗',
      r'= ה | $W$ אכן לא חח"ע, אבל לרוחב בין 0 ל-40 (כמו 24) הטמפרטורה נקבעת ביחידות ✗']),
  ],
  ans=r'ג'),

dict(id='27Q-m5', exam='27Q', num='שאלה 5 (אמריקאית)', pts=13, topics=['cont', 'limits'], level=2, mc=True,
  q=r'ל-$f(x)=\frac2{9-3^{1/x}}$ יש שתי נקודות שבהן היא לא מוגדרת: $x_0=0$ ו-$x_0=0.5$. מי נכונה? '
    + opts(r'$0$ - מסוג שני (עיקרית); $0.5$ - מסוג ראשון (קפיצה)', r'$0$ - סליקה; $0.5$ - מסוג ראשון (קפיצה)',
           r'$0$ - מסוג ראשון (קפיצה); $0.5$ - מסוג שני (עיקרית)', r'שתיהן מסוג ראשון (קפיצה)', r'$0$ - סליקה; $0.5$ - מסוג שני (עיקרית)'),
  steps=[
    (r'ב-$x_0=0$', [
      r'= $x\to0^+$ | $\frac1x\to\infty$, $3^{1/x}\to\infty$ ⇒ $f\to0$',
      r'= $x\to0^-$ | $\frac1x\to-\infty$, $3^{1/x}\to0$ ⇒ $f\to\frac29$',
      r'גבולות חד-צדדיים סופיים ושונים - קפיצה (סוג ראשון).']),
    (r'ב-$x_0=0.5$', [
      r'$3^{1/x}\to3^2=9$, המכנה $\to0$ והמונה 2 ⇒ $f\to\pm\infty$ - סוג שני.']),
  ],
  ans=r'ג'),

dict(id='27Q-m6', exam='27Q', num='שאלה 6 (אמריקאית)', pts=13, topics=['limits'], level=2, mc=True,
  q=r'חשבו $\lim_{x\to\infty}x\left(-\frac\pi2+\arctan x\right)$. '
    + opts(r'$0$', r'$-\infty$', r'$-\frac\pi2$', r'$-1$', r'הגבול לא קיים'),
  steps=[
    (r'מצב $\infty\cdot0$ - כותבים כמנה', [
      r'↓ $\frac{\arctan x-\frac\pi2}{1/x}$ | מצב $\frac00$',
      r'↓ לופיטל: $\frac{\frac1{1+x^2}}{-\frac1{x^2}}=-\frac{x^2}{1+x^2}\to-1$']),
  ],
  ans=r'ד. $-1$'),

dict(id='27Q-m7', exam='27Q', num='שאלה 7 (אמריקאית)', pts=13, topics=['deriv', 'cont'], level=2, mc=True,
  q=r'$f(x)=3x+4$ ל-$x\leq1$, $\ f(x)=2x^2-x+7$ ל-$x>1$. מי נכונה? '
    + opts(r'$f$ לא גזירה ב-$x=1$, ו-$f^{\prime}_+(1)=3$', r'$f$ לא גזירה ב-$x=1$, ו-$f^{\prime}_-(1)=3$', r'$f$ גזירה ב-$x=1$ ו-$f^{\prime}(1)=3$',
           r'$f$ גזירה ב-$x=2$ ו-$f^{\prime}(2)=3$', r'$f$ גזירה ב-$x=2$ ו-$f^{\prime}(2)=8$'),
  steps=[
    (r'רציפות ב-1', [
      r'= | $f(1)=7$, אבל $\lim_{x\to1^+}f=2-1+7=8$',
      r'לא רציפה מימין ⇒ לא גזירה ב-1, ו-$f^{\prime}_+(1)$ לא קיימת (א, ג שגויות).']),
    (r'נגזרת משמאל', [
      r'משמאל $f=3x+4$ עד הנקודה כולל: $f^{\prime}_-(1)=3$ ✓']),
    (r'ב-$x=2$', [
      r'$f^{\prime}(x)=4x-1$ ⇒ $f^{\prime}(2)=7$ (ד, ה שגויות).']),
  ],
  ans=r'ב'),

dict(id='27Q-m8', exam='27Q', num='שאלה 8 (אמריקאית)', pts=13, topics=['mvt'], level=2, mc=True,
  q=r'$f$ גזירה ב-$\mathbb R$, ויש בדיוק 3 נקודות שבהן $f^{\prime}(x)=0$. מה אפשר להסיק בעזרת משפט רול? '
    + opts(r'ל-$f$ יש בדיוק 4 נקודות קיצון מקומיות', r'לא ייתכן של-$f(x)=0$ יש בדיוק 2 פתרונות', r'לא ייתכן של-$f(x)=0$ יש בדיוק 5 פתרונות',
           r'ל-$f$ יש בדיוק 3 נקודות קיצון מקומיות', r'אף תשובה לא נכונה'),
  steps=[
    (r'משפט רול', [
      r'בין כל שני שורשים סמוכים של $f$ יש שורש של $f^{\prime}$.',
      r'= | 5 שורשים של $f$ ⇒ לפחות 4 שורשים של $f^{\prime}$ - סתירה ✓']),
    (r'שאר הטענות', [
      r'= ב | 2 שורשים דורשים רק שורש אחד של $f^{\prime}$ - אפשרי ✗',
      r'= א, ד | $f^{\prime}=0$ לא מבטיח קיצון (למשל $x^3$ ב-0) ✗']),
  ],
  ans=r'ג'),

# ============================================================== בוחן אמצע תשפ"ז, 18.12.2026
dict(id='27M-m1', exam='27M', num='שאלה 1 (אמריקאית)', pts=13, topics=['deriv'], level=1, mc=True,
  q=r'$f$ גזירה לכל $x$ ומקיימת $f(2)=3$, $\ f^{\prime}(2)=5$. נגדיר $g(x)=\arctan(f(x))$. $g^{\prime}(2)$ שווה ל: '
    + opts(r'$\frac12$', r'$2$', r'$1$', r'$5$', r'$3$'),
  steps=[
    (r'כלל השרשרת', [r'$$g^{\prime}(x)=\frac1{1+f(x)^2}\cdot f^{\prime}(x)$$']),
    (r'מציבים $x=2$', [r'$$g^{\prime}(2)=\frac5{1+3^2}=\frac12$$']),
  ],
  ans=r'א. $\frac12$'),

dict(id='27M-m2', exam='27M', num='שאלה 2 (אמריקאית)', pts=13, topics=['func'], level=1, mc=True,
  q=r'גרף הפונקציה $f(x)=\cos\left(2x+\frac\pi2\right)$ הוא תוצאה של: '
    + opts(r'הזזת הגרף של $\cos(2x)$ ב-$\frac\pi4$ יחידות שמאלה', r'הזזת הגרף של $\cos(2x)$ ב-$\frac\pi4$ יחידות ימינה', r'מתיחת הגרף של $\cos(x)$ פי 2 בכיוון האנכי',
           r'הזזת הגרף של $\cos(2x)$ ב-$\frac\pi2$ יחידות שמאלה', r'הזזת הגרף של $\cos(2x)$ ב-$\frac\pi2$ יחידות כלפי מעלה'),
  steps=[
    (r'קודם מוציאים את ה-2 כגורם משותף', [r'$$2x+\frac\pi2=2\left(x+\frac\pi4\right)$$']),
    (r'קוראים את ההזזה', [r'אם $g(x)=\cos(2x)$ אז $f(x)=g\left(x+\frac\pi4\right)$. הוספה ל-$x$ מזיזה <b>שמאלה</b>, ב-$\frac\pi4$.',
                         r'התשובה עם $\frac\pi2$ היא המלכודת: היא מתקבלת כששוכחים להוציא את ה-2.']),
  ],
  ans=r'א. $\frac\pi4$ שמאלה'),

dict(id='27M-m3', exam='27M', num='שאלה 3 (אמריקאית)', pts=13, topics=['analysis'], level=2, mc=True,
  q=r'נתון גרף ה<b>נגזרת</b> $f^{\prime}$: היא חיובית ויורדת עד $x=4$, שם היא נוגעת בציר ($f^{\prime}(4)=0$) בלי לחתוך אותו; עולה בין 4 ל-5.5; יורדת אחרי 5.5 וחותכת את הציר ב-$x=6$ אל ערכים שליליים. מי מהטענות על $f$ נכונה? '
    + opts(r'ל-$f$ יש בדיוק 2 נקודות פיתול', r'$f$ יורדת ממש ב-$[2,4]$ ועולה ממש ב-$[4,5.5]$', r'ל-$f$ יש בדיוק 2 נקודות קיצון מקומי: מינימום אחד ומקסימום אחד',
           r'ל-$f$ יש נקודת קיצון מקומי אחת בלבד, והיא מינימום', r'$f$ קמורה (מחייכת) בקטע $(2,4)$'),
  steps=[
    (r'פיתול = $f^{\prime}$ עוברת מירידה לעלייה או להפך', [r'זה קורה ב-$x=4$ וב-$x=5.5$. בדיוק 2 נקודות פיתול ✓']),
    (r'שאר הטענות', [r'= ב | ב-$(2,4)$ $f^{\prime}>0$, ולכן $f$ <b>עולה</b> ✗',
                   r'= ג, ד | $f^{\prime}$ מחליפה סימן רק ב-6, מחיובי לשלילי: מקסימום אחד בלבד ✗',
                   r'= ה | ב-$(2,4)$ $f^{\prime}$ יורדת, ולכן $f$ קעורה ✗']),
  ],
  ans=r'א'),

dict(id='27M-m4', exam='27M', num='שאלה 4 (אמריקאית)', pts=13, topics=['analysis'], level=1, mc=True,
  q=r'ריכוז חומר חיטוי במים (מ"ג לליטר) אחרי $t\ge0$ שעות הוא $C(t)=\frac{12t}{t^2+9}$. מי מהטענות נכונה? '
    + opts(r'הריכוז עולה ב-$[0,3]$ ויורד ב-$[3,\infty)$', r'הריכוז עולה ב-$[0,9]$ ויורד ב-$[9,\infty)$', r'הריכוז עולה ב-$[0,2]$ ויורד ב-$[2,\infty)$',
           r'הריכוז עולה ב-$[0,6]$ ויורד ב-$[6,\infty)$', r'הריכוז המקסימלי מתקבל ב-$t=3$ וערכו 4 מ"ג לליטר'),
  steps=[
    (r'כלל המנה', [r'$$C^{\prime}(t)=\frac{12(t^2+9)-12t\cdot2t}{(t^2+9)^2}=\frac{12(9-t^2)}{(t^2+9)^2}$$']),
    (r'סימן', [r'המכנה חיובי. $9-t^2>0$ כש-$t<3$: עולה עד 3, ואז יורדת ✓']),
    (r'ה שגויה', [r'$C(3)=\frac{36}{18}=2$, ולא 4.']),
  ],
  ans=r'א'),

dict(id='27M-m5', exam='27M', num='שאלה 5 (אמריקאית)', pts=13, topics=['cont', 'limits'], level=2, mc=True,
  q=r'$f(x)=(1+2x)^{\frac1x}$ ל-$x>0$, $\ f(0)=0$, $\ f(x)=\frac{e^{2x}-1}x$ ל-$x<0$. מה נכון לגבי $x_0=0$? '
    + opts(r'אי-רציפות מסוג ראשון (קפיצה)', r'$f$ רציפה', r'אי-רציפות מסוג שני (עיקרית)', r'שני הגבולות החד-צדדיים שווים ל-$e^2$, ולכן סליקה', r'שני הגבולות החד-צדדיים שווים ל-$e^{0.5}$, ולכן סליקה'),
  steps=[
    (r'מימין: גבול מיוחד', [r'$$\lim_{x\to0^+}(1+2x)^{\frac1x}=e^2$$']),
    (r'משמאל: $\frac00$, לופיטל', [r'$$\lim_{x\to0^-}\frac{e^{2x}-1}x=\lim_{x\to0^-}\frac{2e^{2x}}1=2$$']),
    (r'משווים', [r'שני הגבולות סופיים, ו-$e^2\neq2$. קפיצה.']),
  ],
  ans=r'א'),

dict(id='27M-m6', exam='27M', num='שאלה 6 (אמריקאית)', pts=13, topics=['analysis', 'limits'], level=2, mc=True,
  q=r'$f(x)=\frac{2x^2+3}x+\arctan\left(\frac x{x-1}\right)$. מהי האסימפטוטה המשופעת ב-$\infty$? '
    + opts(r'$y=2x+\frac\pi4$', r'$y=2x+\frac\pi2$', r'$y=2x$', r'$y=2x+3+\frac\pi4$', r'אין אסימפטוטה משופעת'),
  steps=[
    (r'מפצלים את השבר', [r'$$f(x)=2x+\frac3x+\arctan\left(\frac x{x-1}\right)$$']),
    (r'השיפוע', [r'$$a=\lim_{x\to\infty}\frac{f(x)}x=2$$', r'$\arctan$ חסומה, ולכן כשמחלקים אותה ב-$x$ היא שואפת ל-0.']),
    (r'החיתוך', [r'$$b=\lim_{x\to\infty}(f(x)-2x)=0+\arctan(1)=\frac\pi4$$']),
  ],
  ans=r'א. $y=2x+\frac\pi4$'),

dict(id='27M-m7', exam='27M', num='שאלה 7 (אמריקאית)', pts=13, topics=['mvt'], level=1, mc=True,
  q=r'$f$ רציפה ב-$[1,4]$ וגזירה ב-$(1,4)$, ולכל $x\in(1,4)$ מתקיים $2\le f^{\prime}(x)\le5$. נתון $f(1)=3$. מה אפשר להסיק ממשפט לגרנז׳? '
    + opts(r'$9\le f(4)\le18$', r'$6\le f(4)\le15$', r'$2\le f(4)\le5$', r'$3\le f(4)\le12$', r'$4\le f(4)\le13$'),
  steps=[
    (r'לגרנז׳', [r'קיימת $c\in(1,4)$ כך ש:', r'$$f^{\prime}(c)=\frac{f(4)-3}{3}$$']),
    (r'חוסמים', [r'$$2\le\frac{f(4)-3}3\le5$$', r'כופלים ב-3 ומוסיפים 3: $\ 9\le f(4)\le18$.']),
  ],
  ans=r'א. $9\le f(4)\le18$'),

dict(id='27M-m8', exam='27M', num='שאלה 8 (אמריקאית)', pts=13, topics=['deriv', 'cont'], level=2, mc=True,
  q=r'$f(x)=4x-2$ ל-$x\ge2$, $\ f(x)=x^2+1$ ל-$x<2$. מי נכונה? '
    + opts(r'$f$ לא גזירה ב-$x=2$, ו-$f^{\prime}_+(2)=4$', r'$f$ לא גזירה ב-$x=2$, ו-$f^{\prime}_-(2)=4$', r'$f$ גזירה ב-$x=2$ ו-$f^{\prime}(2)=4$', r'$f$ גזירה ב-$x=1$ ו-$f^{\prime}(1)=4$', r'$f$ גזירה ב-$x=1$ ו-$f^{\prime}(1)=3$'),
  steps=[
    (r'רציפות ב-2', [r'$f(2)=6$, אבל $\lim_{x\to2^-}f(x)=5$. לא רציפה, ולכן לא גזירה.']),
    (r'נגזרת ימנית', [r'$$f^{\prime}_+(2)=\lim_{h\to0^+}\frac{(4(2+h)-2)-6}h=4$$']),
    (r'נגזרת שמאלית', [r'$$\frac{((2+h)^2+1)-6}h=\frac{h^2+4h-1}h\to+\infty$$', r'לא קיימת, ולכן ב שגויה.']),
    (r'ב-$x=1$', [r'$f^{\prime}(x)=2x$, ולכן $f^{\prime}(1)=2$. ד, ה שגויות.']),
  ],
  ans=r'א'),

# ============================================================== מועד ב תשפ"ה
dict(id='25B-1', exam='25B', num='שאלה 1', pts=30, topics=['analysis', 'limits', 'deriv'], level=2,
  q=r'$f(x)=x^x$ ל-$x>0$, $\ f(0)=1$. א. חשבו $\lim_{x\to0^+}f(x)$ והוכיחו ש-$f$ רציפה מימין ב-0. ב. מצאו תחומי עלייה וירידה ונקודות קיצון. ג. מצאו את משוואת המשיק ב-$x=1$. ד. הוכיחו בעזרת ההגדרה ש-$f^{\prime}_+(0)=-\infty$.',
  steps=[
    (r'א. $x^x=e^{x\ln x}$', [
      r'↓ $x\ln x=\frac{\ln x}{1/x}\to0$ | לופיטל: $\frac{1/x}{-1/x^2}=-x\to0$',
      r'↓ $x^x\to e^0=1=f(0)$ ⇒ רציפה מימין']),
    (r'ב. נגזרת', [
      r'$f^{\prime}(x)=x^x(\ln x+1)$, מתאפסת ב-$x=\frac1e$',
      r'= $0<x<\frac1e$ | $f^{\prime}<0$ - יורדת',
      r'= $x>\frac1e$ | $f^{\prime}>0$ - עולה; מינימום $f(\frac1e)=e^{-1/e}$']),
    (r'ג. משיק', [r'$f(1)=1$, $\ f^{\prime}(1)=1$ ⇒ $y=x$']),
    (r'ד. נגזרת ימנית לפי ההגדרה', [
      r'$$f^{\prime}_+(0)=\lim_{\Delta x\to0^+}\frac{(\Delta x)^{\Delta x}-1}{\Delta x}=\lim_{\Delta x\to0^+}(\Delta x)^{\Delta x}(\ln\Delta x+1)=-\infty$$ (לופיטל)']),
  ],
  ans=r'גבול 1; יורדת ב-$(0,\frac1e]$, עולה ב-$[\frac1e,\infty)$, מינימום $e^{-1/e}$; משיק $y=x$; $f^{\prime}_+(0)=-\infty$'),

dict(id='25B-2a', exam='25B', num='שאלה 2א', pts=10, topics=['mvt'], level=2,
  q=r'הוכיחו שלכל $b>2$ מתקיים $12(b-2)<b^3-8<3b^2(b-2)$.',
  steps=[
    (r'לגרנז׳ ל-$x^3$ בקטע $[2,b]$', [r'קיים $c\in(2,b)$ עם $\frac{b^3-8}{b-2}=3c^2$']),
    (r'חוסמים את $3c^2$', [r'$2<c<b$ ⇒ $12<3c^2<3b^2$', r'כופלים ב-$b-2>0$ ומקבלים את האי-שוויון.']),
  ],
  ans=r'הוכחה בעזרת לגרנז׳ ל-$x^3$ ב-$[2,b]$'),

dict(id='25B-2b', exam='25B', num='שאלה 2ב', pts=20, topics=['indef'], level=2,
  q=r'חשבו $\int\frac{5x^2+5x+10}{x(x^2+2x+5)}dx$.',
  steps=[
    (r'שברים חלקיים', [r'$$\frac{5x^2+5x+10}{x(x^2+2x+5)}=\frac Ax+\frac{Bx+C}{x^2+2x+5}$$',
                       r'= $x=0$ | $10=5A$, $\ A=2$', r'= מקדם $x$ | $5=2A+C$, $\ C=1$', r'= מקדם $x^2$ | $5=A+B$, $\ B=3$']),
    (r'הגורם הריבועי', [r'= הצבה | $u=x+1$, $\ x^2+2x+5=u^2+4$',
                       r'$$\int\frac{3x+1}{(x+1)^2+4}dx=\int\frac{3(u-1)+1}{u^2+4}du$$',
                       r'$$=3\int\frac{u}{u^2+4}du-2\int\frac{du}{u^2+4}$$']),
    (r'אינטגרציה', [r'$$2\ln|x|+\frac32\ln(u^2+4)-\arctan\frac u2+C$$', r'ומחזירים $u=x+1$.']),
  ],
  ans=r'$2\ln|x|+\frac32\ln(x^2+2x+5)-\arctan\frac{x+1}2+C$'),

dict(id='25B-3', exam='25B', num='שאלה 3', pts=30, topics=['analysis', 'improper'], level=2,
  q=r'$f(x)=(2+e^{-x})x+3$. א. מצאו תחומי קמירות וקעירות ונקודות פיתול. ב. מצאו את האסימפטוטה ב-$\infty$. ג. לאילו $x$ הפונקציה מעל האסימפטוטה? ד. חשבו את השטח בין הגרף לאסימפטוטה בתחום $x\ge1$.',
  steps=[
    (r'א. נגזרת שנייה', [r'= | $f^{\prime}(x)=2+e^{-x}-xe^{-x}$', r'= | $f^{\prime\prime}(x)=(x-2)e^{-x}$', r'קעורה ב-$(-\infty,2)$, קמורה ב-$(2,\infty)$, פיתול ב-$x=2$']),
    (r'ב. אסימפטוטה $y=ax+b$', [r'↓ $a=\lim_{x\to\infty}\frac{f(x)}x=\lim\left(2+e^{-x}+\frac3x\right)=2$', r'↓ $b=\lim_{x\to\infty}(f(x)-2x)=\lim(xe^{-x}+3)=3$', r'↓ $y=2x+3$']),
    (r'ג. ההפרש', [r'$f(x)-(2x+3)=xe^{-x}>0$ ⇔ $x>0$']),
    (r'ד. אינטגרל מוכלל', [r'$$\int_1^\infty xe^{-x}dx$$', r'= בחלקים | $f=x$, $\ g^{\prime}=e^{-x}$', r'= | $f^{\prime}=1$, $\ g=-e^{-x}$',
                           r'$$\lim_{k\to\infty}\left(\left[-xe^{-x}\right]_1^k+\left[-e^{-x}\right]_1^k\right)=\frac1e+\frac1e=\frac2e$$']),
  ],
  ans=r'פיתול ב-2 (קעורה משמאל, קמורה מימין); $y=2x+3$; מעל כש-$x>0$; שטח $\frac2e$'),

dict(id='25B-m1', exam='25B', num='שאלה 1 (אמריקאית)', pts=7, topics=['limits'], level=1, mc=True,
  q=r'חשבו $\lim_{x\to\infty}\left(\frac{x^2+1}{x^2-1}\right)^{x^2}$. ' + opts(r'$e^2$', r'$e^{-2}$', r'$e$', r'$1$', r'$\frac1e$'),
  steps=[
    (r'$1^\infty$', [r'$\frac{x^2+1}{x^2-1}=1+\frac2{x^2-1}$', r'$$\left[\left(1+\frac2{x^2-1}\right)^{x^2-1}\right]\cdot\left(1+\frac2{x^2-1}\right)\to e^2\cdot1$$']),
  ],
  ans=r'א. $e^2$'),

dict(id='25B-m2', exam='25B', num='שאלה 2 (אמריקאית)', pts=7, topics=['analysis'], level=2, mc=True,
  q=r'$f(x)=3x^4+4x^3+c$. לאילו ערכי $c$ אין למשוואה $f(x)=0$ פתרונות ממשיים? ' + opts(r'$c>1$', r'$c>2$', r'$c>0$', r'$c>3$', r'$c>-1$'),
  steps=[
    (r'נקודות קריטיות', [r'$f^{\prime}=12x^2(x+1)$: יורדת עד $-1$, עולה אחרי (ב-0 אין קיצון)']),
    (r'המינימום', [r'$f(-1)=3-4+c=c-1$; אין שורשים ⇔ $c-1>0$']),
  ],
  ans=r'א. $c>1$'),

dict(id='25B-m3', exam='25B', num='שאלה 3 (אמריקאית)', pts=7, topics=['cont', 'limits'], level=2, mc=True,
  q=r'$f(x)=\frac{a^x-a}{x-1}$ ל-$x<1$, $\ f(1)=2$, $\ f(x)=\frac{\ln(1+a(x-1))}{x-1}$ ל-$x>1$ ($a>0$). מי נכונה? '
    + opts(r'אם $x_0=1$ אי-רציפות סליקה אז $a=e$', r'אם $x_0=1$ אי-רציפות סליקה אז $a\neq e$', r'אם $x_0=1$ קפיצה אז $a=2$',
           r'אם $x_0=1$ קפיצה אז $a\neq2$', r'אם $x_0=1$ קפיצה אז $a=\frac12$'),
  steps=[
    (r'גבולות חד-צדדיים', [r'= משמאל | לופיטל: $a^x\ln a\to a\ln a$', r'= מימין | $\frac{a}{1+a(x-1)}\to a$']),
    (r'סליקה', [r'$a\ln a=a$ ⇒ $\ln a=1$ ⇒ $a=e$, והגבול $e\neq2=f(1)$ ⇒ סליקה. קפיצה: כל $a\neq e$ (לא רק ערך אחד).']),
  ],
  ans=r'א'),

dict(id='25B-m4', exam='25B', num='שאלה 4 (אמריקאית)', pts=7, topics=['definite'], level=1, mc=True,
  q=r'חשבו $\int_0^{\pi/2}\cos^6x\sin x\,dx$. ' + opts(r'$\frac17$', r'$\frac16$', r'$\frac17\left(\frac\pi2\right)^7$', r'$\frac16\left(\frac\pi2\right)^6$', r'$0$'),
  steps=[(r'הצבה $u=\cos x$', [r'$$-\int_1^0u^6du=\int_0^1u^6du=\frac17$$'])],
  ans=r'א. $\frac17$'),

dict(id='25B-m5', exam='25B', num='שאלה 5 (אמריקאית)', pts=7, topics=['definite'], level=2, mc=True,
  q=r'האינטגרל $\int_1^e\cos(\ln x)dx$ שווה ל: ' + opts(r'$\frac12e(\cos1+\sin1)-\frac12$', r'$e(1-\cos1+\sin1)$', r'$\frac12e(-1+\cos1-\sin1)$', r'$e(-\cos1+\sin1)-1$', r'$e(\cos1+\sin1)-\frac12$'),
  steps=[
    (r'בחלקים - פעם ראשונה', [r'= | $f=\cos(\ln x)$, $\ g^{\prime}=1$', r'= | $f^{\prime}=-\frac{\sin(\ln x)}x$, $\ g=x$',
                              r'$$\left[x\cos(\ln x)\right]_1^e+\int_1^e\sin(\ln x)dx$$']),
    (r'בחלקים - פעם שנייה', [r'= | $f=\sin(\ln x)$, $\ g^{\prime}=1$', r'$$e\cos1-1+e\sin1-\int_1^e\cos(\ln x)dx$$']),
    (r'אותו אינטגרל בשני האגפים', [r'$$2\int_1^e\cos(\ln x)dx=e(\cos1+\sin1)-1$$']),
  ],
  ans=r'א'),

dict(id='25B-m6', exam='25B', num='שאלה 6 (אמריקאית)', pts=7, topics=['definite', 'deriv', 'limits'], level=2, mc=True,
  q=r'$f(x)=\int_0^{x^2-4x}(3+\cos(t^2))dt$. מי נכונה? ' + opts(r'$\lim_{x\to0}\frac{f(x)}{\sin x}=-16$', r'$f^{\prime}(0)=4$', r'$f^{\prime}(0)=3$', r'$x=2$ מקסימום מקומי וגלובלי', r'$x=4$ מינימום מקומי וגלובלי'),
  steps=[
    (r'המשפט היסודי', [r'$f^{\prime}(x)=(3+\cos((x^2-4x)^2))(2x-4)$ ⇒ $f^{\prime}(0)=4\cdot(-4)=-16$']),
    (r'הגבול', [r'$f(0)=0$, לופיטל: $\frac{f^{\prime}(0)}{\cos0}=-16$']),
    (r'קיצון', [r'$3+\cos(\dots)>0$, אז הסימן לפי $2x-4$: ב-$x=2$ מינימום (לא מקסימום); ב-4 אין קיצון.']),
  ],
  ans=r'א'),

# ============================================================== מועד א תשפ"ו (ובחינה לדוגמה תשפ"ז, שחוזרת על רוב השאלות)
dict(id='26A-1', exam='26A', num='שאלה 1', pts=30, topics=['deriv', 'analysis', 'definite'], level=2, also=['27S'],
  q=r'$f(x)=\frac{|x|}{1+x^2}$. א. (1) הוכיחו לפי ההגדרה ש-$f$ לא גזירה ב-0. (2) הוכיחו ש-$g(x)=xf(x)$ גזירה ב-0 וחשבו $g^{\prime}(0)$. ב. הסבירו מדוע ל-$f$ יש מקסימום ומינימום גלובליים ב-$[-2,1]$ ומצאו אותם. ג. חשבו את השטח בין הגרף לציר $x$ בקטע $[-2,1]$.',
  steps=[
    (r'א(1). נגזרות חד-צדדיות', [r'$$\lim_{\Delta x\to0^\pm}\frac{|\Delta x|}{\Delta x(1+(\Delta x)^2)}=\pm1$$ - שונות ⇒ לא גזירה']),
    (r'א(2).', [r'$$g^{\prime}(0)=\lim_{\Delta x\to0}\frac{\Delta x|\Delta x|}{\Delta x(1+(\Delta x)^2)}=\lim_{\Delta x\to0}\frac{|\Delta x|}{1+(\Delta x)^2}=0$$']),
    (r'ב. ויירשטראס', [r'$f$ רציפה בקטע סגור ⇒ יש קיצון גלובלי.',
                        r'= $x>0$ | $f=\frac x{1+x^2}$, $f^{\prime}=\frac{1-x^2}{(1+x^2)^2}$, מקסימום ב-1',
                        r'= $x<0$ | $f=\frac{-x}{1+x^2}$, מקסימום ב-$-1$',
                        r'ערכים: $f(0)=0$, $f(\pm1)=\frac12$, $f(-2)=\frac25$ ⇒ מקסימום $\frac12$ (ב-$\pm1$), מינימום 0 (ב-0)']),
    (r'ג. שטח', [r'$$\int_{-2}^1\frac{|x|}{1+x^2}dx=\int_0^2\frac{x}{1+x^2}dx+\int_0^1\frac x{1+x^2}dx=\frac12\ln5+\frac12\ln2=\frac12\ln10$$']),
  ],
  ans=r'$g^{\prime}(0)=0$; מקסימום $\frac12$ ב-$x=\pm1$, מינימום 0 ב-$x=0$; שטח $\frac12\ln10$'),

dict(id='26A-2a', exam='26A', num='שאלה 2א', pts=15, topics=['cont', 'analysis'], level=2, also=['27S'],
  q=r'הוכיחו שלמשוואה $x^2e^{x^2}-2=0$ יש בדיוק פתרון ממשי אחד בקטע $[0,\infty)$ (מותר: $2<e<3$).',
  steps=[
    (r'קיום - ערך הביניים', [r'$f(x)=x^2e^{x^2}-2$ רציפה; $f(0)=-2<0$, $\ f(1)=e-2>0$ ⇒ יש $c\in(0,1)$ עם $f(c)=0$']),
    (r'יחידות - מונוטוניות', [r'$f^{\prime}(x)=2xe^{x^2}(1+x^2)>0$ ל-$x>0$ ⇒ עולה ממש ⇒ לכל היותר שורש אחד']),
  ],
  ans=r'פתרון יחיד, בקטע $(0,1)$'),

dict(id='26A-2b', exam='26A', num='שאלה 2ב', pts=15, topics=['indef'], level=2, also=['27S'],
  q=r'חשבו $\int\frac{e^{2x}}{(e^{2x}+2)(e^{2x}+1)^2}dx$ (הציבו $u=e^{2x}$).',
  steps=[
    (r'הצבה', [r'$du=2e^{2x}dx$ ⇒ $$\frac12\int\frac{du}{(u+2)(u+1)^2}$$']),
    (r'שברים חלקיים', [r'$$\frac1{(u+1)^2(u+2)}=\frac A{u+1}+\frac B{(u+1)^2}+\frac C{u+2}$$',
                       r'$$1=A(u+1)(u+2)+B(u+2)+C(u+1)^2$$',
                       r'= $u=-1$ | $B=1$', r'= $u=-2$ | $C=1$', r'= $u=0$ | $1=2A+2B+C\Rightarrow A=-1$']),
    (r'אינטגרציה', [r'$$\frac12\left[-\ln|u+1|-\frac1{u+1}+\ln|u+2|\right]+C$$', r'ומחזירים $u=e^{2x}$.']),
  ],
  ans=r'$\frac12\ln\frac{e^{2x}+2}{e^{2x}+1}-\frac1{2(e^{2x}+1)}+C$'),

dict(id='26A-3a', exam='26A', num='שאלה 3א', pts=10, topics=['improper'], level=1, also=['27S'],
  q=r'האם $\int_1^\infty\frac{3x+2}{\sqrt{x^4+2}}dx$ מתכנס?',
  steps=[
    (r'השוואה גבולית', [r'= | $f(x)=\frac{3x+2}{\sqrt{x^4+2}}$', r'= | $g(x)=\frac1x$',
      r'$$L=\lim_{x\to\infty}\frac{f(x)}{g(x)}=\lim_{x\to\infty}\frac{(3x+2)x}{\sqrt{x^4+2}}=3$$', r'$0<L<\infty$, ו-$\int_1^\infty\frac{dx}x$ מתבדר - לכן גם $\int_1^\infty f(x)dx$ מתבדר.']),
  ],
  ans=r'מתבדר'),

dict(id='26A-3b', exam='26A', num='שאלה 3ב', pts=20, topics=['analysis', 'limits'], level=2,
  q=r'$f(x)=x^{2x}$, $x>0$. (1) מצאו תחומי עלייה וירידה. (2) חשבו $\lim_{x\to0^+}f(x)$.',
  steps=[
    (r'(1)', [r'$f=e^{2x\ln x}$, $\ f^{\prime}=x^{2x}(2\ln x+2)$', r'יורדת ב-$(0,\frac1e]$, עולה ב-$[\frac1e,\infty)$']),
    (r'(2)', [r'$2x\ln x\to0$ (לופיטל) ⇒ $f\to e^0=1$']),
  ],
  ans=r'יורדת ב-$(0,\frac1e]$, עולה אחרי; הגבול 1'),

dict(id='26A-m1', exam='26A', num='שאלה 1 (אמריקאית)', pts=7, topics=['definite'], level=1, mc=True, also=['27S'],
  q=r'ערך האינטגרל $\int_0^\pi(1+x)\cos\frac x2dx$ הוא: ' + opts(r'$2\pi-2$', r'$\pi-1$', r'$\pi+1$', r'$\pi$', r'$2\pi+2$'),
  steps=[
    (r'בחלקים', [r'= | $u=1+x$, $\ v^{\prime}=\cos\frac x2$', r'= | $u^{\prime}=1$, $\ v=2\sin\frac x2$',
      r'$$\left[2(1+x)\sin\frac x2\right]_0^\pi-\int_0^\pi2\sin\frac x2dx=2(1+\pi)-4$$']),
  ],
  ans=r'א. $2\pi-2$'),

dict(id='26A-m2', exam='26A', num='שאלה 2 (אמריקאית)', pts=7, topics=['deriv'], level=1, mc=True, also=['27S'],
  q=r'הישר $y=-2x+6$ משיק לגרף $f$ בנקודה $(1,4)$, ו-$g(x)=\frac1{f(x)}$. מהו $g^{\prime}(1)$? ' + opts(r'$\frac18$', r'$-\frac34$', r'$-\frac18$', r'$\frac38$', r'$-\frac14$'),
  steps=[(r'מהמשיק', [r'$f(1)=4$, $\ f^{\prime}(1)=-2$', r'$$g^{\prime}(1)=-\frac{f^{\prime}(1)}{f(1)^2}=\frac2{16}=\frac18$$'])],
  ans=r'א. $\frac18$'),

dict(id='26A-m3', exam='26A', num='שאלה 3 (אמריקאית)', pts=7, topics=['analysis'], level=2, mc=True, also=['27S'],
  q=r'נתון גרף $f^{\prime}$: מתאפסת ב-0, 2 ו-4 (שלילית לפני 0, חיובית ב-$(0,2)$, שלילית ב-$(2,4)$, חיובית אחרי 4), מקסימום מקומי ב-1 ומינימום מקומי ב-3. מי נכונה לגבי $f$? '
    + opts(r'קמורה ב-$(-\infty,1)$ וב-$(3,\infty)$, קעורה ב-$(1,3)$', r'קמורה ב-$(2,\infty)$, קעורה ב-$(-\infty,2)$', r'$x_0=2$ מינימום מקומי', r'$x_0=1$ מקסימום מקומי', r'בדיוק 3 נקודות פיתול'),
  steps=[(r'קוראים את $f^{\prime}$', [r'= קמירות | $f^{\prime}$ עולה ב-$(-\infty,1)$ ו-$(3,\infty)$, יורדת ב-$(1,3)$',
                                     r'= ב-2 | $f^{\prime}$ מ-+ ל-− ⇒ מקסימום (לא מינימום)', r'= פיתול | רק ב-1 וב-3'])],
  ans=r'א'),

dict(id='26A-m4', exam='26A', num='שאלה 4 (אמריקאית)', pts=7, topics=['limits'], level=2, mc=True,
  q=r'הגבול $\lim_{x\to\infty}\frac{\pi-2\arctan x}{\ln(1+\frac1x)}$ הוא: ' + opts(r'$2$', r'$1$', r'$\frac\pi2$', r'$\frac\pi4$', r'$\infty$'),
  steps=[(r'לופיטל ($\frac00$)', [r'$$\frac{-\frac2{1+x^2}}{\frac{-1/x^2}{1+1/x}}=\frac{2x^2(1+\frac1x)}{1+x^2}\to2$$'])],
  ans=r'א. $2$'),

dict(id='26A-m5', exam='26A', num='שאלה 5 (אמריקאית)', pts=7, topics=['cont', 'limits'], level=2, mc=True, also=['27S'],
  q=r'$f(x)=\frac{\sin(2x-6)}{x-3}$ ל-$x<3$, $\ f(3)=a$, $\ f(x)=\frac{\sqrt{x-2}-1}{x-3}$ ל-$x>3$. מי נכונה? '
    + opts(r'לכל $a$, $x_0=3$ קפיצה (סוג 1)', r'לכל $a$, $x_0=3$ עיקרית (סוג 2)', r'אם $a\neq\frac12$, $x_0=3$ סליקה', r'$y=\frac12$ אסימפטוטה אופקית ב-$\infty$', r'$y=2$ אסימפטוטה אופקית ב-$\infty$'),
  steps=[(r'גבולות ב-3', [r'= משמאל | $\frac{\sin(2(x-3))}{x-3}\to2$', r'= מימין | $\frac1{\sqrt{x-2}+1}\to\frac12$', r'שונים וסופיים ⇒ קפיצה לכל $a$. באינסוף: $\frac{\sqrt{x-2}-1}{x-3}\to0$.'])],
  ans=r'א'),

dict(id='26A-m6', exam='26A', num='שאלה 6 (אמריקאית)', pts=7, topics=['definite', 'analysis'], level=2, mc=True, also=['27S'],
  q=r'$f(x)=\int_0^{x^2-4x}(3+\cos(t^2))dt$. מי נכונה? ' + opts(r'$x=2$ מינימום מקומי', r'$x=0$ מינימום מקומי', r'$f^{\prime}(0)=4$', r'$f^{\prime}(0)=3$', r'$x=4$ מינימום מקומי'),
  steps=[(r'המשפט היסודי', [r'$f^{\prime}(x)=(3+\cos((x^2-4x)^2))(2x-4)$; הגורם הראשון חיובי', r'$f^{\prime}<0$ ל-$x<2$, $f^{\prime}>0$ ל-$x>2$ ⇒ מינימום ב-2; $f^{\prime}(0)=-16$'])],
  ans=r'א'),

# ============================================================== מועד ב תשפ"ו
dict(id='26B-1a', exam='26B', num='שאלה 1א', pts=15, topics=['mvt'], level=2,
  q=r'הוכיחו שלכל $0<a<2$ מתקיים $4a^3(2-a)<2^4-a^4<32(2-a)$.',
  steps=[
    (r'לגרנז׳ ל-$x^4$ ב-$[a,2]$', [r'קיים $c\in(a,2)$ עם $\frac{16-a^4}{2-a}=4c^3$']),
    (r'חסימה', [r'$a<c<2$ ⇒ $4a^3<4c^3<32$; כופלים ב-$2-a>0$.']),
  ],
  ans=r'הוכחה בעזרת לגרנז׳ ל-$x^4$ ב-$[a,2]$'),

dict(id='26B-1b', exam='26B', num='שאלה 1ב', pts=15, topics=['definite', 'analysis'], level=2,
  q=r'$f(x)=\int_1^{x^3}\frac{\ln t}{\sqrt t}dt$, $x>0$. מצאו תחומי קמירות וקעירות.',
  steps=[
    (r'המשפט היסודי + שרשרת', [r'$$f^{\prime}(x)=\frac{\ln x^3}{\sqrt{x^3}}\cdot3x^2=9\sqrt x\ln x$$']),
    (r'נגזרת שנייה', [r'$$f^{\prime\prime}(x)=\frac{9(\ln x+2)}{2\sqrt x}$$', r'שלילית ל-$x<e^{-2}$, חיובית ל-$x>e^{-2}$']),
  ],
  ans=r'קעורה ב-$(0,e^{-2})$, קמורה ב-$(e^{-2},\infty)$, פיתול ב-$x=e^{-2}$'),

dict(id='26B-2', exam='26B', num='שאלה 2', pts=30, topics=['analysis', 'deriv'], level=2,
  q=r'$f(x)=\frac{(x+1)^2}{2(|x|-1)}$, $x\neq\pm1$. א. מצאו את האסימפטוטות המשופעות (ב-$\pm\infty$). ב. מצאו תחומי עלייה וירידה. ג. בעזרת ההגדרה חשבו $f^{\prime}_-(0)$ ונמקו מדוע $f$ לא גזירה ב-0 (נתון $f^{\prime}_+(0)=-\frac32$).',
  steps=[
    (r'שני ענפים', [r'= $x\ge0$ | $f=\frac{(x+1)^2}{2(x-1)}$', r'= $x<0$ | $f=\frac{(x+1)^2}{-2(x+1)}=-\frac{x+1}2$']),
    (r'א. אסימפטוטות', [r'מחפשים $y=ax+b$. ב-$+\infty$:', r'= | $a=\lim_{x\to\infty}\frac{f(x)}x=\frac12$', r'= | $b=\lim_{x\to\infty}(f(x)-ax)=\frac32$', r'↓ $y=\frac12x+\frac32$', r'= $-\infty$ | $y=-\frac x2-\frac12$ (הענף הוא הישר עצמו)']),
    (r'ב. עלייה וירידה', [r'= $x<0$ | שיפוע $-\frac12$ - יורדת', r'= $x>0$ | $f^{\prime}=\frac{(x-3)(x+1)}{2(x-1)^2}$: יורדת עד 3, עולה אחרי',
                         r'יורדת ב-$(-\infty,-1)$, ב-$(-1,1)$ וב-$(1,3]$; עולה ב-$[3,\infty)$']),
    (r'ג.', [r'$$f^{\prime}_-(0)=\lim_{\Delta x\to0^-}\frac{-\frac12(\Delta x+1)+\frac12}{\Delta x}=-\frac12\neq-\frac32$$ ⇒ לא גזירה']),
  ],
  ans=r'$y=\frac x2+\frac32$ ב-$\infty$, $y=-\frac x2-\frac12$ ב-$-\infty$; עולה רק ב-$[3,\infty)$; $f^{\prime}_-(0)=-\frac12$'),

dict(id='26B-3', exam='26B', num='שאלה 3', pts=30, topics=['limits', 'indef', 'improper'], level=2,
  q=r'א. חשבו $\lim_{x\to\infty}\frac{\ln x}x$. ב. חשבו $\int\frac{\ln x}{x^2}dx$. ג. חשבו $\int_1^\infty\frac{\ln x}{x^2}dx$ או קבעו התבדרות. ד. חשבו $\int\frac{5x^2-x+8}{(x-2)(x^2+2x+5)}dx$.',
  steps=[
    (r'א.', [r'לופיטל: $\frac{1/x}1\to0$']),
    (r'ב. בחלקים', [r'= | $f=\ln x$, $\ g^{\prime}=\frac1{x^2}$', r'= | $f^{\prime}=\frac1x$, $\ g=-\frac1x$', r'$$-\frac{\ln x}x+\int\frac{dx}{x^2}=-\frac{\ln x}x-\frac1x+C$$']),
    (r'ג.', [r'$$\lim_{k\to\infty}\left[-\frac{\ln x+1}x\right]_1^k=0+1=1$$ (לפי א)']),
    (r'ד. שברים חלקיים', [r'$$\frac{5x^2-x+8}{(x-2)(x^2+2x+5)}=\frac A{x-2}+\frac{Bx+C}{x^2+2x+5}$$', r'= $x=2$ | $26=13A\Rightarrow A=2$', r'= מקדם $x^2$ | $5=A+B\Rightarrow B=3$', r'= $x=0$ | $8=5A-2C\Rightarrow C=1$', r'= הצבה | $t=x+1$, $\ x^2+2x+5=t^2+4$', r'$$\int\frac{3(t-1)+1}{t^2+4}dt=\frac32\ln(t^2+4)-\arctan\frac t2$$', r'$$2\ln|x-2|+\frac32\ln(x^2+2x+5)-\arctan\frac{x+1}2+C$$']),
  ],
  ans=r'0; $-\frac{\ln x+1}x+C$; 1; $2\ln|x-2|+\frac32\ln(x^2+2x+5)-\arctan\frac{x+1}2+C$'),

dict(id='26B-m1', exam='26B', num='שאלה 1 (אמריקאית)', pts=7, topics=['deriv'], level=2, mc=True,
  q=r'$f(x)=(4x+1)^{x^2+1}$, ו-$y=ax+b$ משיק לגרף ב-$(0,f(0))$. מהו $a+b$? ' + opts(r'5', r'4', r'1', r'17', r'2'),
  steps=[(r'גזירה לוגריתמית', [r'$f(0)=1=b$', r'$\frac{f^{\prime}}f=2x\ln(4x+1)+\frac{4(x^2+1)}{4x+1}$ ⇒ $f^{\prime}(0)=1\cdot4=4=a$'])],
  ans=r'א. 5'),

dict(id='26B-m2', exam='26B', num='שאלה 2 (אמריקאית)', pts=7, topics=['deriv'], level=1, mc=True,
  q=r'$f(1)=2$, $f^{\prime}(x)=\frac x{1+x^8}$, ו-$g(x)=[f(x^2)]^4$. מהו $g^{\prime}(1)$? ' + opts(r'32', r'16', r'2', r'64', r'1'),
  steps=[(r'שרשרת', [r'$$g^{\prime}(x)=4f(x^2)^3\cdot f^{\prime}(x^2)\cdot2x$$', r'$g^{\prime}(1)=4\cdot8\cdot\frac12\cdot2=32$'])],
  ans=r'א. 32'),

dict(id='26B-m3', exam='26B', num='שאלה 3 (אמריקאית)', pts=7, topics=['definite'], level=2, mc=True,
  q=r'ערך האינטגרל $\int_0^{\pi/2}\frac{\cos x\sin^2x}{4+\sin^2x}dx$ (הציבו $u=\sin x$): ' + opts(r'$1-2\arctan\frac12$', r'$1-\arctan\frac12$', r'$2-\arctan1$', r'$2-\arctan\frac12$', r'$1-\arctan1$'),
  steps=[(r'הצבה', [r'$$\int_0^1\frac{u^2}{4+u^2}du=\int_0^1\left(1-\frac4{4+u^2}\right)du=1-2\arctan\frac12$$'])],
  ans=r'א'),

dict(id='26B-m4', exam='26B', num='שאלה 4 (אמריקאית)', pts=7, topics=['analysis'], level=1, mc=True,
  q=r'$f(x)=|x|x^2-3x$. מצאו את נקודת המינימום הגלובלי של $f$ בקטע $[-1,2]$. ' + opts(r'$x_0=1$', r'$x_0=0$', r'$x_0=0.5$', r'$x_0=2$', r'$x_0=-1$'),
  steps=[(r'שני ענפים', [r'= $[0,2]$ | $x^3-3x$, נגזרת $3x^2-3$ ⇒ מינימום ב-1: $f(1)=-2$', r'= $[-1,0]$ | $-x^3-3x$ יורדת מ-4 ל-0', r'$f(2)=2$ ⇒ המינימום $-2$ ב-$x=1$'])],
  ans=r'א. $x_0=1$'),

dict(id='26B-m5', exam='26B', num='שאלה 5 (אמריקאית)', pts=7, topics=['cont', 'limits'], level=2, mc=True,
  q=r'$f(x)=e^{-2a}(1+ax)^{2/x}$ ל-$x>0$, $\ f(0)=a$, $\ f(x)=\frac{\sin ax}{4x}+ax\sin\frac1x$ ל-$x<0$. מי נכונה? '
    + opts(r'0 אי-רציפות סליקה אם ורק אם $a=4$', r'לכל $a$, 0 עיקרית (סוג 2)', r'לכל $a$, 0 קפיצה', r'0 עיקרית אם ורק אם $a\neq0$', r'$f$ רציפה ב-0 אם ורק אם $a=4$'),
  steps=[(r'גבולות', [r'= מימין | $(1+ax)^{2/x}\to e^{2a}$ ⇒ $f\to1$', r'= משמאל | $\frac a4+0$ (חסומה כפול אפס)',
                      r'שווים ⇔ $a=4$, ואז $f(0)=4\neq1$ ⇒ סליקה; רציפה - אף פעם'])],
  ans=r'א'),

dict(id='26B-m6', exam='26B', num='שאלה 6 (אמריקאית)', pts=7, topics=['definite'], level=1, mc=True,
  q=r'$g$ זוגית ו-$\int_{-8}^{10}x^3g(x)dx=A$. מה אפשר להסיק? ' + opts(r'$\int_8^{10}x^3g(x)dx=A$', r'$\int_8^{10}x^3g(x)dx=\frac A2$', r'$A=0$', r'$\int_{-8}^0x^3g=\int_0^8x^3g$', r'$\int_8^{10}x^3g(x)dx=2A$'),
  steps=[(r'אי-זוגיות ואדיטיביות', [r'$x^3g(x)$ אי-זוגית ⇒ $\int_{-8}^8=0$', r'$A=\int_{-8}^8+\int_8^{10}=\int_8^{10}$'])],
  ans=r'א'),

# ============================================================== בחינה לדוגמה תשפ"ז - השאלות החדשות (השאר זהות למועד א תשפ"ו)
dict(id='27S-3b', exam='27S', num='שאלה 3ב', pts=20, topics=['analysis', 'limits'], level=2,
  q=r'ריכוז חומר פעיל: $C(t)=6te^{-0.5t}$ (מ"ג לליטר, $t\ge0$ בשעות). (1) תחומי עלייה וירידה; מתי הריכוז מרבי ומה ערכו? (2) קמירות, קעירות ופיתול. (3) $\lim_{t\to\infty}C(t)$ והאסימפטוטה.',
  steps=[
    (r'(1)', [r'$C^{\prime}(t)=-3(t-2)e^{-t/2}$: עולה ב-$[0,2]$, יורדת אחרי; מקסימום $C(2)=\frac{12}e\approx4.41$']),
    (r'(2)', [r'$C^{\prime\prime}(t)=\frac32(t-4)e^{-t/2}$: קעורה ב-$[0,4)$, קמורה ב-$(4,\infty)$, פיתול ב-$t=4$']),
    (r'(3)', [r'$\frac{6t}{e^{t/2}}\to0$ (לופיטל) ⇒ אסימפטוטה $y=0$ - החומר מתפנה מהגוף']),
  ],
  ans=r'מקסימום $\frac{12}e$ ב-$t=2$; פיתול ב-$t=4$; $C\to0$'),

dict(id='27S-m4', exam='27S', num='שאלה 4 (אמריקאית)', pts=7, topics=['limits'], level=2, mc=True,
  q=r'סטודנט חישב $\lim_{x\to\infty}\frac{5x+\sin2x}{2x-\cos x}$ בלופיטל, קיבל $\frac{5+2\cos2x}{2+\sin x}$ (שאין לה גבול) וטען שגם לגבול המקורי אין גבול. מי נכונה? '
    + opts(r'הסטודנט צדק', r'טעה: הגבול המקורי $\frac52$', r'טעה בגזירה, והגבול 0', r'טעה: הגבול 7', r'טעה כי לופיטל לא תקף כש-$x\to\infty$'),
  steps=[
    (r'לופיטל בכיוון אחד בלבד', [r'אם לנגזרות יש גבול - גם למקור. אם אין - לא נובע כלום.']),
    (r'מחלקים ב-$x$', [r'$$\frac{5+\frac{\sin2x}x}{2-\frac{\cos x}x}\to\frac52$$']),
  ],
  ans=r'ב. $\frac52$'),

]


# ---------- סילבוס: באיזה שבוע נלמד כל נושא (לסינון "רק מה שכבר למדנו") ----------
SYLLABUS_PDF = 'syllabus.pdf'

# המבחנים המקוריים (files/exams): קוד -> (יש קובץ פתרון נפרד, הערה)
EXAM_FILES = {'21A': (True, ''), '22A': (True, ''), '22B': (False, 'כולל פתרון בכתב יד'), '23A': (False, 'כולל פתרון בכתב יד'),
              '23B': (True, ''), '24A': (False, 'כולל פתרון בכתב יד'), '24S': (True, ''), '25A': (True, ''), '25B': (True, ''),
              '25S': (True, ''), '26Q': (True, ''), '26A': (True, ''), '26B': (True, ''), '27Q': (True, ''), '27M': (True, ''), '27S': (True, '')}
EXAM_WORD = 'מבחנים ובחנים'
# קבצים נוספים מהדרייב שאינם מבחן נפרד: (שם הקובץ בלי .pdf, אחרי איזה מבחן, שם, הערה)
EXAM_EXTRA = []
STAGE_LABEL = 'שבוע'
SYLLABUS = [
    (1, 'פונקציות: תחום, טווח, זוגיות, הזזות, הרכבה'),
    (2, 'תכונות פונקציות; מושג הגבול, גבולות חד-צדדיים ובאינסוף'),
    (3, 'מצבי אי-ודאות, סנדוויץ׳, הגבול sin x/x; הגדרת רציפות'),
    (4, 'המספר e והגבולות שלו, ln; מיון אי-רציפות; ערך הביניים, ויירשטראס'),
    (5, 'הגדרת הנגזרת, ישר משיק, כלל השרשרת'),
    (6, 'נגזרת של פונקציה הפוכה; פרמה, רול'),
    (7, 'לגראנז׳, מבחני הנגזרת הראשונה והשנייה, לופיטל'),
    (8, 'קמירות וקעירות, אסימפטוטות, חקירת פונקציה'),
    (9, 'אינטגרל לא מסוים: מיידיים, הצבה, חלקים'),
    (10, 'אינטגרציה של פונקציות רציונליות וטריגונומטריות'),
    (11, 'אינטגרל מסוים, ערך ממוצע, המשפט היסודי'),
    (12, 'גבולות משתנים, אינטגרלים מוכללים ומבחני השוואה'),
    (13, 'יישומי האינטגרל, סיכום וחזרה'),
]
STAGE = 13         # עד כאן נלמד לפי הקבצים שהועלו (תרגיל בית 13: אינטגרל מוכלל - כל הסילבוס)
TOPIC_UNIT = {'func': 1, 'limits': 4, 'cont': 4, 'deriv': 6, 'mvt': 7, 'analysis': 8, 'indef': 10, 'definite': 12, 'improper': 12}
UNIT = {'21A-m2': 5,      # גבול דרך הגדרת הנגזרת
        '22A-m4': 7, '24A-m4': 7, '24A-1': 7}   # לופיטל
