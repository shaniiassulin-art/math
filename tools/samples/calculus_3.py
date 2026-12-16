# -*- coding: utf-8 -*-
# השאלות לדוגמה ליחידות 11-13 באתר "הכנה למבחן - חדו"א 1" (תרגילי בית 11-13), עם פתרון מלא.
# כל התשובות נבדקו בחישוב סימבולי (sympy). אותו פורמט כמו ב-calculus_1.py (נטען משם).

SAMPLES = {
# ==================================================================== תרגיל 11
'ex11-s1': [dict(
    src='תרגיל 11, שאלה 1א',
    q=r'חשבו $\int\frac{x}{x^2+5x+6}dx$.',
    steps=[
        (r'פירוק המכנה', [r'$x^2+5x+6=(x+2)(x+3)$']),
        (r'שברים חלקיים', [r'$$\frac{x}{(x+2)(x+3)}=\frac A{x+2}+\frac B{x+3}$$',
                           r'↓ $x=A(x+3)+B(x+2)$', r'↓ $x=-2$: $\ A=-2$', r'↓ $x=-3$: $\ B=3$']),
        (r'אינטגרציה', [r'$$\int\left(\frac{-2}{x+2}+\frac3{x+3}\right)dx=-2\ln|x+2|+3\ln|x+3|+C$$']),
    ],
    ans=r'$3\ln|x+3|-2\ln|x+2|+C$')],
'ex11-s2': [dict(
    src='תרגול נוסף לתרגיל 11, שאלה 1ג',
    q=r'חשבו $\int\frac{x^2+1}{(x+1)^2(x-1)}dx$.',
    steps=[
        (r'פירוק עם גורם חוזר', [r'$$\frac{x^2+1}{(x+1)^2(x-1)}=\frac A{x-1}+\frac B{x+1}+\frac C{(x+1)^2}$$',
                                 r'↓ $x^2+1=A(x+1)^2+B(x-1)(x+1)+C(x-1)$']),
        (r'הצבות ומקדמים', [r'= $x=1$ | $2=4A$, $\ A=\frac12$', r'= $x=-1$ | $2=-2C$, $\ C=-1$',
                            r'= מקדם $x^2$ | $1=A+B$, $\ B=\frac12$']),
        (r'אינטגרציה', [r'$$\frac12\ln|x-1|+\frac12\ln|x+1|+\frac1{x+1}+C$$']),
    ],
    ans=r'$\frac12\ln|x^2-1|+\frac1{x+1}+C$')],
'ex11-s3': [dict(
    src='תרגיל 11, שאלה 1ו',
    q=r'חשבו $\int\frac{x-1}{x^2+2x+5}dx$.',
    steps=[
        (r'אין שורשים', [r'$\Delta=4-20<0$ ⇒ השלמה לריבוע: $x^2+2x+5=(x+1)^2+4$']),
        (r'פיצול המונה', [r'$$\frac{x-1}{x^2+2x+5}=\frac12\cdot\frac{2x+2}{x^2+2x+5}-\frac2{(x+1)^2+4}$$']),
        (r'אינטגרציה', [r'= חלק ראשון | $\frac12\ln(x^2+2x+5)$', r'= חלק שני | $-2\cdot\frac12\arctan\frac{x+1}2$']),
    ],
    ans=r'$\frac12\ln(x^2+2x+5)-\arctan\frac{x+1}2+C$')],
'ex11-s4': [dict(
    src='תרגיל 11, שאלה 1ד',
    q=r'חשבו $\int\frac{3x+2}{(x+1)(x^2+1)}dx$.',
    steps=[
        (r'פירוק', [r'$$\frac{3x+2}{(x+1)(x^2+1)}=\frac A{x+1}+\frac{Bx+C}{x^2+1}$$', r'↓ $3x+2=A(x^2+1)+(Bx+C)(x+1)$']),
        (r'קבועים', [r'= $x=-1$ | $-1=2A$, $\ A=-\frac12$', r'= מקדם $x^2$ | $0=A+B$, $\ B=\frac12$', r'= $x=0$ | $2=A+C$, $\ C=\frac52$']),
        (r'אינטגרציה', [r'$$-\frac12\ln|x+1|+\frac14\ln(x^2+1)+\frac52\arctan x+C$$']),
    ],
    ans=r'$-\frac12\ln|x+1|+\frac14\ln(x^2+1)+\frac52\arctan x+C$')],
'ex11-s5': [dict(
    src='תרגיל 11, שאלה 1ה',
    q=r'חשבו $\int\frac{x^3}{x^3-1}dx$.',
    steps=[
        (r'חילוק (מעלות שוות)', [r'$$\frac{x^3}{x^3-1}=1+\frac1{x^3-1},\qquad x^3-1=(x-1)(x^2+x+1)$$']),
        (r'פירוק', [r'$$\frac1{x^3-1}=\frac{1/3}{x-1}-\frac13\cdot\frac{x+2}{x^2+x+1}$$']),
        (r'הגורם הריבועי', [r'$$\frac{x+2}{x^2+x+1}=\frac12\cdot\frac{2x+1}{x^2+x+1}+\frac32\cdot\frac1{(x+\frac12)^2+\frac34}$$',
                            r'↓ $\int=\frac12\ln(x^2+x+1)+\sqrt3\arctan\frac{2x+1}{\sqrt3}$']),
        (r'הכול יחד', [r'$$x+\frac13\ln|x-1|-\frac16\ln(x^2+x+1)-\frac1{\sqrt3}\arctan\frac{2x+1}{\sqrt3}+C$$']),
    ],
    ans=r'$x+\frac13\ln|x-1|-\frac16\ln(x^2+x+1)-\frac{1}{\sqrt3}\arctan\frac{2x+1}{\sqrt3}+C$')],
'ex11-s6': [dict(
    src='תרגיל 11, שאלה 2ב',
    q=r'חשבו $\int\sin^3x\cos^4x\,dx$.',
    steps=[
        (r'מפרידים sin אחד', [r'$\sin^3x\cos^4x=(1-\cos^2x)\cos^4x\cdot\sin x$']),
        (r'הצבה', [r'$t=\cos x$, $\ dt=-\sin x\,dx$', r'$$-\int(1-t^2)t^4dt=-\frac{t^5}5+\frac{t^7}7+C$$']),
    ],
    ans=r'$\frac{\cos^7x}7-\frac{\cos^5x}5+C$'),
  dict(
    src='תרגיל 11, שאלה 2ד',
    q=r'חשבו $\int\frac{\cos^2x}{\sin x}dx$.',
    steps=[
        (r'מפרקים', [r'$$\frac{\cos^2x}{\sin x}=\frac{1-\sin^2x}{\sin x}=\frac1{\sin x}-\sin x$$']),
        (r'$\int\frac{dx}{\sin x}$', [r'$$\int\frac{\sin x}{1-\cos^2x}dx=-\int\frac{dt}{1-t^2}=\frac12\ln\left|\frac{1-\cos x}{1+\cos x}\right|$$ (הצבה $t=\cos x$)']),
        (r'הכול יחד', [r'$$\frac12\ln\left|\frac{1-\cos x}{1+\cos x}\right|+\cos x+C$$']),
    ],
    ans=r'$\frac12\ln\left|\frac{1-\cos x}{1+\cos x}\right|+\cos x+C$')],
'ex11-s7': [dict(
    src='תרגיל 11, שאלה 2א',
    q=r'חשבו $\int\sin^2x\cos^2x\,dx$.',
    steps=[
        (r'זווית כפולה', [r'$\sin x\cos x=\frac12\sin2x$ ⇒ $\sin^2x\cos^2x=\frac14\sin^22x$']),
        (r'הורדת מעלה', [r'$$\frac14\sin^22x=\frac14\cdot\frac{1-\cos4x}2=\frac18-\frac18\cos4x$$']),
        (r'אינטגרציה', [r'$$\frac x8-\frac{\sin4x}{32}+C$$']),
    ],
    ans=r'$\frac x8-\frac{\sin4x}{32}+C$')],
'ex11-s8': [dict(
    src='תרגיל 11, שאלה 2ג',
    q=r'חשבו $\int\sin x\cos(3x)\cos(5x)dx$.',
    steps=[
        (r'קודם שני גורמים', [r'$$\cos3x\cos5x=\frac12[\cos8x+\cos2x]$$']),
        (r'ואז עם $\sin x$', [r'↓ $\sin x\cos8x=\frac12[\sin9x-\sin7x]$', r'↓ $\sin x\cos2x=\frac12[\sin3x-\sin x]$',
                              r'$$\sin x\cos3x\cos5x=\frac14[\sin9x-\sin7x+\sin3x-\sin x]$$']),
        (r'אינטגרציה', [r'$$\frac14\left[-\frac{\cos9x}9+\frac{\cos7x}7-\frac{\cos3x}3+\cos x\right]+C$$']),
    ],
    ans=r'$\frac{\cos x}4-\frac{\cos3x}{12}+\frac{\cos7x}{28}-\frac{\cos9x}{36}+C$')],
'ex11-s9': [dict(
    src='תרגיל 11, שאלה 3',
    q=r'תאוצת רכב: $a(t)=\frac{80}{(t+2)(t+4)}$ (מ׳/שנ׳²), ו-$v(0)=0$. א. מצאו את $v(t)$. ב. מה המהירות אחרי 4 שניות? ג. חשבו $\lim_{t\to\infty}v(t)$ ופרשו.',
    steps=[
        (r'א. אינטגרל של התאוצה', [r'$$\frac{80}{(t+2)(t+4)}=\frac{40}{t+2}-\frac{40}{t+4}$$', r'↓ $v(t)=40\ln\frac{t+2}{t+4}+C$',
                                   r'↓ $v(0)=0$: $\ 40\ln\frac12+C=0$, $\ C=40\ln2$', r'↓ $v(t)=40\ln\frac{2(t+2)}{t+4}$']),
        (r'ב. אחרי 4 שניות', [r'$v(4)=40\ln\frac{12}8=40\ln\frac32\approx16.2$ מ׳/שנ׳']),
        (r'ג. באינסוף', [r'$\frac{2(t+2)}{t+4}\to2$ ⇒ $v\to40\ln2\approx27.7$ מ׳/שנ׳ - מהירות מקסימלית שהרכב מתקרב אליה (התאוצה דועכת).']),
    ],
    ans=r'$v(t)=40\ln\frac{2(t+2)}{t+4}$, $\ v(4)=40\ln1.5\approx16.2$, $\ v\to40\ln2\approx27.7$')],
'ex11-s10': [dict(
    src='תרגיל 11, שאלה 4',
    q=r'סטודנט כתב: $\frac{x^2}{x^2-1}=\frac A{x-1}+\frac B{x+1}$, קיבל $A=\frac12$, $B=-\frac12$ ו-$\int\frac{x^2}{x^2-1}dx=\frac12\ln|x-1|-\frac12\ln|x+1|+C$. מצאו את הטעות ותקנו.',
    steps=[
        (r'גזירה של התשובה', [r'$$\frac12\cdot\frac1{x-1}-\frac12\cdot\frac1{x+1}=\frac1{x^2-1}\ne\frac{x^2}{x^2-1}$$']),
        (r'הטעות', [r'מעלת המונה (2) שווה למעלת המכנה - צריך לחלק קודם. בפירוק $x^2=A(x+1)+B(x-1)$ אגף ימין ממעלה 1, ולכן אין $A,B$ שמקיימים אותו (מקדם $x^2$: $1=0$).']),
        (r'תיקון', [r'$$\frac{x^2}{x^2-1}=1+\frac1{x^2-1}$$', r'$$\int=x+\frac12\ln\left|\frac{x-1}{x+1}\right|+C$$']),
    ],
    ans=r'$x+\frac12\ln\left|\frac{x-1}{x+1}\right|+C$ (חסר חילוק פולינומים)')],
# ==================================================================== תרגיל 12
'ex12-s1': [dict(
    src='תרגיל 12, שאלה 1ג',
    q=r'חשבו $\int_0^4x^3\sqrt{16-x^2}\,dx$ (הציבו $t=16-x^2$).',
    steps=[
        (r'הצבה', [r'$t=16-x^2$, $\ dt=-2x\,dx$, $\ x^2=16-t$', r'= גבולות | $x=0\to t=16$, $\ x=4\to t=0$']),
        (r'באינטגרל', [r'$$\int_0^4x^2\sqrt{16-x^2}\cdot x\,dx=\frac12\int_0^{16}(16-t)\sqrt t\,dt$$']),
        (r'חישוב', [r'$$\frac12\left[\frac{32}3t^{3/2}-\frac25t^{5/2}\right]_0^{16}=\frac12\left(\frac{2048}3-\frac{2048}5\right)=\frac{2048}{15}$$']),
    ],
    ans=r'$\frac{2048}{15}$'),
  dict(
    src='תרגיל 12, שאלה 1ד',
    q=r'חשבו $\int_0^1\frac{\sqrt{\arctan x}}{1+x^2}dx$.',
    steps=[
        (r'הצבה', [r'$t=\arctan x$, $\ dt=\frac{dx}{1+x^2}$; $\ x=0\to0$, $\ x=1\to\frac\pi4$']),
        (r'חישוב', [r'$$\int_0^{\pi/4}\sqrt t\,dt=\frac23\left(\frac\pi4\right)^{3/2}=\frac{\pi^{3/2}}{12}$$']),
    ],
    ans=r'$\frac{\pi\sqrt\pi}{12}$')],
'ex12-s2': [dict(
    src='תרגיל 12, שאלה 1ה',
    q=r'חשבו $\int_0^{\pi/4}\frac{x}{\cos^2x}dx$.',
    steps=[
        (r'בחלקים', [r'$u=x$, $\ v^{\prime}=\frac1{\cos^2x}$ ⇒ $u^{\prime}=1$, $\ v=\tan x$']),
        (r'הצבת גבולות', [r'$$[x\tan x]_0^{\pi/4}-\int_0^{\pi/4}\tan x\,dx=\frac\pi4+[\ln\cos x]_0^{\pi/4}$$']),
        (r'פישוט', [r'$\ln\cos\frac\pi4=\ln\frac{\sqrt2}2=-\frac12\ln2$']),
    ],
    ans=r'$\frac\pi4-\frac12\ln2$')],
'ex12-s3': [dict(
    src='תרגיל 12, שאלה 1ו',
    q=r'חשבו $\int_0^4\sqrt{x^2-6x+9}\,dx$.',
    steps=[
        (r'ערך מוחלט', [r'$\sqrt{x^2-6x+9}=\sqrt{(x-3)^2}=|x-3|$']),
        (r'פיצול ב-3', [r'$$\int_0^3(3-x)dx+\int_3^4(x-3)dx=\frac92+\frac12$$']),
    ],
    ans=r'$5$')],
'ex12-s4': [dict(
    src='תרגיל 12, שאלה 3 ושאלה 4',
    q=r'א. חשבו $\int_{-1}^1\frac{x^5}{3+\cos x}dx$. ב. $f$ רציפה וזוגית; חשבו $\int_{-4}^4(\sin x\cdot f(x)+|x|)dx$.',
    steps=[
        (r'א. אי-זוגית', [r'$\frac{(-x)^5}{3+\cos(-x)}=-\frac{x^5}{3+\cos x}$ - אי-זוגית בקטע סימטרי ⇒ 0.']),
        (r'ב. כל איבר בנפרד', [r'= $\sin x\cdot f(x)$ | אי-זוגית × זוגית = אי-זוגית ⇒ 0',
                                r'= $|x|$ | זוגית ⇒ $2\int_0^4x\,dx=16$']),
    ],
    ans=r'א. $0$; ב. $16$')],
'ex12-s5': [dict(
    src='תרגיל 12, שאלה 2',
    q=r'חשבו את הערך הממוצע של $f(x)=(x-1)^2$ בקטע $[0,3]$, ומצאו את הנקודות $c$ שבהן $f(c)=f_{ave}$.',
    steps=[
        (r'הערך הממוצע', [r'$$f_{ave}=\frac13\int_0^3(x-1)^2dx=\frac13\left[\frac{(x-1)^3}3\right]_0^3=\frac13\cdot\frac{8+1}3=1$$']),
        (r'הנקודות', [r'↓ $(c-1)^2=1$', r'↓ $c=0$ או $c=2$ - שתיהן בקטע (יותר מנקודה אחת - המשפט מבטיח לפחות אחת).']),
    ],
    ans=r'$f_{ave}=1$, $\ c=0$ ו-$c=2$')],
'ex12-s6': [dict(
    src='תרגיל 12, שאלה 6',
    q=r'מצאו תחומי עלייה וירידה ותחומי קמירות וקעירות של $f(x)=\int_0^xt^2e^{-t}dt$ בתחום $x>0$.',
    steps=[
        (r'נגזרת ראשונה', [r'המשפט היסודי: $f^{\prime}(x)=x^2e^{-x}>0$ לכל $x>0$ ⇒ עולה בכל התחום.']),
        (r'נגזרת שנייה', [r'$$f^{\prime\prime}(x)=2xe^{-x}-x^2e^{-x}=x(2-x)e^{-x}$$']),
        (r'סימן', [r'= $0<x<2$ | $f^{\prime\prime}>0$ ⇒ קמורה', r'= $x>2$ | $f^{\prime\prime}<0$ ⇒ קעורה; פיתול ב-$x=2$']),
    ],
    ans=r'עולה בכל $x>0$; קמורה ב-$(0,2)$, קעורה ב-$(2,\infty)$')],
'ex12-s7': [dict(
    src='תרגיל 12, שאלה 5ב',
    q=r'חשבו $\lim_{x\to0}\frac{\int_0^{x^2}\sin t\,dt}{x^4}$.',
    steps=[
        (r'מצב $\frac00$', [r'המונה: אינטגרל מ-0 עד 0 ⇒ 0; המכנה 0.']),
        (r'לופיטל + המשפט היסודי', [r'$$\lim_{x\to0}\frac{\sin(x^2)\cdot2x}{4x^3}=\lim_{x\to0}\frac{\sin(x^2)}{2x^2}=\frac12$$']),
    ],
    ans=r'$\frac12$'),
  dict(
    src='תרגיל 12, שאלה 5א',
    q=r'חשבו $\lim_{x\to0}\frac{\int_0^x\tan t\,dt}{x\sin x}$.',
    steps=[
        (r'לופיטל', [r'$$\lim\frac{\tan x}{\sin x+x\cos x}$$ - עדיין $\frac00$']),
        (r'שוב', [r'$$\lim\frac{1/\cos^2x}{2\cos x-x\sin x}=\frac12$$']),
    ],
    ans=r'$\frac12$')],
'ex12-s8': [dict(
    src='תרגיל 12, שאלה 7',
    q=r'חשבו את שטח התחום החסום על ידי: א. $y=\cos x$, $y=\sin x$, $x=0$, $x=\frac\pi4$. ב. $y=\sqrt x$, $y=2\sqrt{5-x}$ וציר $x$.',
    steps=[
        (r'א. מי למעלה', [r'בקטע $[0,\frac\pi4]$: $\cos x\ge\sin x$.', r'$$\int_0^{\pi/4}(\cos x-\sin x)dx=[\sin x+\cos x]_0^{\pi/4}=\sqrt2-1$$']),
        (r'ב. חיתוך', [r'$\sqrt x=2\sqrt{5-x}$ ⇒ $x=20-4x$ ⇒ $x=4$; $\ 2\sqrt{5-x}$ פוגשת את ציר $x$ ב-5.']),
        (r'ב. שטח', [r'$$\int_0^4\sqrt x\,dx+\int_4^52\sqrt{5-x}\,dx=\frac{16}3+\frac43=\frac{20}3$$']),
    ],
    ans=r'א. $\sqrt2-1$; ב. $\frac{20}3$')],
'ex12-s9': [dict(
    src='תרגיל 12, שאלה 8',
    q=r'גשר: ישר עליון $y=5$, קשת $y=4-\frac14x^2$ ($-4\le x\le4$), פני המים $y=0$. א. מה רוחב הפתח? ב. מה שטח הפתח? ג. מה שטח גוף הגשר? ד. מה נפח הבטון לגשר ברוחב 10 מ׳?',
    steps=[
        (r'א.', [r'$4-\frac14x^2=0$ ⇒ $x=\pm4$ ⇒ רוחב 8 מ׳.']),
        (r'ב.', [r'$$\int_{-4}^4\left(4-\frac{x^2}4\right)dx=2\left[4x-\frac{x^3}{12}\right]_0^4=\frac{64}3$$']),
        (r'ג.', [r'$$\int_{-4}^4\left(5-\left(4-\frac{x^2}4\right)\right)dx=40-\frac{64}3=\frac{56}3$$ - בדיקה: שני השטחים יחד = $5\cdot8=40$.']),
        (r'ד.', [r'$\frac{56}3\cdot10=\frac{560}3\approx186.7$ מ״ק.']),
    ],
    ans=r'8 מ׳; $\frac{64}3$ מ״ר; $\frac{56}3$ מ״ר; $\frac{560}3\approx186.7$ מ״ק')],
'ex12-s10': [dict(
    src='תרגיל 12, שאלה 9',
    q=r'סטודנט חישב $\int_{-1}^1\frac{dx}{x^2}=\left[-\frac1x\right]_{-1}^1=-2$. א. מדוע זה לא ייתכן? ב. איזה תנאי הופר? ג. באיזה מהקטעים $[-2,-1]$ או $[-1,2]$ מותר להשתמש בנוסחה? חשבו.',
    steps=[
        (r'א.', [r'$\frac1{x^2}>0$, ולכן האינטגרל חייב להיות חיובי.']),
        (r'ב.', [r'ניוטון-לייבניץ דורש $f$ רציפה בכל $[a,b]$; $\frac1{x^2}$ לא מוגדרת ב-$x=0\in[-1,1]$.']),
        (r'ג.', [r'$[-1,2]$ מכיל את 0 - אסור. ב-$[-2,-1]$ מותר:', r'$$\int_{-2}^{-1}\frac{dx}{x^2}=\left[-\frac1x\right]_{-2}^{-1}=1-\frac12=\frac12$$']),
    ],
    ans=r'הופר תנאי הרציפות (0 בקטע); $\int_{-2}^{-1}\frac{dx}{x^2}=\frac12$')],
'ex12-s11': [dict(
    src='תרגיל 12, שאלה 10',
    q=r'חשבו את אורך הכבל $y(x)=\frac{x^4}{16}+\frac1{2x^2}$ בין $x=2$ ל-$x=3$.',
    steps=[
        (r'נגזרת', [r'$y^{\prime}=\frac{x^3}4-\frac1{x^3}$']),
        (r'ריבוע שלם', [r'$$1+(y^{\prime})^2=1+\frac{x^6}{16}-\frac12+\frac1{x^6}=\left(\frac{x^3}4+\frac1{x^3}\right)^2$$']),
        (r'אורך', [r'$$\int_2^3\left(\frac{x^3}4+\frac1{x^3}\right)dx=\left[\frac{x^4}{16}-\frac1{2x^2}\right]_2^3=\frac{595}{144}$$']),
    ],
    ans=r'$\frac{595}{144}\approx4.13$')],
# ==================================================================== תרגיל 13
'ex13-s1': [dict(
    src='תרגיל 13, שאלה 1ו',
    q=r'חשבו $\int_1^\infty\frac{\ln x}{x^3}dx$ או קבעו שהוא מתבדר.',
    steps=[
        (r'בחלקים עד $k$', [r'$u=\ln x$, $\ v^{\prime}=x^{-3}$ ⇒ $v=-\frac1{2x^2}$',
                            r'$$\int_1^k\frac{\ln x}{x^3}dx=\left[-\frac{\ln x}{2x^2}\right]_1^k+\int_1^k\frac{dx}{2x^3}=-\frac{\ln k}{2k^2}+\frac14-\frac1{4k^2}$$']),
        (r'גבול', [r'$\frac{\ln k}{k^2}\to0$ (לופיטל) ⇒ הגבול $\frac14$.']),
    ],
    ans=r'מתכנס, $\frac14$'),
  dict(
    src='תרגיל 13, שאלה 1ב',
    q=r'חשבו $\int_{-1}^\infty\frac{dx}{x^2+5x+6}$.',
    steps=[
        (r'פירוק', [r'$\frac1{(x+2)(x+3)}=\frac1{x+2}-\frac1{x+3}$']),
        (r'עד $k$', [r'$$\left[\ln\frac{x+2}{x+3}\right]_{-1}^k=\ln\frac{k+2}{k+3}-\ln\frac12$$']),
        (r'גבול', [r'$\ln\frac{k+2}{k+3}\to\ln1=0$ ⇒ $\ln2$.']),
    ],
    ans=r'מתכנס, $\ln2$')],
'ex13-s2': [dict(
    src='תרגיל 13, שאלה 1א ו-1ג',
    q=r'חשבו: א. $\int_{-\infty}^0xe^xdx$. ב. $\int_{-\infty}^\infty e^{-|x|}dx$.',
    steps=[
        (r'א. בחלקים', [r'$\int xe^xdx=(x-1)e^x$', r'$$\lim_{k\to-\infty}\left[(x-1)e^x\right]_k^0=-1-\lim_{k\to-\infty}(k-1)e^k=-1$$', r'($ke^k\to0$ כש-$k\to-\infty$)']),
        (r'ב. זוגית - שני חצאים שווים', [r'$$\int_0^\infty e^{-x}dx=\lim_{k\to\infty}(1-e^{-k})=1$$', r'שני החצאים מתכנסים ⇒ $2\cdot1=2$']),
    ],
    ans=r'א. $-1$; ב. $2$')],
'ex13-s3': [dict(
    src='תרגיל 13, שאלה 2ד ו-2ה',
    q=r'בדקו התכנסות: א. $\int_0^\infty\frac{2+\cos(4x)}{x^2+4}dx$. ב. $\int_2^\infty\frac{2+\cos^2x}{x}dx$.',
    steps=[
        (r'א. חסם מלמעלה', [r'$$0<\frac{2+\cos4x}{x^2+4}\le\frac3{x^2+4},\qquad\int_0^\infty\frac{3dx}{x^2+4}=\frac32\cdot\frac\pi2<\infty$$', r'⇒ מתכנס']),
        (r'ב. חסם מלמטה', [r'$$\frac{2+\cos^2x}{x}\ge\frac2x,\qquad\int_2^\infty\frac2xdx=\infty$$', r'⇒ מתבדר']),
    ],
    ans=r'א. מתכנס; ב. מתבדר')],
'ex13-s4': [dict(
    src='תרגיל 13, שאלה 2א, 2ב ו-2ו',
    q=r'בדקו התכנסות: א. $\int_5^\infty\frac{10x^3-1}{6x^7+x^3+2x^2+7}dx$. ב. $\int_2^\infty\frac{dx}{x+\ln x}$. ג. $\int_1^\infty\frac{\sin(1/x)}{2+x\sqrt x}dx$.',
    steps=[
        (r'א.', [r'$$\lim_{x\to\infty}\frac{\frac{10x^3-1}{6x^7+\dots}}{1/x^4}=\frac{10}6$$ - כמו $\frac1{x^4}$, $p=4>1$ ⇒ מתכנס']),
        (r'ב.', [r'$$\lim_{x\to\infty}\frac{1/(x+\ln x)}{1/x}=\lim\frac{x}{x+\ln x}=1$$ - כמו $\frac1x$, $p=1$ ⇒ מתבדר']),
        (r'ג.', [r'$\sin\frac1x\sim\frac1x$, ולכן $$\lim\frac{\frac{\sin(1/x)}{2+x^{3/2}}}{1/x^{5/2}}=1$$ - $p=\frac52>1$ ⇒ מתכנס']),
    ],
    ans=r'א. מתכנס; ב. מתבדר; ג. מתכנס')],
'ex13-s5': [dict(
    src='תרגיל 13, שאלה 3',
    q=r'ריכוז תרופה בדם: $C(t)=8te^{-0.5t}$ (mg/L, $t$ בשעות). א. חשבו $C(0)$ ו-$\lim_{t\to\infty}C(t)$. ב. חשבו $\mathrm{AUC}=\int_0^\infty C(t)dt$. ג. החשיפה המרבית המותרת היא 40 (mg/L)·h - האם המינון בטוח?',
    steps=[
        (r'א.', [r'$C(0)=0$; $\ \lim\frac{8t}{e^{0.5t}}=\lim\frac8{0.5e^{0.5t}}=0$ (לופיטל) - התרופה מתפנה.']),
        (r'ב. בחלקים', [r'$$\int_0^k8te^{-0.5t}dt=\left[-16te^{-0.5t}\right]_0^k+16\int_0^ke^{-0.5t}dt=-16ke^{-0.5k}+32(1-e^{-0.5k})$$', r'↓ $k\to\infty$: $\ 32$']),
        (r'ג.', [r'$32<40$ ⇒ המינון בגבול המותר.']),
    ],
    ans=r'$C(0)=0$, $C\to0$; $\mathrm{AUC}=32$ (mg/L)·h; בטוח')],
'ex13-s6': [dict(
    src='תרגיל 13, שאלה 4',
    q=r'סטודנט כתב: "$\frac x{x^2+1}$ אי-זוגית, לכן $\int_{-k}^k=0$ ו-$\int_{-\infty}^\infty\frac x{x^2+1}dx=\lim_{k\to\infty}0=0$". א. מה הטעות? ב. האם האינטגרל מתכנס? ג. ומה לגבי $\int_{-\infty}^\infty\frac x{(x^2+1)^2}dx$?',
    steps=[
        (r'א.', [r'לפי ההגדרה צריך $\int_{-\infty}^0$ ו-$\int_0^\infty$ <b>כל אחד מתכנס בנפרד</b>; $\lim\int_{-k}^k$ אינו ההגדרה.']),
        (r'ב.', [r'$$\int_0^k\frac{x}{x^2+1}dx=\frac12\ln(k^2+1)\to\infty$$ ⇒ מתבדר.']),
        (r'ג.', [r'$$\int_0^\infty\frac{x}{(x^2+1)^2}dx=\lim\left[-\frac1{2(x^2+1)}\right]_0^k=\frac12$$ - מתכנס, ומאי-זוגיות גם החצי השני ($-\frac12$) ⇒ סך הכול 0.']),
    ],
    ans=r'ב. מתבדר; ג. מתכנס, וערכו 0')],
}
