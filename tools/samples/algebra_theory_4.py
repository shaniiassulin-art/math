# -*- coding: utf-8 -*-
# השאלות לדוגמה ליחידות י-יא באתר החומר התיאורטי: הדוגמאות והתרגילים מהמצגות
# 2.10.1 דרגה של מטריצה, 2.11.1 מטריצה ניתנת ללכסון - עם פתרון מלא בדרך של המצגת.
# אותו פורמט בדיוק כמו ב-algebra_theory.py (נטען משם).

SAMPLES = {
# ==================================================================== דרגה של מטריצה
'ex10-s1': [dict(
    src=r'מצגת דרגה של מטריצה - דוגמה (שקף 4)',
    q=r'נתונה $A=\begin{bmatrix}1&1&0&1\\1&0&1&2\\2&1&1&3\end{bmatrix}$. מצאו בסיס ל-$Row(A)$ ובסיס ל-$Col(A)$.',
    steps=[
        (r'מרחב השורות: מדרגים לפי שורות', [
            r'$$\begin{bmatrix}1&1&0&1\\1&0&1&2\\2&1&1&3\end{bmatrix}\xrightarrow[R_3\to R_3-2R_1]{R_2\to R_2-R_1}\begin{bmatrix}1&1&0&1\\0&-1&1&1\\0&-1&1&1\end{bmatrix}\xrightarrow{R_3\to R_3-R_2}\begin{bmatrix}1&1&0&1\\0&-1&1&1\\0&0&0&0\end{bmatrix}$$',
            r'$$Row(A)=\operatorname{span}\left\{\begin{pmatrix}1\\1\\0\\1\end{pmatrix},\begin{pmatrix}0\\-1\\1\\1\end{pmatrix}\right\}\subseteq\mathbb{R}^4$$']),
        (r'מרחב העמודות: העמודות כשורות, ומדרגים', [
            r'$$\begin{bmatrix}1&1&2\\1&0&1\\0&1&1\\1&2&3\end{bmatrix}\to\begin{bmatrix}1&1&2\\0&-1&-1\\0&1&1\\0&1&1\end{bmatrix}\to\begin{bmatrix}1&1&2\\0&1&1\\0&0&0\\0&0&0\end{bmatrix}$$',
            r'$$Col(A)=\operatorname{span}\left\{\begin{pmatrix}1\\1\\2\end{pmatrix},\begin{pmatrix}0\\1\\1\end{pmatrix}\right\}\subseteq\mathbb{R}^3$$']),
        (r'בדיקה', [
            r'$C_2=\begin{pmatrix}1\\0\\1\end{pmatrix}=\begin{pmatrix}1\\1\\2\end{pmatrix}-\begin{pmatrix}0\\1\\1\end{pmatrix}$, $\ C_4=\begin{pmatrix}1\\2\\3\end{pmatrix}=\begin{pmatrix}1\\1\\2\end{pmatrix}+\begin{pmatrix}0\\1\\1\end{pmatrix}$ ✓']),
    ],
    ans=r'$Row(A)=\operatorname{span}\{(1,1,0,1),(0,-1,1,1)\}$, $\ Col(A)=\operatorname{span}\{(1,1,2),(0,1,1)\}$')],
'ex10-s2': [dict(
    src=r'מצגת דרגה של מטריצה - טענה ודוגמה, לכן rank(A)=2 (שקפים 7, 11)',
    q=r'עבור $A=\begin{bmatrix}1&1&0&1\\1&0&1&2\\2&1&1&3\end{bmatrix}$: א. חשבו $A\begin{pmatrix}1\\3\\5\\4\end{pmatrix}$ והראו שהוא שייך ל-$Col(A)$. ב. מהי $rank(A)$?',
    steps=[
        (r'א. המכפלה', [
            r'$$A\begin{pmatrix}1\\3\\5\\4\end{pmatrix}=1\begin{pmatrix}1\\1\\2\end{pmatrix}+3\begin{pmatrix}1\\0\\1\end{pmatrix}+5\begin{pmatrix}0\\1\\1\end{pmatrix}+4\begin{pmatrix}1\\2\\3\end{pmatrix}=\begin{pmatrix}8\\14\\22\end{pmatrix}$$',
            r'זה צירוף לינארי של העמודות - ולכן שייך ל-$Col(A)$.']),
        (r'בבסיס שמצאנו', [
            r'$$\begin{pmatrix}8\\14\\22\end{pmatrix}=8\begin{pmatrix}1\\1\\2\end{pmatrix}+6\begin{pmatrix}0\\1\\1\end{pmatrix}$$']),
        (r'ב. הדרגה', [
            r'= $\dim Row(A)$ | 2',
            r'= $\dim Col(A)$ | 2',
            r'ולכן $rank(A)=2\le\min(3,4)$.']),
    ],
    ans=r'$A\vec v=(8,14,22)=8(1,1,2)+6(0,1,1)\in Col(A)$; $\ rank(A)=2$')],
'ex10-s3': [dict(
    src=r'מצגת דרגה של מטריצה - טענה ו"לא תמיד נכון", חשוב (שקפים 14-16)',
    q=r'א. נתונות $A=\begin{bmatrix}1&0&0&0\\0&0&1&0\end{bmatrix}$ ו-$B=\begin{bmatrix}1&0&0&2\\0&0&1&0\end{bmatrix}$. הראו ש-$rank(A)=rank(B)$ אבל $A,B$ אינן שקולות שורות. ב. ל-$M\in M_4(\mathbb{R})$ יש $rank(M)=3$. האם $M$ הפיכה? מהי $\det M$?',
    steps=[
        (r'א. הדרגות', [
            r'שתי המטריצות כבר מדורגות קנונית, עם 2 שורות שאינן אפס: $rank(A)=rank(B)=2$.']),
        (r'למה לא שקולות שורות', [
            r'לכל מטריצה יש צורה מדורגת קנונית יחידה, ומטריצות שקולות שורות הן בעלות אותה צורה קנונית.',
            r'$A$ ו-$B$ הן כבר קנוניות ושונות (האיבר במקום $(1,4)$: 0 לעומת 2) - ולכן אינן שקולות שורות.']),
        (r'ב. מטריצה ריבועית', [
            r'$rank(M)=3<4=n$, ולכן $M$ סינגולרית:',
            r'$$\det M=0,\qquad M\not\sim I_4$$']),
    ],
    ans=r'א. $rank=2$ לשתיהן, אבל צורות קנוניות שונות - לא שקולות שורות. ב. $M$ לא הפיכה, $\det M=0$')],
'ex10-s4': [dict(
    src=r'מצגת דרגה של מטריצה - שאלות 1-4 (שקפים 17-26)',
    q=r'נכון או לא נכון (כל המטריצות ריבועיות מאותו סדר)? א. $rank(A)=rank(A^t)$. ב. $rank(AB)=rank(BA)$. ג. $rank(AB)\le rank(A)$. ד. אם $B$ הפיכה אז $rank(AB)=rank(A)$.',
    steps=[
        (r'א. נכון', [
            r'השורות של $A$ הן העמודות של $A^t$, ולכן $\dim Row(A)=\dim Col(A^t)$, כלומר $rank(A)=rank(A^t)$.']),
        (r'ב. לא נכון - דוגמה נגדית', [
            r'$A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$, $\ B=\begin{pmatrix}0&1\\0&0\end{pmatrix}$:',
            r'= $AB$ | $\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $\ rank(AB)=1$',
            r'= $BA$ | $\begin{pmatrix}0&0\\0&0\end{pmatrix}$, $\ rank(BA)=0$']),
        (r'ג. נכון', [
            r'העמודות של $AB$ הן צירופים לינאריים של העמודות של $A$, ולכן $Col(AB)\subseteq Col(A)$ ו-$rank(AB)\le rank(A)$.']),
        (r'ד. נכון - שני אי-שוויונים', [
            r'↓ $rank(AB)\le rank(A)$ | לפי ג',
            r'↓ $rank(A)=rank(AB\cdot B^{-1})\le rank(AB)$ | לפי ג, עם $AB$ במקום $A$',
            r'ולכן $rank(AB)=rank(A)$.']),
    ],
    ans=r'א. נכון. ב. לא נכון. ג. נכון. ד. נכון')],
'ex10-s5': [dict(
    src=r'מצגת דרגה של מטריצה - פרק 3: דוגמה (שקפים 28-29)',
    q=r'מצאו את המימד ובסיס של מרחב הפתרונות של המערכת $\begin{cases}x_1+x_2+x_4+x_5=0\\x_1+x_3+2x_4+3x_5=0\\2x_1+x_2+x_3+3x_4+4x_5=0\end{cases}$.',
    steps=[
        (r'מטריצת המקדמים ודירוג', [
            r'$$A=\begin{bmatrix}1&1&0&1&1\\1&0&1&2&3\\2&1&1&3&4\end{bmatrix}\to\begin{bmatrix}1&1&0&1&1\\0&-1&1&1&2\\0&-1&1&1&2\end{bmatrix}\to\begin{bmatrix}1&1&0&1&1\\0&-1&1&1&2\\0&0&0&0&0\end{bmatrix}$$',
            r'$rank(A)=2$.']),
        (r'משפט המימדים', [
            r'יש $n=5$ נעלמים:',
            r'$$\dim Null(A)=n-rank(A)=5-2=3$$']),
        (r'בסיס: $x_3,x_4,x_5$ חופשיים', [
            r'↓ $x_2=x_3+x_4+2x_5$ | משורה 2',
            r'↓ $x_1=-x_2-x_4-x_5=-x_3-2x_4-3x_5$ | משורה 1',
            r'$$Null(A)=\operatorname{span}\left\{\begin{pmatrix}-1\\1\\1\\0\\0\end{pmatrix},\begin{pmatrix}-2\\1\\0\\1\\0\end{pmatrix},\begin{pmatrix}-3\\2\\0\\0\\1\end{pmatrix}\right\}$$']),
    ],
    ans=r'$\dim Null(A)=3$, $\ Null(A)=\operatorname{span}\{(-1,1,1,0,0),(-2,1,0,1,0),(-3,2,0,0,1)\}$')],
# ==================================================================== מטריצה ניתנת ללכסון
'ex11-s1': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - דוגמאות (שקפים 3-10)',
    q=r'נתונה $A=\begin{bmatrix}4&2\\-1&1\end{bmatrix}$. בדקו לכל אחד מהווקטורים $v_1=\begin{pmatrix}-2\\1\end{pmatrix}$, $v_2=\begin{pmatrix}1\\-1\end{pmatrix}$, $v_3=\begin{pmatrix}0\\1\end{pmatrix}$ אם הוא וקטור עצמי של $A$, ואם כן - לאיזה ערך עצמי.',
    steps=[
        (r'$v_1$', [
            r'$$Av_1=\begin{bmatrix}4&2\\-1&1\end{bmatrix}\begin{bmatrix}-2\\1\end{bmatrix}=\begin{bmatrix}-6\\3\end{bmatrix}=3\begin{bmatrix}-2\\1\end{bmatrix}$$',
            r'וקטור עצמי, מתאים ל-$\lambda=3$.']),
        (r'$v_2$', [
            r'$$Av_2=\begin{bmatrix}2\\-2\end{bmatrix}=2\begin{bmatrix}1\\-1\end{bmatrix}$$',
            r'וקטור עצמי, מתאים ל-$\lambda=2$.']),
        (r'$v_3$', [
            r'$$Av_3=\begin{bmatrix}2\\1\end{bmatrix}$$',
            r'אין $\lambda$ עם $\begin{pmatrix}2\\1\end{pmatrix}=\lambda\begin{pmatrix}0\\1\end{pmatrix}$ (הרכיב הראשון: $2\neq0$) - לא וקטור עצמי.']),
    ],
    ans=r'$v_1$ - וקטור עצמי של $\lambda=3$; $\ v_2$ - של $\lambda=2$; $\ v_3$ - לא וקטור עצמי')],
'ex11-s2': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - דוגמאות: מצאו את הערכים העצמיים (שקפים 15-18)',
    q=r'מצאו את הערכים העצמיים של א. $A=\begin{bmatrix}4&2\\-1&1\end{bmatrix}$. ב. $B=\begin{bmatrix}1&-3\\1&-1\end{bmatrix}$.',
    steps=[
        (r'א. הפולינום האופייני', [
            r'$$P_A(x)=\det\begin{bmatrix}x-4&-2\\1&x-1\end{bmatrix}=(x-4)(x-1)+2=x^2-5x+6=(x-2)(x-3)$$',
            r'$Spec(A)=\{2,3\}$.']),
        (r'ב. הפולינום האופייני', [
            r'$$P_B(x)=\det\begin{bmatrix}x-1&3\\-1&x+1\end{bmatrix}=(x-1)(x+1)+3=x^2+2$$']),
        (r'אין שורשים ממשיים', [
            r'$x^2+2=0$ אין לה פתרון ב-$\mathbb{R}$, ולכן $Spec(B)=\varnothing$.']),
    ],
    ans=r'א. $Spec(A)=\{2,3\}$. ב. $Spec(B)=\varnothing$ - אין ערכים עצמיים ממשיים')],
'ex11-s3': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - דוגמאות: מטריצה משולשת, עקבה ודטרמיננטה, ערך עצמי 0 (שקפים 19-25)',
    q=r'א. מצאו את הערכים העצמיים של $A=\begin{bmatrix}2&2&3&2\\0&5&4&3\\0&0&6&4\\0&0&0&7\end{bmatrix}$. ב. ל-$M=\begin{bmatrix}4&2\\-1&1\end{bmatrix}$ $Spec=\{2,3\}$; מצאו $tr(M)$ ו-$\det M$ בלי לחשב אותם ישירות. ג. האם 0 ערך עצמי של $C=\begin{bmatrix}2&2&2&2\\2&2&2&2\\1&2&3&4\\1&3&6&7\end{bmatrix}$?',
    steps=[
        (r'א. משולשת', [
            r'$$P_A(x)=(x-2)(x-5)(x-6)(x-7)$$',
            r'הערכים העצמיים הם איברי האלכסון: $2,5,6,7$.']),
        (r'ב. סכום ומכפלה', [
            r'↓ $tr(M)=2+3=5$ | ובאמת $4+1=5$',
            r'↓ $\det M=2\cdot3=6$ | ובאמת $4\cdot1-2\cdot(-1)=6$']),
        (r'ג. ערך עצמי 0', [
            r'שתי השורות הראשונות של $C$ שוות, ולכן $\det C=0$.',
            r'$0\in Spec(C)\iff\det C=0$ - כן, $0\in Spec(C)$, ו-$C$ לא הפיכה.']),
    ],
    ans=r'א. $2,5,6,7$. ב. $tr=5$, $\ \det=6$. ג. כן, $0\in Spec(C)$')],
'ex11-s4': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - דוגמאות: בסיסים למרחבים עצמיים (שקפים 28-29, 32-38)',
    q=r'מצאו את הערכים העצמיים ובסיסים למרחבים העצמיים של $A=\begin{bmatrix}1&-1&-1\\-1&1&-1\\1&1&3\end{bmatrix}$.',
    steps=[
        (r'הפולינום האופייני', [
            r'$$P_A(x)=\begin{vmatrix}x-1&1&1\\1&x-1&1\\-1&-1&x-3\end{vmatrix}=x^3-5x^2+8x-4$$']),
        (r'פירוק: $P_A(1)=0$', [
            r'מחלקים ב-$(x-1)$:',
            r'$$P_A(x)=(x-1)(x^2-4x+4)=(x-1)(x-2)^2$$',
            r'$Spec(A)=\{1,2\}$.']),
        (r'$V_1$: $(I-A)\vec X=\vec0$', [
            r'$$\begin{bmatrix}0&1&1\\1&0&1\\-1&-1&-2\end{bmatrix}\ \Rightarrow\ y+z=0,\ x+z=0\ \Rightarrow\ V_1=\operatorname{span}\left\{\begin{pmatrix}1\\1\\-1\end{pmatrix}\right\}$$']),
        (r'$V_2$: $(2I-A)\vec X=\vec0$', [
            r'$$\begin{bmatrix}1&1&1\\1&1&1\\-1&-1&-1\end{bmatrix}\ \Rightarrow\ x+y+z=0\ \Rightarrow\ V_2=\operatorname{span}\left\{\begin{pmatrix}1\\-1\\0\end{pmatrix},\begin{pmatrix}0\\1\\-1\end{pmatrix}\right\}$$']),
    ],
    ans=r'$Spec(A)=\{1,2\}$; $\ V_1=\operatorname{span}\{(1,1,-1)\}$, $\ V_2=\operatorname{span}\{(1,-1,0),(0,1,-1)\}$')],
'ex11-s5': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - טענה, הוכחה ודוגמה (שקפים 41-45)',
    q=r'א. הוכיחו: אם $u_1,u_2$ וקטורים עצמיים של $A$ המתאימים לערכים עצמיים $\lambda_1\neq\lambda_2$, אז $u_1,u_2$ בת"ל. ב. עבור $A=\begin{bmatrix}1&-1&-1\\-1&1&-1\\1&1&3\end{bmatrix}$ (עם $V_1=\operatorname{span}\{(1,1,-1)\}$, $V_2=\operatorname{span}\{(1,-1,0),(0,1,-1)\}$) - האם הקבוצה $\{(1,-1,0),(3,-3,0)\}$ בת"ל?',
    steps=[
        (r'א. מניחים צירוף שמתאפס', [
            r'$(L_1):\ xu_1+yu_2=\vec0$. מכפילים ב-$A$:',
            r'$$(L_2):\ x\lambda_1u_1+y\lambda_2u_2=\vec0$$']),
        (r'מבטלים את $u_1$', [
            r'↓ $\lambda_1L_1-L_2:\ y(\lambda_1-\lambda_2)u_2=\vec0$',
            r'↓ $y=0$ | כי $\lambda_1\neq\lambda_2$ ו-$u_2\neq\vec0$',
            r'↓ $xu_1=\vec0\Rightarrow x=0$ | כי $u_1\neq\vec0$']),
        (r'ב. שני וקטורים מאותו מרחב עצמי', [
            r'שניהם ב-$V_2$, אבל $(3,-3,0)=3(1,-1,0)$ - הקבוצה <b>תלויה</b> לינארית.',
            r'(לעומת זאת $\{(1,1,-1),(1,-1,0)\}$ - מערכים עצמיים שונים - בת"ל לפי א.)']),
    ],
    ans=r'א. $x=y=0$, ולכן בת"ל. ב. לא - $\{(1,-1,0),(3,-3,0)\}$ ת"ל')],
'ex11-s6': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - תרגיל שאלה 1 (שקפים 95-96)',
    q=r'נתונה $A=\begin{bmatrix}-1&6\\-3&8\end{bmatrix}$. האם $A$ ניתנת ללכסון?',
    steps=[
        (r'הפולינום האופייני', [
            r'$$\det(\lambda I-A)=\begin{vmatrix}\lambda+1&-6\\3&\lambda-8\end{vmatrix}=\lambda^2-7\lambda+10=(\lambda-2)(\lambda-5)$$']),
        (r'שני ערכים עצמיים שונים', [
            r'ל-$A\in M_2$ יש 2 ערכים עצמיים שונים: $2,5$.',
            r'לפי ההערה - $n$ ערכים עצמיים שונים $\Rightarrow$ ניתנת ללכסון.']),
    ],
    ans=r'כן - יש לה 2 ערכים עצמיים שונים (2 ו-5)')],
'ex11-s7': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - דוגמה 1 ודוגמה 2 (שקפים 51-54)',
    q=r'קבעו אם המטריצה ניתנת ללכסון: א. $A=\begin{bmatrix}1&-1&-1\\-1&1&-1\\1&1&3\end{bmatrix}$. ב. $B=\begin{bmatrix}3&1&1\\0&3&1\\0&0&5\end{bmatrix}$.',
    steps=[
        (r'א. מהסעיף הקודם', [
            r'$Spec(A)=\{1,2\}$, $\ V_1=\operatorname{span}\{(1,1,-1)\}$, $\ V_2=\operatorname{span}\{(1,-1,0),(0,1,-1)\}$.',
            r'$$\sum\dim V_\lambda=\dim V_1+\dim V_2=1+2=3=n$$',
            r'ניתנת ללכסון.']),
        (r'ב. משולשת: $P_B(x)=(x-5)(x-3)^2$', [
            r'= ריבוי אלגברי | של 5: 1; של 3: 2']),
        (r'המרחבים העצמיים', [
            r'$$V_5:\ \begin{bmatrix}2&-1&-1\\0&2&-1\\0&0&0\end{bmatrix}\Rightarrow 2x-y-z=0,\ 2y-z=0\Rightarrow V_5=\operatorname{span}\{(3,2,4)\}$$',
            r'$$V_3:\ \begin{bmatrix}0&-1&-1\\0&0&-1\\0&0&-2\end{bmatrix}\Rightarrow y+z=0,\ z=0\Rightarrow V_3=\operatorname{span}\{(1,0,0)\}$$']),
        (r'סכום המימדים', [
            r'$\dim V_5+\dim V_3=1+1=2\neq3$ - הריבוי הגאומטרי של 3 (1) קטן מהאלגברי (2).']),
    ],
    ans=r'א. ניתנת ללכסון ($1+2=3$). ב. לא ניתנת ללכסון ($1+1=2\neq3$)')],
'ex11-s8': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - שיקוף, הטלה, סיבוב (שקפים 55-63)',
    q=r'מצאו את הערכים העצמיים והמרחבים העצמיים, ותארו גאומטרית: א. $A=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. ב. $B=\frac12\begin{bmatrix}1&1\\1&1\end{bmatrix}$. ג. הסבירו למה ל-$R=\begin{bmatrix}\cos\alpha&-\sin\alpha\\\sin\alpha&\cos\alpha\end{bmatrix}$, $\alpha\neq k\pi$, אין ערכים עצמיים.',
    steps=[
        (r'א. שיקוף', [
            r'$P_A(x)=x^2-1=(x+1)(x-1)$, $\ Spec(A)=\{1,-1\}$.',
            r'= $V_1$ | $x-y=0$: $\ \operatorname{span}\{(1,1)\}$',
            r'= $V_{-1}$ | $x+y=0$: $\ \operatorname{span}\{(1,-1)\}$',
            r'$A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y\\x\end{pmatrix}$ - שיקוף ביחס לישר $y=x$.']),
        (r'ב. הטלה', [
            r'$P_B(x)=(x-\tfrac12)^2-\tfrac14=x(x-1)$, $\ Spec(B)=\{0,1\}$.',
            r'= $V_1$ | $\operatorname{span}\{(1,1)\}$',
            r'= $V_0$ | $\operatorname{span}\{(1,-1)\}$',
            r'$B\begin{pmatrix}x\\y\end{pmatrix}=\frac12\begin{pmatrix}x+y\\x+y\end{pmatrix}$ - הטלה על הישר $y=x$.']),
        (r'ג. סיבוב', [
            r'$$P_R(x)=(x-\cos\alpha)^2+\sin^2\alpha$$',
            r'$\sin\alpha\neq0$ כש-$\alpha\neq k\pi$, ולכן $P_R(x)>0$ לכל $x$ - אין שורשים, $Spec(R)=\varnothing$.',
            r'גאומטרית: $R$ מסובב כל וקטור בזווית $\alpha$, ולכן אף וקטור לא נשאר על הישר שלו.']),
    ],
    ans=r'א. $\{1,-1\}$ - שיקוף ביחס ל-$y=x$. ב. $\{0,1\}$ - הטלה על $y=x$. ג. $P_R>0$, אין שורשים - $Spec=\varnothing$')],
'ex11-s9': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - פרק 3: שאלות וכדאי לזכור (שקפים 66-72)',
    q=r'נכון או לא נכון? א. $A\sim B\Rightarrow\det A=\det B$. ב. $A\sim B\Rightarrow tr\,A=tr\,B$. ג. $tr\,A=tr\,B\Rightarrow A\sim B$. ד. $rank\,A=rank\,B\Rightarrow A\sim B$.',
    steps=[
        (r'א. נכון', [
            r'$A=P^{-1}BP$:',
            r'$$\det A=\det(P^{-1}\cdot BP)=\det(BP\cdot P^{-1})=\det B$$']),
        (r'ב. נכון', [
            r'$$tr\,A=tr(P^{-1}\cdot BP)=tr(BP\cdot P^{-1})=tr\,B$$',
            r'השתמשנו ב-$tr(MN)=tr(NM)$.']),
        (r'ג. לא נכון', [
            r'$A=\begin{bmatrix}1&2\\0&4\end{bmatrix}$, $\ B=\begin{bmatrix}3&2\\6&2\end{bmatrix}$: $\ tr\,A=tr\,B=5$,',
            r'אבל $\det A=4\neq-6=\det B$ - ולפי א הן לא דומות.']),
        (r'ד. לא נכון', [
            r'$A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $\ B=\begin{bmatrix}1&2\\6&8\end{bmatrix}$: $\ rank\,A=rank\,B=2$,',
            r'אבל $tr\,A=5\neq9=tr\,B$ - ולפי ב הן לא דומות.']),
    ],
    ans=r'א. נכון. ב. נכון. ג. לא נכון. ד. לא נכון')],
'ex11-s10': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - סיכום: דוגמה מלאה (שקפים 84-93)',
    q=r'נתונה $A=\begin{bmatrix}5&4&4\\0&1&0\\-2&-2&-1\end{bmatrix}$. מצאו מטריצה אלכסונית $D$ ומטריצה הפיכה $P$ כך ש-$D=P^{-1}AP$.',
    steps=[
        (r'ערכים עצמיים', [
            r'$$P_A(x)=\begin{vmatrix}x-5&-4&-4\\0&x-1&0\\2&2&x+1\end{vmatrix}=(x-1)\begin{vmatrix}x-5&-4\\2&x+1\end{vmatrix}=(x-1)(x^2-4x+3)=(x-3)(x-1)^2$$',
            r'$Spec(A)=\{1,3\}$.']),
        (r'$V_1$: $(I-A)\vec v=\vec0$', [
            r'$$\begin{bmatrix}-4&-4&-4\\0&0&0\\2&2&2\end{bmatrix}\to\begin{bmatrix}1&1&1\\0&0&0\\0&0&0\end{bmatrix}\ \Rightarrow\ V_1=\operatorname{span}\left\{\begin{pmatrix}1\\0\\-1\end{pmatrix},\begin{pmatrix}0\\1\\-1\end{pmatrix}\right\}$$']),
        (r'$V_3$: $(3I-A)\vec v=\vec0$', [
            r'$$\begin{bmatrix}-2&-4&-4\\0&2&0\\2&2&4\end{bmatrix}\to\begin{bmatrix}1&0&2\\0&1&0\\0&0&0\end{bmatrix}\ \Rightarrow\ V_3=\operatorname{span}\left\{\begin{pmatrix}2\\0\\-1\end{pmatrix}\right\}$$']),
        (r'ניתנת ללכסון, ו-$P$, $D$', [
            r'$\dim V_1+\dim V_3=2+1=3$.',
            r'$$P=\begin{bmatrix}1&0&2\\0&1&0\\-1&-1&-1\end{bmatrix},\qquad D=\begin{bmatrix}1&0&0\\0&1&0\\0&0&3\end{bmatrix}$$']),
    ],
    ans=r'$P=\begin{bmatrix}1&0&2\\0&1&0\\-1&-1&-1\end{bmatrix}$, $\ D=\operatorname{diag}(1,1,3)$')],
'ex11-s11': [dict(
    src=r'מצגת מטריצה ניתנת ללכסון - תרגיל שאלה 2: חזקות של מטריצה (שקפים 97-100)',
    q=r'נתונה $A=\begin{bmatrix}-1&6\\-3&8\end{bmatrix}$ (עם $Spec(A)=\{2,5\}$). חשבו $A^{11}$.',
    steps=[
        (r'וקטורים עצמיים', [
            r'$$\lambda=2:\ \begin{bmatrix}3&-6\\3&-6\end{bmatrix}\Rightarrow 3x-6y=0\Rightarrow v_1=\begin{pmatrix}2\\1\end{pmatrix}$$',
            r'$$\lambda=5:\ \begin{bmatrix}6&-6\\3&-3\end{bmatrix}\Rightarrow x-y=0\Rightarrow v_2=\begin{pmatrix}1\\1\end{pmatrix}$$']),
        (r'$P$, $D$ ו-$P^{-1}$', [
            r'$$P=\begin{bmatrix}2&1\\1&1\end{bmatrix},\quad D=\begin{bmatrix}2&0\\0&5\end{bmatrix},\quad P^{-1}=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$$']),
        (r'$A^{11}=PD^{11}P^{-1}$', [
            r'$$A^{11}=\begin{bmatrix}2&1\\1&1\end{bmatrix}\begin{bmatrix}2^{11}&0\\0&5^{11}\end{bmatrix}\begin{bmatrix}1&-1\\-1&2\end{bmatrix}=\begin{bmatrix}2^{12}&5^{11}\\2^{11}&5^{11}\end{bmatrix}\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$$',
            r'$$=\begin{bmatrix}2^{12}-5^{11}&-2^{12}+2\cdot5^{11}\\2^{11}-5^{11}&-2^{11}+2\cdot5^{11}\end{bmatrix}$$']),
    ],
    ans=r'$A^{11}=\begin{bmatrix}2^{12}-5^{11}&-2^{12}+2\cdot5^{11}\\2^{11}-5^{11}&-2^{11}+2\cdot5^{11}\end{bmatrix}$')],
}
