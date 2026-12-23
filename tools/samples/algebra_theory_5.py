# -*- coding: utf-8 -*-
# השאלות לדוגמה ליחידה יב באתר החומר התיאורטי: הדוגמאות והתרגילים מהמצגת 2.12 העתקה לינארית, עם פתרון מלא.
# בשקף של הגרעין (R^5 -> R^3) יש במצגת טעות סימן: (-2,-1,0,0,1) לא מקיים x1+2x2+x3=0. כאן התשובה הנכונה: (2,-1,0,0,1). נבדק ב-sympy.
import importlib.util as _iu, os as _o
_s = _iu.spec_from_file_location('u5', _o.path.join(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))), 'units', 'algebra_theory_u5.py'))
_u = _iu.module_from_spec(_s); _s.loader.exec_module(_u)
SL, _M = _u.SL, _u._M
_T5 = r'T\begin{pmatrix}x_1\\x_2\\x_3\\x_4\\x_5\end{pmatrix}=\begin{pmatrix}x_1+2x_2+x_3\\x_2+x_4+x_5\\x_1+x_2+x_3-x_4-x_5\end{pmatrix}'
_TM = r'T\begin{bmatrix}a&b\\c&d\end{bmatrix}=(a+b+d)+(a-c)X+(b+c+d)X^2'

SAMPLES = {
'ex12-s1': [
  dict(src=_M + 'דוגמאות 1-3 (%s)' % SL(11, 26),
    q=r'קבעו לכל אחת מההעתקות $\mathbb{R}^2\to\mathbb{R}^3$ אם היא לינארית: א. $T_1\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y+1\\y+3x\\2x-5y\end{pmatrix}$. ב. $T_2\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y-x\\y^2+3x\\2x-5y\end{pmatrix}$. ג. $T_3\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y\\y+3x\\2x-y\end{pmatrix}$.',
    steps=[
      (r'א - בודקים את האפס', [r'$$T_1\begin{pmatrix}0\\0\end{pmatrix}=\begin{pmatrix}1\\0\\0\end{pmatrix}\neq\begin{pmatrix}0\\0\\0\end{pmatrix}$$', r'לא לינארית.']),
      (r'ב - האפס בסדר, אבל $y^2$ חשוד', [r'לוקחים $u=\begin{pmatrix}1\\1\end{pmatrix}$ ומשווים $2T(u)$ ל-$T(2u)$:', r'$$2T_2(u)=2\begin{pmatrix}0\\4\\-3\end{pmatrix}=\begin{pmatrix}0\\8\\-6\end{pmatrix}$$', r'$$T_2(2u)=\begin{pmatrix}0\\10\\-6\end{pmatrix}$$', r'לא שווים, ולכן לא לינארית.']),
      (r'ג - הכול נראה לינארי, אז מוכיחים', [r'$u_1=\begin{pmatrix}x_1\\y_1\end{pmatrix}$, $\ u_2=\begin{pmatrix}x_2\\y_2\end{pmatrix}$, $\ \lambda\in\mathbb{R}$.', r'$$T_3(\lambda u_1+u_2)=\begin{pmatrix}\lambda y_1+y_2\\(\lambda y_1+y_2)+3(\lambda x_1+x_2)\\2(\lambda x_1+x_2)-(\lambda y_1+y_2)\end{pmatrix}$$']),
      (r'מפרידים את החלק עם $\lambda$', [r'$$=\lambda\begin{pmatrix}y_1\\y_1+3x_1\\2x_1-y_1\end{pmatrix}+\begin{pmatrix}y_2\\y_2+3x_2\\2x_2-y_2\end{pmatrix}=\lambda T_3(u_1)+T_3(u_2)$$', r'לינארית.']),
    ],
    ans=r'א. לא לינארית. ב. לא לינארית. ג. לינארית'),
  dict(src=_M + 'דוגמה 4 (%s)' % SL(35),
    q=r'$T:\mathbb{R}_3[X]\to\mathbb{R}_3[X]$, $\ T(P)=2P+P^{\prime}$. א. חשבו את $T(X^3+X)$. ב. הוכיחו ש-$T$ העתקה לינארית.',
    steps=[
      (r'א - מציבים', [r'$P=X^3+X$, ולכן $P^{\prime}=3X^2+1$:', r'$$T(P)=2X^3+3X^2+2X+1$$']),
      (r'ב - מתחילים מ-$T(\lambda P+Q)$', [r'$$T(\lambda P+Q)=2(\lambda P+Q)+(\lambda P+Q)^{\prime}$$', r'הנגזרת לינארית: $(\lambda P+Q)^{\prime}=\lambda P^{\prime}+Q^{\prime}$.']),
      (r'מסדרים', [r'$$=\lambda(2P+P^{\prime})+(2Q+Q^{\prime})=\lambda T(P)+T(Q)$$']),
    ],
    ans=r'א. $2X^3+3X^2+2X+1$. ב. $T(\lambda P+Q)=\lambda T(P)+T(Q)$, ולכן לינארית'),
],
'ex12-s2': [
  dict(src=_M + 'דוגמה 5 (%s)' % SL(39),
    q=r'$A=\begin{bmatrix}1&2&4&-1\\1&0&3&0\\1&1&0&1\end{bmatrix}$ ו-$T(\vec X)=A\vec X$. מאיזה מרחב לאיזה מרחב $T$ פועלת, ומה הנוסחה שלה?',
    steps=[
      (r'הגודל קובע את המרחבים', [r'$A$ מגודל $3\times4$: 4 עמודות - הכניסה $\mathbb{R}^4$. 3 שורות - היציאה $\mathbb{R}^3$.']),
      (r'כופלים בווקטור של נעלמים', [r'$$T\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}x_1+2x_2+4x_3-x_4\\x_1+3x_3\\x_1+x_2+x_4\end{pmatrix}$$']),
    ],
    ans=r'$T:\mathbb{R}^4\to\mathbb{R}^3$, $\ T\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}x_1+2x_2+4x_3-x_4\\x_1+3x_3\\x_1+x_2+x_4\end{pmatrix}$'),
  dict(src=_M + 'סיבוב וקטורי (%s)' % SL(73, 77),
    q=r'$T:\mathbb{R}^2\to\mathbb{R}^2$, $\ T\begin{pmatrix}x\\y\end{pmatrix}=\frac12\begin{bmatrix}\sqrt3&-1\\1&\sqrt3\end{bmatrix}\begin{pmatrix}x\\y\end{pmatrix}$. תארו גאומטרית מה $T$ עושה.',
    steps=[
      (r'מכניסים את החצי פנימה', [r'$$\begin{bmatrix}\frac{\sqrt3}2&-\frac12\\\frac12&\frac{\sqrt3}2\end{bmatrix}$$']),
      (r'משווים למטריצת סיבוב', [r'$$\begin{bmatrix}\cos\alpha&-\sin\alpha\\\sin\alpha&\cos\alpha\end{bmatrix}$$', r'$\cos\alpha=\frac{\sqrt3}2$ ו-$\sin\alpha=\frac12$, ולכן $\alpha=\frac\pi6$.']),
    ],
    ans=r'סיבוב בזווית $\frac\pi6$ (30 מעלות) נגד כיוון השעון'),
],
'ex12-s3': [
  dict(src=_M + 'מצאו KerT (%s); בשקף יש טעות סימן, וכאן התשובה המתוקנת' % SL(104, 110),
    q=r'$T:\mathbb{R}^5\to\mathbb{R}^3$, $\ ' + _T5 + r'$. מצאו בסיס ל-$\operatorname{Ker}T$.',
    steps=[
      (r'משווים כל רכיב לאפס', [r'$$\begin{cases}x_1+2x_2+x_3=0\\x_2+x_4+x_5=0\\x_1+x_2+x_3-x_4-x_5=0\end{cases}$$']),
      (r'מדרגים', [r'$L_3\to L_3-L_1$ נותן $-x_2-x_4-x_5=0$. זו המשוואה השנייה בסימן הפוך, ולכן היא מתאפסת.', r'נשארות 2 משוואות ל-5 נעלמים: $x_3,x_4,x_5$ חופשיים.']),
      (r'מבטאים בעזרת החופשיים', [r'= ממשוואה 2 | $x_2=-x_4-x_5$', r'= ממשוואה 1 | $x_1=-2x_2-x_3=-x_3+2x_4+2x_5$']),
      (r'מפרקים לפי החופשיים', [r'$$x_3\begin{pmatrix}-1\\0\\1\\0\\0\end{pmatrix}+x_4\begin{pmatrix}2\\-1\\0\\1\\0\end{pmatrix}+x_5\begin{pmatrix}2\\-1\\0\\0\\1\end{pmatrix}$$']),
      (r'בודקים וקטור אחד', [r'ב-$(2,-1,0,1,0)$: $\ 2-2+0=0$, $\ -1+1+0=0$, $\ 2-1+0-1-0=0$ ✓', r'במצגת כתוב $-2$ ברכיב הראשון של שני הווקטורים האחרונים. עם $-2$ המשוואה הראשונה נותנת $-4$, ולכן זו טעות סימן.']),
    ],
    ans=r'הבסיס הוא שלושת הווקטורים $(-1,0,1,0,0)$, $(2,-1,0,1,0)$ ו-$(2,-1,0,0,1)$. המימד: $\dim\operatorname{Ker}T=3$'),
  dict(src=_M + 'דוגמאות 1-2 (%s)' % SL(84, 88),
    q=r'מצאו את הגרעין: א. $T:\mathbb{R}^3\to\mathbb{R}^2$, $\ T(x,y,z)=(x-y,\ y-z)$. ב. $T:\mathbb{R}_3[X]\to\mathbb{R}_3[X]$, $\ T(P)=P^{\prime}$.',
    steps=[
      (r'א - משווים לאפס', [r'$x-y=0$ ו-$y-z=0$, כלומר $x=y=z$.', r'$$\operatorname{Ker}T=\operatorname{Span}\{(1,1,1)\}$$', r'זה ישר ב-$\mathbb{R}^3$.']),
      (r'ב - למי הנגזרת היא 0?', [r'$P^{\prime}=0$ רק כש-$P$ קבוע:', r'$$\operatorname{Ker}T=\operatorname{Span}\{1\}$$']),
    ],
    ans=r'א. $\operatorname{Span}\{(1,1,1)\}$. ב. $\operatorname{Span}\{1\}$ - הפולינומים הקבועים'),
],
'ex12-s4': [
  dict(src=_M + 'דוגמה 2: מצאו ImT (%s)' % SL(149, 153),
    q=r'$T:\mathbb{R}^5\to\mathbb{R}^3$, $\ ' + _T5 + r'$. מצאו בסיס ל-$\operatorname{Im}T$.',
    steps=[
      (r'מחשבים את $T$ על הבסיס הסטנדרטי', [r'מציבים 1 בנעלם אחד ו-0 בשאר:', r'= $T(e_1)$ | $(1,0,1)$', r'= $T(e_2)$ | $(2,1,1)$', r'= $T(e_3)$ | $(1,0,1)$', r'= $T(e_4)=T(e_5)$ | $(0,1,-1)$']),
      (r'מוציאים תלויים', [r'$T(e_3)=T(e_1)$ ו-$T(e_5)=T(e_4)$. וגם:', r'$$(2,1,1)=2(1,0,1)+(0,1,-1)$$']),
      (r'מה שנשאר בת"ל', [r'$(1,0,1)$ ו-$(0,1,-1)$ לא כפולה אחד של השני.', r'$$\operatorname{Im}T=\operatorname{Span}\{(1,0,1),(0,1,-1)\}$$']),
    ],
    ans=r'בסיס: $\{(1,0,1),\ (0,1,-1)\}$, $\ \dim\operatorname{Im}T=2$'),
  dict(src=_M + 'דוגמה 1 (%s)' % SL(145),
    q=r'$T:\mathbb{R}_3[X]\to\mathbb{R}_3[X]$, $\ T(P)=P^{\prime}$. מצאו את $\operatorname{Im}T$.',
    steps=[
      (r'מחשבים על הבסיס $\{1,X,X^2,X^3\}$', [r'$T(1)=0$, $\ T(X)=1$, $\ T(X^2)=2X$, $\ T(X^3)=3X^2$.']),
      (r'ה-Span', [r'האפס לא מוסיף כלום, ומספר לפני פולינום לא משנה את ה-Span:', r'$$\operatorname{Im}T=\operatorname{Span}\{1,2X,3X^2\}=\operatorname{Span}\{1,X,X^2\}$$']),
    ],
    ans=r'$\operatorname{Im}T=\mathbb{R}_2[X]$, מימד 3'),
],
'ex12-s5': [
  dict(src=_M + 'משפט המימדים, דוגמאות 1-2 (%s)' % SL(160, 166),
    q=r'בדקו שמשפט המימדים מתקיים: א. $T:\mathbb{R}_3[X]\to\mathbb{R}_3[X]$, $T(P)=P^{\prime}$. ב. $T:\mathbb{R}^5\to\mathbb{R}^3$ מהסעיפים הקודמים, עם גרעין ממימד 3 ותמונה ממימד 2.',
    steps=[
      (r'א', [r'$\dim\mathbb{R}_3[X]=4$. הגרעין $\operatorname{Span}\{1\}$ ממימד 1, והתמונה $\mathbb{R}_2[X]$ ממימד 3:', r'$$4=1+3$$']),
      (r'ב', [r'$$5=3+2$$', r'שימי לב שמשווים ל-5, המימד של הכניסה, ולא ל-3.']),
    ],
    ans=r'א. $4=1+3$ ✓. ב. $5=3+2$ ✓'),
  dict(src='שאלת תרגול בסגנון המבחן, לפי משפט המימדים במצגת',
    q=r'$T:M_2(\mathbb{R})\to\mathbb{R}_4[X]$ העתקה לינארית. א. האם ייתכן ש-$T$ על? ב. נתון ש-$T\begin{bmatrix}1&0\\0&1\end{bmatrix}=0$. מה המימד הגדול ביותר האפשרי של $\operatorname{Im}T$?',
    steps=[
      (r'מימדים', [r'$\dim M_2(\mathbb{R})=4$ ו-$\dim\mathbb{R}_4[X]=5$.']),
      (r'א', [r'$\dim\operatorname{Im}T\le\dim E=4<5$. התמונה לא יכולה להיות כל $\mathbb{R}_4[X]$.']),
      (r'ב', [r'בגרעין יש וקטור שונה מאפס, ולכן $\dim\operatorname{Ker}T\ge1$:', r'$$\dim\operatorname{Im}T=4-\dim\operatorname{Ker}T\le3$$']),
    ],
    ans=r'א. לא, $T$ בהכרח לא על. ב. לכל היותר 3'),
],
'ex12-s6': [
  dict(src=_M + 'תרגיל סיכום (%s)' % SL(193, 221),
    q=r'$T:\mathbb{R}_2[X]\to M_2(\mathbb{R})$, $\ T(P)=\begin{bmatrix}P(1)&P^{\prime}(0)\\2P^{\prime}(0)&P(1)\end{bmatrix}$. א. מצאו בסיס ל-$\operatorname{Ker}T$. האם $T$ חח"ע? ב. מצאו בסיס ל-$\operatorname{Im}T$. האם $T$ על?',
    steps=[
      (r'כותבים פולינום כללי', [r'$P=a+bX+cX^2$, ולכן $P(1)=a+b+c$ ו-$P^{\prime}(0)=b$.']),
      (r'א - הגרעין', [r'$T(P)=0$ כש-$b=0$ וגם $a+b+c=0$, כלומר $c=-a$:', r'$$P=a-aX^2=a(1-X^2)$$', r'$\operatorname{Ker}T=\operatorname{Span}\{1-X^2\}\neq\{0\}$, ולכן $T$ לא חח"ע.']),
      (r'ב - התמונה: מחשבים על $\{1,X,X^2\}$', [r'$$T(1)=T(X^2)=\begin{bmatrix}1&0\\0&1\end{bmatrix}$$', r'$$T(X)=\begin{bmatrix}1&1\\2&1\end{bmatrix}$$']),
      (r'האם על?', [r'שתי המטריצות בת"ל, ולכן $\dim\operatorname{Im}T=2$. אבל $\dim M_2(\mathbb{R})=4$, ולכן $T$ לא על.', r'בדיקה: $3=1+2$ ✓']),
    ],
    ans=r'א. $\{1-X^2\}$, לא חח"ע. ב. $\left\{\begin{bmatrix}1&0\\0&1\end{bmatrix},\begin{bmatrix}1&1\\2&1\end{bmatrix}\right\}$, לא על'),
],
'ex12-s7': [
  dict(src=_M + 'דוגמאות (%s)' % SL(235, 258),
    q=r'מצאו את המטריצה הסטנדרטית: א. $T:\mathbb{R}^2\to\mathbb{R}^3$, $\ T(x,y)=(x+y,\ 2x+3y,\ y)$. ב. $T:\mathbb{R}^2\to M_2(\mathbb{R})$, $\ T(x,y)=\begin{bmatrix}2x-y&3x\\x-y&y\end{bmatrix}$.',
    steps=[
      (r'א - $T$ של כל וקטור בסיס', [r'$T(1,0)=(1,2,0)$ ו-$T(0,1)=(1,3,1)$. אלה העמודות:', r'$$[T]=\begin{bmatrix}1&1\\2&3\\0&1\end{bmatrix}$$']),
      (r'ב - הגודל', [r'$\dim M_2(\mathbb{R})=4$, ולכן 4 שורות ו-2 עמודות.']),
      (r'ב - קואורדינטות של מטריצה', [r'קוראים את המטריצה שורה אחרי שורה:', r'= $T(1,0)=\begin{bmatrix}2&3\\1&0\end{bmatrix}$ | $(2,3,1,0)$', r'= $T(0,1)=\begin{bmatrix}-1&0\\-1&1\end{bmatrix}$ | $(-1,0,-1,1)$', r'$$[T]=\begin{bmatrix}2&-1\\3&0\\1&-1\\0&1\end{bmatrix}$$']),
    ],
    ans=r'א. $\begin{bmatrix}1&1\\2&3\\0&1\end{bmatrix}$. ב. $\begin{bmatrix}2&-1\\3&0\\1&-1\\0&1\end{bmatrix}$'),
  dict(src=_M + 'תרגיל, סעיף 1 (%s)' % SL(266, 267),
    q=r'$T:M_2(\mathbb{R})\to\mathbb{R}_2[X]$, $\ ' + _TM + r'$. מצאו את המטריצה הסטנדרטית.',
    steps=[
      (r'הגודל', [r'$\dim\mathbb{R}_2[X]=3$ שורות, $\dim M_2(\mathbb{R})=4$ עמודות.']),
      (r'קיצור דרך: כל מקדם הוא שורה', [r'הנעלמים לפי הסדר $a,b,c,d$:', r'= המקדם של 1 | $a+b+d$: $\ (1,1,0,1)$', r'= המקדם של $X$ | $a-c$: $\ (1,0,-1,0)$', r'= המקדם של $X^2$ | $b+c+d$: $\ (0,1,1,1)$']),
      (r'המטריצה', [r'$$[T]=\begin{bmatrix}1&1&0&1\\1&0&-1&0\\0&1&1&1\end{bmatrix}$$', r'בדיקה: העמודה הראשונה היא $T\begin{bmatrix}1&0\\0&0\end{bmatrix}=1+X$ ✓']),
    ],
    ans=r'$[T]=\begin{bmatrix}1&1&0&1\\1&0&-1&0\\0&1&1&1\end{bmatrix}$'),
],
'ex12-s8': [
  dict(src=_M + 'תרגיל, סעיפים 2-3 (%s)' % SL(273, 296),
    q=r'$T:M_2(\mathbb{R})\to\mathbb{R}_2[X]$ עם $[T]=\begin{bmatrix}1&1&0&1\\1&0&-1&0\\0&1&1&1\end{bmatrix}$. א. חשבו את $T\begin{bmatrix}1&2\\4&7\end{bmatrix}$. ב. מצאו בסיס ל-$\operatorname{Ker}T$. ג. מצאו בסיס ל-$\operatorname{Im}T$.',
    steps=[
      (r'א - כופלים בקואורדינטות', [r'$$\begin{bmatrix}1&1&0&1\\1&0&-1&0\\0&1&1&1\end{bmatrix}\begin{pmatrix}1\\2\\4\\7\end{pmatrix}=\begin{pmatrix}10\\-3\\13\end{pmatrix}$$', r'מתרגמים לפולינום: $10-3X+13X^2$.']),
      (r'ב - מדרגים לפי שורות', [r'$$[T]\to\begin{bmatrix}1&0&-1&0\\0&1&1&1\\0&0&0&0\end{bmatrix}$$', r'$a=c$ ו-$b=-c-d$, כש-$c,d$ חופשיים.']),
      (r'מתרגמים למטריצות', [r'= $c=1,\ d=0$ | $\begin{bmatrix}1&-1\\1&0\end{bmatrix}$', r'= $c=0,\ d=1$ | $\begin{bmatrix}0&-1\\0&1\end{bmatrix}$']),
      (r'ג - עמודות', [r'הדרגה 2, והמובילים בעמודות 1 ו-2. לוקחים את העמודות <b>המקוריות</b>: $(1,1,0)$ ו-$(1,0,1)$, כלומר $1+X$ ו-$1+X^2$.', r'בדיקה: $4=2+2$ ✓', r'במצגת הבסיס הוא $\{1+X,\ -X+X^2\}$. גם הוא נכון: $-X+X^2=(1+X^2)-(1+X)$.']),
    ],
    ans=r'א. $10-3X+13X^2$. ב. $\left\{\begin{bmatrix}1&-1\\1&0\end{bmatrix},\begin{bmatrix}0&-1\\0&1\end{bmatrix}\right\}$. ג. $\{1+X,\ 1+X^2\}$'),
],
'ex12-s9': [
  dict(src=_M + 'הרכבה, דוגמה (%s)' % SL(301, 310),
    q=r'$T:\mathbb{R}^4\to\mathbb{R}^3$, $\ T\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}x_1+2x_2+x_4\\x_2+x_4\\x_1+x_2+x_3\end{pmatrix}$, ו-$S:\mathbb{R}^3\to\mathbb{R}^2$, $\ S\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}=\begin{pmatrix}x_2+2x_3\\x_1+4x_2+x_3\end{pmatrix}$. מצאו את $S\circ T$.',
    steps=[
      (r'שתי המטריצות', [r'$$[T]=\begin{bmatrix}1&2&0&1\\0&1&0&1\\1&1&1&0\end{bmatrix}$$', r'$$[S]=\begin{bmatrix}0&1&2\\1&4&1\end{bmatrix}$$']),
      (r'כופלים $[S][T]$', [r'גודל: $(2\times3)(3\times4)=2\times4$.', r'$$[S\circ T]=\begin{bmatrix}2&3&2&1\\2&7&1&5\end{bmatrix}$$']),
      (r'הנוסחה', [r'$$\begin{pmatrix}2x_1+3x_2+2x_3+x_4\\2x_1+7x_2+x_3+5x_4\end{pmatrix}$$']),
    ],
    ans=r'$(S\circ T)(\vec X)=\begin{pmatrix}2x_1+3x_2+2x_3+x_4\\2x_1+7x_2+x_3+5x_4\end{pmatrix}$'),
],
}
