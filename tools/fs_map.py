# -*- coding: utf-8 -*-
"""באיזה שלב בדיוק משתמשים בכל נוסחה מדף הנוסחאות - כל שאלות החובה, אחרי מעבר ידני על כל שלב (27.12).
הכלל: הנוסחה מופיעה רק בשלב שבו היא באמת מוצבת, ולא בשלב שרק מזכיר אותה.
שאלה #שלב: מזהה מ-fs_use.CAT | @n = מתחת לכותרת של תת-שלב n | ~ מה מציבים בה כאן.  שאלה שמופיעה כאן (גם בלי שלבים) - רק מה שכתוב כאן."""

A = r'''
ex1-s1 #3 mod_def #4 mod_conj
ex1-s2-q3 #1 mod_conj @2 ~ במקום $z$ שמים את המכנה, $1+i$
ex1-s2
ex1-s3 #2 mod_conj ~ במקום $z$ שמים את המכנה, $7-3i$
ex1-s3-q3 #2 mod_conj ~ במקום $z$ שמים את המכנה, $8-6i$
ex1-s4-q3
ex1-s4
ex1-s6
ex1-s6-q2
ex1-s7 #2 mod_quot ; mod_prod #3 mod_def
ex1-s7-q2 #1 mod_prod #2 mod_def
ex1-s7-q3 #4 mod_quot ; mod_prod ; mod_def
ex1-s7-q4 #4 mod_quot ; mod_prod #5 mod_def
ex1-s7-q5 #3 mod_def
ex1-s8 #1 conj_im @1 ~ במקום $z$ שמים $\omega$ #2 conj_quot @1 ; conj_sum @1
ex1-s8-q2 #1 mod_prod @1 ~ כופלים את $z$ בעצמו 5785 פעמים ; mod_conj @2 #3 conj_im @1 ~ במקום $z$ שמים את כל השבר ; conj_quot @2 ; conj_sum @2
ex1-s8-q3 #1 conj_re @1 ~ במקום $z$ שמים $\omega$ #2 conj_quot @1 ; conj_sum @1 ; conj_prod @1 ~ עבור $iz$ #5 mod_conj @1
ex1-s8-q4
ex1-s8-q5 #1 conj_sum @1 ~ הצמוד של $z-i$, איבר איבר ; mod_conj @2 ~ במקום $z$ שמים $z-i$ #2 mod_conj @2 ~ עכשיו עם $z$ עצמו: $z\overline z$ הופך ל-$|z|^2$ #4 conj_quot @1 ; conj_sum @1 ; conj_prod @1 ~ עבור $iz$ #5 conj_re @1 ~ במקום $z$ שמים את כל השבר #6 mod_conj @1 ~ $z\overline z$ הופך ל-$|z|^2$
ex1-s8-q6 #1 conj_im @1 ~ במקום $z$ שמים $\omega$ ; conj_quot @2 ; conj_sum @2
ex1-s9 #1 mod_conj ~ פעמיים: עם $z+1$ ועם $z-1$ ; conj_sum #3 conj_im
ex1-s9-q2 #1 mod_conj ~ פעמיים: עם $1+iz$ ועם $1-iz$ ; conj_sum ; conj_prod ~ עבור $iz$ #4 conj_re
ex1-s9-q3 #2 mod_def
ex1-s9-q4 #1 conj_sum @2 ~ הצמוד של $z-i$, איבר איבר ; mod_conj @3 ~ במקום $z$ שמים $z-i$ #2 mod_conj @2 ~ עכשיו עם $z$ עצמו: $z\overline z$ הופך ל-$|z|^2$
ex1-s11-q2 #2 mod_def
ex1-s11
ex1-s11-q3
ex1-s12-q3 #1 pol_r #2 pol
ex1-s12 #2 pol_r #3 pol_t #5 pol
ex1-s13 #1 pol_r @1 ; pol_t @2 #2 moivre @1 ~ $n=7$ #3 pol @2
ex1-s13-q3 #1 pol_r ; pol_t #2 moivre ~ $n=-6$ #3 pol
ex2-s1 #1 pol @2 #2 pol @1 ; arg_p @2 #3 roots @1 ~ $n=4$, $\rho=16$, $\alpha=4\pi/7$
ex2-s1-q3 #1 pol @1 #2 roots @1 ~ $n=3$, $\rho=27$, $\alpha=\pi$ #3 pol @2
ex2-s2 #3 pol_r @1 ; pol_t @3 #4 roots @1 ~ $n=4$, $\rho=2\sqrt3$, $\alpha=-\pi/3$
ex2-s2-q2 #2 pol @3 #3 roots @1 ~ $n=4$, $\rho=81$, $\alpha=-\pi/2$
ex2-s3 #2 pol_r @1 ; pol_t @1 #3 mod_quot @1 ; arg_q @2 #4 roots @1 ~ $n=6$, $\rho=2^{-1/2}$, $\alpha=-7\pi/12$
ex2-s3-q3 #1 pol_r @1 ; pol_t @1 ; moivre @2 ~ $n=5$, $\theta=-\pi/3$ #2 roots @1 ~ $n=3$, $\rho=32$, $\alpha=\pi/3$
ex3-s1
ex3-s2
ex4-s1
ex4-s1-q2 #4 t_prod @2
ex4-s2
ex4-s3
ex4-s5 #2 tr_def @1
ex4-s5-q2
ex4-s6 #2 t_prod @1 ; t_sum @2 ; t_lam @2 #3 t_prod @2 #4 t_prod @2 ~ במקום $B$ שמים $A^t$
ex5-s1 #3 tr_def @1
ex5-s2
ex5-s3
ex5-s3-q2
ex5-s4
ex5-s5 #1 det_thm @1
ex6-s1
ex6-s1-q2 #3 t_prod @1 ~ במקום $A$ שמים $A^t$, ובמקום $B$ שמים $A$ ; t_lam @1 ~ $\lambda=1/8$ ; inv_t @2
ex6-s3
ex6-s3-q2
ex6-s4 #3 inv_row @1
ex6-s4-q2 #3 inv_row @2
ex6-s5 #1 inv_row @3
ex7-s1
ex7-s1-q2
ex7-s2 #2 det_t @1
ex7-s3 #1 det_prod @2 ; det_lam @2 ~ $\lambda=2$, $n=3$ ; det_inv @2
ex7-s3-q2 #2 det_prod @1 ~ שתי המטריצות הן $A$ ; det_lam @2 ~ $\lambda=4$, ובמקום $A$ שמים $I$
ex7-s4 #2 inv_row @1 ; det_thm @2 #3 det_thm @2
ex7-s5 #3 adj @1
ex7-s6
ex7-s6-q2
ex8-s1 #2 sub2 @1 ; sub1 @2 ~ $x,y$ הם שני פולינומים מ-$U$ #3 sub1 @3 ~ בודקים רק חיבור, כלומר $\lambda=1$ #4 sub2 @1
ex8-s3 #1 sub2 @1 ; sub1 @2 ; tr_sum @2 ; tr_lam @2 #2 sub2 @1 #3 sub1 @2 ~ בודקים רק כפל במספר, כלומר $y=0$
ex9-s1
ex9-s1-q2
ex9-s2
ex9-s2-q2
ex9-s4
ex9-s5 #3 det_thm
ex9-s6 #1 det_thm @2
ex9-s6-q2 #2 det_thm @1
ex9-s7 #2 det_thm @2 ~ כאן הדטרמיננטה 0, ולכן לא הפיכה
ex9-s7-q2
ex10-s1 #1 det_thm @2
ex10-s2
ex10-s2-q2
ex10-s3 #3 rank_def ~ $V$ הוא מרחב העמודות, ולכן הממד שלו הוא הדרגה
ex10-s4
ex10-s5 #1 rank_def @3 #2 det_thm @1 ~ כאן מחפשים דטרמיננטה 0
ex10-s5-q2
ex10-s6
ex11-s1 #2 det_thm ; rank_reg ~ $n=3$ #3 det_thm @1 ; rank_reg @1 ~ כאן $A$ לא הפיכה, ולכן הדרגה קטנה מ-3
ex11-s1-q2 #2 det_thm @1 ; rank_reg @1 ~ $n=3$ ; null @2 ~ $n=3$ #3 null @2 ~ $n=3$
ex11-s1-q3 #1 rank_row @1 #2 null @2 ~ $n=4$ #3 null @2 ~ $n=4$
ex11-s2
ex11-s2-q2 #1 rank_prod @1 ~ במקום $B$ שמים $A$ #3 rank_reg @1 ~ $n=3$ ; det_thm @1 ; det_prod @2 ~ במקום $B$ שמים $A$ #6 det_t @1 ; det_lam @1 ~ $\lambda=-1$, $n=3$
ex11-s2-q3 #2 rank_def #3 null ~ $n$ הוא מספר העמודות, 3
ex11-s3 #1 pa @1 #2 dg ~ $n=3$ #3 vl @1 ~ $\lambda=3$ #4 vl @1 ~ $\lambda=4$
ex11-s3-q2 #1 ev #2 vl @1 ~ $\lambda=1$ ; dg @2 ~ $n=3$ #3 pa @1 #4 vl @1 ~ $\lambda=-1$ #5 vl @1 ~ $\lambda=2$ ; dg @2 ~ $n=3$
ex11-s3-q3 #1 pa @1 #2 vl @1 ~ $\lambda=1$ #3 vl @1 ~ $\lambda=-1$ ; dg @2 ~ $n=3$ #4 ev @1 ; vl @2 ~ $\lambda=2$ ; dg @2 ~ $n=2$
ex11-s3-q4 #1 pa @4 #3 dg @2 ~ $n=3$
ex11-s4 #1 pa @1 #2 dg ~ $n=3$ #3 vl @1 ~ $\lambda=3$ ; dg @2 ~ $n=3$ #4 vl @1 ~ $\lambda=-1$ ; dg @2 ~ $n=3$
ex11-s4-q2 #1 ev @1 ; dg @2 ~ $n=2$ #2 vl @1 ~ $\lambda=1$ ; dg @2 ~ $n=2$
ex11-s4-q3 #1 ev @1 ; dg @2 ~ $n=3$ #2 vl ~ $\lambda=1$ ; dg ~ $n=3$ #3 vl ~ $\lambda=-1$ ; dg ~ $n=3$
ex11-s5 #2 dg @2 ~ $n=3$ #3 dg @2 ~ $n=3$ #4 dg @1 ~ $n=3$ #5 ev @1 ~ $\lambda=0$ ; det_thm @1
ex11-s5-q2 #2 dg @2 ~ $n=3$
ex11-s5-q3 #2 dg @2 ~ $n=3$
ex11-s6 #1 t_sum @1 ; det_t @2 ~ במקום $A$ שמים $xI-A$ ; pa @2
ex11-s6-q2 #3 det_prod @2 ; ev @2 ~ $\lambda=0$, עם המטריצה $BA$
'''

C = r'''
ex1-s1-q2
ex1-s1
ex1-s1-q3
ex1-s2
ex1-s2-q3
ex1-s4
ex1-s4-q2
ex1-s4-q3 #2 psin
ex1-s5 #4 a90
ex1-s7
ex1-s7-q3
ex1-s9
ex1-s10
ex1-s11
ex1-s18 #3 a90
ex1-s19
ex2-s1
ex2-s1-q3
ex2-s2
ex2-s2-q2
ex2-s8
ex2-s8-q2
ex2-s12
ex3-s1
ex3-s1-q3
ex3-s2
ex3-s2-q2
ex3-s2-q3
ex3-s3
ex3-s3-q2
ex3-s3-q3
ex3-s3-q4
ex3-s3-q5
ex3-s3-q6
ex3-s3-q7
ex3-s3-q8
ex3-s3-q9
ex3-s4
ex3-s4-q2
ex3-s4-q3
ex3-s5
ex3-s5-q2
ex3-s6
ex3-s7
ex3-s9
ex3-s9-q3
ex3-s10
ex3-s10-q2
ex3-s10-q3
ex3-s12
ex3-s12-q2
ex3-s12-q3
ex3-s14
ex4-s1 #3 sin @1 ~ פעם אחת עם $\alpha x$, ופעם אחת עם $\beta x$
ex4-s1-q2 #1 tg @1 ~ $\alpha=2x$ #3 sin @1 ~ פעם אחת עם $2x$, ופעם אחת עם $5x$ ; a0 @2
ex4-s1-q3 #2 sin @1 ~ פעם אחת עם $3x$, ופעם אחת עם $2x$
ex4-s1-q4 #1 tg @1 ~ $\alpha=kx$ #2 sin @1 ~ במקום $x$ שמים $kx$ ; a0 @1
ex4-s2 #4 a0 @1
ex4-s3 #2 sin @1 ~ פעם אחת עם $2x$, ופעם אחת עם $4x$
ex4-s3-q2
ex4-s4 #3 sin @2 ~ במקום $x$ כתוב $t$
ex4-s5
ex4-s5-q3
ex4-s6
ex4-s7
ex4-s7-q3
ex4-s8 #4 ei @1 ~ ה-$a$ הוא הגבול שחישבנו בשלב 3
ex4-s8-q2 #3 ei @1 ~ ה-$a$ הוא הגבול שחישבנו בשלב 2
ex4-s8-q3 #3 ei @1 ~ ה-$a$ הוא הגבול שחישבנו בשלב 2
ex4-s8-q4 #3 ei @1 ~ ה-$a$ הוא הגבול שחישבנו בשלב 2
ex4-s8-q5 #3 ei @1 ~ ה-$a$ הוא הגבול שחישבנו בשלב 2
ex4-s8-q6 #2 ei @1 ~ ה-$a$ הוא הגבול שחישבנו בשלב 1
ex4-s9
ex4-s9-q3
ex4-s10 #3 e0 @1 ~ במקום $x$ שמים $2\sin x$, ואז $a=1$ ; sin @2
ex4-s10-q2 #3 e0 @1 ~ במקום $x$ שמים $3x$, ואז $a=1$
ex4-s10-q3 #3 e0 @1 ~ במקום $x$ שמים $-2x$, ואז $a=1$
ex4-s11 #2 sin @2
ex4-s11-q2
ex4-s11-q3 #2 sin @1
ex4-s11-q4 #2 a0 @2
ex4-s11-q5
ex4-s11-q6
ex4-s11-q7
ex4-s11-q8
ex4-s12
ex5-s1 #3 ivt @1 ~ $f$ היא $P$, ו-$t=0$ כי מחפשים שורש
ex5-s1-q2 #2 a90 @1 ; a0 @1 #3 ivt @1 ~ $t=0$ כי מחפשים שורש
ex5-s2 #1 ivt @3 ~ $f$ היא $F$, ו-$t=0$
ex5-s3 #4 weier @1
ex5-s4 #4 cmc @2 #5 sin @2 ~ במקום $x$ שמים $h/2$
ex5-s5
ex6-s1 #1 d_pow @1 #2 tang @2 ~ $x_0=\sqrt3$, והשיפוע 7 #3 dq @2
ex6-s2 #2 d_pow @1 ~ $\alpha=1/3$ ; dq @2 ; chain @4 #3 d_pow @2 ~ $n=3$ ; d_sin @2 ; chain @3
ex6-s3 #1 chain @2 ; dq @4 ~ $f$ של הדף היא $u$, ו-$g$ של הדף היא $v$
ex6-s4 #1 d_a @1 ~ $a=5$ ; chain @3 #2 d_atan @1 ; chain @3 #3 d_acos @1 ; chain @2
ex6-s7 #2 dp @1 ; d_ln @2 ; chain @2 #3 d_e @1 ; chain @1
ex7-s1 #1 dp @2 ; d_e @2 ; mono @2 #2 fermat @3
ex7-s1-q2 #1 fermat @1
ex7-s2 #1 rolle @1
ex7-s3 #2 d_atan @1 ; lagr @2
ex7-s5 #1 dp @2 ; d_ln @2 #2 mono @1
ex7-s6 #2 d_e @1 ; mono @3
ex7-s7 #2 d_e @1 ; mono @2
ex8-s1 #1 d_pow @1 #2 fermat @1 #3 mono @1 #4 mono @2
ex8-s2 #2 lhop @2 ; d_cos @2 ; sin @3 #3 lhop @2 ; d_ln @2 ; d_pow @2 #4 lhop @3 ; d_ln @3 #5 sin @2 ; lhop @2
ex8-s3 #1 lhop @1
ex8-s4 #1 dp @1 ; d_ln @1 #2 conv @1 ; infl @2
ex8-s5 #1 dp @1 ; d_e @1 #2 mono @1 #3 dp @1 ; conv @2 ; infl @2 #5 lhop @2
ex8-s6 #1 asym @2 #4 asym @1 #5 asym @1 ; a45 @1
ex9-s1 #2 lhop @1 ; d_e @1 ; asym @2 ~ כאן $a=0$ ו-$b=0$ #3 dp @1 ; d_e @1 ; mono @2 #4 dp @1 ; conv @2 ; infl @3
ex9-s2 #1 dq @1 ; d_ln @1 ; mono @2 #2 lhop @2 ; d_ln @2
ex9-s4 #2 dq @1 ; mono @3
ex10-s1 #1 subst @1 #2 i_sin @1 #3 i_sin @2 #4 i_tan @1
ex10-s2 #1 i_pow @2 #2 cos2 @1 ~ $\alpha=2x$ ; i_cos @2 #3 dsin @2 ; i_sin @3 #4 i_atan @2 ~ במקום $x$ שמים $x-2$, ו-$a=3$
ex10-s3 #2 subst @2 ; i_pow @2 ; d_asin @3 #3 dsin @1 ; subst @2 ; i_ln @2
ex10-s3-q3 #1 d_cos @1 ; subst @2 ; i_pow @2 #2 d_ln @1 ; subst @2 ; i_pow @2 #3 subst @2 ; i_e @2
ex10-s4 #2 d_atan @1 ; parts @2 ; i_atan @3 #3 subst @1 #4 d_ln @1 ; parts @2
ex10-s4-q2 #2 i_e @1 ; parts @2 #3 i_cos @1 ; parts @2 ; i_sin @3
ex10-s4-q3 #1 parts @3 #2 parts @2
ex10-s4-q4 #1 subst @1 #2 i_sin @1 ; parts @2 #3 subst @1 #4 i_cos @1 ; parts @2
ex11-s1 #4 i_ln @1
ex11-s2 #3 i_ln @1 ; i_pow @1 ~ $\alpha=-2$
ex11-s3 #3 i_ln @1 ; i_atan @2 ~ $a=2$, ובמקום $x$ שמים $x+1$
ex11-s4 #3 i_ln @1 ; i_atan @2 ~ $a=1$
ex11-s5 #3 i_ln @3 ; i_atan @3 ~ במקום $x$ שמים $x+1/2$ #4 i_ln @1
ex11-s6 #2 subst @1 ; i_pow @2
ex11-s6-q2 #2 subst @2 ; i_ln @3 #3 i_sin @1
ex11-s7 #1 dsin @2 ~ $\alpha=x$ #2 sin2 @1 ~ $\alpha=2x$ #3 i_cos @1
ex12-s1 #2 subst @1 #3 i_pow @1 ; nl @2
ex12-s1-q2 #1 d_atan @1 ; subst @1 ; a45 @2 #2 i_pow @1 ~ $\alpha=1/2$ ; nl @2
ex12-s2 #1 i_tan @1 #2 parts @1 ; a45 @2 ; tg @3 #3 a45s @1 ; nl @1
ex12-s3 #2 i_pow @2 ; nl @2
ex12-s4 #3 i_pow @2 ; nl @2
ex12-s5 #2 i_pow @1 ; nl @2
ex12-s6 #1 ftc @1 ; mono @2 #2 dp @1 ; d_e @1 #3 conv @1 ; infl @1
ex12-s7-q2 #1 ftc @2 ; dp @3 ; lhop @4 #2 lhop @1 ; d_tan @1 ; dp @1
ex12-s7 #2 leib @1 ~ $h(x)=x^2$, $g(x)=0$ #3 lhop @1 ; sin @2 ~ במקום $x$ שמים $x^2$
ex12-s8 #2 i_cos @2 ; i_sin @2 ; nl @3 ; a45s @3 #4 i_pow @2 ; nl @2
ex13-s1-q2 #2 i_ln @1 ; nl @2
ex13-s1 #2 i_pow @1 ~ $\alpha=-3$ ; parts @2 ; nl @3 #3 lhop @1
ex13-s3 #2 cmp1 @1 ; i_atan @2 ~ $a=2$ #3 cmp1 @1 ~ הפוך: אם הקטנה מתבדרת, גם הגדולה ; pint @2 ~ $p=1$
ex13-s4 #2 cmp2 @2 ; pint @3 ~ $p=4$ #3 cmp2 @2 ; pint @3 ~ $p=1$ #4 sin @2 ~ במקום $x$ שמים $1/x$ ; cmp2 @2 ; pint @3 ~ $p=5/2$
ex13-s5 #1 lhop @2 #2 i_e @1 ; parts @2 ; nl @3
'''


def parse(t, known):
    import re
    out = {}
    for ln in t.strip().split('\n'):
        x, _, rest = ln.partition(' '); out[x] = {}
        for p in re.split(r'(?:^|\s)#(?=\d+ )', ' ' + rest.strip())[1:]:
            n, body = p.split(' ', 1); L = []
            for y in body.split(' ; '):
                m = re.fullmatch(r'(\w+)(?: @(\d+))?(?: ~ (.+))?', y.strip()); assert m and m[1] in known, (x, y)
                L.append((m[1], int(m[2] or 0), m[3] or ''))
            assert n not in out[x]; out[x][int(n)] = L
    return out
