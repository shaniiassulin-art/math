# -*- coding: utf-8 -*-
"""הנוסחה עצמה בתוך שלב הפתרון שמשתמש בה - בניסוח של דף הנוסחאות (files/formulas.pdf), ורק הנוסחה שצריך.
CAT: {קורס: {מזהה: (עמוד בדף, הסעיף בדף, הנוסח, מפתח ההסבר ב-fs_explain)}}
step_ids(site, x, i, שלב): אילו נוסחאות צריך בשלב i (מ-0) של השאלה x. לפי הזיהוי של fs_marks + SOL_FS (exam_like), ואחר כך OV למקרים שבהם צריך לבחור.
אותה פונקציה משמשת גם את האתר וגם את הקובץ היומי, ולכן הם תמיד זהים."""
import re

_DM = r'A\in M_{n}(IR)'
CAT = {'A': {
  't_sum': (1, '1. מטריצה משוחלפת', r'$(A+B)^{t}=A^{t}+B^{t}$', 'transp'), 't_lam': (1, '1. מטריצה משוחלפת', r'$(\lambda A)^{t}=\lambda A^{t}$', 'transp'), 't_prod': (1, '1. מטריצה משוחלפת', r'$(AB)^{t}=B^{t}A^{t}$', 'transp'),
  'tr_def': (1, '2. עקבה של מטריצה ריבועית', r'$Tr(A)=a_{1,1}+a_{2,2}+a_{3,3}+\dots+a_{n,n}$', 'trace'), 'tr_lam': (1, '2. עקבה של מטריצה ריבועית', r'$tr(\lambda A)=\lambda\,tr(A)$', 'trace'),
  'tr_sum': (1, '2. עקבה של מטריצה ריבועית', r'$tr(A+B)=tr(A)+tr(B)$', 'trace'), 'tr_t': (1, '2. עקבה של מטריצה ריבועית', r'$tr(A^{t})=tr(A)$', 'trace'), 'tr_ab': (1, '2. עקבה של מטריצה ריבועית', r'$tr(AB)=tr(BA)$', 'trace'),
  'inv_prod': (1, '3. מטריצה ריבועית הפיכה', r'$(AB)^{-1}=B^{-1}A^{-1}$', 'inv'), 'inv_lam': (1, '3. מטריצה ריבועית הפיכה', r'$(\lambda A)^{-1}=\frac{1}{\lambda}A^{-1}$', 'inv'), 'inv_t': (1, '3. מטריצה ריבועית הפיכה', r'$(A^{t})^{-1}=(A^{-1})^{t}$', 'inv'),
  'inv_row': (1, '3. מטריצה ריבועית הפיכה - משפט', rf'${_DM}$ הפיכה אם ורק אם $A$ שקולת שורה למטריצת היחידה $I_{{n}}$', 'inv_row'),
  'adj': (1, '3. חישוב של $A^{-1}$ על ידי המטריצה הצמודה', r'$A^{-1}=\frac{1}{\det(A)}Adj(A)$', 'adj'),
  'det_prod': (1, '4. דטרמיננטה של מטריצה ריבועית', r'$\det(AB)=\det(A)\det(B)=\det(BA)$', 'det'), 'det_lam': (1, '4. דטרמיננטה של מטריצה ריבועית', r'$\det(\lambda A)=\lambda^{n}\det(A)$', 'det'),
  'det_t': (1, '4. דטרמיננטה של מטריצה ריבועית', r'$\det(A^{t})=\det(A)$', 'det'), 'det_inv': (1, '4. דטרמיננטה של מטריצה ריבועית', r'$\det(A^{-1})=\frac{1}{\det(A)}$', 'det'),
  'det_thm': (1, '4. דטרמיננטה של מטריצה ריבועית - משפט', rf'${_DM}$: $A$ הפיכה אם ורק אם $\det(A)\neq 0$', 'det_inv'),
  'rank_def': (1, '5. דרגה של מטריצה', r'$rank(A)=\dim(Col(A))=\dim(Row(A))$', 'rank'), 'rank_reg': (1, '5. דרגה של מטריצה, טענה 2', r'$A$ רגולרית אם ורק אם $rank(A)=n$', 'rank'),
  'rank_row': (1, '5. דרגה של מטריצה, טענה 1', r'אם $A,B\in M_{n,p}(IR)$ שקולות שורות אז $rank(A)=rank(B)$', 'rank'), 'rank_prod': (1, '5. דרגה של מטריצה, טענה 3', r'$rank(AB)\le\min(rank(A),rank(B))$', 'rank'),
  'null': (1, '5. דרגה של מטריצה - משפט', r'$n=\dim(Null(A))+rank(A)$', 'null'), 'map_dim': (2, '12. העתקה לינארית, טענה 2', r'$\dim E=\dim(\ker T)+\dim(Im\,T)$', 'map_dim'),
  'conj_sum': (1, '7. מספר המרוכב הצמוד', r'$\overline{z_{1}+z_{2}}=\overline{z_{1}}+\overline{z_{2}}$', 'conj'), 'conj_prod': (1, '7. מספר המרוכב הצמוד', r'$\overline{z_{1}\cdot z_{2}}=\overline{z_{1}}\cdot\overline{z_{2}}$', 'conj'),
  'conj_quot': (1, '7. מספר המרוכב הצמוד', r'$$\overline{z_{1}\cdot z_{2}}=\overline{z_{1}}\cdot\overline{z_{2}}$$ (בדף כתוב הכלל למכפלה, והוא נכון גם למנה)', 'conj'),
  'conj_re': (1, '7. מספר המרוכב הצמוד, טענה 1', r'$z$ ממשי אם ורק אם $z-\overline{z}=0$', 'conj_re'), 'conj_im': (1, '7. מספר המרוכב הצמוד, טענה 2', r'$z$ מדומה טהור אם ורק אם $z+\overline{z}=0$', 'conj_re'),
  'mod_def': (1, '8. מודול של מספר מרוכב', r'$|z|=|a+ib|=\sqrt{a^{2}+b^{2}}$', 'mod'), 'mod_conj': (1, '8. מודול של מספר מרוכב', r'$z\overline{z}=|z|^{2}$', 'mod'),
  'mod_prod': (1, '8. מודול של מספר מרוכב', r'$|z_{1}\cdot z_{2}|=|z_{1}|\cdot|z_{2}|$', 'mod'), 'mod_quot': (1, '8. מודול של מספר מרוכב', r'$\left|\frac{z_{1}}{z_{2}}\right|=\frac{|z_{1}|}{|z_{2}|}$', 'mod'),
  'pol': (1, '9. הצגה קוטבית של מספר מרוכב', r'$z=a+ib=r(\cos(\theta)+i\sin(\theta))=re^{i\theta}$', 'polar'), 'pol_r': (1, '9. הצגה קוטבית: מודול של z', r'$r=\sqrt{a^{2}+b^{2}}=|z|$', 'polar'),
  'pol_t': (1, '9. הצגה קוטבית של מספר מרוכב', r'$\tan(\theta)=\frac{b}{a}$', 'polar'), 'arg_q': (1, '9. הצגה קוטבית, טענה 1', r'$\arg\left(\frac{z_{1}}{z_{2}}\right)=\arg(z_{1})-\arg(z_{2})$', 'arg'),
  'arg_p': (1, '9. הצגה קוטבית, טענה 1', r'$\arg(z_{1}\cdot z_{2})=\arg(z_{1})+\arg(z_{2})$', 'arg'),
  'moivre': (1, '9. טענה 2: נוסחת DE MOIVRE', r'$(\cos(\theta)+i\sin(\theta))^{n}=\cos(n\theta)+i\sin(n\theta)$', 'moivre'),
  'roots': (1, '9. טענה 3', r'למשוואה $Z^{n}=a+ib=\rho e^{i\alpha}$ יש $n$ פתרונות: $$z_{k}=\sqrt[n]{\rho}\;e^{i\left(\frac{\alpha}{n}+\frac{2k\pi}{n}\right)}$$ $0\le k\le n-1$', 'roots'),
  'sub1': (1, '10. תת מרחב וקטורי, טענה 1', r'$V$ הוא תת-מרחב וקטורי של $E$ אם ורק אם לכל $x,y\in V$ ו-$\lambda\in IR$: $$(\lambda\otimes x)\oplus y\in V$$', 'subsp'), 'sub2': (1, '10. תת מרחב וקטורי, טענה 2', r'אם $V$ הוא תת-מרחב וקטורי של $E$ אז $0_{E}\in V$', 'subsp'),
  'ev': (2, '11. לכסון, טענה 1', r'$\lambda$ הוא ערך עצמי של $A$ אם ורק אם $\det(\lambda I_{n}-A)=0$', 'diag'), 'pa': (2, '11. לכסון, הגדרה', r'$P_{A}(x)=\det(xI_{n}-A)$ נקרא הפולינום האופייני של $A$', 'diag'),
  'vl': (2, '11. לכסון, טענה 2', r'$v$ וקטור עצמי של $A$ מתאים ל-$\lambda$ אם ורק אם $$v\in V_{\lambda}=\{u\mid(\lambda I-A)u=0\}$$', 'diag'),
  'dg': (2, '11. לכסון, טענה 3', r'$A\in M_{n}(IR)$ ניתנת ללכסון אם ורק אם $$\sum_{\lambda\in Spec_{IR}(A)}\dim V_{\lambda}=n$$', 'diag'),
 }, 'C': {
  'sin': (1, 'I. גבולות מיוחדים', r'$\lim_{x\to 0}\frac{\sin x}{x}=1$', 'lim_sin'), 'ln': (1, 'I. גבולות מיוחדים', r'$\lim_{x\to 0}\frac{\ln(1+x)}{x}=1$', 'lim_ln'),
  'e0': (1, 'I. גבולות מיוחדים', r'$\lim_{x\to 0}(1+ax)^{\frac{1}{x}}=e^{a}$', 'lim_e'), 'ei': (1, 'I. גבולות מיוחדים', r'$\lim_{x\to\pm\infty}\left(1+\frac{a}{x}\right)^{x}=e^{a}$', 'lim_e'),
  'ivt': (1, '1. משפט ערך הביניים', r'אם $f$ רציפה ב-$[a,b]$ ו-$t$ מספר בין $f(a)$ ל-$f(b)$, אז קיימת נקודה $c\in(a,b)$ כך ש-$f(c)=t$.', 'ivt'),
  'weier': (1, '2. משפט ויירשטראס', r'אם $f$ רציפה ב-$[a,b]$, אז $f$ חסומה ב-$[a,b]$ ומקבלת בו ערכי קיצון (מקסימום ומינימום) גלובליים.', 'weier'),
  'dp': (1, '3. כללי גזירה', r"$(fg)'=f'g+fg'$", 'rules'), 'dq': (1, '3. כללי גזירה', r"$$\left(\frac{f}{g}\right)'=\frac{f'g-fg'}{g^{2}}$$ (כש-$g(x)\neq 0$)", 'rules'),
  'chain': (1, '4. כלל השרשרת', r"אם $g(x)=f(u(x))$ אז: $$g'(x_{0})=f'(u(x_{0}))\cdot u'(x_{0})$$", 'chain'),
  'inv': (1, '5. נגזרת של פונקציה הפוכה', r"אם $f'(x_{0})\neq 0$, אז $f^{-1}$ גזירה ב-$y_{0}=f(x_{0})$ ומתקיים: $$(f^{-1})'(y_{0})=\frac{1}{f'(x_{0})}=\frac{1}{f'(f^{-1}(y_{0}))}$$", 'inv'),
  'fermat': (1, '6. משפט פרמה', r"אם $x_{0}$ נקודת קיצון מקומי של $f$ ו-$f$ גזירה ב-$x_{0}$, אז $f'(x_{0})=0$.", 'fermat'),
  'lagr': (1, "7. משפט לגרנג'", r"$f$ רציפה ב-$[a,b]$ וגזירה ב-$(a,b)$. אז קיימת $c\in(a,b)$ כך ש: $$f'(c)=\frac{f(b)-f(a)}{b-a}$$", 'lagr'),
  'rolle': (1, "7. משפט לגרנג' - המקרה הפרטי: משפט רול", r"$f$ רציפה ב-$[a,b]$ וגזירה ב-$(a,b)$. אם $f(a)=f(b)$, קיימת $c\in(a,b)$ כך ש-$f'(c)=0$.", 'rolle'),
  'lhop': (1, '8. כלל לופיטל', r"אם $\lim f(x)=\lim g(x)=0$ (או $\lim|f|=\lim|g|=\infty$), $g'(x)\neq 0$ בסביבה נקובה של $x_{0}$, וקיים $\lim_{x\to x_{0}}\frac{f'(x)}{g'(x)}=L$, אז: $$\lim_{x\to x_{0}}\frac{f(x)}{g(x)}=L$$", 'lhop'),
  'mono': (1, '10. מונוטוניות', r"אם $f'(x)>0$ בכל נקודה פנימית של $I$, אז $f$ עולה ממש ב-$I$; אם $f'(x)<0$ בכל נקודה פנימית של $I$, אז $f$ יורדת ממש ב-$I$.", 'mono'),
  'conv': (1, '11. קמירות וקעירות', r"אם $f''(x)>0$ לכל $x\in I$, אז $f$ קמורה (מחייכת) ב-$I$; אם $f''(x)<0$ לכל $x\in I$, אז $f$ קעורה (עצובה) ב-$I$.", 'conv'),
  'infl': (1, '12. נקודת פיתול', r"אם $f''(x)$ משנה סימן במעבר דרך $x_{0}$, אז $x_{0}$ היא נקודת פיתול של $f$.", 'infl'),
  'asym': (1, '14. אסימפטוטה משופעת / אופקית', r'הישר $y=ax+b$ הוא אסימפטוטה של $f(x)$ ב-$+\infty$ אם ורק אם: $$\lim_{x\to+\infty}\frac{f(x)}{x}=a$$ $$\lim_{x\to+\infty}(f(x)-ax)=b$$ (ובאופן דומה עבור $x\to-\infty$)', 'asym'),
  'tang': (1, '15. משוואת הישר המשיק', r"משוואת המשיק לגרף $y=f(x)$ בנקודה $(x_{0},f(x_{0}))$ היא: $$y=f(x_{0})+f'(x_{0})(x-x_{0})$$", 'tang'),
  'parts': (2, '16. אינטגרציה בחלקים', r"$$\int f'(x)g(x)\,dx=f(x)g(x)-\int f(x)g'(x)\,dx$$", 'parts'), 'subst': (2, '16. אינטגרציה בהצבה', r"$$\int f(u(x))u'(x)\,dx=F(u(x))+C$$ (כש-$F'=f$)", 'subst'),
  'ftc': (2, '17. המשפט היסודי של החשבון האינטגרלי', r"$$F'(x)=\frac{d}{dx}\int_{a}^{x}f(t)\,dt=f(x)$$", 'ftc'), 'nl': (2, '18. נוסחת ניוטון-לייבניץ', r'$$\int_{a}^{b}f(t)\,dt=F(b)-F(a)$$', 'nl'),
  'leib': (2, '19. גזירת אינטגרל עם גבולות משתנים', r"$$\frac{d}{dx}\left(\int_{g(x)}^{h(x)}f(t)\,dt\right)=f(h(x))h'(x)-f(g(x))g'(x)$$", 'leib'),
  'arc': (2, '20. אורך קשת', r"$$L=\int_{a}^{b}\sqrt{1+(f'(x))^{2}}\,dx$$", 'arc'),
  'cmp1': (2, '21. מבחן ההשוואה הראשון', r'אם עבור $x$ מספיק גדול $0\le f(x)\le g(x)$, ו-$\int_{a}^{\infty}g(x)\,dx$ מתכנס, אז גם $\int_{a}^{\infty}f(x)\,dx$ מתכנס.', 'cmp1'),
  'cmp2': (2, '22. מבחן ההשוואה השני (הגבולי)', r'אם $\lim_{x\to\infty}\frac{f(x)}{g(x)}=L$ כך ש-$0<L<\infty$, אז: $\int_{a}^{\infty}f(x)\,dx$ מתכנס $\Leftrightarrow$ $\int_{a}^{\infty}g(x)\,dx$ מתכנס.', 'cmp2'),
  'pint': (2, '23. האינטגרל המוכלל של $\\frac{1}{x^{p}}$', r'$\int_{1}^{\infty}\frac{dx}{x^{p}}$ מתכנס $\Leftrightarrow$ $p>1$', 'pint'),
  'cos2': (2, 'VIII. נוסחאות טריגונומטריות', r'$\cos^{2}\alpha=\frac{1+\cos(2\alpha)}{2}$', 't_sq'), 'sin2': (2, 'VIII. נוסחאות טריגונומטריות', r'$\sin^{2}\alpha=\frac{1-\cos(2\alpha)}{2}$', 't_sq'),
  'dsin': (2, 'VIII. נוסחאות טריגונומטריות', r'$\sin(2\alpha)=2\sin\alpha\cos\alpha$', 't_dbl'), 'psin': (2, 'VIII. נוסחאות טריגונומטריות', r'$\sin(-\alpha)=-\sin\alpha$', 't_par'),
  'cc': (2, 'VIII. נוסחאות טריגונומטריות', r'$\cos\alpha\cos\beta=\frac{1}{2}[\cos(\alpha-\beta)+\cos(\alpha+\beta)]$', 't_prod'), 'sc': (2, 'VIII. נוסחאות טריגונומטריות', r'$\sin\alpha\cos\beta=\frac{1}{2}[\sin(\alpha+\beta)+\sin(\alpha-\beta)]$', 't_prod'),
  'tg': (2, 'VIII. נוסחאות טריגונומטריות', r'$\mathrm{tg}\,\alpha=\frac{\sin\alpha}{\cos\alpha}$', 't_tan'), 'cot': (2, 'VIII. נוסחאות טריגונומטריות', r'$\cot\alpha=\frac{\cos\alpha}{\sin\alpha}$', 't_tan'),
  'cmc': (2, 'VIII. נוסחאות טריגונומטריות', r'$\cos\alpha-\cos\beta=-2\sin\left(\frac{\alpha+\beta}{2}\right)\sin\left(\frac{\alpha-\beta}{2}\right)$', 't_sum'),
  'a90': (3, 'VIII. ערכים של זוויות מיוחדות', r'$\sin 0=0=\cos\left(\frac{\pi}{2}\right)$', 'angles'),
  'a0': (3, 'VIII. ערכים של זוויות מיוחדות', r'$\sin\left(\frac{\pi}{2}\right)=1=\cos 0$', 'angles'), 'a45': (3, 'VIII. ערכים של זוויות מיוחדות', r'$\mathrm{tg}\left(\frac{\pi}{4}\right)=1$', 'angles'), 'a45s': (3, 'VIII. ערכים של זוויות מיוחדות', r'$\sin\left(\frac{\pi}{4}\right)=\frac{\sqrt{2}}{2}=\cos\left(\frac{\pi}{4}\right)$', 'angles'),
  'd_pow': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(x^{n})'=nx^{n-1},\quad (x^{\alpha})'=\alpha x^{\alpha-1}$", 'dtab'), 'd_e': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(e^{x})'=e^{x}$", 'dtab'), 'd_ln': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\ln|x|)'=\frac{1}{x}$", 'dtab'), 'd_sin': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\sin x)'=\cos x$", 'dtab'),
  'd_cos': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\cos x)'=-\sin x$", 'dtab'), 'd_tan': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\mathrm{tg}\,x)'=\frac{1}{\cos^{2}x}$", 'dtab'), 'd_asin': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\arcsin x)'=\frac{1}{\sqrt{1-x^{2}}}$", 'dtab'),
  'i_cos': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$\int\cos x\,dx=\sin x+C$', 'itab'), 'i_tan': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$\int\frac{dx}{\cos^{2}x}=\mathrm{tg}\,x+C$', 'itab'),
  'd_atan': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\mathrm{arctg}\,x)'=\frac{1}{1+x^{2}}$", 'dtab'), 'd_a': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(a^{x})'=a^{x}\ln a$", 'dtab'), 'd_acos': (3, 'IX. נגזרות של פונקציות אלמנטריות', r"$(\arccos x)'=\frac{-1}{\sqrt{1-x^{2}}}$", 'dtab'),
  'i_pow': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$$\int x^{\alpha}\,dx=\frac{x^{\alpha+1}}{\alpha+1}+C$$ $(\alpha\neq -1)$', 'itab'), 'i_ln': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$\int\frac{dx}{x}=\ln|x|+C$', 'itab'), 'i_e': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$\int e^{x}\,dx=e^{x}+C$', 'itab'),
  'i_sin': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$\int\sin x\,dx=-\cos x+C$', 'itab'), 'i_atan': (3, 'IX. אינטגרלים של פונקציות אלמנטריות', r'$\int\frac{dx}{a^{2}+x^{2}}=\frac{1}{a}\mathrm{arctg}\frac{x}{a}+C$', 'iarctan'),
 }}

# תווית של fs_marks -> נוסחה. רשימה של (ביטוי על כל השלב, מזהים); הראשון שמתאים
RULE = {'A': [
  (r'^1\.', [('', 't_prod')]), (r'^3\. .*adj', [('', 'adj')]), (r'^3\.', [('שקולת|\\[A', 'inv_row'), ('', 'inv_prod')]),
  (r'^4\.', [('', 'det_thm')]), (r'^5\.', [('', 'null')]), (r'^7\.', [('מדומה טהור', 'conj_im'), ('ממשי', 'conj_re'), ('', 'conj_im')]),
  (r'^8\.', [('zz̄|בריבוע|בצמוד', 'mod_conj'), ('', 'mod_def')]), (r'^9\. n', [('', 'roots')]), (r'^9\. נוסחת', [('', 'moivre')]), (r'^9\.', [('', 'pol')]),
  (r'^10\.', [('', 'sub1')]), (r'^11\.', [('', 'pa')])],
 'C': [
  (r'^I\.', [('sin', 'sin'), ('', 'ei')]), (r'^1\.', [('', 'ivt')]), (r'^2\.', [('', 'weier')]), (r'^3\.', [('המנה', 'dq'), ('', 'dp')]), (r'^4\.', [('', 'chain')]), (r'^5\.', [('', 'inv')]), (r'^6\.', [('', 'fermat')]),
  (r'^7\.', [('רול', 'rolle'), ('', 'lagr')]), (r'^8\.', [('', 'lhop')]), (r'^10\.', [('', 'mono')]), (r'^11\.', [('', 'conv')]), (r'^12\.', [('', 'infl')]), (r'^14\.', [('', 'asym')]), (r'^15\.', [('', 'tang')]),
  (r'^16\. .*חלקים', [('', 'parts')]), (r'^16\.', [('', 'subst')]), (r'^17\.', [('', 'ftc')]), (r'^18\.', [('', 'nl')]), (r'^19\.', [('', 'leib')]), (r'^20\.', [('', 'arc')]), (r'^21\.', [('', 'cmp1')]), (r'^22\.', [('', 'cmp2 pint')]), (r'^23\.', [('', 'pint')]),
  (r'^VIII\. ערכים', [('', 'a90')]), (r'^IX\. .*נגזרות', [('', 'd_atan')])]}

# בחירה ידנית: {אתר: {'שאלה#שלב (מ-1)': 'מזהים'}}. S = אלגברה תרגול, T = אלגברה חומר, C = חדו״א. ריק = לא משתמשים בדף
OV = {'S': {
  'ex1-s1#3': 'mod_def', 'ex1-s3-q6#1': 'mod_conj', 'ex1-s3-q6#5': 'conj_quot', 'ex1-s7#2': 'mod_quot mod_prod', 'ex1-s7-q2#1': 'mod_prod', 'ex1-s7-q3#4': 'mod_quot mod_prod', 'ex1-s7-q4#4': 'mod_quot mod_prod', 'ex1-s7-q5#3': 'mod_def',
  'ex1-s8-q2#1': 'mod_prod mod_conj', 'ex1-s8-q3#1': 'conj_re', 'ex1-s8#1': 'conj_im', 'ex1-s8-q5#4': 'conj_quot', 'ex1-s8-q5#5': 'conj_re', 'ex1-s9-q3#2': 'mod_def', 'ex1-s9-q4#1': 'mod_conj', 'ex1-s10#1': 'mod_prod', 'ex1-s10-q2#1': 'mod_prod', 'ex1-s10-q3#1': 'mod_conj',
  'ex1-s12#2': 'pol_r', 'ex1-s12#3': 'pol_t', 'ex1-s12-q4#2': 'pol_r pol_t', 'ex1-s12-q5#2': 'pol_r', 'ex1-s12-q5#3': 'pol_t', 'ex1-s12-q6#1': 'pol_r', 'ex1-s12-q6#2': 'pol_t', 'ex1-s12-q7#2': 'pol_r', 'ex1-s12-q7#3': 'pol_t', 'ex1-s12-q8#2': 'pol_r', 'ex1-s12-q8#3': 'pol_t',
  'ex4-s1-q2#4': 't_prod', 'ex7-s4#2': 'det_thm inv_row', 'ex9-s4#1': '', 'ex2-s3#2': 'pol_r pol_t', 'ex2-s3#3': 'mod_quot arg_q', 'ex2-s5#2': 'pol_t pol', 'ex4-s6#2': 't_prod t_sum t_lam', 'ex6-s1-q2#3': 't_prod inv_t',
  'ex7-s2#2': 'det_t', 'ex7-s3#1': 'det_prod det_lam det_inv', 'ex7-s3-q2#2': 'det_prod det_lam', 'ex8-s1#1': 'sub1 sub2', 'ex8-s3#1': 'sub1', 'ex8-s3#2': 'sub2', 'ex10-s3#1': 'rank_def',
  'ex11-s1#2': 'det_thm rank_reg', 'ex11-s1-q4#1': 'det_thm rank_reg', 'ex11-s1-q4#2': 'rank_reg det_thm', 'ex11-s2-q2#3': 'rank_reg det_prod', 'ex11-s2-q2#6': 'det_t det_lam', 'ex11-s3-q3#2': 'vl', 'ex11-s4-q2#1': 'ev dg', 'ex11-s4-q3#1': 'ev dg', 'ex11-s5#2': 'dg', 'ex11-s5-q2#2': 'dg', 'ex11-s5-q3#2': 'dg',
  'ex11-s6#1': 'det_t pa', 'ex11-s6-q2#3': 'det_prod', 'rv-B6a#1': 'sub1 t_sum t_lam', 'rv-A6a#1': 'sub1 sub2', 'rv-Am2#2': 'det_prod det_lam', 'rv-Am4#1': 'det_lam', 'rv-Bm5#1': 'det_prod det_lam det_t', 'rv-S3b#3': 'det_t det_lam', 'rv-Am3#2': 'map_dim', 'rv-Sm1#1': 'mod_prod mod_def',
 }, 'T': {
  'ex4-s5#2': 'inv_row', 'ex5-s6-q2#1': 'det_thm', 'ex5-s6-q2#2': 'adj', 'ex9-s2#4': 'det_thm', 'ex11-s7#2': 'pa', 'ex11-s7#3': 'vl', 'ex11-s7#4': 'dg', 'ex11-s7#7': 'dg',
  'ex1-s10-q2#2': 'conj_sum conj_prod', 'ex1-s3-q3#1': 'conj_re', 'ex1-s3-q3#2': 'conj_re', 'ex1-s4#1': 'mod_def', 'ex1-s4-q2#3': 'mod_def', 'ex2-s7-q2#1': 'tr_sum', 'ex2-s7-q4#2': 'tr_t', 'ex2-s7-q5#2': 'tr_ab',
  'ex4-s2-q2#2': 'inv_prod', 'ex4-s2-q2#3': 'inv_lam', 'ex5-s4#1': 'det_lam det_t det_inv', 'ex6-s6#1': 'sub1 sub2', 'ex11-s1#1': 'pa ev',
 }, 'C': {
  'ex1-s3#1': 'cot', 'ex1-s3-q2#1': 'tg', 'ex1-s4-q3#2': 'psin', 'ex4-s1-q2#1': 'tg sin', 'ex4-s1-q4#1': 'tg', 'ex4-s1-q4#2': 'sin', 'ex4-s5-q4#2': 'sin2 sin', 'ex4-s7-q2#1': 'cot', 'ex5-s4#4': 'cmc', 'ex10-s2#2': 'cos2', 'ex11-s7#1': 'dsin', 'ex11-s7#2': 'sin2',
  'ex11-s8#1': 'cc sc', 'ex11-s8#2': 'cc', 'ex11-s8#3': 'sc', 'ex4-s10#3': 'e0', 'ex4-s10-q2#2': 'e0', 'ex4-s10-q3#2': 'e0', 'ex6-s7#2': 'dp chain', 'ex6-s3#1': 'dq chain', 'ex12-s7#2': 'leib', 'ex12-s7-q2#1': 'lhop ftc dp',
  'ex10-s1#2': 'i_sin', 'ex10-s1-q2#2': 'i_pow', 'ex10-s2#4': 'i_atan', 'ex10-s2-q2#2': 'i_e', 'ex10-s4-q2#3': 'i_sin', 'ex11-s1#4': 'i_ln', 'ex11-s2#3': 'i_ln i_pow', 'ex11-s3#3': 'i_ln i_atan', 'ex11-s4#3': 'i_ln i_atan', 'ex11-s5#3': 'i_ln i_atan', 'ex11-s9#1': 'i_ln',
  'ex4-s4#1': 'sin', 'ex6-s2#1': 'chain dq', 'ex9-s2#1': 'dq mono', 'rv-24S-4b#1': '', 'rv-22A-m2#1': 'chain dp', 'rv-27M-m1#1': 'chain d_atan', 'rv-27Q-m6#1': 'lhop d_atan',
  'rv-26Q-m7#2': '', 'rv-27M-m5#1': 'e0', 'rv-26B-m5#1': 'e0', 'rv-21A-m3#1': 'dp chain leib', 'rv-22A-m1#1': 'lhop leib', 'rv-23A-m2#1': 'leib', 'rv-25A-m4#1': 'lhop leib', 'rv-25B-m6#1': 'leib', 'rv-26A-m6#1': 'leib mono', 'rv-26B-1b#1': 'leib',
 }}
# השלבים שעברתי עליהם ידנית: היישום עצמו של הנוסחה, ולא רק השלב שמזכיר אותה
OV['S'].update(x.split(':') for x in '''ex1-s2-q2#3:mod_prod mod_def|ex1-s5-q4#4:mod_def|ex1-s7#3:mod_def|ex1-s7-q2#2:mod_def|ex1-s7-q4#5:mod_def|ex1-s8#2:conj_quot conj_sum|ex1-s8-q3#2:conj_quot|ex1-s8-q5#1:mod_conj|ex1-s8-q5#2:mod_conj|ex1-s8-q5#6:|ex1-s9-q4#2:mod_conj|ex1-s10#3:pol|ex1-s10-q2#3:pol|ex1-s10-q3#2:conj_quot
ex1-s12#5:pol|ex1-s12-q2#1:pol_r|ex1-s12-q3#1:pol_r|ex1-s12-q2#2:pol|ex1-s12-q3#2:pol|ex1-s12-q4#3:pol|ex1-s12-q5#4:pol|ex1-s12-q6#3:pol|ex1-s12-q7#4:pol|ex1-s12-q8#4:pol|ex1-s13#3:pol|ex1-s13-q2#1:pol_r pol_t|ex1-s13-q3#1:pol_r pol_t
ex2-s1#2:arg_p|ex2-s1-q3#1:pol|ex2-s1-q4#1:pol_r pol_t|ex2-s1-q5#1:pol_r pol_t|ex2-s2#3:pol_r pol_t|ex2-s2-q2#2:pol|ex2-s3-q2#1:pol|ex2-s3-q4#1:arg_q|ex2-s5-q2#1:pol_r pol_t|ex2-s5-q2#4:arg_p|ex2-s8#2:mod_conj|ex2-s8#3:conj_im conj_quot
ex8-s1#2:sub1|ex8-s1#4:sub2|ex8-s2#2:sub1|ex8-s2#3:sub1|ex8-s2#4:sub1|ex11-s1#3:det_thm rank_reg|ex11-s3#2:dg|ex11-s3#3:vl|ex11-s3#4:vl|ex11-s3-q2#1:ev|ex11-s3-q2#2:vl dg|ex11-s3-q2#4:vl|ex11-s3-q2#5:dg|ex11-s3-q3#3:vl dg|ex11-s3-q3#4:vl dg|ex11-s3-q4#3:dg
ex11-s4#2:dg|ex11-s4#3:vl dg|ex11-s4#4:vl dg|ex11-s4-q2#2:vl dg|ex11-s4-q3#2:vl dg|ex11-s4-q3#3:vl dg|ex11-s5#3:dg|ex11-s5#4:dg|rv-A3#2:mod_def|rv-A3#4:pol moivre|rv-A4#3:adj|rv-A5#2:vl|rv-A5#4:tr_ab|rv-Am1#1:mod_prod mod_quot|rv-B3a#1:pol|rv-B4#1:det_thm|rv-B5#2:vl dg'''.replace('\n', '|').split('|'))
OV['C'].update(x.split(':') for x in '''ex8-s2#1:|ex8-s2#2:lhop|ex8-s2#3:lhop|ex6-s2#1:|ex6-s2#2:chain dq|ex6-s2#3:chain|ex6-s4#1:d_a chain|ex6-s4#2:d_atan chain|ex6-s4#3:d_acos chain|ex7-s5#1:dp|ex8-s6#4:asym|ex8-s6#5:asym|ex9-s1#3:dp mono|ex10-s2#3:dsin|ex10-s4-q2#2:parts|ex10-s4-q2#3:parts i_sin
ex12-s7#3:sin|ex12-s1-q2#2:i_pow nl|ex12-s8#4:nl|ex12-s9#3:nl|ex12-s6#2:dp|ex12-s6#3:conv infl|ex13-s3#1:|ex13-s3#2:cmp1|ex13-s3#3:cmp1|ex13-s4#1:|ex13-s4#2:cmp2 pint|ex13-s4#3:cmp2 pint|ex13-s4#4:cmp2 pint|ex13-s5#1:lhop
rv-21A-m1#1:dp d_a|rv-21A-8#1:chain|rv-21A-8#2:mono|rv-21A-10#3:lhop|rv-21A-11#2:i_ln i_atan|rv-21A-11#3:nl|rv-22A-m1#2:ln|rv-22A-m5#1:asym lhop|rv-22A-7#2:mono|rv-22A-9#2:i_ln|rv-22A-10#1:sin2 cos2|rv-22B-m2#1:rolle|rv-22B-m5#1:leib|rv-22B-7#1:dq mono|rv-22B-7#2:dq conv infl
rv-23A-7a#2:dq|rv-23A-7b#1:asym|rv-23A-7b#2:asym lhop|rv-23A-9b#2:cmp1 pint|rv-23A-10#2:i_ln i_atan|rv-23B-m4#2:i_pow nl|rv-23B-7#3:asym lhop|rv-23B-8b#2:i_ln i_atan|rv-23B-9#1:dq|rv-23B-9#2:lhop|rv-23B-10#1:e0|rv-24A-1#1:sin lhop|rv-24A-2a#1:ivt|rv-24A-2a#2:mono|rv-24A-3a#1:dsin mono|rv-24S-2#1:mono
rv-25A-1b#3:i_ln i_atan|rv-25A-m2#1:chain|rv-25A-m6#1:asym lhop|rv-25A-x#1:lhop|rv-26Q-m5#3:tang|rv-26Q-m8#1:dp mono|rv-27Q-m3#1:dp mono|rv-27M-m4#2:mono|rv-27M-m6#2:asym|rv-27M-m6#3:asym|rv-25B-1#1:lhop|rv-25B-1#2:chain dp mono|rv-25B-1#3:tang|rv-25B-2b#2:subst|rv-25B-2b#3:i_ln i_atan|rv-25B-3#2:asym
rv-26A-2a#2:mono|rv-26A-2b#3:i_ln i_pow|rv-26A-3b#1:chain dp mono|rv-26A-m2#1:tang|rv-26A-m3#1:conv infl|ex8-s1-q3#1:|rv-26A-m5#1:sin|rv-26B-1b#2:conv|rv-26B-2#2:asym|rv-26B-2#3:mono|rv-27S-3b#1:mono'''.replace('\n', '|').split('|'))
assert all(j in CAT['C' if g == 'C' else 'A'] for g, o in OV.items() for v in o.values() for j in v.split())
# השאלות שהושלמו מהקבצים (samples/full_*.py): הנוסחאות כתובות ליד כל שאלה
def _full():
    import importlib, json, os, sys
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'samples'); sys.path.insert(0, d)
    base = json.load(open(os.path.join(d, 'base_n.json')))
    for g, k, f in (('C', 'C', 'full_c'), ('S', 'A', 'full_a')):
        for sid, qs in importlib.import_module(f).A.items():
            for n, q in enumerate(qs, base[k].get(sid, 0) + 1):
                x = sid if n == 1 else f'{sid}-q{n}'
                for i in range(1, len(q['steps']) + 1): OV[g][f'{x}#{i}'] = q.get('fs', {}).get(i, '')


_full()
assert all(j in CAT['C' if g == 'C' else 'A'] for g, o in OV.items() for v in o.values() for j in v.split())
BASE_FS = None
import fs_map  # noqa: E402
MAP = {'C': fs_map.parse(fs_map.C, CAT['C']), 'S': fs_map.parse(fs_map.A, CAT['A'])}      # שאלות החובה: קודם לכל דבר אחר
GRP = {'algebra-solutions': 'S', 'algebra-theory': 'T', 'calculus-1': 'C'}
_cache = {}


def _flat(e):
    import plan
    return re.sub(r'\s+', ' ', plan._lin(e)).strip()


def uses(site, x, i):
    """[(מזהה, תת-שלב, מה מציבים)] לשלב i (מ-0), או None אם השאלה לא ב-fs_map"""
    q = MAP.get(GRP[site], {}).get(x)
    return None if q is None else q.get(i + 1, [])


def step_ids(site, x, i, st):
    u = uses(site, x, i)
    if u is not None: return [j for j, _, _ in u]
    if st.select_one('.ls-d'):      # פתרון מפורק לתתי שלבים: הנוסחאות שהשלב משתמש בהן נקבעו לפני הפירוק (lessons/fs_base.json), כי הנוסח החדש מזכיר גם נוסחאות אחרות
        global BASE_FS
        if BASE_FS is None:
            import json, os
            BASE_FS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lessons', 'fs_base.json'), encoding='utf-8'))
        v = BASE_FS['S' if x.startswith('rv-') and GRP[site] == 'T' else GRP[site]].get(f'{x}#{i + 1}')
        if v is not None: return v.split()
    if st.select_one('.fs-use, .ls-alt'):
        import copy
        st = copy.copy(st); [u.decompose() for u in st.select('.fs-use, .ls-alt')]
    """st = אלמנט BeautifulSoup של השלב, בלי הסימונים של האתר"""
    import exam_like, fs_marks
    g = GRP[site]; k = 'C' if g == 'C' else 'A'
    if g == 'T' and x.startswith('rv-'): g = 'S'      # אותם מבחנים בשני אתרי האלגברה
    ov = OV[g].get(f'{x}#{i + 1}')
    if ov is not None: return ov.split()
    labs = []
    for e in st.select('.fl-f, .formula, .kv-v, .tline, .mline'):
        if e.find_parent(class_='tip-panel'): continue
        labs += [w for _, w in fs_marks.find(k, _flat(e)) if w not in labs]
    if g != 'T': labs += [w for _, w in exam_like.sol_fs(k, x, i) if w not in labs]
    if not labs: return []
    f, out = _flat(st), []
    for w in labs:
        r = next((v for rx, v in RULE[k] if re.search(rx, w)), None)
        if r is None: raise SystemExit(f'fs_use: אין כלל לתווית {w!r} ({site} {x} שלב {i + 1})')
        for j in next(v for rx, v in r if re.search(rx, f)).split():
            if j not in out: out.append(j)
    return out


def text_html(t):
    """הנוסח של הדף: $...$ בתוך משפט, $$...$$ בשורה משלה"""
    import fs_explain as F
    if re.fullmatch(r'\$[^$]+\$', t): t = f'${t}$'      # רק נוסחה - בשורה משלה ובגודל מלא
    return ''.join(f'<div class="fs-use-m">{F._m(x, True)}</div>' if n % 2 else F._inl(x.strip()) for n, x in enumerate(t.split('$$')) if x.strip())


def name_html(k, j):
    import fs_explain as F
    return F._inl(CAT[k][j][1].replace('\\\\', '\\'))


def item(k, j, note='', again=False):
    """למה הנוסחה, הנוסחה, ואיך מציבים. again = כבר הופיעה באותו פתרון, ולכן לא חוזרים על ההסבר"""
    import fs_explain as F
    from fs_why import W
    p, name, t, ex = CAT[k][j]; why, how = W[k][j]
    dot = lambda s: s if s[-1] in '.!?' else s + '.'
    lead = 'שוב אותה נוסחה:' if again else F._inl(why) + ':'
    tail = f'<b>כאן:</b> {F._inl(dot(note))} ' if note else '' if again else f'<b>איך מציבים?</b> {F._inl(dot(how))} '
    if again: return f'<div class="fs-use-i" data-fs-id="{j}"><div class="fs-use-w">{lead}</div><div class="fs-use-f">{text_html(t)}</div>' + (f'<div class="fs-use-w">{tail}</div>' if tail else '') + '</div>'
    return (f'<div class="fs-use-i" data-fs-id="{j}"><div class="fs-use-w">{lead}</div><div class="fs-use-f">{text_html(t)}</div><div class="fs-use-w">{tail}'
            f'<span class="fs-use-l"><a class="fs-use-a" href="files/formulas.pdf#page={p}" target="_blank" rel="noopener" aria-label="דף הנוסחאות, עמוד {p}, {re.sub("<[^>]+>|[$]", "", name)}">📄 דף נוסחאות, עמ׳ {p}</a>'
            + (f'<button type="button" class="fx-btn" data-fx="k:{ex}" aria-expanded="false" aria-label="הסבר הנוסחה">💡 הסבר</button>' if ex else '') + '</span></div></div>')


def block(site, x, i, ids, notes=(), seen=()):
    k = 'C' if GRP[site] == 'C' else 'A'
    return '<!--fu--><div class="fs-use">' + ''.join(item(k, j, dict(notes).get(j, ''), j in seen) for j in ids) + '</div><!--/fu-->'


_TAG = re.compile(r'<!--.*?-->|<(/?)([a-zA-Z][\w-]*)[^>]*?(/?)>', re.S)
_VOID = {'br', 'img', 'hr', 'input', 'wbr'}


def kids(h, a, z):
    """הילדים הישירים בקטע h[a:z]: [(התחלה, סוף, תגית פתיחה)]"""
    out, dep, st, tag = [], 0, 0, ''
    for m in _TAG.finditer(h, a, z):
        if not m[2]: continue
        if m[1]:
            dep -= 1
            if dep < 0: break
            if dep == 0: out.append((st, m.end(), tag))
        elif not m[3] and m[2] not in _VOID:
            if dep == 0: st, tag = m.start(), m[0]
            dep += 1
    return out


# המילים שמסגירות איפה בשלב משתמשים בנוסחה, כשהשורה עצמה לא מזוהה
KEYW = {'lhop': 'לופיטל', 'parts': 'בחלקים|תפקידים', 'ivt': 'ערך הביניים|הקצה', 'weier': 'ויירשטראס', 'rolle': 'רול', 'lagr': "לגרנז", 'mono': 'הסימן|עולה', 'conv': 'קעורה|קמורה|הסימן', 'infl': 'פיתול', 'dq': 'כלל המנה', 'dp': 'כלל המכפלה', 'chain': 'שרשרת',
        'tang': 'המשיק', 'nl': 'מציבים$|החלק הראשון', 'subst': 'מציבים|בוחרים', 'i_ln': 'לוגריתם|כל שבר|החלק הראשון|כל חלק', 'i_atan': 'arctan|השני|כל שבר|כל חלק', 'cmp1': 'משווים|חוסמים', 'cmp2': 'הגבול של המנה', 'pint': r'\bp=|מתכנס', 'sin': 'sin|הגבול המיוחד', 'det_thm': 'הפיכה', 'dg': 'ניתנת ללכסון',
        'roots': 'נוסחת השורשים', 'pol': 'קוטבית', 'moivre': 'בחזקת', 'adj': 'מציבים בנוסחה', 'tr_ab': 'העקבה', 'vl': 'λ=', 'sin2': 'פעם ראשונה', 'cos2': 'פעם שנייה', 'i_pow': 'קדומה|אינטגרל', 'dsin': 'sin2x', 'det_prod': 'מכפלה', 'det_t': 'משחלפים', 'det_lam': 'המינוס|מוציאים'}


def place(k, h, a, z, j):
    """איפה בקטע h[a:z] להכניס את הנוסחה j: לפני השורה שמציבה בה, ואם לפניה יש משפט שמסתיים בנקודתיים - לפניו"""
    import fs_marks
    K = [c for c in kids(h, a, z) if not re.search(r'class="(ls-alt|dia|fs-use|sol-g)', c[2])]
    calc = [n for n, c in enumerate(K) if re.search(r'class="[^"]*\b(formula|kv|flow|fl|sol-line|sol-bul)\b', c[2])]
    import fs_marks as _m
    if 'class="ls-sub"' in h[a:z] and j in KEYW:      # שלב שלם שמפורק לתתי שלבים: קודם מוצאים את התת-שלב שמשתמש בה
        sb = [n for n, c in enumerate(K) if 'class="ls-sub"' in c[2]] + [len(K)]
        for p, q in zip(sb, sb[1:]):
            if any(re.search(KEYW[j], _m._flat(h[c[0]:c[1]]).strip()) for c in K[p:q]):
                if p > sb[0]: return place(k, h, K[p][1], K[q][0] if q < len(K) else z, j)
                z = K[q][0] if q < len(K) else z; K = K[:q]; calc = [n for n in calc if n < q]; break
    def hit(n):
        for _, w in fs_marks.find(k, fs_marks._flat(h[K[n][0]:K[n][1]])):
            r = next((v for rx, v in RULE[k] if re.search(rx, w)), None) or []
            if any(j in ids.split() for _, ids in r): return True
        return False
    n = next((n for n in calc if hit(n)), None)
    if n is None: n = next((n for n in calc if '<math' in h[K[n][0]:K[n][1]]), calc[0] if calc else None)
    if n is None: return a
    while n > 0 and K[n - 1][2].startswith('<p') and re.search(r':\s*(</[^>]+>|<!--.*?-->|\s)*$', h[K[n - 1][0]:K[n - 1][1]]): n -= 1
    return K[n][0]


def F_inl(t):
    import fs_explain as F
    return F._inl(t)
