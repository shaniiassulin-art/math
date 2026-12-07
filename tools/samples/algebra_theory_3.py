# -*- coding: utf-8 -*-
# השאלות לדוגמה ליחידות ו-ט באתר החומר התיאורטי: הדוגמאות והתרגילים מהמצגות
# 2.6.1 מרחב וקטורי, 2.7.1 קבוצה פורשת, 2.8.1 תלות לינארית, 2.9.1 בסיס - עם פתרון מלא בדרך של המצגת.
# אותו פורמט בדיוק כמו ב-algebra_theory.py (נטען משם).

SAMPLES = {
# ==================================================================== מרחב וקטורי
'ex6-s1': [dict(
    src=r'מצגת מרחב וקטורי - ההגדרה ו-ℝ² (שקפים 4-8)',
    q=r'הראו ש-$\mathbb{R}^2$ עם החיבור והכפל בסקלר הרגילים מקיים את תכונות 4 ו-5 (איבר נייטרלי ואיבר נגדי), ומצאו אותם.',
    steps=[
        (r'הפעולות', [
            r'= חיבור | $\begin{pmatrix}x_1\\y_1\end{pmatrix}\oplus\begin{pmatrix}x_2\\y_2\end{pmatrix}=\begin{pmatrix}x_1+x_2\\y_1+y_2\end{pmatrix}$',
            r'= כפל בסקלר | $\lambda\otimes\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}\lambda x\\\lambda y\end{pmatrix}$']),
        (r'איבר נייטרלי', [
            r'מחפשים $\vec0$ כך ש-$\begin{pmatrix}x\\y\end{pmatrix}\oplus\vec0=\begin{pmatrix}x\\y\end{pmatrix}$ לכל $x,y$:',
            r'$$0_E=\begin{pmatrix}0\\0\end{pmatrix}$$']),
        (r'איבר נגדי', [
            r'$$\begin{pmatrix}x\\y\end{pmatrix}\oplus\begin{pmatrix}-x\\-y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$',
            r'ולכן $-\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}-x\\-y\end{pmatrix}$.']),
    ],
    ans=r'$0_E=\begin{pmatrix}0\\0\end{pmatrix}$, $\ -\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}-x\\-y\end{pmatrix}$')],
'ex6-s2': [dict(
    src=r'מצגת מרחב וקטורי - דוגמאות: מטריצות ופולינומים (שקפים 11-16)',
    q=r'א. חשבו ב-$M_{3,2}(\mathbb{R})$: $\begin{bmatrix}1&2\\3&4\\6&7\end{bmatrix}\oplus\begin{bmatrix}6&0\\-2&5\\0&7\end{bmatrix}$ ו-$3\otimes\begin{bmatrix}1&2\\3&4\\6&7\end{bmatrix}$. ב. חשבו ב-$\mathbb{R}_3[X]$: $(2X^3+4X^2-X+5)\oplus(X^3-2X^2+X+2)$ ו-$5\otimes(2X^3+4X^2-X+5)$. ג. מהם האיבר הנייטרלי והאיבר הנגדי בכל מרחב?',
    steps=[
        (r'מטריצות: איבר-איבר', [
            r'$$\begin{bmatrix}1&2\\3&4\\6&7\end{bmatrix}+\begin{bmatrix}6&0\\-2&5\\0&7\end{bmatrix}=\begin{bmatrix}7&2\\1&9\\6&14\end{bmatrix}$$',
            r'$$3\begin{bmatrix}1&2\\3&4\\6&7\end{bmatrix}=\begin{bmatrix}3&6\\9&12\\18&21\end{bmatrix}$$']),
        (r'פולינומים: מקדם-מקדם', [
            r'↓ $(2+1)X^3+(4-2)X^2+(-1+1)X+(5+2)$ | מחברים מקדמים של אותה חזקה',
            r'↓ $3X^3+2X^2+7$',
            r'$$5(2X^3+4X^2-X+5)=10X^3+20X^2-5X+25$$']),
        (r'הנייטרלי והנגדי', [
            r'= מטריצות | $0_E$ = מטריצת האפס, $\ -A=(-1)A$',
            r'= פולינומים | $0_E$ = הפולינום הקבוע 0, $\ -P=(-1)P$']),
    ],
    ans=r'$\begin{bmatrix}7&2\\1&9\\6&14\end{bmatrix}$, $\begin{bmatrix}3&6\\9&12\\18&21\end{bmatrix}$; $\ 3X^3+2X^2+7$, $\ 10X^3+20X^2-5X+25$')],
'ex6-s3': [dict(
    src=r'מצגת מרחב וקטורי - דוגמה (שקפים 19-22)',
    q=r'ב-$\mathbb{R}^2$ מגדירים חיבור רגיל, וכפל בסקלר $\lambda\otimes\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x\\\lambda y\end{pmatrix}$. האם זה מרחב וקטורי?',
    steps=[
        (r'אילו תכונות כן מתקיימות', [
            r'תכונות 1, 2, 3, 4, 5, 6, 7, 9, 10 מתקיימות (בדיקה ישירה).']),
        (r'בודקים את תכונה 8 - אגף שמאל', [
            r'$$(\lambda+\mu)\otimes\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x\\(\lambda+\mu)y\end{pmatrix}$$']),
        (r'אגף ימין', [
            r'$$\left(\lambda\otimes\begin{pmatrix}x\\y\end{pmatrix}\right)\oplus\left(\mu\otimes\begin{pmatrix}x\\y\end{pmatrix}\right)=\begin{pmatrix}x\\\lambda y\end{pmatrix}+\begin{pmatrix}x\\\mu y\end{pmatrix}=\begin{pmatrix}2x\\(\lambda+\mu)y\end{pmatrix}$$']),
        (r'משווים', [
            r'כש-$x\neq0$: $\ x\neq2x$. למשל $x=1$: הרכיב הראשון הוא 1 משמאל ו-2 מימין.',
            r'תכונה 8 לא מתקיימת.']),
    ],
    ans=r'לא - תכונה 8 (פילוג) לא מתקיימת, ולכן $(\mathbb{R}^2,\oplus,\otimes)$ אינו מרחב וקטורי')],
'ex6-s4': [dict(
    src=r'מצגת מרחב וקטורי - תכונות א ו-ד (שקפים 23-25)',
    q=r'הוכיחו שבכל מרחב וקטורי $E$: א. $0\cdot u=\vec0$ לכל $u\in E$. ב. $(-1)\cdot u=-u$ לכל $u\in E$.',
    steps=[
        (r'א. מפצלים את 0', [
            r'↓ $0\cdot u=(0+0)\cdot u$',
            r'↓ $=0\cdot u+0\cdot u$ | לפי תכונה 8']),
        (r'מוסיפים לשני האגפים את $-(0\cdot u)$', [
            r'$$0\cdot u+(-0\cdot u)=0\cdot u+0\cdot u+(-0\cdot u)$$',
            r'אגף שמאל הוא $\vec0$, ואגף ימין הוא $0\cdot u$. לכן $0\cdot u=\vec0$.']),
        (r'ב. צריך להראות ש-$(-1)\cdot u+u=\vec0$', [
            r'↓ $(-1)\cdot u+u=(-1)\cdot u+1\cdot u$ | לפי 10',
            r'↓ $=((-1)+1)\cdot u$ | לפי 8',
            r'↓ $=0\cdot u=\vec0$ | לפי א']),
        (r'מסקנה', [
            r'$(-1)\cdot u$ מחובר ל-$u$ נותן $\vec0$ - ולכן הוא האיבר הנגדי $-u$.']),
    ],
    ans=r'$0\cdot u=\vec0$ ו-$(-1)\cdot u=-u$')],
'ex6-s5': [dict(
    src=r'מצגת מרחב וקטורי - הגדרה ודוגמאות של תמ"ו (שקף 27)',
    q=r'קבעו לכל זוג אם הראשון הוא תמ"ו של השני: א. $\mathbb{R}_3[X]$ של $\mathbb{R}_4[X]$. ב. $C^1(\mathbb{R})$ של $C^0(\mathbb{R})$. ג. $\{0_E\}$ של $E$. ד. $\mathbb{R}^2$ של $\mathbb{R}^3$.',
    steps=[
        (r'א-ג: הכלה, ואותן פעולות', [
            r'= א | פולינום ממעלה $\le3$ הוא גם ממעלה $\le4$, והסכום / הכפולה נשארים ממעלה $\le3$',
            r'= ב | פונקציה גזירה היא רציפה, וסכום / כפולה של גזירות - גזירה',
            r'= ג | $0_E+0_E=0_E$ ו-$\lambda0_E=0_E$']),
        (r'ד: אין בכלל הכלה', [
            r'וקטור של $\mathbb{R}^2$ הוא $\begin{pmatrix}x\\y\end{pmatrix}$ - שני רכיבים - והוא <b>לא</b> איבר של $\mathbb{R}^3$.']),
    ],
    ans=r'א, ב, ג - כן; ד - לא ($\mathbb{R}^2\not\subseteq\mathbb{R}^3$)')],
'ex6-s6': [dict(
    src=r'מצגת מרחב וקטורי - תרגיל: הישר 2x−y=0 (שקפים 34-37)',
    q=r'האם $V=\left\{\begin{pmatrix}x\\y\end{pmatrix}\in\mathbb{R}^2\ \middle|\ 2x-y=0\right\}$ תמ"ו של $\mathbb{R}^2$?',
    steps=[
        (r'בדיקה 1: $V\neq\varnothing$', [
            r'$\begin{pmatrix}1\\2\end{pmatrix}\in V$, כי $2\cdot1-2=0$.']),
        (r'לוקחים איברים כלליים', [
            r'= $\begin{pmatrix}x_1\\y_1\end{pmatrix}\in V$ | $2x_1-y_1=0$',
            r'= $\begin{pmatrix}x_2\\y_2\end{pmatrix}\in V$ | $2x_2-y_2=0$',
            r'ו-$\lambda\in\mathbb{R}$. נוכיח ש-$\lambda\begin{pmatrix}x_1\\y_1\end{pmatrix}+\begin{pmatrix}x_2\\y_2\end{pmatrix}=\begin{pmatrix}\lambda x_1+x_2\\\lambda y_1+y_2\end{pmatrix}\in V$.']),
        (r'בודקים את התנאי', [
            r'$$2(\lambda x_1+x_2)-(\lambda y_1+y_2)=\lambda\underbrace{(2x_1-y_1)}_0+\underbrace{(2x_2-y_2)}_0=0$$']),
        (r'מסקנה', [
            r'$V$ סגורה, ולכן תמ"ו - זה ישר דרך הראשית.']),
    ],
    ans=r'כן, $V$ תמ"ו של $\mathbb{R}^2$')],
'ex6-s7': [dict(
    src=r'מצגת מרחב וקטורי - תרגילים (שקפים 33, 38-39)',
    q=r'האם תמ"ו של $\mathbb{R}^2$: א. $V=\{(x,y)\mid x^2-y=0\}$. ב. $V=\{(x,y)\mid 2x-y=2\}$.',
    steps=[
        (r'א. $0_E$ כן שייך - מחפשים דוגמה נגדית', [
            r'= | $(2,4)\in V$ כי $4-4=0$',
            r'= | $(3,9)\in V$ כי $9-9=0$',
            r'= | $(2,4)+(3,9)=(5,13)$, ו-$25-13\neq0$ ← $(5,13)\notin V$',
            r'אין סגירות לחיבור - $V$ (פרבולה) <b>אינו</b> תמ"ו.']),
        (r'ב. בודקים את $0_E$', [
            r'$2\cdot0-0=0\neq2$, ולכן $(0,0)\notin V$ - <b>לא</b> תמ"ו (ישר שלא עובר בראשית).']),
    ],
    ans=r'א - לא (דוגמה נגדית); ב - לא ($0\notin V$)'),
  dict(
    src=r'מצגת מרחב וקטורי - מערכת הומוגנית ומשוואה דיפרנציאלית (שקפים 43-47)',
    q=r'א. הוכיחו ש-$V=\{\vec v\in\mathbb{R}^3\mid 2x+y+z=0,\ y-z=0\}$ תמ"ו של $\mathbb{R}^3$. ב. הוכיחו ש-$V=\{f\in C^2(\mathbb{R})\mid f^{\prime\prime}+3f^{\prime}+5f=0\}$ תמ"ו. ג. האם $\{f\mid f^{\prime\prime}-3f^{\prime}+2f=6\}$ תמ"ו?',
    steps=[
        (r'א. כותבים כמערכת הומוגנית', [
            r'$$A=\begin{bmatrix}2&1&1\\0&1&-1\end{bmatrix},\qquad V=\{\vec v\mid A\vec v=\vec0\}$$',
            r'אם $A\vec v_1=\vec0$ ו-$A\vec v_2=\vec0$ אז $A(\lambda\vec v_1+\vec v_2)=\lambda A\vec v_1+A\vec v_2=\vec0$.']),
        (r'ב. אותו רעיון עם נגזרות', [
            r'$$(\lambda f+g)^{\prime\prime}+3(\lambda f+g)^{\prime}+5(\lambda f+g)=\lambda\underbrace{(f^{\prime\prime}+3f^{\prime}+5f)}_0+\underbrace{(g^{\prime\prime}+3g^{\prime}+5g)}_0=0$$',
            r'וגם $0\in V$ - לכן תמ"ו.']),
        (r'ג. בודקים את $0_E$', [
            r'הפונקציה $f=0$ נותנת $0\neq6$, ולכן $0\notin V$ - לא תמ"ו.']),
    ],
    ans=r'א, ב - תמ"ו; ג - לא, כי $0\notin V$')],
'ex6-s8': [dict(
    src=r'מצגת מרחב וקטורי - "כדאי לדעת" ושאלות חזרה 1-2 (שקפים 40-41, 49-50)',
    q=r'האם תמ"ו של $\mathbb{R}^2$: א. $V=\{(x,y)\mid x>0,y>0\}$. ב. $V=\{(x,y)\mid x\ge0,y\ge0\}$. ג. מהם כל תתי-המרחבים של $\mathbb{R}^2$?',
    steps=[
        (r'א', [
            r'$(0,0)\notin V$ (צריך $x>0$) - לא תמ"ו.']),
        (r'ב. $0_E$ כן שייך - בודקים כפל במינוס', [
            r'$(1,2)\in V$, אבל $-(1,2)=(-1,-2)\notin V$ - אין סגירות לכפל בסקלר. לא תמ"ו.']),
        (r'ג', [
            r'$\{\vec0\}$, כל ישר שעובר דרך הראשית, ו-$\mathbb{R}^2$ עצמו.']),
    ],
    ans=r'א, ב - לא; תתי-המרחבים: $\{\vec0\}$, ישרים דרך הראשית, $\mathbb{R}^2$')],
# ==================================================================== קבוצה פורשת
'ex7-s1': [dict(
    src=r'מצגת קבוצה פורשת - דוגמאות 1-2 ב-ℝ³ (שקפים 3-5)',
    q=r'א. האם $u=\begin{pmatrix}-3\\2\\4\end{pmatrix}$ צירוף לינארי של $v_1=\begin{pmatrix}1\\2\\3\end{pmatrix},v_2=\begin{pmatrix}1\\0\\1\end{pmatrix},v_3=\begin{pmatrix}2\\4\\1\end{pmatrix}$? ב. האם $u=\begin{pmatrix}1\\2\\3\end{pmatrix}$ צירוף לינארי של $v_1=\begin{pmatrix}1\\2\\0\end{pmatrix},v_2=\begin{pmatrix}0\\5\\0\end{pmatrix}$?',
    steps=[
        (r'א. רכיב-רכיב', [
            r'$$\begin{cases}\lambda_1+\lambda_2+2\lambda_3=-3\\2\lambda_1+4\lambda_3=2\\3\lambda_1+\lambda_2+\lambda_3=4\end{cases}$$']),
        (r'פותרים', [
            r'↓ $\lambda_1=3,\ \lambda_2=-4,\ \lambda_3=-1$',
            r'בדיקה: $3v_1-4v_2-v_3=(3-4-2,\ 6-0-4,\ 9-4-1)=(-3,2,4)$ ✓']),
        (r'ב. רכיב-רכיב', [
            r'$$\begin{cases}\lambda_1=1\\2\lambda_1+5\lambda_2=2\\0=3\end{cases}$$',
            r'המשוואה האחרונה היא $0=3$ - אין פתרון.']),
    ],
    ans=r'א - כן: $u=3v_1-4v_2-v_3$; ב - לא')],
'ex7-s2': [dict(
    src=r'מצגת קבוצה פורשת - פולינומים ופונקציות (שקפים 6-11)',
    q=r'א. האם $P=3X^2-4X+1$ צירוף לינארי של $P_1=X^2+1$, $P_2=X^2-2X$, $P_3=X^2+4X+3$? ב. האם $g(x)=e^{2x}$ צירוף לינארי של $e^{-x}$ ו-$e^x$?',
    steps=[
        (r'א. מסדרים לפי חזקות', [
            r'$$\lambda_1P_1+\lambda_2P_2+\lambda_3P_3=(\lambda_1+\lambda_2+\lambda_3)X^2+(-2\lambda_2+4\lambda_3)X+(\lambda_1+3\lambda_3)$$']),
        (r'משווים מקדמים ומדרגים', [
            r'$$\left[\begin{array}{ccc|c}1&1&1&3\\0&-2&4&-4\\1&0&3&1\end{array}\right]\to\left[\begin{array}{ccc|c}1&1&1&3\\0&1&-2&2\\0&0&0&0\end{array}\right]$$',
            r'יש פתרונות (אפילו אינסוף) - ולכן כן צירוף לינארי.']),
        (r'ב. מניחים שכן', [
            r'↓ $e^{2x}=\lambda_1e^{-x}+\lambda_2e^x$ | לכל $x$',
            r'↓ $1=\lambda_1e^{-3x}+\lambda_2e^{-x}$ | מחלקים ב-$e^{2x}$']),
        (r'גבול באינסוף', [
            r'כש-$x\to\infty$: אגף שמאל שואף ל-1 ואגף ימין ל-0 - סתירה.']),
    ],
    ans=r'א - כן; ב - לא')],
'ex7-s3': [dict(
    src=r'מצגת קבוצה פורשת - דוגמאות למרחב הנפרש (שקפים 16-19)',
    q=r'תארו במילים / במשוואה: א. $\operatorname{Span}\{X^7,X^5,X^3,X\}$ ב-$\mathbb{R}_7[X]$. ב. $\operatorname{Span}\left\{\begin{pmatrix}1&0\\0&0\end{pmatrix},\begin{pmatrix}0&1\\1&0\end{pmatrix},\begin{pmatrix}0&0\\0&1\end{pmatrix}\right\}$. ג. $\operatorname{Span}\left\{\begin{pmatrix}1\\1\\0\end{pmatrix},\begin{pmatrix}1\\0\\1\end{pmatrix}\right\}$.',
    steps=[
        (r'א. צירוף כללי', [
            r'$\lambda_1X^7+\lambda_2X^5+\lambda_3X^3+\lambda_4X$ - כל הפולינומים האי-זוגיים ממעלה $\le7$.']),
        (r'ב. צירוף כללי', [
            r'$$\lambda\begin{pmatrix}1&0\\0&0\end{pmatrix}+\mu\begin{pmatrix}0&1\\1&0\end{pmatrix}+\nu\begin{pmatrix}0&0\\0&1\end{pmatrix}=\begin{pmatrix}\lambda&\mu\\\mu&\nu\end{pmatrix}$$',
            r'כל המטריצות הסימטריות: $M=M^t$.']),
        (r'ג. משוואה פרמטרית ← קרטזית', [
            r'↓ $x=\lambda+\mu,\ y=\lambda,\ z=\mu$',
            r'↓ $x=y+z$ | מבטלים את $\lambda,\mu$',
            r'זה מישור ב-$\mathbb{R}^3$ דרך הראשית.']),
    ],
    ans=r'א - הפולינומים האי-זוגיים; ב - המטריצות הסימטריות ב-$M_2$; ג - המישור $x=y+z$')],
'ex7-s4': [dict(
    src=r'מצגת קבוצה פורשת - תרגיל והערה (שקפים 20-22)',
    q=r'א. האם $A=\begin{bmatrix}4&7\\10&12\end{bmatrix}\in\operatorname{Span}\{M_1,M_2,M_3\}$, כש-$M_1=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $M_2=\begin{bmatrix}1&1\\1&0\end{bmatrix}$, $M_3=\begin{bmatrix}2&1\\0&-4\end{bmatrix}$? ב. הוכיחו ש-$V=\left\{\begin{bmatrix}a&a+b\\c+3b&c+2a\end{bmatrix}\right\}$ תמ"ו של $M_2(\mathbb{R})$.',
    steps=[
        (r'א. משווים כל מקום', [
            r'$$\begin{cases}\lambda_1+\lambda_2+2\lambda_3=4\\2\lambda_1+\lambda_2+\lambda_3=7\\3\lambda_1+\lambda_2=10\\4\lambda_1-4\lambda_3=12\end{cases}$$']),
        (r'מדרגים', [
            r'$$\left[\begin{array}{ccc|c}1&1&2&4\\2&1&1&7\\3&1&0&10\\4&0&-4&12\end{array}\right]\to\left[\begin{array}{ccc|c}1&1&2&4\\0&-1&-3&-1\\0&0&0&0\\0&0&0&0\end{array}\right]$$',
            r'מערכת עם אינסוף פתרונות - ולכן $A\in\operatorname{Span}$.']),
        (r'ב. מפרקים לפי הפרמטרים', [
            r'$$\begin{bmatrix}a&a+b\\c+3b&c+2a\end{bmatrix}=a\begin{bmatrix}1&1\\0&2\end{bmatrix}+b\begin{bmatrix}0&1\\3&0\end{bmatrix}+c\begin{bmatrix}0&0\\1&1\end{bmatrix}$$',
            r'כלומר $V=\operatorname{Span}\{\dots\}$ - וכל Span הוא תמ"ו.']),
    ],
    ans=r'א - כן; ב - $V=\operatorname{Span}\left\{\begin{bmatrix}1&1\\0&2\end{bmatrix},\begin{bmatrix}0&1\\3&0\end{bmatrix},\begin{bmatrix}0&0\\1&1\end{bmatrix}\right\}$')],
'ex7-s5': [dict(
    src=r'מצגת קבוצה פורשת - שאלות נכון / לא נכון (שקפים 23-28)',
    q=r'נכון או לא נכון: א. $\operatorname{Span}\{v_1..v_n\}\subseteq\operatorname{Span}\{v_1..v_n,v_{n+1}\}$. ב. $\operatorname{Span}\{v_1..v_n\}=\operatorname{Span}\{v_1..v_n,v_{n+1}\}\iff v_{n+1}\in\operatorname{Span}\{v_1..v_n\}$. ג. $\operatorname{Span}\{v_1..v_n\}=\operatorname{Span}\{v_1..v_n,0_E\}$.',
    steps=[
        (r'א', [
            r'צירוף $\sum_{i\le n}\lambda_iv_i$ הוא גם $\sum_{i\le n}\lambda_iv_i+0\cdot v_{n+1}$. <b>נכון</b>.']),
        (r'ב', [
            r'= ⟸ | אם $v_{n+1}=\sum\mu_iv_i$, כל צירוף שכולל את $v_{n+1}$ הוא צירוף של $v_1..v_n$ בלבד',
            r'= ⟹ | $v_{n+1}$ שייך לאגף ימין, ולכן גם לאגף שמאל',
            r'<b>נכון</b>.']),
        (r'ג', [
            r'$0_E=0v_1+\dots+0v_n\in\operatorname{Span}\{v_1..v_n\}$ - לפי ב. <b>נכון</b>.']),
    ],
    ans=r'א, ב, ג - נכון')],
'ex7-s6': [dict(
    src=r'מצגת קבוצה פורשת - תרגילים 1-2 (שקפים 33-36)',
    q=r'א. האם $\{X,\ 2+X,\ 1+X^2,\ X-X^2\}$ פורשת את $\mathbb{R}_2[X]$? ב. האם $\{X,\ 2X+X^2,\ X+X^2,\ X-X^2\}$ פורשת את $\mathbb{R}_2[X]$?',
    steps=[
        (r'א. פולינום כללי $P=a+bX+cX^2$', [
            r'$$a+bX+cX^2=(2\lambda_2+\lambda_3)+(\lambda_1+\lambda_2+\lambda_4)X+(\lambda_3-\lambda_4)X^2$$',
            r'$$\begin{cases}\lambda_1+\lambda_2+\lambda_4=b\\2\lambda_2+\lambda_3=a\\\lambda_3-\lambda_4=c\end{cases}$$',
            r'מערכת מדורגת עם 3 איברים מובילים - פתירה לכל $a,b,c$ (אפילו אינסוף פתרונות). <b>פורשת</b>.']),
        (r'ב. אותו דבר', [
            r'$$a+bX+cX^2=(\lambda_1+2\lambda_2+\lambda_3+\lambda_4)X+(\lambda_2+\lambda_3-\lambda_4)X^2$$',
            r'אין מקדם חופשי באגף ימין, ולכן מתקבלת המשוואה $0=a$.']),
        (r'מסקנה', [
            r'כש-$a\neq0$ אין $\lambda_i$ מתאימים (למשל $P=1$ אינו צירוף). <b>לא פורשת</b>.']),
    ],
    ans=r'א - פורשת; ב - לא פורשת')],
'ex7-s7': [dict(
    src=r'מצגת קבוצה פורשת - תרגילים 3-5 (שקפים 37-42)',
    q=r'מצאו קבוצה פורשת: א. $V=\{\vec x\in\mathbb{R}^4\mid 2x_1+6x_2+x_3=0,\ 4x_1+12x_2-4x_4=0,\ 3x_1+9x_2-2x_3-7x_4=0\}$. ב. $V=\{P\in\mathbb{R}_2[X]\mid P(0)+P(1)=0\}$. ג. $V=\{P\in\mathbb{R}_2[X]\mid P(0)+P^{\prime}(1)+P^{\prime\prime}(2)=0\}$.',
    steps=[
        (r'א. מדרגים את המערכת ההומוגנית', [
            r'$$\begin{bmatrix}2&6&1&0\\4&12&0&-4\\3&9&-2&-7\end{bmatrix}\to\begin{bmatrix}1&3&0&-1\\0&0&1&2\\0&0&0&0\end{bmatrix}$$',
            r'= קשורים | $x_1,x_3$',
            r'= חופשיים | $x_2=\alpha,\ x_4=\beta$']),
        (r'מפרקים לפי החופשיים', [
            r'$$\vec x=\begin{pmatrix}-3\alpha+\beta\\\alpha\\-2\beta\\\beta\end{pmatrix}=\alpha\begin{pmatrix}-3\\1\\0\\0\end{pmatrix}+\beta\begin{pmatrix}1\\0\\-2\\1\end{pmatrix}$$']),
        (r'ב. $P=aX^2+bX+c$', [
            r'↓ $P(0)+P(1)=c+(a+b+c)=0$ | $a=-b-2c$',
            r'$$P=(-b-2c)X^2+bX+c=b(-X^2+X)+c(-2X^2+1)$$']),
        (r'ג. $P^{\prime}=2aX+b$, $P^{\prime\prime}=2a$', [
            r'↓ $c+(2a+b)+2a=0$ | $c=-4a-b$',
            r'$$P=aX^2+bX-4a-b=a(X^2-4)+b(X-1)$$']),
    ],
    ans=r'א - $\operatorname{Span}\{(-3,1,0,0),(1,0,-2,1)\}$; ב - $\operatorname{Span}\{-X^2+X,-2X^2+1\}$; ג - $\operatorname{Span}\{X^2-4,X-1\}$')],
'ex7-s8': [dict(
    src=r'מצגת קבוצה פורשת - שאלות (שקפים 43-46)',
    q=r'נכון או לא נכון: א. אם $\{v_1..v_n\}$ פורשת את $E$ אז גם $\{v_1..v_n,v_{n+1}\}$ פורשת. ב. אם $\{v_1..v_n,v_{n+1}\}$ פורשת את $E$, אז $\{v_1..v_n\}$ לא יכולה להיות פורשת.',
    steps=[
        (r'א', [
            r'כל $u\in E$ הוא $\sum_{i\le n}\lambda_iv_i=\sum_{i\le n}\lambda_iv_i+0\cdot v_{n+1}$. <b>נכון</b>.']),
        (r'ב. דוגמה נגדית ב-$\mathbb{R}^2$', [
            r'$\left\{\begin{pmatrix}1\\0\end{pmatrix},\begin{pmatrix}0\\1\end{pmatrix},\begin{pmatrix}1\\1\end{pmatrix}\right\}$ פורשת את $\mathbb{R}^2$,',
            r'וגם $\left\{\begin{pmatrix}1\\0\end{pmatrix},\begin{pmatrix}0\\1\end{pmatrix}\right\}$ פורשת. <b>לא נכון</b>.']),
    ],
    ans=r'א - נכון; ב - לא נכון')],
# ==================================================================== תלות לינארית
'ex8-s1': [dict(
    src=r'מצגת תלות לינארית - דוגמאות (שקפים 3-4)',
    q=r'א. האם $v_1=\begin{pmatrix}1\\2\end{pmatrix},v_2=\begin{pmatrix}2\\1\end{pmatrix},v_3=\begin{pmatrix}4\\5\end{pmatrix}$ ת"ל או בת"ל? ב. האם $P_1=3X+1$, $P_2=X^2+2X$, $P_3=X^2-X-1$ ת"ל או בת"ל ב-$\mathbb{R}_2[X]$?',
    steps=[
        (r'א. מוצאים צירוף שמתאפס', [
            r'$$v_2+2v_1-v_3=\begin{pmatrix}2\\1\end{pmatrix}+\begin{pmatrix}2\\4\end{pmatrix}-\begin{pmatrix}4\\5\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$',
            r'המקדמים $2,1,-1$ לא כולם 0 - <b>ת"ל</b>.']),
        (r'ב', [
            r'$$(3X+1)-(X^2+2X)+(X^2-X-1)=0$$',
            r'המקדמים $1,-1,1$ - <b>ת"ל</b>.']),
    ],
    ans=r'א - ת"ל; ב - ת"ל')],
'ex8-s2': [dict(
    src=r'מצגת תלות לינארית - תרגילים (שקפים 5-10)',
    q=r'א. האם $P_1=X^2+3$, $P_2=X^2+2X+1$, $P_3=X+4$ ת"ל? ב. האם $M_1=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $M_2=\begin{bmatrix}1&1\\1&0\end{bmatrix}$, $M_3=\begin{bmatrix}2&1\\0&-4\end{bmatrix}$ ת"ל?',
    steps=[
        (r'א. מסדרים לפי חזקות', [
            r'$$(\lambda_1+\lambda_2)X^2+(2\lambda_2+\lambda_3)X+(3\lambda_1+\lambda_2+4\lambda_3)=0$$',
            r'$$\begin{cases}\lambda_1+\lambda_2=0\\2\lambda_2+\lambda_3=0\\3\lambda_1+\lambda_2+4\lambda_3=0\end{cases}\to\begin{cases}\lambda_1+\lambda_2=0\\2\lambda_2+\lambda_3=0\\5\lambda_3=0\end{cases}$$',
            r'פתרון יחיד $\lambda_1=\lambda_2=\lambda_3=0$ - <b>בת"ל</b>.']),
        (r'ב. משווים כל מקום במטריצה', [
            r'$$\begin{cases}\lambda_1+\lambda_2+2\lambda_3=0\\2\lambda_1+\lambda_2+\lambda_3=0\\3\lambda_1+\lambda_2=0\\4\lambda_1-4\lambda_3=0\end{cases}\to\begin{cases}\lambda_1+\lambda_2+2\lambda_3=0\\-\lambda_2-3\lambda_3=0\\0=0\\0=0\end{cases}$$',
            r'$\lambda_3$ חופשי - אינסוף פתרונות. <b>ת"ל</b>.']),
    ],
    ans=r'א - בת"ל; ב - ת"ל')],
'ex8-s3': [dict(
    src=r'מצגת תלות לינארית - טענה ודוגמאות (שקפים 13-17)',
    q=r'הראו שהקבוצות ת"ל: א. $\begin{pmatrix}1\\2\\3\end{pmatrix},\begin{pmatrix}2\\1\\1\end{pmatrix},\begin{pmatrix}-1\\4\\7\end{pmatrix}$. ב. $f=e^x,\ g=e^x\sin^2x,\ h=e^x\cos(2x)$. ג. $\begin{pmatrix}1\\2\\3\end{pmatrix},\begin{pmatrix}0\\0\\0\end{pmatrix},\begin{pmatrix}-1\\4\\7\end{pmatrix}$.',
    steps=[
        (r'א. וקטור אחד הוא צירוף של האחרים', [
            r'$$\begin{pmatrix}-1\\4\\7\end{pmatrix}=3\begin{pmatrix}1\\2\\3\end{pmatrix}-2\begin{pmatrix}2\\1\\1\end{pmatrix}$$']),
        (r'ב. זהות טריגונומטרית', [
            r'$\cos2\alpha=1-2\sin^2\alpha$, ולכן',
            r'$$h=e^x\cos(2x)=e^x-2e^x\sin^2x=f-2g$$']),
        (r'ג. יש וקטור אפס', [
            r'$\vec0=0\cdot v_1+0\cdot v_3$ - הוא צירוף של האחרים. כל קבוצה עם וקטור 0 היא ת"ל.']),
    ],
    ans=r'שלוש הקבוצות ת"ל')],
'ex8-s4': [dict(
    src=r'מצגת תלות לינארית - שאלות (שקפים 21-30)',
    q=r'נכון או לא נכון: א. $\{v_1..v_n,v_{n+1}\}$ בת"ל ⇒ $\{v_1..v_n\}$ בת"ל. ב. $\{v_1..v_n\}$ בת"ל ⇒ $\{v_1..v_n,0_E\}$ בת"ל. ג. $\{v_1..v_n\}$ ת"ל ⇒ $\{v_1..v_n,v_{n+1}\}$ ת"ל. ד. $\{v_1..v_n,v_{n+1}\}$ ת"ל ⇒ $\{v_1..v_n\}$ ת"ל.',
    steps=[
        (r'א', [
            r'אם $\sum_{i\le n}\lambda_iv_i=\vec0$, זה גם צירוף של הקבוצה הגדולה עם מקדם 0 ל-$v_{n+1}$; הקבוצה הגדולה בת"ל, אז כל $\lambda_i=0$. <b>נכון</b>.']),
        (r'ב', [
            r'כל קבוצה עם $0_E$ היא ת"ל. <b>לא נכון</b>.']),
        (r'ג', [
            r'הצירוף הלא טריוויאלי של הקבוצה הקטנה, עם $0\cdot v_{n+1}$, הוא צירוף לא טריוויאלי של הגדולה. <b>נכון</b>.']),
        (r'ד. דוגמה נגדית', [
            r'$\{(1,1,1),(0,0,1),(2,2,2)\}$ ת"ל (כי $(2,2,2)=2(1,1,1)$), אבל $\{(1,1,1),(0,0,1)\}$ בת"ל. <b>לא נכון</b>.']),
    ],
    ans=r'א - נכון; ב - לא נכון; ג - נכון; ד - לא נכון')],
'ex8-s5': [dict(
    src=r'מצגת תלות לינארית - דוגמאות בדטרמיננטה ו"חשוב" (שקפים 34-37)',
    q=r'א. האם $\begin{pmatrix}1\\2\\3\end{pmatrix},\begin{pmatrix}0\\2\\0\end{pmatrix},\begin{pmatrix}1\\0\\1\end{pmatrix}$ בת"ל? ב. האם $\begin{pmatrix}1\\2\\3\end{pmatrix},\begin{pmatrix}0\\2\\0\end{pmatrix},\begin{pmatrix}1\\4\\3\end{pmatrix}$ בת"ל? ג. האם 6 וקטורים ב-$\mathbb{R}^5$ יכולים להיות בת"ל?',
    steps=[
        (r'א. דטרמיננטה (פיתוח לפי עמודה 2)', [
            r'$$\det\begin{bmatrix}1&0&1\\2&2&0\\3&0&1\end{bmatrix}=2\begin{vmatrix}1&1\\3&1\end{vmatrix}=2(1-3)=-4\neq0$$',
            r'<b>בת"ל</b>.']),
        (r'ב', [
            r'$$\det\begin{bmatrix}1&0&1\\2&2&4\\3&0&3\end{bmatrix}=2\begin{vmatrix}1&1\\3&3\end{vmatrix}=0$$',
            r'<b>ת"ל</b> (ואכן $v_3=v_1+v_2$).']),
        (r'ג', [
            r'$n+1$ וקטורים ב-$\mathbb{R}^n$ תמיד ת"ל: המערכת ההומוגנית עם 6 נעלמים ו-5 משוואות - יש משתנה חופשי. <b>לא</b>.']),
    ],
    ans=r'א - בת"ל ($\det=-4$); ב - ת"ל ($\det=0$); ג - לא, תמיד ת"ל')],
# ==================================================================== בסיס
'ex9-s1': [dict(
    src=r'מצגת בסיס - הגדרה ובסיס סטנדרטי (שקפים 3-6)',
    q=r'רשמו בסיס סטנדרטי ואת המימד של: א. $\mathbb{R}^3$. ב. $\mathbb{R}_2[X]$. ג. $M_2(\mathbb{R})$.',
    steps=[
        (r'א', [
            r'$e_1=\begin{pmatrix}1\\0\\0\end{pmatrix},e_2=\begin{pmatrix}0\\1\\0\end{pmatrix},e_3=\begin{pmatrix}0\\0\\1\end{pmatrix}$ - פורשים ($\begin{pmatrix}x\\y\\z\end{pmatrix}=xe_1+ye_2+ze_3$) ובת"ל. $\dim=3$.']),
        (r'ב', [
            r'$\{1,X,X^2\}$, ולכן $\dim\mathbb{R}_2[X]=3$ (לא 2!).']),
        (r'ג', [
            r'$\left\{\begin{pmatrix}1&0\\0&0\end{pmatrix},\begin{pmatrix}0&0\\1&0\end{pmatrix},\begin{pmatrix}0&1\\0&0\end{pmatrix},\begin{pmatrix}0&0\\0&1\end{pmatrix}\right\}$, ולכן $\dim M_2=4$.']),
    ],
    ans=r'$\dim\mathbb{R}^3=3$, $\ \dim\mathbb{R}_2[X]=3$, $\ \dim M_2(\mathbb{R})=4$')],
'ex9-s2': [dict(
    src=r'מצגת בסיס - "חשוב" ודוגמאות (שקפים 8-12)',
    q=r'א. האם $\{X^3+3,\ X^2+X+1,\ X+2\}$ פורשת את $\mathbb{R}_3[X]$? ב. האם 5 מטריצות ב-$M_2(\mathbb{R})$ יכולות להיות בת"ל? ג. האם $B=\{X^2+3,\ X^2+2X+1,\ X+4\}$ בסיס של $\mathbb{R}_2[X]$?',
    steps=[
        (r'א. משווים למימד', [
            r'$\dim\mathbb{R}_3[X]=4$, וקבוצה פורשת צריכה לפחות 4 וקטורים - יש רק 3. <b>לא פורשת</b>.']),
        (r'ב', [
            r'$\dim M_2=4$, וקבוצה בת"ל יכולה להכיל לכל היותר 4 וקטורים. <b>לא</b>.']),
        (r'ג. בדיוק 3 וקטורים, $\dim=3$', [
            r'מספיק לבדוק בת"ל - ובסעיף 2 של תלות לינארית ראינו ש-$B$ בת"ל.',
            r'לכן $B$ בסיס - <b>אין צורך להוכיח שהיא גם פורשת</b>.']),
    ],
    ans=r'א - לא; ב - לא; ג - כן, $B$ בסיס')],
'ex9-s3': [dict(
    src=r'מצגת בסיס - דוגמאות (שקפים 13-14)',
    q=r'א. הקבוצה $\left\{\begin{pmatrix}1\\1\\1\end{pmatrix},\begin{pmatrix}1\\2\\1\end{pmatrix},\begin{pmatrix}0\\1\\0\end{pmatrix},\begin{pmatrix}7\\2\\5\end{pmatrix}\right\}$ פורשת את $\mathbb{R}^3$. מצאו תת-קבוצה שהיא בסיס. ב. השלימו את $\left\{\begin{pmatrix}1\\1\\1\end{pmatrix},\begin{pmatrix}0\\0\\1\end{pmatrix}\right\}$ לבסיס של $\mathbb{R}^3$.',
    steps=[
        (r'א. 4 וקטורים ב-$\mathbb{R}^3$ - ת"ל, צריך להוריד אחד', [
            r'$\begin{pmatrix}1\\2\\1\end{pmatrix}=\begin{pmatrix}1\\1\\1\end{pmatrix}+\begin{pmatrix}0\\1\\0\end{pmatrix}$ - אם נשאיר את שלושתם, הם ת"ל.',
            r'$$\det\begin{bmatrix}1&1&7\\1&2&2\\1&1&5\end{bmatrix}=-2\neq0$$',
            r'לכן $\left\{\begin{pmatrix}1\\1\\1\end{pmatrix},\begin{pmatrix}1\\2\\1\end{pmatrix},\begin{pmatrix}7\\2\\5\end{pmatrix}\right\}$ בסיס.']),
        (r'ב. מוסיפים וקטור סטנדרטי שאינו ב-Span', [
            r'$e_2=\begin{pmatrix}0\\1\\0\end{pmatrix}$:',
            r'$$\det\begin{bmatrix}1&0&0\\1&1&0\\1&0&1\end{bmatrix}=1\neq0$$',
            r'שלושה וקטורים בת"ל ב-$\mathbb{R}^3$ - בסיס.']),
    ],
    ans=r'א - למשל $\{(1,1,1),(1,2,1),(7,2,5)\}$; ב - להוסיף $(0,1,0)$')],
'ex9-s4': [dict(
    src=r'מצגת בסיס - דוגמאות ותרגילים בקואורדינטות (שקפים 19-24)',
    q=r'א. מצאו $[u]_C$ עבור $u=\begin{pmatrix}3\\2\end{pmatrix}$ ו-$C=\left\{v_1=\begin{pmatrix}1\\4\end{pmatrix},v_2=\begin{pmatrix}1\\2\end{pmatrix}\right\}$. ב. מצאו את הקואורדינטות של $P=X^2+3X+4$ בבסיס $B=\{1,X,X^2\}$ ובבסיס $C=\{X^2+3,\ X^2+2X+1,\ X+4\}$.',
    steps=[
        (r'א. פותרים $u=\lambda_1v_1+\lambda_2v_2$', [
            r'$$\begin{cases}\lambda_1+\lambda_2=3\\4\lambda_1+2\lambda_2=2\end{cases}\ \Rightarrow\ \lambda_1=-2,\ \lambda_2=5$$',
            r'$[u]_C=\begin{pmatrix}-2\\5\end{pmatrix}$ (ובסדר הפוך $D=\{v_2,v_1\}$: $[u]_D=\begin{pmatrix}5\\-2\end{pmatrix}$).']),
        (r'ב. בבסיס הסטנדרטי - קוראים מקדמים', [
            r'$P=4\cdot1+3\cdot X+1\cdot X^2$, ולכן $[P]_B=\begin{pmatrix}4\\3\\1\end{pmatrix}$.']),
        (r'בבסיס $C$ - מסדרים לפי חזקות', [
            r'$$X^2+3X+4=(\lambda_1+\lambda_2)X^2+(2\lambda_2+\lambda_3)X+(3\lambda_1+\lambda_2+4\lambda_3)$$',
            r'$$\begin{cases}\lambda_1+\lambda_2=1\\2\lambda_2+\lambda_3=3\\3\lambda_1+\lambda_2+4\lambda_3=4\end{cases}\ \Rightarrow\ \lambda_1=-\tfrac1{10},\ \lambda_2=\tfrac{11}{10},\ \lambda_3=\tfrac45$$']),
    ],
    ans=r'$[u]_C=\begin{pmatrix}-2\\5\end{pmatrix}$; $\ [P]_B=\begin{pmatrix}4\\3\\1\end{pmatrix}$, $\ [P]_C=\begin{pmatrix}-\frac1{10}\\\frac{11}{10}\\\frac45\end{pmatrix}$')],
'ex9-s5': [dict(
    src=r'מצגת בסיס - טענות 1-2 (שקפים 25-27)',
    q=r'הוכיחו ש-$\{1+X+X^2,\ 1+3X+4X^2,\ 2X-6X^2\}$ בסיס של $\mathbb{R}_2[X]$.',
    steps=[
        (r'עוברים לקואורדינטות בבסיס $\{1,X,X^2\}$', [
            r'$$[P_1]=\begin{pmatrix}1\\1\\1\end{pmatrix},\ [P_2]=\begin{pmatrix}1\\3\\4\end{pmatrix},\ [P_3]=\begin{pmatrix}0\\2\\-6\end{pmatrix}$$']),
        (r'דטרמיננטה', [
            r'$$\det\begin{bmatrix}1&1&0\\1&3&2\\1&4&-6\end{bmatrix}=1(-18-8)-1(-6-2)=-26+8=-18\neq0$$']),
        (r'מסקנה', [
            r'הקואורדינטות בת"ל, ולכן הפולינומים בת"ל (טענה 2).',
            r'3 וקטורים בת"ל במרחב ממימד 3 - בסיס.']),
    ],
    ans=r'$\det=-18\neq0$, ולכן הקבוצה בסיס')],
'ex9-s6': [dict(
    src=r'מצגת בסיס - דרך 1 ותרגיל (שקפים 31, 35)',
    q=r'מצאו בסיס ומימד של $V=\operatorname{Span}\left\{\begin{pmatrix}1\\1\\1\\4\end{pmatrix},\begin{pmatrix}2\\-4\\0\\0\end{pmatrix},\begin{pmatrix}0\\1\\-1\\0\end{pmatrix},\begin{pmatrix}1\\-2\\0\\0\end{pmatrix},\begin{pmatrix}1\\3\\-3\\2\end{pmatrix}\right\}$.',
    steps=[
        (r'מטריצה עם הווקטורים כעמודות', [
            r'$$\begin{bmatrix}1&2&0&1&1\\1&-4&1&-2&3\\1&0&-1&0&-3\\4&0&0&0&2\end{bmatrix}$$']),
        (r'מאפסים את השורה הראשונה בפעולות עמודה', [
            r'↓ $C_2\to C_2-2C_1,\ C_4\to C_4-C_1,\ C_5\to C_5-C_1$',
            r'↓ ממשיכים לדרג (החלפת עמודות, כפל עמודה, הוספת כפולות)']),
        (r'הצורה המדורגת לפי עמודות', [
            r'$$\begin{bmatrix}1&0&0&0&0\\1&1&0&0&0\\1&-1&1&0&0\\4&0&1&0&0\end{bmatrix}$$',
            r'שלוש עמודות שאינן אפס.']),
    ],
    ans=r'$V=\operatorname{Span}\{(1,1,1,4),(0,1,-1,0),(0,0,1,1)\}$, $\ \dim V=3$')],
'ex9-s7': [dict(
    src=r'מצגת בסיס - דרך 2 ותרגיל בפולינומים (שקפים 34, 36)',
    q=r'א. מצאו בסיס של $V=\operatorname{Span}\{v_1..v_5\}$ מתוך הווקטורים, כש-$v_1=(1,1,1,4)$, $v_2=(2,2,2,8)$, $v_3=(0,1,-1,0)$, $v_4=(1,2,0,4)$, $v_5=(1,3,-3,2)$. ב. מצאו בסיס של $\operatorname{Span}\{1+X+X^2,\ 1-2X+4X^2,\ 1+7X-5X^2,\ X-X^2\}$.',
    steps=[
        (r'א. עמודות, ודירוג לפי שורות', [
            r'$$\begin{bmatrix}1&2&0&1&1\\1&2&1&2&3\\1&2&-1&0&-3\\4&8&0&4&2\end{bmatrix}\to\begin{bmatrix}1&2&0&1&1\\0&0&1&1&2\\0&0&0&0&-2\\0&0&0&0&0\end{bmatrix}$$',
            r'איברים מובילים בעמודות 1, 3, 5.']),
        (r'הבסיס - הווקטורים המקוריים', [
            r'$\{v_1,v_3,v_5\}$, ו-$\dim V=3$.']),
        (r'ב. קואורדינטות בבסיס $\{1,X,X^2\}$ ודירוג', [
            r'$$\begin{bmatrix}1&1&1&0\\1&-2&7&1\\1&4&-5&-1\end{bmatrix}\to\begin{bmatrix}1&1&1&0\\0&-3&6&1\\0&0&0&0\end{bmatrix}$$',
            r'שני איברים מובילים - $\dim V=2$, ובסיס: $\{1+X+X^2,\ 1-2X+4X^2\}$.',
            r'(בדירוג לפי עמודות מקבלים בסיס אחר של אותו מרחב: $\{1+X+X^2,\ X-X^2\}$.)']),
    ],
    ans=r'א - $\{v_1,v_3,v_5\}$, $\dim=3$; ב - $\dim=2$, למשל $\{1+X+X^2,\ X-X^2\}$')],
}
