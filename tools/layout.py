# -*- coding: utf-8 -*-
"""מסגרת העמוד החדשה של AllMath (Swiss Modernist × Editorial) - שלב אחרון בבנייה, אפשר להריץ שוב ושוב.

מה משתנה במבנה ה-HTML של כל אתר לימוד:
  * הסרגל העליון (בין הסמנים hub:topbar) - לוגו, ניווט בין הקורסים, מקום לשדה החיפוש, חיפוש חכם, תפריט "כלים", רענון.
    במובייל: כפתור ☰ לפתיחת המגירה, וכפתור חיפוש שפותח את המגירה עם שדה החיפוש.
  * סרגל הצד הופך לניווט בלבד: כפתורי החיפוש החכם ומחולל המבחנים עוברים לסרגל העליון (לא נמחקים),
    ובראש המגירה (במובייל) - רשימת הקורסים.
  * כפתור "תוכן עניינים" הצף מוחלף בכפתור ☰ שבסרגל העליון.
  * פתיחת הקורס (#intro): פירורי לחם ושורת הקשר מעל הכותרת.
  * layout.js נטען בכל עמוד (שדה החיפוש: בסרגל העליון במחשב ובמגירה במובייל; תפריט הכלים; ✓ התקדמות מהלוח; הגדלת גרפים).
התוכן, המזהים, הקישורים והסקריפטים הקיימים לא משתנים.
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# שלב האבטיפוס: רק אתר החדו״א. אחרי האישור מוסיפים את שני אתרי האלגברה ואת דף הבית.
SITES = ['calculus-1', 'algebra-solutions', 'algebra-theory']

COURSES = [('calculus-1', 'חדו״א 1', 'חדו״א 1'),
           ('algebra-solutions', 'אלגברה · תרגול', 'אלגברה לינארית · תרגול'),
           ('algebra-theory', 'אלגברה · חומר', 'אלגברה לינארית · חומר')]
TOOLS = {'calculus-1': ['plan', 'files', 'review'], 'algebra-solutions': ['plan', 'files', 'review'],
         'algebra-theory': ['files', 'review', 'shorten']}
TOOL_LABEL = {'plan': '🗓️ לוח למידה', 'files': '📄 קבצי הקורס', 'review': '📝 מבחני חזרה', 'shorten': '✂️ קיצור מצגת'}

SVG_MENU = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
            '<line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>')
SVG_SEARCH = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
              '<circle cx="11" cy="11" r="6.5"/><line x1="16" y1="16" x2="20.5" y2="20.5"/></svg>')
SVG_TOOLS = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8">'
             '<rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/>'
             '<rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/></svg>')
SVG_REFRESH = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
               'stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><polyline points="20 4 20 9 15 9"/></svg>')
LOGO = ('<a class="hub-home am-logo" href="../" aria-label="AllMath - דף הבית">'
        '<svg class="am-logo-mark" viewBox="0 0 40 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M2 18 C7 18 8 5 13 5 S19 19 24 19 S31 6 38 4"/></svg><span class="am-logo-word">AllMath</span></a>')
SVG_GEAR = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>')
SVG_GRID = SVG_TOOLS
SVG_ASK = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M20 11.5a7.5 7.5 0 0 1-7.5 7.5H5l1.6-2.6A7.5 7.5 0 1 1 20 11.5z"/><path d="M10.2 9.6a2.2 2.2 0 1 1 3.2 2c-.7.4-1 .8-1 1.4"/><path d="M12.4 15.4v.01"/></svg>')


def gemini_menu(site):
    """כל מה שקשור ל-Gemini במקום אחד. באתר החומר אין חלון שיחה, ולכן השאלה החופשית נפתחת באתר התרגול"""
    ask = ('<a href="../algebra-solutions/#ask" role="menuitem">שאלה חופשית</a>' if site == 'algebra-theory' else
           '<button type="button" data-ask role="menuitem">שאלה חופשית</button><button type="button" data-talks role="menuitem">השיחות שלי</button>')
    return ('<details class="am-drop am-gem"><summary aria-label="Gemini: עזרה עם תרגיל"><span aria-hidden="true">✨</span><span class="am-lbl">Gemini</span></summary>'
            '<div class="am-drop-menu" role="menu"><button type="button" data-ai-open role="menuitem">העלאת תרגיל</button>' + ask +
            '<a class="am-sep" href="../#key" role="menuitem">הגדרת המפתח</a></div></details>')


HOME_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linejoin="round"><path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/></svg>')
EXAM_SIDEBAR = '<button type="button" class="exam-open-btn" data-exam-open>📝 מחולל מבחנים</button>'
AI_SIDEBAR = '<button type="button" class="ai-open-btn" data-ai-open>✨ חיפוש חכם - העלאת תרגיל</button>'


def courses_nav(cur, cls, short=True):
    out = f'<nav class="{cls}" aria-label="קורסים">'
    for slug, s, full in COURSES:
        here = ' aria-current="page"' if slug == cur else ''
        out += f'<a href="../{slug}/"{here}>{s if short else full}</a>'
    return out + '</nav>'


def courses_menu(cur, rel='../'):
    """"קורסים ▾" - תפריט נפתח עם שלושת האתרים"""
    items = ''.join(f'<a href="{rel}{slug}/"{" aria-current=\"page\"" if slug == cur else ""} role="menuitem">{full}</a>' for slug, s, full in COURSES)
    return (f'<details class="am-drop am-courses-drop"><summary>קורסים</summary><div class="am-drop-menu" role="menu">{items}</div></details>')


def header(site):
    """כל יעד מופיע פעם אחת: במחשב בשורה העליונה, ובטלפון בכפתור אחד (הריבועים)"""
    L = {'plan': 'לוח למידה', 'files': 'קבצים', 'shorten': 'קיצור מצגת'}
    link = lambda x, txt: f'<a href="#{x}" data-tool="{x if x != "intro" else "guide"}">{txt}</a>'
    main_nav = ('<nav class="am-nav" aria-label="ניווט ראשי">' + courses_menu(site) + link('intro', 'המדריך')
                + (link('plan', L['plan']) if 'plan' in TOOLS[site] else '')
                + '<details class="am-drop am-tests"><summary>מבחנים</summary><div class="am-drop-menu" role="menu">'
                '<a href="#review" data-tool="review" role="menuitem">מבחנים קודמים</a><button type="button" class="am-exam" data-exam-open role="menuitem">מחולל מבחנים</button></div></details>'
                + link('files', L['files']) + (link('shorten', L['shorten']) if 'shorten' in TOOLS[site] else '') + '</nav>')
    menu = (link('intro', 'המדריך') + (link('plan', L['plan']) if 'plan' in TOOLS[site] else '') + link('review', 'מבחנים קודמים')
            + '<button type="button" class="am-exam" data-exam-open>מחולל מבחנים</button>' + link('files', L['files'])
            + (link('shorten', L['shorten']) if 'shorten' in TOOLS[site] else ''))
    return ('<!-- hub:topbar:start -->\n'
            '<header class="hub-topbar am-top">'
            f'<label for="menuToggle" class="am-icon am-menu" role="button" tabindex="0" aria-label="פתיחת הניווט בקורס">{SVG_MENU}</label>'
            + LOGO + main_nav +
            '<div class="am-search-slot" id="amSearchSlot"></div>'
            '<span class="hub-actions am-actions">'
            f'<button type="button" class="am-icon am-search-btn" id="amSearchBtn" aria-label="חיפוש בקורס">{SVG_SEARCH}</button>'
            + gemini_menu(site) +
            f'<details class="am-tools" id="amTools"><summary aria-label="לוח, מבחנים וקבצים">{SVG_TOOLS}</summary>'
            '<div class="am-tools-menu" role="menu">' + menu + '</div></details>'
            '<button type="button" class="hub-refresh am-icon" id="hubRefresh" aria-label="רענון: טעינת הגרסה העדכנית של האתר" title="רענון">'
            + SVG_REFRESH + '<span>רענון</span></button>'
            '</span></header>\n<!-- hub:topbar:end -->\n')


def course_pick(site):
    """בראש סרגל הצד: בחירת הקורס (כמו בעיצוב המבוקש), ואחריה הכותרת 'תוכן הקורס'"""
    cur = next(full for slug, s, full in COURSES if slug == site)
    items = ''.join(f'<a href="../{slug}/"{" aria-current=\"page\"" if slug == site else ""}>{full}</a>' for slug, s, full in COURSES)
    return (f'<details class="am-course-pick"><summary><span class="acp-ic">{SVG_GRID}</span><span class="acp-name">{cur}</span></summary>'
            f'<div class="acp-menu">{items}</div></details><p class="am-side-h">תוכן הקורס</p>')


def rail(site):
    """העמודה השמאלית: התקדמות אמיתית (מהלוח) והדבר החשוב ביחידה הנוכחית"""
    prog = ''
    if True:
        prog = ('<section class="rail-card rail-progress" id="amProgress" hidden aria-labelledby="amProgH"><h2 id="amProgH">התקדמות בקורס</h2>'
                '<div class="rail-prog"><svg class="ring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18" class="ring-bg"/>'
                '<circle cx="22" cy="22" r="18" class="ring-fg" id="amRing" pathLength="100" stroke-dasharray="0 100"/></svg>'
                '<b class="ring-pct" id="amProgPct">0%</b><p id="amProgTxt"></p></div>' + ('<a class="rail-more" href="#plan">ללוח הלמידה ←</a>' if 'plan' in TOOLS[site] else '') + '</section>')
    return ('<!-- am:rail:start -->\n  <aside class="am-rail" aria-label="התקדמות וכלים">' + prog +
            '<section class="rail-card rail-tip" id="amTip" hidden aria-labelledby="amTipH"><h2 id="amTipH">טיפ ללמידה</h2><div id="amTipBody"></div></section>'
            '</aside>\n  <!-- am:rail:end -->\n')


def wrap_topics(page):
    """כל נושא (h3.q עם ההסברים והשאלות שלו) עובר לתוך <article class="topic"> - "כרטיס" אחד לכל נושא.
    בדרך מתוקן סדר קיים: שאלות לדוגמה שהגיעו אחרי כותרת החלק הבא חוזרות לנושא שלהן, והכותרת באה אחריהן."""
    from html.parser import HTMLParser

    class P(HTMLParser):
        VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'col', 'wbr', 'area', 'mspace', 'none', 'mprescripts'}

        def __init__(self):
            super().__init__(convert_charrefs=False); self.d = 0; self.kids = []

        def handle_starttag(self, t, a):
            if self.d == 1:
                self.kids.append([self.off(), t, dict(a)])
            if t not in self.VOID: self.d += 1

        def handle_startendtag(self, t, a):
            if self.d == 1: self.kids.append([self.off(), t, dict(a)])

        def handle_endtag(self, t):
            if t not in self.VOID: self.d -= 1

        def off(self):
            ln, col = self.getpos(); return self.lines[ln - 1] + col

    out, pos = [], 0
    for m in re.finditer(r'<section class="exercise" id="ex\d+"[^>]*>', page):
        a = m.start(); b = page.index('\n    </section>', a) if '\n    </section>' in page[a:] else page.index('</section>', a)
        sec = page[a:b]
        if '<article class="topic"' in sec or '<h3 class="q"' not in sec:
            continue
        p = P(); p.lines = [0]
        for line in sec.split('\n')[:-1]: p.lines.append(p.lines[-1] + len(line) + 1)
        p.feed(sec + '</section>')
        kids = p.kids
        for i, k in enumerate(kids): k.append(kids[i + 1][0] if i + 1 < len(kids) else len(sec))
        chunks = [sec[:kids[0][0]]] if kids else [sec]
        cur, pend = None, []

        def close():
            nonlocal cur, pend
            if cur is not None:
                chunks.append(f'<article class="topic" aria-labelledby="{cur[0]}">\n' + ''.join(cur[1]).rstrip() + '\n      </article>\n      ')
                cur = None
            chunks.extend(pend); pend = []
        for st, tag, at, en in kids:
            html_ = sec[st:en]; cls = at.get('class') or ''; idv = at.get('id') or ''
            if tag == 'h3' and 'q' in cls.split():
                close(); cur = [idv, [html_]]
            elif cur is not None and tag == 'h2':
                pend.append(html_)
            elif cur is not None and pend and not (idv.startswith(cur[0] + '-') and 'sample' in cls):
                close(); chunks.append(html_)
            elif cur is not None and any(c in cls.split() for c in ('summary-sheet', 'key-idea', 'unit-pager', 'end-of-exercise')):
                close(); chunks.append(html_)
            elif cur is not None:
                cur[1].append(html_)
            else:
                chunks.append(html_)
        close()
        out.append(page[pos:a]); out.append(''.join(chunks)); pos = b
    out.append(page[pos:])
    return ''.join(out)


DESC = {'calculus-1': 'חדו״א 1 למבחן: שיטות פתרון לכל סוג שאלה, שלב אחרי שלב, עם שאלות פתורות, גרפים, קבצי הקורס ולוח למידה.',
        'algebra-solutions': 'אלגברה לינארית למבחן: שיטות פתרון לכל סוג שאלה, שלב אחרי שלב, עם שאלות פתורות, קבצי הקורס ולוח למידה.',
        'algebra-theory': 'אלגברה לינארית - כל החומר: הגדרות, משפטים, הוכחות, דוגמאות מחושבות ודפי נוסחאות מסכמים.'}

# רץ לפני שהעמוד מצויר: איזו יחידה להציג (לפי הכתובת, או המקום האחרון שבו עצרת). layout.js ממשיך משם.
BOOT = """<script id="amBoot">(function(){var u='intro';try{var h=decodeURIComponent(location.hash.slice(1)),m=/^(?:hl:)?(ex\\d+)(?:-|~|$)/.exec(h);
if(m)u=m[1];else if(!h||!/^intro$/.test(h)){var s=JSON.parse(localStorage.getItem('mathPlace_v1:'+location.pathname)||'null');m=s&&/^(ex\\d+)(?:-|$)/.exec(s.a||'');if(m)u=m[1];}}catch(e){}
window.__amUnit=u;var c=document.createElement('style'),T=/^#(plan|files|review|shorten|fs)\b/.exec(location.hash);c.id='amBootCss';c.textContent=T?'.content>*,.am-rail{display:none!important}.content::before{content:"רגע, פותחים את '+({plan:'לוח הלמידה',files:'הקבצים',review:'המבחנים'}[T[1]]||'העמוד')+'...";display:block;padding:20vh 16px;text-align:center;font-size:1.15rem;color:#5B6B7C}':'.content>.exercise:not(#'+u+')'+(u==='intro'?'':',.content>#intro')+'{display:none}';document.head.appendChild(c);
window.addEventListener('hashchange',function(){if(window.amHash)amHash();});})();</script>
  <script type="speculationrules">{"prerender":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/*.pdf"}},{"not":{"href_matches":"/api/*"}},{"not":{"href_matches":"/sync/*"}}]},"eagerness":"moderate"}]}</script>"""


def units_grid(page):
    """בעמוד הפתיחה: כל היחידות של הקורס, עם מספר הנושאים וההתקדמות (הטקסט - מתוכן העניינים ומכותרות החלקים)"""
    old = dict(re.findall(r'<a href="#(ex\d+)"><b>.*?</b><span>(.*?)</span></a>', page))
    out = ''
    for m in re.finditer(r'<section class="exercise" id="(ex(\d+))".*?(?=<section class="exercise"|<!-- units:end -->)', page, re.S):
        ex, n, u = m.group(1), m.group(2), m.group(0)
        t = re.search(rf'<a href="#{ex}" class="top-link"[^>]*>\s*<span class="num">.*?</span>\s*<span>(.*?)</span>', page, re.S)
        ttl = t.group(1) if t else re.search(r'<h2 class="ex-title">(.*?)</h2>', u, re.S).group(1)
        d = old.get(ex) or ' · '.join(re.sub(r'^חלק\s*\S+\s*[-–:]\s*', '', x) for x in re.findall(r'<span class="um-t">(.*?)</span>', u, re.S) if 'האם AI' not in x)
        k = len(re.findall(r'<h3 class="q"', u))
        out += (f'<li><a href="#{ex}" data-ex="{n}"><span class="au-n">{n}</span><span class="au-b"><b>{ttl}</b>'
                + (f'<span class="au-d">{d}</span>' if d else '') + f'<span class="au-c" data-n="{k}">{k} נושאים</span></span></a></li>')
    return ('<!-- am:units:start --><div class="am-units"><p class="am-units-h">היחידות בקורס</p>'
            '<a class="am-resume" id="amResume" hidden></a><ol>' + out + '</ol></div><!-- am:units:end -->')


def unique_svg_ids(page):
    """לכל איור מזהים משלו (clip, חצים): אותו מזהה חזר באיורים שונים, וכשהראשון מוסתר החצים והחיתוך נעלמו באחרים"""
    k = [0]

    def one(m):
        svg = m.group(0)
        if 'class="ring"' in svg[:60]: return svg
        ids = set(re.findall(r'\sid="([^"]+)"', svg))
        if not ids: return svg
        k[0] += 1
        for i in sorted(ids, key=len, reverse=True):
            new = re.sub(r'__\d+$', '', i) + f'__{k[0]}'
            svg = svg.replace(f'id="{i}"', f'id="{new}"').replace(f'url(#{i})', f'url(#{new})').replace(f'href="#{i}"', f'href="#{new}"')
        return svg
    parts = re.split(r'(<script\b.*?</script>)', page, flags=re.S)
    return ''.join(x if i % 2 else re.sub(r'<svg\b.*?</svg>', one, x, flags=re.S) for i, x in enumerate(parts))


def hub_header():
    """הסרגל העליון של דף הבית: לוגו, הקורסים, רענון (אין בו חיפוש בתוכן - החיפוש בתוך כל קורס)"""
    nav = '<nav class="am-courses" aria-label="קורסים">' + ''.join(f'<a href="{slug}/">{s}</a>' for slug, s, full in COURSES) + '</nav>'
    return ('<!-- hub:topbar:start -->\n<header class="hub-topbar am-top">'
            + LOGO.replace('href="../"', 'href="./"') + nav + '<div class="am-search-slot"></div>'
            '<span class="hub-actions am-actions">'
            '<button type="button" class="hub-refresh am-icon" id="hubRefresh" aria-label="רענון: טעינת הגרסה העדכנית של האתר" title="רענון">'
            + SVG_REFRESH + '<span>רענון</span></button></span></header>\n<!-- hub:topbar:end -->\n')


def apply(site, page, v):
    # 1. הסרגל העליון
    a = page.index('<!-- hub:topbar:start -->'); b = page.index('<!-- hub:topbar:end -->') + len('<!-- hub:topbar:end -->')
    if page[b:b + 1] == '\n': b += 1
    head = header(site)
    page = page[:a] + head + page[b:]
    h_end = page.index('<!-- hub:topbar:end -->')
    # 2. סרגל הצד: ניווט בלבד. החיפוש החכם והמחולל עוברים לסרגל העליון
    #    (וכפתור מחולל שנוסף בבנייה ליד כפתור חיפוש חכם אחר - נמחק, כי הוא כבר בתפריט הכלים)
    rest = page[h_end:]
    rest = re.sub(r'\n?[ \t]*' + re.escape(AI_SIDEBAR), '', rest)
    rest = re.sub(r'\n?[ \t]*' + re.escape(EXAM_SIDEBAR), '', rest)
    page = page[:h_end] + rest
    page = re.sub(r'\n?[ \t]*<nav class="am-drawer-courses".*?</nav>', '', page, flags=re.S)
    page = re.sub(r'\n?[ \t]*<details class="am-course-pick">.*?</details><p class="am-side-h">תוכן הקורס</p>', '', page, flags=re.S)
    page = re.sub(r'(<nav class="sidebar" id="sidebar"[^>]*>\s*<label for="menuToggle" class="sidebar-close"[^>]*>.*?</label>)',
                  lambda m: m.group(1) + '\n    ' + course_pick(site), page, count=1, flags=re.S)
    # העמודה השמאלית (התקדמות, כלים, טיפ) - אחרי אזור התוכן, בתוך .layout
    page = re.sub(r'\n[ \t]*<!-- am:rail:start -->.*?<!-- am:rail:end -->', '', page, flags=re.S)
    i = page.index('</main>') + len('</main>')
    page = page[:i] + '\n  ' + rail(site).rstrip('\n') + page[i:]
    # כל נושא - כרטיס אחד
    page = wrap_topics(page)
    # 3. כפתור הניווט הצף - הוחלף בכפתור ☰ שבסרגל העליון
    page = re.sub(r'\n?[ \t]*<label for="menuToggle" class="menu-fab"[^>]*>.*?</label>', '', page, flags=re.S)
    # 4. פתיחת הקורס: פירורי לחם ושורת הקשר
    page = re.sub(r'(?:\n\s*<nav class="crumbs am-hero-ctx".*?</nav>)?\n\s*<(p|div) class="unit-kicker am-hero-kicker">.*?</\1>', '', page, count=1, flags=re.S)
    if True:
        course = next(full for slug, s, full in COURSES if slug == site)
        n = len(re.findall(r'<section class="exercise" id="ex\d+"', page))
        ctx = f'\n      <div class="unit-kicker am-hero-kicker"><span class="unit-of">{course} · {n} יחידות</span></div>'
        page = re.sub(r'\n[ \t]*<button type="button" class="ai-hero-btn".*?</button>', '', page, flags=re.S)
        page = page.replace('<section class="hero" id="intro">', '<section class="hero" id="intro">' + ctx, 1)
    # 5. תיקון באג קיים בסימון הנושא הפעיל בתוכן העניינים: עמודי הכלים המוסתרים (לוח, קבצים...) נספרו כאילו הם
    #    בראש העמוד (offsetTop = 0), ולכן אף נושא לא סומן. סופרים רק אלמנטים שמוצגים, וקישורים שעדיין בעמוד.
    page = page.replace('if(t.el.offsetTop <= y) current = t;', 'if(t.el.offsetParent && t.a.isConnected && t.el.offsetTop <= y) current = t;')
    # 5ב. יחידה אחת על המסך: הסקריפטים הקיימים שמודדים מקום בעמוד מדלגים על יחידות מוסתרות, והחיפוש החכם פותח את היחידה לפני הקפיצה
    page = page.replace('if(t.el.offsetParent && t.a.isConnected', "if(!t.el.closest('[hidden]') && t.el.offsetParent && t.a.isConnected")
    page = page.replace("t.el.offsetParent && t.a.isConnected && t.el.offsetTop <= y) current = t;", "t.el.offsetParent && t.a.isConnected && t.el.getBoundingClientRect().top <= 240) current = t;")      # הנושא שבראש המסך, גם כשהוא בתוך כרטיס
    page = page.replace("if(el.offsetParent === null || el.closest('[hidden], .sidebar, header, nav, .hub-topbar, button')) continue;",
                        "if(el.closest('[hidden], .sidebar, header, nav, .hub-topbar, button') || el.offsetParent === null) continue;")
    page = re.sub(r'function jump\(id\)\{(?!\s*if\(window\.amShow)', 'function jump(id){ if(window.amShow) amShow(id);', page)
    # קישור ישיר לנושא: לא לדרוס אותו במקום השמור מהביקור הקודם
    page = page.replace('const saved = localStorage.getItem(SCROLL_KEY);\n', 'const saved = location.hash ? null : localStorage.getItem(SCROLL_KEY);\n')
    # באתר התיאוריה סקריפט ישן מחק את ה-# מהכתובת, ולכן קישורים ישירים (קבצים, מבחני חזרה, נושא) נפתחו בראש העמוד
    page = re.sub(r"if \(location\.hash\) \{ try \{ history\.replaceState\(null, '', location\.pathname \+ location\.search\); \} catch\(e\)\{\} \}\s*window\.scrollTo\(0, 0\);\s*"
                  r"window\.addEventListener\('load', \(\) => window\.scrollTo\(0, 0\)\);", '', page)
    page = re.sub(r'<!-- am:units:start -->.*?<!-- am:units:end -->', '', page, flags=re.S)
    grid = units_grid(page)
    i = page.index('<section class="hero" id="intro">'); j = page.index('<details class="legend"', i)
    page = page[:j] + grid + page[j:]
    page = unique_svg_ids(page)
    page = re.sub(r'(class="toc-part-link"[^>]*>)חלק\s*\S+\s*[-–:]\s*', r'\1', page)
    page = page.replace('אפשר לחפש בעמוד עם Ctrl+F - כל התוכן נמצא באותו דף אחד', 'שדה החיפוש מחפש בכל היחידות של הקורס')
    page = re.sub(r'\s*<meta name="description"[^>]*>', '', page)
    page = re.sub(r'\s*<script id="amBoot">.*?</script>', '', page, flags=re.S)
    page = re.sub(r'\s*<script type="speculationrules">.*?</script>', '', page, flags=re.S)
    page = page.replace('</title>', f'</title>\n<meta name="description" content="{DESC[site]}">', 1)
    page = page.replace('</head>', '  ' + BOOT + '\n</head>', 1)
    # 6. הסקריפט של הפריסה
    page = re.sub(r'\s*<link rel="stylesheet" href="\.\./layout\.css\?v=[^"]*">', '', page)
    page = re.sub(r'\s*<script src="\.\./(?:layout|sync|ink)\.js\?v=[^"]*" defer></script>', '', page)
    page = page.replace('</head>', f'  <link rel="stylesheet" href="../layout.css?v={v}">\n  <script src="../ink.js?v={v}" defer></script>\n  <script src="../layout.js?v={v}" defer></script>\n  <script src="../sync.js?v={v}" defer></script>\n</head>', 1)
    page = page.replace('<body>', '<body class="am">', 1) if '<body>' in page else page
    return rtl_arrows(page)


_TOK = re.compile(r'<!--.*?-->|<(?:script|style|svg|title|textarea)\b.*?</(?:script|style|svg|title|textarea)>|<math\b.*?</math>|</?[A-Za-z][^>]*>|<![^>]*>|[^<]+|<', re.S)
_VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'col', 'wbr', 'area'}
_FLIP = {'\u21d2': '\u21d0', '\u27f9': '\u27f8', '\u2192': '\u2190'}
_AR = r'<mo[^>]*>\s*(&#x021D2;|&#x027F9;|&#x02192;|[\u21d2\u27f9\u2192])\s*</mo>'


def rtl_arrows(page):
    """בטקסט בעברית קוראים מימין לשמאל, ולכן "גורר" ו"שואף" מצביעים שמאלה (\u21d0). בתוך נוסחה, ובשורה שכולה נוסחאות, נשאר \u21d2"""
    kv = lambda m: f'<div class="{m.group(1)} heb{m.group(2)}">' + m.group(3)
    page = re.sub(r'<div class="(kv-v)((?: (?!heb)[\w-]+)*)">(\u27f9</div>)', kv, page)
    page = re.sub(r'<div class="(kv-v)((?: (?!heb)[\w-]+)*)">(<math[^>]*><mrow><mo>(?:&#x021D2;|\u21d2)</mo>)', kv, page)
    out, st, prev = [], [], ''          # st: (תגית, האם שמאל-לימין); prev: הטקסט שלפני, באותה שורה
    toks = _TOK.findall(page)
    ltr = lambda: st[-1][1] if st else False
    for n, t in enumerate(toks):
        if t.startswith('<math'):
            if not ltr() and re.search('021D2|02192|027F9|[\u21d2\u27f9\u2192]', t):
                ch = lambda x: html.unescape(x)
                only = re.fullmatch(r'<math[^>]*><mrow>' + _AR + r'</mrow></math>', t)
                if only and ch(only.group(1)) != '\u2192':
                    t = _FLIP[ch(only.group(1))]
                elif not only:
                    m = re.match(r'(<math[^>]*><mrow>)' + _AR, t)
                    p = prev.strip()
                    if m and (ch(m.group(2)) == '\u21d2' and (p or (st and 'kv-v heb' in st[-1][2])) or ch(m.group(2)) == '\u2192' and re.search('[\u05d0-\u05ea]$', p)):
                        t = _FLIP[ch(m.group(2))] + ' ' + m.group(1) + t[m.end():]
                    m = re.search(_AR + r'(</mrow></math>)$', t)
                    if m and ch(m.group(1)) == '\u21d2':
                        t = t[:m.start()] + m.group(2) + ' \u21d0'
            if not ltr() and toks[n + 1:] and re.match(r'\s*או ', toks[n + 1]):      # "A גורר B או C": ה-B וה-C באותו צד של החץ
                m = re.fullmatch(r'(<math[^>]*><mrow>)(.*?)<mo[^>]*>(?:&#x021D2;|\u21d2)</mo>(.*)(</mrow></math>)', t, re.S)
                if m and all(len(re.findall(r'<\w', x)) - len(re.findall(r'/>', x)) == x.count('</') for x in m.group(2, 3)):
                    t = m.group(1) + m.group(2) + m.group(4) + ' \u21d0 ' + m.group(1) + m.group(3) + m.group(4)
            prev += 'x'
        elif t[0] != '<' or t == '<':
            if not ltr():
                t = re.sub('[\u21d2\u21d0]\\s\u2190(\\s*)$', '\u2190\\1', t).replace('\u21d2', '\u21d0').replace('\u27f9', '\u27f8')
            prev += t
        elif t.startswith('</'):
            tag = t[2:-1].strip().lower()
            for i in range(len(st) - 1, -1, -1):
                if st[i][0] == tag:
                    del st[i:]
                    break
            if tag not in ('b', 'i', 'span', 'a', 'bdi', 'em', 'strong'):
                prev = ''
        elif t[1] not in '!?' and not t.startswith(('<script', '<style', '<svg', '<title', '<textarea')):
            tag = re.match(r'<([\w-]+)', t).group(1).lower()
            if tag not in ('b', 'i', 'span', 'a', 'bdi', 'em', 'strong') or 'class="tline"' in t:
                prev = ''
            if tag not in _VOID and not t.endswith('/>'):
                c = re.search(r'\bclass="([^"]*)"', t)
                c = c.group(1).split() if c else []
                d = ltr()
                if 'dir="ltr"' in t or 'kv-v' in c and 'heb' not in c:
                    d = True
                elif 'dir="rtl"' in t or 'heb' in c or 'kv-k' in c:
                    d = False
                st.append((tag, d, ' '.join(c)))
        out.append(t)
    return ''.join(out)


def hub_assets(page, v):
    """דף הבית (ותבנית דף הבית): אותה גרסת עיצוב בכל הקישורים, ו-layout.css אחרי השאר"""
    page = re.sub(r'(href="(?:redesign|site-fixes)\.css\?v=)[^"]*"', lambda m: m.group(1) + v + '"', page)
    page = re.sub(r'\s*<link rel="stylesheet" href="layout\.css\?v=[^"]*">', '', page)
    page = re.sub(r'\s*<script src="sync\.js\?v=[^"]*" defer></script>', '', page)
    return page.replace('</head>', f'  <link rel="stylesheet" href="layout.css?v={v}">\n  <script src="sync.js?v={v}" defer></script>\n</head>', 1)


def main(v=None):
    if v is None:   # בלי לייבא את plan.py (גם בבנייה של Netlify, שמריצה רק את build_hub.py)
        v = re.search(r'THEME_V = "([^"]+)"', open(os.path.join(HERE, 'plan.py'), encoding='utf-8').read()).group(1)
    for name in ('index.html', 'hub_template.html'):
        p = os.path.join(ROOT, name)
        s = open(p, encoding='utf-8').read(); t = hub_assets(s, v)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); print('פריסה:', name)
    for site in SITES:
        p = os.path.join(ROOT, site, 'index.html')
        s = open(p, encoding='utf-8').read()
        t = apply(site, s, v)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            print('פריסה:', site)


if __name__ == '__main__':
    main()
