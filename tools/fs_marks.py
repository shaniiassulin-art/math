# -*- coding: utf-8 -*-
"""מדגיש בשלבי הפתרון (הכלליים ושל כל שאלה) כל שורה שהנוסחה או המשפט שבה מופיעים בדף הנוסחאות של המבחן.
RULES: (עמוד בדף, הסעיף בדף, ביטוי חיפוש על השורה בכתיב שטוח). נבנה מול files/formulas.pdf של כל קורס, ונבדק שורה-שורה.
שימו לב: sin²+cos²=1 וההגדרה של אינטגרל מוכלל כגבול לא מופיעים בדף, ולכן לא מסומנים."""
import re

_V = r'\(?[^()=/|]{1,9}?\)?'
RULES = {
 'C': [
  (1, 'I. גבולות מיוחדים', r'sin\(?([^()=/]{1,8}?)\)?/\(?\1\)?(?![\w²³]).*(→ ?1|=1\b)|lim[^=]*sin\(?([^()=/]{1,8}?)\)?/\(?\3\)?=1|ln\(1\+([^()=/]{1,8}?)\)/\(?\4\)?.*(→ ?1|=1\b)|\(1\+[^=]{1,14}\).{0,12}(=|→) ?e(?!\w)|הגבול המיוחד|גבול מיוחד|גבולות מיוחדים|התבנית של e'),
  (1, '1. משפט ערך הביניים', r'ערך הביניים'),
  (1, '2. משפט ויירשטראס', r'ויירשטראס'),
  (1, '3. כללי גזירה', r"כלל ה?(מנה|מכפלה)|נגזרת של (מכפלה|מנה)|\((u|f)(·)?(v|g)\)′=|\((u|f)/(v|g)\)′="),
  (1, '4. כלל השרשרת', r'שרשרת'),
  (1, '5. נגזרת של פונקציה הפוכה', r'\([fg]⁻¹\)′|נגזרת (של )?ה?(פונקציה )?ה?הפוכה'),
  (1, '6. משפט פרמה', r'פרמה'),
  (1, '7. משפט לגרנז׳ (והמקרה הפרטי: רול)', r"לגראנז|לגרנז|משפט רול|תנאי רול|לפי רול|\bרול\b"),
  (1, '8. כלל לופיטל', r'לופיטל'),
  (1, '10. מונוטוניות', r"[a-zA-Z]′(?!′).*[<>] ?0.*(עולה|יורדת)|(עולה|יורדת).*[fghGF]′(\([^)]*\))? ?[<>] ?0|[a-zA-Z]′(\([a-z]\))?[=:].*(עולה|יורדת)|ל-f′ - חיובית"),
  (1, '11. קמירות וקעירות', r'קמור|קעור|קמירות|קעירות'),
  (1, '12. נקודת פיתול', r'פיתול'),
  (1, '14. אסימפטוטה משופעת / אופקית', r'אסימפטוטה (משופעת|אופקית)|אסימפטוטות (משופעות|אופקיות)|משופעת'),
  (1, '15. משוואת הישר המשיק', r'משוואת ה?(ישר ה)?משיק|y=f\(\w[₀₁]?\)\+f′'),
  (2, '16. אינטגרציה בחלקים', r'בחלקים|∫ ?udv|∫ ?u dv'),
  (2, '16. אינטגרציה בהצבה', r'הצבה(?! (נותנת|ופירוש))(?<!- הצבה)|(^|[ ,←])d[tu]='),
  (2, '17. המשפט היסודי', r'המשפט היסודי'),
  (2, '18. נוסחת ניוטון-לייבניץ', r'ניוטון|\]_|F\(b\)−F\(a\)'),
  (2, '19. גזירת אינטגרל עם גבולות משתנים', r"גבולות משתנים|f\(h\(x\)\)|d/dx ?\(?∫"),
  (2, '20. אורך קשת', r"√\(1\+\(?[yf]′|אורך (ה)?(קשת|עקומה)"),
  (2, '21. מבחן ההשוואה הראשון', r'מבחן ההשוואה(?! ה?(גבולי|שני))'),
  (2, '22. מבחן ההשוואה הגבולי', r'השוואה ה?(גבולי|שני)|ההשוואה ה?(גבולי|שני)'),
  (2, '23. האינטגרל של 1/xᵖ', r'p ?> ?1|1/x\^?ᵖ|1/x\^p'),
  (2, 'VIII. נוסחאות טריגונומטריות', r"(sin|cos)² ?[^=+]{0,8}=\(?1 ?[−+] ?cos(?!²)|sin\(?2\w\)?=2sin|cos\(?2\w\)?=cos²|(sin|cos)\(?\w+\)?(sin|cos)\(?\w+\)?=1/2|(tan|cot)\(?\w+\)?=(sin|cos)\(?\w+\)?/(sin|cos)|(sin|cos)\(−\w\)=|1\+tan²|(cos|sin)\w+[−+](cos|sin)\w+=−?2|זווית כפולה|מכפלה לסכום"),
  (3, 'VIII. ערכים של זוויות מיוחדות', r'(^|[ ,=←])(sin|cos|tan)\(?π/[2346]\)?='),
  (3, 'IX. טבלת הנגזרות', r'\((sin|cos|tan|cot|arctan|arcsin|ln)\|?\w{1,2}\|?\)′=|\([ea]\^?ˣ\)′='),
  (3, 'IX. טבלת האינטגרלים', r'∫ ?(sin|cos)\w ?d\w=|∫ ?eˣ ?dx=|∫ ?dx/x=|∫ ?1/x ?dx=|∫ ?x[ⁿᵃ].{0,3}dx=|∫ ?d[xu]/\(?(a²\+[xu]²|[xu]²\+a²)\)?='),
 ],
 'A': [
  (1, '1. מטריצה משוחלפת', r'\([A-Z]{2,3}\)\^?[tᵗ]=|\([A-Z]\+[A-Z]\)\^?[tᵗ]=|\([λαk]A\)\^?[tᵗ]='),
  (1, '2. עקבה', r'tr\(?(AB|A\+B|[λαk]A|A\^?[tᵗ])\)?='),
  (1, '3. מטריצה הפיכה', r'\([A-Z]{2,3}\)⁻¹=|\([λαk]A\)⁻¹=|שקולת[- ]שורה ל'),
  (1, '3. חישוב A⁻¹ בעזרת adj', r'A⁻¹=1/\(?det ?\(?A\)?\)? ?·? ?adj|A⁻¹=.{0,12}adj'),
  (1, '4. דטרמיננטה', r'det\(?(AB|[A-Z]{2}|[λαk0-9]+A|A\^?[tᵗ]|Aⁿ)\)?=|det\(A⁻¹\)=1/|det ?\(?A?\)? ?≠ ?0'),
  (1, '5. דרגה ומשפט המימדים', r'משפט המימדים|dim ?\(?Null.{0,10}=|rank ?\(?A\)? ?\+|n ?= ?dim|rank\(?A\)?=dim'),
  (1, '7. המספר המרוכב הצמוד', r'([zω])[₁₂]? ?[−+] ?\1̄ ?= ?0|הצמוד של (סכום|מכפלה|מנה)|צמוד של (סכום|מכפלה|מנה)'),
  (1, '8. מודול של מספר מרוכב', r'([zωu])[₁₂]? ?·? ?\1̄ ?= ?\|\1|\|[zωu]\|² ?= ?[zωu] ?·? ?[zωu]̄|\|[zωa][^|]{0,6}\|=√\((a²|x²)|\|z₁·?z₂\|=|\|z₁/z₂\|=|\|z₁\|/\|z₂\|'),
  (1, '9. הצגה קוטבית', r'r=√\(a²|r=\|z\||tanθ=b/a|z=re\^|=re\^\(?iθ|r\(cosθ\+isinθ\)|a=rcosθ|b=rsinθ|הצגה קוטבית:|arg\(z₁'),
  (1, '9. נוסחת דה-מואבר', r'מואבר|cos\(?nθ\)?\+isin'),
  (1, '9. n הפתרונות של zⁿ = w', r'(2πk|2kπ)\)?/|πk/2|n פתרונות'),
  (1, '10. תת-מרחב וקטורי', r'(תת[- ]מרחב|תמ"ו).*(סגור|0∈|מכיל את 0|וקטור האפס)|סגור(ה)? לחיבור|סגירות ל'),
  (2, '11. לכסון', r'פולינום ה?אופייני|det\([λx]I(ₙ|_n)?−A\)|P⁻¹AP|ניתנת ללכסון אם|D=P'),
 ]}
_C = {k: [(p, w, re.compile(rx)) for p, w, rx in v] for k, v in RULES.items()}


# ניסוחים שנראים כמו נוסחה מהדף אבל לא משתמשים בה: "שרשרת" של הרכבה (לא גזירה), הצבת מספר במציאת A,B, ו-sin²+cos²=1 שלא בדף
_NOT = re.compile(r'^(מבינים את )?השרשרת$|הצבה חכמה|הגבול המיוחד לא רלוונטי|sin²x=1−cos²x')


def find(k, t):
    """הסעיפים בדף הנוסחאות שמופיעים בשורה t (עד שניים)"""
    t = re.sub(r'\s+', ' ', t).strip()
    out = []
    if _NOT.search(t): return out
    for p, w, rx in _C[k]:
        if rx.search(t) and (p, w) not in out: out.append((p, w))
    return out[:2]


# ---------------------------------------------------------------- הזרקה לעמוד
_EL = re.compile(r'<div class="(?:fl-f|formula|kv-v)[^"]*">.*?</div>|<span class="tline">.*?</span><!--/t-->|<span class="mline">.*?</span>', re.S)
_REG = re.compile(r'(<ol class="steps">.*?</ol>|<div class="sample-sol"[^>]*>.*?<div class="sol-ans)', re.S)
_CHIP = re.compile(r'<!--fss-->.*?<!--/fss-->', re.S)
_TAG = re.compile(r'<button type="button" class="fs-tag".*?</button>', re.S)
_cache = {}


def strip(page):
    return re.sub(r'<!--fu-->.*?<!--/fu-->', '', _TAG.sub('', page), flags=re.S).replace(' in-fs"', '"')


def _flat(h):
    if h not in _cache:
        from bs4 import BeautifulSoup
        import plan
        _cache[h] = re.sub(r'\s+', ' ', plan._lin(BeautifulSoup(h, 'html.parser'))).strip()
    return _cache[h]


def _tag(items):
    import html as H
    return ''.join(f'<button type="button" class="fs-tag" data-fs-page="{p}" data-fs-what="{H.escape(w, quote=True)}">📄 בדף הנוסחאות: {H.escape(w)}</button>' for p, w in items)


def _solution(site, x, h):
    """פתרון של שאלה: הנוסחה עצמה בראש השלב שמשתמש בה (fs_use), והשורה שמשתמשת בה מודגשת"""
    import fs_use
    from bs4 import BeautifulSoup
    k, out, i, seen = 'C' if site == 'calculus-1' else 'A', [], -1, set()
    for st in re.split(r'(?=<div class="sol-step">)', h):
        if st.startswith('<div class="sol-step">'):
            i += 1
            ids = fs_use.step_ids(site, x, i, BeautifulSoup(st, 'html.parser').select_one('.sol-step'))
            if ids:
                st = _EL.sub(lambda m: re.sub(r'class="([^"]*)"', r'class="\1 in-fs"', m.group(0), count=1) if find(k, _flat(m.group(0))) and not m.group(0).startswith('<span class="tline') else m.group(0), st)
                us = fs_use.uses(site, x, i) or [(j, 0, '') for j in ids]
                T = re.search(r'<div class="sol-title">', st); t0 = next(c[1] for c in fs_use.kids(st, T.start(), len(st)))      # סוף כותרת השלב
                D = re.match(r'(?:\s|<!--.*?-->)*<div class="ls-d">', st[t0:]); t0 += D.end() if D else 0
                put = {}
                for j, sb, note in us:      # ממש לפני השורה שמציבה בנוסחה, בתוך התת-שלב שמשתמש בה
                    a, z = t0, len(st)
                    if sb:
                        S = [c for c in fs_use.kids(st, t0, len(st)) if 'class="ls-sub"' in c[2]]; assert sb <= len(S), (site, x, i, sb)
                        a, z = S[sb - 1][1], S[sb][0] if sb < len(S) else len(st)
                    put.setdefault(fs_use.place(k, st, a, z, j), []).append((j, note))
                for p in sorted(put, reverse=True):
                    st = st[:p] + fs_use.block(site, x, i, [u[0] for u in put[p]], put[p], seen) + st[p:]
                seen |= {u[0] for u in us}
        out.append(st)
    return ''.join(out)


def _region(k, h, site=None):
    sm = re.match(r'<div class="sample-sol"[^>]*id="([\w.-]+)-sol"', h)
    if sm: return _solution(site, sm[1], h)
    # כפתורי "בשלב הזה - דף הנוסחאות" הופכים להדגשה של השורה שלפניהם
    want = {}
    def chip(m):
        want.setdefault(m.start(), re.findall(r'data-fs-page="(\d+)" data-fs-what="([^"]*)"', m.group(0))); return '\x07' * 1
    h = _CHIP.sub(chip, h)
    want = list(want.values())
    # שלב = מ-<li או מ-sol-step ועד הבא
    out = []
    for st in re.split(r'(?=<li[ >])|(?=<div class="sol-step">)', h):
        seen, n = set(), st.count('\x07')
        todo = [(int(p), w.replace('&#x27;', "'").replace('&quot;', '"')) for _ in range(n) for p, w in want.pop(0)]
        st = st.replace('\x07', '')
        num = lambda w: re.match(r'(\w+)\.', w).group(1) if re.match(r'(\w+)\.', w) else w
        def el(m):
            x = m.group(0); f = find(k, _flat(x))
            if not f: return x
            new = [i for i in f if num(i[1]) not in seen]; seen.update(num(i[1]) for i in f)
            x = re.sub(r'class="([^"]*)"', r'class="\1 in-fs"', x, count=1)
            t = _tag(new)
            if not t: return x
            return x.replace('</span><!--/t-->', t + '</span><!--/t-->') if x.startswith('<span class="tline') else re.sub(r'^(<[^>]*>)', lambda q: q.group(1) + t, x, count=1)
        st = _EL.sub(el, st)
        left = [i for i in todo if num(i[1]) not in seen]
        if left:      # שלב שממופה לדף ואין בו שורה שזוהתה - מדגישים את השורה הראשונה שלו
            st = re.sub(r'<span class="tline( in-fs)?">(.*?)</span><!--/t-->', lambda q: '<span class="tline in-fs">' + q.group(2) + _tag(left) + '</span><!--/t-->', st, count=1, flags=re.S)
        out.append(st)
    return ''.join(out)


def mark(k, page, site):
    return _REG.sub(lambda m: _region(k, m.group(0), site), strip(page))
