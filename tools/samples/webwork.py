# -*- coding: utf-8 -*-
# שאלות מהתרגילים הממוחשבים (WeBWorK) כשאלות לדוגמה במדריך - נוספות אחרי השאלות של דפי התרגול באותו סעיף.
# כל התשובות נבדקו (בגזירה / בחישוב סימבולי).

SAMPLES_C = {
'ex10-s1': [dict(
    src='WeBWorK 10, שאלה 2',
    q=r'חשבו: $\int\frac{dx}{\sqrt{5x+1}}$',
    steps=[
        (r'כותבים כחזקה', [r'$\frac1{\sqrt{5x+1}}=(5x+1)^{-1/2}$']),
        (r'אינטגרל של חזקה', [r'↓ מעלים ב-1: $\frac{(5x+1)^{1/2}}{1/2}$']),
        (r'פנימית לינארית - מחלקים במקדם', [r'↓ $\frac15\cdot2\sqrt{5x+1}=\frac25\sqrt{5x+1}$']),
        (r'בדיקה בגזירה', [r'$\left(\frac25\sqrt{5x+1}\right)^{\prime}=\frac25\cdot\frac{5}{2\sqrt{5x+1}}=\frac1{\sqrt{5x+1}}$ ✓']),
    ],
    ans=r'$\frac25\sqrt{5x+1}+C$')],
'ex10-s2': [dict(
    src='WeBWorK 10, שאלה 1',
    q=r'חשבו: $\int\frac{e^{2x}-1}{e^{x}}dx$',
    steps=[
        (r'מפרקים את השבר', [r'$\frac{e^{2x}}{e^x}-\frac1{e^x}=e^{x}-e^{-x}$']),
        (r'אינטגרל מיידי לכל איבר', [r'↓ $\int e^xdx=e^x$', r'↓ $\int e^{-x}dx=-e^{-x}$']),
        (r'מחברים', [r'$e^x-(-e^{-x})=e^x+e^{-x}$']),
    ],
    ans=r'$e^{x}+e^{-x}+C$')],
'ex10-s3': [dict(
    src='WeBWorK 10, שאלות 3, 6',
    q=r'חשבו: א. $\int\frac{\cos\sqrt x}{\sqrt x}dx$. ב. $\int\frac{(\ln x)^4}{x}dx$.',
    steps=[
        (r'א. $t=\sqrt x$', [r'↓ $dt=\frac{dx}{2\sqrt x}$, כלומר $\frac{dx}{\sqrt x}=2dt$', r'↓ $\int2\cos t\,dt=2\sin t=2\sin\sqrt x$']),
        (r'ב. $t=\ln x$', [r'↓ $dt=\frac{dx}x$', r'↓ $\int t^4dt=\frac{t^5}5=\frac{(\ln x)^5}5$']),
    ],
    ans=r'$2\sin\sqrt x+C$; $\ \frac{(\ln x)^5}5+C$'),
  dict(
    src='WeBWorK 10, שאלות 4, 5, 7',
    q=r'חשבו בהצבה (מה $t$, מה $dt$, ומה התשובה): א. $\int\cos^3x\sin x\,dx$. ב. $\int\frac{\ln x}x dx$. ג. $\int xe^{-x^2}dx$.',
    steps=[
        (r'א. $t=\cos x$', [r'↓ $dt=-\sin x\,dx$', r'↓ $\int-t^3dt=-\frac{t^4}4=-\frac{\cos^4x}4$']),
        (r'ב. $t=\ln x$', [r'↓ $dt=\frac1x dx$', r'↓ $\int t\,dt=\frac{t^2}2=\frac{(\ln x)^2}2$']),
        (r'ג. $t=-x^2$', [r'↓ $dt=-2x\,dx$, כלומר $x\,dx=-\frac12dt$', r'↓ $-\frac12\int e^tdt=-\frac12e^{-x^2}$']),
    ],
    ans=r'$-\frac{\cos^4x}4+C$; $\ \frac{(\ln x)^2}2+C$; $\ -\frac12e^{-x^2}+C$'),
  dict(
    src='WeBWorK 10, שאלה 8',
    q=r'חשבו: $\int\frac{5x}{1+x^4}dx$',
    steps=[
        (r'רואים $x^4=(x^2)^2$', [r'ו-$x$ במונה הוא כמעט הנגזרת של $x^2$.']),
        (r'$t=x^2$', [r'↓ $dt=2x\,dx$, כלומר $5x\,dx=\frac52dt$', r'↓ $\frac52\int\frac{dt}{1+t^2}=\frac52\arctan t$']),
        (r'מחזירים ל-$x$', [r'$\frac52\arctan(x^2)$']),
    ],
    ans=r'$\frac52\arctan(x^2)+C$')],
'ex10-s4': [dict(
    src='WeBWorK 10, שאלות 9, 10',
    q=r'חשבו בחלקים ($u$, $u^{\prime}$, $v^{\prime}$, $v$): א. $\int xe^{3x}dx$. ב. $\int x\cos x\,dx$.',
    steps=[
        (r'א. $u=x$, $v^{\prime}=e^{3x}$', [r'↓ $u^{\prime}=1$, $\ v=\frac13e^{3x}$', r'↓ $\frac13xe^{3x}-\int\frac13e^{3x}dx=\frac13xe^{3x}-\frac19e^{3x}$']),
        (r'ב. $u=x$, $v^{\prime}=\cos x$', [r'↓ $u^{\prime}=1$, $\ v=\sin x$', r'↓ $x\sin x-\int\sin x\,dx=x\sin x+\cos x$']),
    ],
    ans=r'$\frac13xe^{3x}-\frac19e^{3x}+C$; $\ x\sin x+\cos x+C$'),
  dict(
    src='WeBWorK 10, שאלה 11',
    q=r'חשבו: $\int-7\cos(\ln x)\,dx$, $\ x>0$',
    steps=[
        (r'$I=\int\cos(\ln x)dx$, בחלקים עם $v^{\prime}=1$', [r'↓ $I=x\cos(\ln x)+\int\sin(\ln x)dx$']),
        (r'שוב בחלקים', [r'↓ $\int\sin(\ln x)dx=x\sin(\ln x)-I$']),
        (r'משוואה ב-$I$', [r'↓ $2I=x\cos(\ln x)+x\sin(\ln x)$', r'↓ $I=\frac x2\left(\cos(\ln x)+\sin(\ln x)\right)$']),
        (r'כופלים ב-$-7$', [r'$-\frac{7x}2\left(\cos(\ln x)+\sin(\ln x)\right)$']),
    ],
    ans=r'$-\frac{7x}2\left(\cos(\ln x)+\sin(\ln x)\right)+C$'),
  dict(
    src='WeBWorK 10, שאלות 12, 13',
    q=r'הצבה ואחר כך בחלקים: א. $\int2\sin\sqrt x\,dx$. ב. $\int x^{11}\cos(x^6)dx$.',
    steps=[
        (r'א. $t=\sqrt x$, $dx=2t\,dt$', [r'↓ $4\int t\,\sin t\,dt$', r'↓ בחלקים: $-t\,\cos t+\sin t$', r'↓ $-4\sqrt x\cos\sqrt x+4\sin\sqrt x$']),
        (r'ב. $t=x^6$, $x^{11}dx=\frac16t\,dt$', [r'↓ $\frac16\int t\,\cos t\,dt$', r'↓ בחלקים: $t\,\sin t+\cos t$', r'↓ $\frac16\left(x^6\sin(x^6)+\cos(x^6)\right)$']),
    ],
    ans=r'$-4\sqrt x\cos\sqrt x+4\sin\sqrt x+C$; $\ \frac16\left(x^6\sin(x^6)+\cos(x^6)\right)+C$')],
}

SAMPLES_A = {
'ex9-s1': [dict(
    src='WeBWorK 10, שאלה 2',
    q=r'$z=4u+2v$, $\ w=-4u-v+z$. אילו נכונות בהכרח? A. $\mathrm{Span}\{v\}=\mathrm{Span}\{w\}$ B. $\mathrm{Span}\{u,v\}=\mathrm{Span}\{w\}$ C. $\mathrm{Span}\{u,z\}=\mathrm{Span}\{v,w\}$ D. $\mathrm{Span}\{u,v\}=\mathrm{Span}\{u,w,z\}$',
    steps=[
        (r'מפשטים את $w$', [r'$w=-4u-v+4u+2v=v$']),
        (r'בודקים כל טענה', [r'A. $w=v$ - נכון', r'B. $u$ לא חייב להיות ב-$\mathrm{Span}\{v\}$ - לא בהכרח',
                            r'C. $\mathrm{Span}\{u,z\}=\mathrm{Span}\{u,v\}$, אבל $\mathrm{Span}\{v,w\}=\mathrm{Span}\{v\}$ - לא בהכרח',
                            r'D. $\mathrm{Span}\{u,v,4u+2v\}=\mathrm{Span}\{u,v\}$ - נכון']),
    ],
    ans=r'A ו-D')],
'ex9-s2': [dict(
    src='WeBWorK 10, שאלות 3, 4',
    q=r'האם $\{p_1,p_2,p_3,p_4\}$ תלויה? $p_1=x^3+3x^2+6x+5$, $p_2=-4x^3-11x^2-26x-25$, $p_3=-3x^3-7x^2-30x-5$, $p_4=3x^3+10x^2+12x+20$ (ובשאלה 3 - אותם מספרים כמטריצות $2\times2$).',
    steps=[
        (r'משווים מקדמים ל-0', [r'כל פולינום הופך לעמודה: $(1,3,6,5)$, $(-4,-11,-26,-25)$, $(-3,-7,-30,-5)$, $(3,10,12,20)$']),
        (r'דירוג', [r'↓ $c_1=-\frac92c_4$, $\ c_2=0$, $\ c_3=-\frac12c_4$ - יש משתנה חופשי, ולכן תלויה']),
        (r'בוחרים $c_4=-2$', [r'$9p_1+0p_2+p_3-2p_4=0$ ✓']),
    ],
    ans=r'תלויה: $9p_1+p_3-2p_4=0$ (במטריצות: $9A_1-2A_3+A_4=0$)')],
'ex9-s6': [dict(
    src='WeBWorK 10, שאלה 5',
    q=r'$u,v,w$ בת"ל. תלויה או לא? 1. $\{u+v,v+w,w+u\}$ 2. $\{-2u+4v-4w,\ 5u+10v+10w\}$ 3. $\{-2u+4v-4w,\ 5u-10v+10w\}$ 4. $\{u+2v-2w,\ u-4v+10w,\ u-v+6w\}$ 5. $\{u-v,v-w,w-u\}$ 6. ארבעה צירופים של $u,v,w$',
    steps=[
        (r'קיצורים', [r'3: השני $=-\frac52\cdot$ הראשון - תלויה', r'5: הסכום הוא 0 - תלויה', r'6: 4 וקטורים ב-$\mathrm{Span}\{u,v,w\}$ - תלויה']),
        (r'דטרמיננטה של המקדמים', [r'1: $\det=2\neq0$ - בת"ל', r'4: $\det=-12\neq0$ - בת"ל']),
        (r'שני וקטורים', [r'2: לא כפולה זה של זה - בת"ל']),
    ],
    ans=r'1 בת"ל, 2 בת"ל, 3 תלויה, 4 בת"ל, 5 תלויה, 6 תלויה')],
'ex9-s7': [dict(
    src='WeBWorK 10, שאלה 6',
    q=r'$S$ - שלושה וקטורים ב-$\mathbb R^3$. נכון בהכרח? 2. אם אף וקטור אינו כפולה של אחר - $S$ בת"ל. 5. אם אין וקטור שהוא צירוף של האחרים - $S$ בת"ל. 6. אם $0\notin S$ - $S$ בת"ל. 7. אם כל תת-קבוצה אמיתית בת"ל - $S$ בת"ל.',
    steps=[
        (r'דוגמה נגדית אחת לשלוש טענות', [r'$(1,0,0),(0,1,0),(1,1,0)$: אין כפולות, אין 0, כל זוג בת"ל - אבל השלישי סכום השניים']),
        (r'טענה 5', [r'זה ניסוח שקול להגדרה - נכון']),
    ],
    ans=r'2, 6, 7 לא נכונות; 5 נכונה (וגם 1, 3, 4 בשאלה המלאה - לא נכונות)')],
'ex10-s5': [dict(
    src='WeBWorK 10, שאלה 1',
    q=r'לאיזה $a$ הווקטור $v=(-5,a,-10,-10)$ שייך ל-$\mathrm{Span}\{(-5,-2,-2,2),(0,5,3,5),(0,0,-1,-1)\}$?',
    steps=[
        (r'$c_1v_1+c_2v_2+c_3v_3=v$', [r'שורה 1: $-5c_1=-5\Rightarrow c_1=1$']),
        (r'שורות 3, 4 (בלי $a$)', [r'↓ מחסירים: $4c_1+2c_2=0\Rightarrow c_2=-2$', r'↓ $c_3=2$']),
        (r'שורה 2', [r'$a=-2c_1+5c_2=-12$']),
    ],
    ans=r'$a=-12$')],
}
