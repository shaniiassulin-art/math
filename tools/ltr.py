# -*- coding: utf-8 -*-
"""ביטויים מתמטיים בתוך משפט בעברית: מזהה כל ביטוי (|z|=1, f(x)=a, det(kA)) כדי לקבע לו כיוון משמאל לימין.
בלי זה הדפדפן מעביר סוגריים וסימני ערך מוחלט לצד הלא נכון. אותו כלל גם ב-plan_assets.html (ltrRuns) לקובץ להדפסה."""
import html, re

_RUN = re.compile(r"(?:[^\u0590-\u05FF\u2190-\u21FF\u2600-\U0010FFFF\"“”·?!:;]|(?<=\S)·(?=\S))+")
_PAIR = {')': '(', ']': '['}


def runs(t):
    """[(התחלה, סוף)] של הביטויים"""
    out = []
    for m in _RUN.finditer(t):
        a = m.start()
        for part in re.finditer(r'(?:[^,]|,(?! ))+', m.group(0)):
            s, e = a + part.start(), a + part.end()
            while True:
                s0, e0 = s, e
                while s < e and t[s] in " -–,.'׳": s += 1
                if s > 0 and t[s - 1] == '-' and s < e and t[s].isdigit() and (s < 2 or t[s - 2] in ' (='): s -= 1    # מינוס של מספר
                while e > s and t[e - 1] in " -–,.'": e -= 1
                st, bad = [], []
                for i in range(s, e):
                    if t[i] in '([': st.append(i)
                    elif t[i] in ')]':
                        if st and t[st[-1]] == _PAIR[t[i]]: st.pop()
                        else: bad.append(i)
                if bad and bad[-1] == e - 1: e -= 1
                elif bad and bad[0] == s: s += 1
                elif st and st[0] == s: s += 1
                elif st and st[-1] == e - 1: e -= 1
                elif bad or st: s = e; break
                if (s, e) == (s0, e0): break
            x = t[s:e]
            if re.search(r'[A-Za-zΑ-ωℂℝ√∞]', x) and re.search(r'[^A-Za-z0-9 ]', x): out.append((s, e))
    return out


def bdi(t):
    """טקסט רגיל -> HTML שבו כל ביטוי עטוף ב-<bdi dir="ltr">"""
    res, p = '', 0
    for s, e in runs(t):
        res += html.escape(t[p:s], quote=True) + '<bdi dir="ltr">' + html.escape(t[s:e], quote=True) + '</bdi>'; p = e
    return res + html.escape(t[p:], quote=True)


if __name__ == '__main__':
    for x in ['נתון |z|=1 (או z בחזקה שווה למספר בעל ערך מוחלט 1)', 'תנאי שקובע צורה ל-z: למשל Re(z)=Im(z)', 'משוואות עם det(kA), det(A בחזקת -1) ו-det(adj A)',
              'פרמטר כך שהפולינום יתחלק ב-(x-a) בלי שארית', 'משוואות מטריציוניות: BX=A, XB=A, ו-X בשני הצדדים', 'מה עושה כפל במטריצת תמורה (SA ו-AS)', 'השתמשי ב-|u|²=uū לכל צד.',
              'כש-x שואף ל-0: הצורה (1+u) בחזקת 1 חלקי u', 'מספר הפתרונות של f(x)=a לפי הפרמטר', 'הוצאת גורם (הצבה)', 'למשל |z−w₁|=|z−w₂| אומר ש-z באותו מרחק']:
        print(re.sub('<.?bdi[^>]*>', lambda m: '⟦' if '/' not in m.group(0) else '⟧', bdi(x)))
