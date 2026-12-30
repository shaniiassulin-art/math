#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
files_section.py - מוסיף לאתר חלק "קבצי הקורס": הקבצים המקוריים (עמודי PDF כתמונות מדויקות),
כל קובץ תחת הכותרת שכתובה בו, ולפני כל שאלה - פס עם קישורים לסעיפים המתאימים במדריך.

שימוש:  python3 tools/files_section.py algebra-solutions
קורא:   <site>/files/files.json  (רשימת הקבצים, כותרות, ומיפוי שאלה -> סעיפים במדריך)
        <site>/files/<id>.pdf, <site>/files/<id>-p<N>.webp  (עמודים, מוכנים מראש)
המיקום של כל שאלה בעמוד מחושב מה-PDF (pdftotext) ונשמר ב-files.json, כך שאפשר להריץ שוב גם בלי pdftotext.
אפשר להריץ שוב ושוב: החלק מוחלף בין סימונים, בלי כפילויות.
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR_MARKS = re.compile(r'[‎‏‪-‮]')


def _lines(pdf):
    out = subprocess.run(['pdftotext', '-bbox-layout', pdf, '-'], check=True, capture_output=True, text=True).stdout
    pages = []
    for pm in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', out, re.S):
        L = []
        for lm in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', pm.group(3), re.S):
            words = [(float(a), float(b), float(c), float(d), DIR_MARKS.sub('', html.unescape(t)).strip())
                     for a, b, c, d, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', lm.group(5))]
            words = [w for w in words if w[4]]
            if words:
                L.append((float(lm.group(2)), float(lm.group(4)), words))
        pages.append((float(pm.group(1)), float(pm.group(2)), L))
    return pages


def locate(pdf, expected=None):
    """Where each question starts, per part ('main', and 'extra' after a 'תרגול נוסף' heading if there is one).
    Question numbers are the number at the right end of a line (RTL), merged when split into digits."""
    pages = _lines(pdf)
    W, H = pages[0][0], pages[0][1]
    split, cands, last_y = None, [], 0.0
    for pi, (w, h, L) in enumerate(pages, 1):
        right = max(max(q[2] for q in ws) for _, _, ws in L) if L else w
        for y0, y1, words in L:
            if pi == len(pages):
                last_y = max(last_y, y1)
            flat = ''.join(q[4] for q in words)  # pdftotext gives Hebrew words visually reversed
            if split is None and 'ףסונ' in flat and 'לוגר' in flat and len(flat) < 40 and 'ללוכ' not in flat:
                split = (pi, y0)
            edge = [q for q in words if q[2] >= right - 30]
            ds = [q for q in edge if re.fullmatch(r'[.\d]+', q[4])]
            if ds and max(q[2] for q in ds) >= right - 30:
                digits = ''.join(re.sub(r'\D', '', q[4]) for q in sorted(ds, key=lambda q: q[0]))
                if digits and len(digits) <= 2:
                    cands.append((pi, y0, int(digits)))
            else:
                rw = max(words, key=lambda q: q[2])
                m = re.match(r'^\.?(\d{1,2})\.?(?![\d,])', rw[4])
                if m and rw[2] >= right - 30:
                    cands.append((pi, y0, int(m.group(1))))
    parts = {}
    for name in ('main', 'extra'):
        if name == 'extra' and split is None:
            continue
        want, starts = 1, []
        for p, y, n in cands:
            inside = (split is None or (p, y) < split) if name == 'main' else (p, y) > split
            if inside and n == want:
                starts.append([p, round(y)]); want += 1
        parts[name] = starts
    if expected and len(parts.get('main', [])) != expected:
        raise SystemExit(f'{pdf}: found {len(parts.get("main", []))} questions, expected {expected}')
    return {'w': W, 'h': H, 'pages': len(pages), 'parts': parts,
            'split': [split[0], round(split[1])] if split else None, 'end': [len(pages), min(H, last_y + 28)]}


def crop_x(site_dir, f, W):
    """Horizontal content bounds (in PDF points) over all pages, from the page images, to drop empty side margins."""
    from PIL import Image, ImageOps
    x0, x1 = None, None
    for p in range(1, f['layout']['pages'] + 1):
        im = Image.open(os.path.join(site_dir, 'files', f'{f["id"]}-p{p}.webp')).convert('L')
        bb = ImageOps.invert(im).point(lambda v: 255 if v > 12 else 0).getbbox()
        if bb:
            k = W / im.width
            x0 = bb[0] * k if x0 is None else min(x0, bb[0] * k)
            x1 = bb[2] * k if x1 is None else max(x1, bb[2] * k)
    return [max(0.0, round(x0 - 10, 1)), min(W, round(x1 + 10, 1))]


def cut_points(site_dir, f):
    """Where to cut above each question: normally 12pt above its number, but if a grey heading band
    (the topic title of the question) sits right above it, cut above that band so it stays with its question."""
    from PIL import Image
    lay = f['layout']
    W = lay['w']
    cx0, cx1 = lay.get('crop', [0, W])
    imgs = {}

    def img(p):
        if p not in imgs:
            imgs[p] = Image.open(os.path.join(site_dir, 'files', f'{f["id"]}-p{p}.webp')).convert('RGB')
        return imgs[p]

    others = [(p, y) for st in parts_of(lay).values() for p, y in st]

    def cut(p, y):
        im = img(p)
        k = im.width / W
        xa, xb = int(cx0 * k), int(cx1 * k)
        default = max(0.0, y - 12)
        zones = [(oy - 4, oy + 14) for op, oy in others if op == p and oy < y - 1]   # other questions' number lines
        band_top = None
        r = int((y - 2) * k)
        stop = max(0, int((y - 60) * k))
        while r > stop:
            ypt = r / k
            if any(z0 <= ypt <= z1 for z0, z1 in zones):
                break                                  # never cross into the previous question
            row = im.crop((xa, r, xb, r + 1)).tobytes()
            trip = [row[i:i + 3] for i in range(0, len(row), 3)]
            n = len(trip)
            # neutral grey only (a heading band or question box) - coloured highlights (yellow, cyan) are not bands
            grey = sum(1 for R, G, B in trip if 175 <= R <= 248 and abs(R - G) < 8 and abs(G - B) < 8) / n
            dark = sum(1 for R, G, B in trip if R + G + B < 420) / n
            if grey > 0.45:
                band_top = r                           # grey heading band (topic title)
            elif dark > 0.002 and band_top is not None:
                break                                  # content above the band belongs to the previous question
            r -= 1
        if band_top is None:
            return default
        return max(0.0, min(default, band_top / k - 4))

    cuts = {part: [[p, round(cut(p, y), 1)] for p, y in starts] for part, starts in parts_of(lay).items()}
    split = [lay['split'][0], round(cut(*lay['split']), 1)] if lay.get('split') else None
    return cuts, split


def heading_bands(site_dir, f, after):
    """Grey heading bands (topic titles) from (page, y) on, as [(page, top_pt)]."""
    from PIL import Image
    lay = f['layout']
    W = lay['w']
    cx0, cx1 = lay.get('crop', [0, W])
    out = []
    for p in range(after[0], lay['pages'] + 1):
        im = Image.open(os.path.join(site_dir, 'files', f'{f["id"]}-p{p}.webp')).convert('L')
        k = im.width / W
        xa, xb = int(cx0 * k), int(cx1 * k)
        run = None
        for r in range(im.height + 1):
            g = 0.0
            if r < im.height and not (p == after[0] and r / k < after[1] - 2):
                row = im.crop((xa, r, xb, r + 1)).tobytes()
                g = sum(1 for v in row if 200 <= v <= 248) / len(row)
            if g > 0.45:
                run = r if run is None else run
            else:
                if run is not None and (r - run) / k > 6:
                    out.append([p, round(run / k, 1)])
                run = None
    return out


def extra_by_bands(site_dir, f, cfg):
    """A solution file whose extra-practice part is arranged by topic headings instead of question numbers:
    if the number of grey heading bands after the split equals the number of extra questions in the
    questions file, each band starts the next question."""
    lay = f['layout']
    if not f['id'].endswith('-solution') or not lay.get('split'):
        return False
    ref = next((g for g in cfg['files'] if g['id'] == f['id'][:-len('-solution')]), None)
    if not ref:
        return False
    want = len(parts_of(ref['layout']).get('extra', []))
    have = len(parts_of(lay).get('extra', []))
    if not want or have == want:
        return False
    bands = heading_bands(site_dir, f, lay['split'])
    if len(bands) != want:
        return False
    lay['parts']['extra'] = [[p, round(y + 12)] for p, y in bands]
    lay['cuts']['extra'] = [[p, max(0.0, round(y - 2, 1))] for p, y in bands]
    if lay.get('split_cut'):
        lay['cuts']['extra'][0] = list(lay['split_cut'])
    lay['extra_by_bands'] = True
    return True


def grey_boxes(site_dir, f, min_h=14):
    """Tops of the grey question boxes (neutral grey fill, not coloured highlights) over the whole file: [(page, top_pt)]."""
    from PIL import Image
    lay = f['layout']
    W = lay['w']
    cx0, cx1 = lay.get('crop', [0, W])
    out = []
    for p in range(1, lay['pages'] + 1):
        im = Image.open(os.path.join(site_dir, 'files', f'{f["id"]}-p{p}.webp')).convert('RGB')
        k = im.width / W
        xa, xb = int(cx0 * k), int(cx1 * k)
        run = None
        for r in range(im.height + 1):
            frac = 0.0
            if r < im.height:
                px = im.crop((xa, r, xb, r + 1)).tobytes()
                trip = [px[i:i + 3] for i in range(0, len(px), 3)]
                frac = sum(1 for R, G, B in trip if 175 <= R <= 248 and abs(R - G) < 8 and abs(G - B) < 8) / len(trip)
            if frac > 0.6:
                run = r if run is None else run
            else:
                if run is not None and (r - run) / k >= min_h:
                    top, bottom = round(run / k, 1), round(r / k, 1)
                    if out and out[-1][0] == p and top - out[-1][2] < 22:
                        out[-1][2] = bottom          # same box, interrupted by a dark line of content
                    else:
                        out.append([p, top, bottom])
                run = None
    return [[p, t] for p, t, _ in out]


def check_with_boxes(site_dir, f):
    """Solution files put every question inside a grey box. If there is exactly one box per question and the
    numbers found in the text disagree with the boxes, trust the boxes."""
    lay = f['layout']
    main = parts_of(lay).get('main', [])
    if lay.get('split') or not f['id'].endswith('-solution') or not main:
        return False
    boxes = grey_boxes(site_dir, f)
    if len(boxes) != len(main):
        return False
    off = [b for b, q in zip(boxes, main) if b[0] != q[0] or abs(b[1] + 12 - q[1]) > 25]
    if not off:
        return False
    lay['parts'] = {'main': [[p, round(y + 12)] for p, y in boxes]}
    lay['cuts'] = {'main': [[p, max(0.0, round(y - 3, 1))] for p, y in boxes]}
    lay['by_boxes'] = True
    return True


def parts_of(lay):
    """{'main': [[p,y],...], 'extra': [...]} - also reads the older one-part layout ('starts')."""
    return lay.get('parts') or {'main': lay.get('starts', [])}


def slices(lay):
    """Cut the document into vertical runs: header, then one run per question (and one at the 'תרגול נוסף'
    heading), each run split at page breaks. Returns [(label, [(page, y0, y1), ...])], label = (part, n) or None."""
    H = lay['h']
    marks = [(1, 0.0, None)]
    cuts = lay.get('cuts')
    for part, starts in parts_of(lay).items():
        if cuts:
            marks += [(p, y, (part, i)) for i, (p, y) in enumerate(cuts[part], 1)]
        else:
            marks += [(p, max(0.0, y - 12), (part, i)) for i, (p, y) in enumerate(starts, 1)]
    if lay.get('split'):
        sp = lay.get('split_cut') or [lay['split'][0], max(0.0, lay['split'][1] - 12)]
        marks.append((sp[0], sp[1], None))
    marks.sort(key=lambda m: (m[0], m[1]))
    marks.append((lay['end'][0], lay['end'][1], None))
    runs = []
    for (p0, y0, label), (p1, y1, _) in zip(marks, marks[1:]):
        segs, p, y = [], p0, y0
        while (p, y) < (p1, y1):
            end = y1 if p == p1 else H
            if end - y > 1:
                segs.append((p, y, end))
            p, y = p + 1, 0.0
        runs.append((label, segs))
    return runs


PART_NAMES = {'main': 'שאלה', 'extra': 'חלק ב · שאלה'}
PART_JUMP = {'main': 'קפיצה לשאלה:', 'extra': 'חלק ב (תרגול נוסף):'}


def linked_parts(f, cfg):
    """Parts of this file that get a link bar per question: the file has a map, and (for a solution file)
    its numbering matches the questions file of the same map."""
    if not f.get('map') or f['map'] not in cfg['maps']:
        return set()
    mine = parts_of(f['layout'])
    ref = next((g for g in cfg['files'] if g.get('map') == f['map'] and g is not f and not g['id'].endswith('-solution')), None)
    out = set()
    for part, starts in mine.items():
        if part not in cfg['maps'][f['map']]:
            continue
        if ref is None or f is ref or len(parts_of(ref['layout']).get(part, [])) == len(starts):
            out.add(part)
    return out


def file_type(f):
    if f.get('kind') == 'slides':
        return 'p'
    if f.get('kind') == 'sheet':
        return 'f'
    return 's' if f['id'].endswith('-solution') else 'q'


def short_label(f):
    if f.get('short'):
        return f['short']
    m = re.search(r'(פתרון )?תרגיל (כיתה|בית) \d+', f['title'])
    if m:
        return m.group(0)
    return f['title'].split(' - ')[0].strip()


def base_id(f):
    return re.sub(r'-solution$', '', f['id'])


def _note(t):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from reminders import mathify
    return mathify(t)


def render_doc(f, ids):
    """קובץ אחד: שם, מעבר בין השאלות לפתרון, פתיחת ה-PDF, והעמודים כתמונות מדויקות"""
    e = html.escape
    if f.get('kind') == 'slides':
        body = ''.join(f'\n          <div class="slide"><img src="files/{f["id"]}-p{p}.webp" alt="{e(f["title"])} - שקף {p}" '
                       f'loading="lazy" decoding="async" width="1000" height="750"></div>'
                       + (f'<p class="slide-note">⚠️ {_note(f["notes"][str(p)])}</p>' if str(p) in f.get('notes', {}) else '') for p in range(1, f['pages'] + 1))
        pages = f'<div class="file-pages slides">{body}\n        </div>'
    else:
        lay = f['layout']
        W, H = lay['w'], lay['h']
        cx0, cx1 = lay.get('crop', [0, W])
        cw = cx1 - cx0
        body = ''
        for p in range(1, lay['pages'] + 1):
            y1 = lay['end'][1] if p == lay['pages'] else H
            cls = 'file-slice page-start' if p > 1 else 'file-slice'
            body += (f'\n          <div class="{cls}" style="aspect-ratio:{cw:.1f} / {y1:.1f}">'
                     f'<img src="files/{f["id"]}-p{p}.webp" alt="{e(f["title"])} - עמוד {p}" loading="lazy" decoding="async" '
                     f'style="width:{W / cw * 100:.3f}%;margin-left:-{cx0 / cw * 100:.3f}%"></div>')
        pages = f'<div class="file-scroll"><div class="file-pages">{body}\n        </div></div>'
    b, seg = base_id(f), ''
    if b in ids and b + '-solution' in ids:
        seg = '<span class="fl-seg" role="group" aria-label="שאלות או פתרון">' + ''.join(
            f'<button type="button" data-file="{x}" aria-pressed="{str(x == f["id"]).lower()}">{l}</button>' for x, l in ((b, 'שאלות'), (b + '-solution', 'פתרון'))) + '</span>'
    return f'''
      <div class="file-doc" id="file-{f["id"]}" data-type="{file_type(f)}">
        <h3 class="file-title">{e(short_label(f))}</h3>
        <div class="file-actions">{seg}<a class="file-open" href="files/{e(f["pdf"])}" target="_blank" rel="noopener">פתיחת PDF</a></div>
        {pages}
      </div>'''


GROUPS = [('בחנים לדוגמה', lambda f: 'בוחן' in short_label(f) and 'נוסחאות' not in short_label(f)), ('תרגילי בית', lambda f: 'תרגיל בית' in short_label(f)), ('תרגילי כיתה', lambda f: 'תרגיל כיתה' in short_label(f)),
          ('מצגות', lambda f: file_type(f) == 'p'), ('תרגילים נוספים', lambda f: file_type(f) in 'qs'), ('דפי נוסחאות', lambda f: True)]


def build(site, cfg, guide):
    """הקבצים: רשימה אחת (כל תרגיל פעם אחת), ולידה הקובץ עצמו עם מעבר בין השאלות לפתרון. בטלפון הרשימה היא שדה בחירה"""
    e = html.escape
    ids = {f['id'] for f in cfg['files']}
    left = [f for f in cfg['files'] if not (f['id'].endswith('-solution') and base_id(f) in ids)]
    lst = opts = ''
    for name, ok in GROUPS:
        fs = [f for f in left if ok(f)]; left = [f for f in left if f not in fs]
        if not fs: continue
        num = lambda f: re.sub(r'^תרגיל (?:בית|כיתה) (?=\d)', '', short_label(f))      # בתוך הקבוצה מספיק המספר
        grid = all(num(f).isdigit() for f in fs)
        lst += (f'<div class="fl-g{" fl-num" if grid else ""}"><h3>{name}</h3><div>' + ''.join(
            f'<button type="button" class="fl-f" data-file="{e(f["id"])}"{f" aria-label={chr(34)}{e(short_label(f))}{chr(34)}" if grid else ""}>{e(num(f) if grid else short_label(f))}</button>' for f in fs) + '</div></div>')
        opts += f'<optgroup label="{name}">' + ''.join(f'<option value="{e(f["id"])}">{e(short_label(f))}</option>' for f in fs) + '</optgroup>'
    docs = ''.join(render_doc(f, ids) for f in cfg['files'])
    section = f'''<!-- files-section:start -->
    <section class="files-section" id="files">
      <h2 class="files-title">{e(cfg["section_title"])}</h2>
      <div class="fl">
      <div class="fl-side" id="filesList"><label class="fl-sel"><span>הקובץ</span><select aria-label="בחירת קובץ">{opts}</select></label><div class="fl-list">{lst}</div></div>
      <div class="fl-view">{docs}
      </div>
      </div>
      <script>
      (function(){{
        try {{
          var box = document.getElementById('filesList'); if(!box) return;
          var KEY = 'filesView2_' + location.pathname, sel = box.querySelector('select');
          var docs = [].slice.call(document.querySelectorAll('.files-section .file-doc'));
          function base(id){{ return id.replace(/-solution$/, ''); }}
          function show(id, top){{
            if(!document.getElementById('file-' + id)) id = docs[0].id.slice(5);
            var b = document.getElementById('file-' + base(id)) ? base(id) : id;
            [].forEach.call(box.querySelectorAll('.fl-f'), function(x){{ if(x.dataset.file === b) x.setAttribute('aria-current', 'true'); else x.removeAttribute('aria-current'); }});
            sel.value = b; docs.forEach(function(d){{ d.hidden = d.id !== 'file-' + id; }});
            try {{ localStorage.setItem(KEY, id); }} catch(e){{}}
            if(top){{ var v = document.querySelector('.fl-view'), y = v.getBoundingClientRect().top; if(y < 60) window.scrollBy({{top: y - 90, behavior: 'instant'}}); }}
          }}
          // בחירת תרגיל אחר נשארת באותו מצב: מי שקוראת פתרונות מקבלת את הפתרון
          function pick(id){{ var c = docs.filter(function(d){{ return !d.hidden; }})[0], s = c && /-solution$/.test(c.id) && document.getElementById('file-' + id + '-solution'); show(s ? id + '-solution' : id, true); }}
          box.addEventListener('click', function(e){{ var x = e.target.closest('.fl-f'); if(x) pick(x.dataset.file); }});
          sel.addEventListener('change', function(){{ pick(sel.value); }});
          document.querySelector('.fl-view').addEventListener('click', function(e){{ var x = e.target.closest('.fl-seg button'); if(x) show(x.dataset.file, true); }});
          var saved = null; try {{ saved = localStorage.getItem(KEY); }} catch(e){{}}
          show(saved || box.querySelector('.fl-f').dataset.file);
        }} catch(err){{}}
      }})();
      </script>
    </section>
    <!-- files-section:end -->
'''
    toc_group = f'''<!-- files-toc:start -->
      <li><a href="#files"><span class="num">📄</span><span>{e(cfg["section_title"])}</span></a></li>
      <!-- files-toc:end -->
'''
    return section, toc_group


CSS = '''<!-- files-css:start -->
<style>
  /* ===== קבצי הקורס: רשימה מימין, הקובץ לידה ===== */
  .files-section{ scroll-margin-top:60px; }
  .files-section .files-title{ font-size:1.7rem; line-height:1.3; margin:0 0 24px !important; }
  .fl-sel{ display:grid; gap:6px; font-weight:600; font-size:.95rem; color:#5B6B7C; }
  .fl-sel select{ width:100%; min-height:48px; padding:0 14px; border:1px solid #C5CFDB; border-radius:10px; background:#fff; color:#1F2A3A; font:600 1.05rem 'Assistant',Arial,sans-serif; }
  .fl-list{ display:none; }
  .fl-g h3{ margin:0 0 10px !important; font-size:.92rem !important; font-weight:600 !important; color:#5B6B7C !important; }
  .fl-g + .fl-g{ margin-top:24px; }
  .fl-g > div{ display:grid; gap:2px; }
  .fl-num > div{ grid-template-columns:repeat(5, minmax(0,1fr)); gap:6px; }
  .fl-f{ min-height:44px; padding:6px 12px; border:0; border-radius:8px; background:none; color:#1F2A3A; font:500 1rem/1.4 'Assistant',Arial,sans-serif; text-align:start; cursor:pointer; }
  .fl-num .fl-f{ padding:0; text-align:center; background:#fff; border:1px solid #DDE4EC; font-variant-numeric:tabular-nums; }
  .fl-f:hover{ background:#EAF0F7; }
  .fl-f[aria-current]{ background:#1F3A5C; border-color:#1F3A5C; color:#fff; font-weight:700; }
  .fl-f:focus-visible,.fl-seg button:focus-visible,.file-open:focus-visible,.fl-sel select:focus-visible{ outline:3px solid #7FA6D6; outline-offset:2px; }
  .file-doc{ display:flex; flex-wrap:wrap; align-items:center; gap:14px 16px; margin:28px 0 0; }
  .file-doc[hidden]{ display:none !important; }
  .file-title{ flex:1 1 auto; margin:0 !important; font-size:1.35rem !important; line-height:1.35; }
  .file-actions{ display:flex; flex-wrap:wrap; align-items:center; gap:10px 16px; }
  .fl-seg{ display:inline-flex; padding:3px; border-radius:10px; background:#E6ECF3; }
  .fl-seg button{ min-height:42px; padding:0 20px; border:0; border-radius:8px; background:none; color:#44546A; font:600 1rem 'Assistant',Arial,sans-serif; cursor:pointer; }
  .fl-seg button[aria-pressed="true"]{ background:#fff; color:#1F2A3A; font-weight:700; }
  .files-section .file-open{ display:inline-flex; align-items:center; min-height:44px; padding:0 4px !important; border:0 !important; background:none !important; color:#24577F !important; font-weight:600; text-decoration:underline; text-underline-offset:4px; }
  .file-doc > .fq,.file-doc > .file-scroll,.file-doc > .file-pages{ flex:1 1 100%; width:100%; margin:0 !important; box-sizing:border-box; }
  .file-pages{ background:#fff; border:1px solid #DDE4EC; border-radius:10px; overflow:hidden; }
  .file-slice{ overflow:hidden; line-height:0; direction:ltr; }
  .file-slice img{ display:block; height:auto; max-width:none; }
  .file-slice.page-start{ border-top:1px solid #DDE4EC; }
  .file-pages.slides{ background:none; border:0; border-radius:0; }
  .slide{ margin:0 0 12px; border:1px solid #DDE4EC; border-radius:8px; overflow:hidden; background:#fff; line-height:0; }
  .slide-note{ margin:-4px 0 20px; padding:10px 14px; border-radius:8px; background:#FDF1E7; color:#7A3E12; font-size:.98rem; line-height:1.7; }
  .slide img{ display:block; width:100%; height:auto; }
  @media (min-width:881px){
    .fl{ display:grid; grid-template-columns:264px minmax(0,1fr); gap:40px; align-items:start; }
    .fl-sel{ display:none; } .fl-list{ display:block; }
    .fl-side{ position:sticky; top:88px; max-height:calc(100vh - 112px); overflow-y:auto; padding:3px; scrollbar-width:thin; }
    .file-doc{ margin-top:0; }
  }
  @media print{ .file-actions, .fl-side{ display:none; } }
</style>
<!-- files-css:end -->
'''


def replace_between(s, start, end, new, anchor_before):
    if start in s:
        a = s.index(start); b = s.index(end) + len(end)
        while b < len(s) and s[b] == '\n':
            b += 1
        return s[:a] + new + s[b:]
    i = s.index(anchor_before)
    return s[:i] + new + s[i:]


def main(site):
    d = os.path.join(ROOT, site)
    cfg_path = os.path.join(d, 'files', 'files.json')
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    for f in cfg['files']:
        if f.get('kind') == 'sheet' and 'layout' not in f:
            pages = _lines(os.path.join(d, 'files', f['pdf']))
            W, H = pages[0][0], pages[0][1]
            f['layout'] = {'w': W, 'h': H, 'pages': len(pages), 'parts': {}, 'end': [len(pages), H], 'crop': [0, W], 'boxes_checked': True, 'extra_by_bands': True}
        if f.get('kind') in ('slides', 'sheet'):
            continue
        if 'layout' not in f or '--relocate' in sys.argv:
            f['layout'] = locate(os.path.join(d, 'files', f['pdf']), f.get('questions'))
        if 'crop' not in f['layout'] or '--relocate' in sys.argv:
            f['layout']['crop'] = crop_x(d, f, f['layout']['w'])
        if 'cuts' not in f['layout'] or '--relocate' in sys.argv:
            f['layout']['cuts'], f['layout']['split_cut'] = cut_points(d, f)
    for f in cfg['files']:
        if f.get('kind') in ('slides', 'sheet'):
            continue
        if not f['layout'].get('extra_by_bands') or '--relocate' in sys.argv:
            extra_by_bands(d, f, cfg)
        if not f['layout'].get('by_boxes') and not f['layout'].get('boxes_checked') or '--relocate' in sys.argv:
            if check_with_boxes(d, f):
                print(f"  {f['id']}: question positions taken from the grey boxes")
            f['layout']['boxes_checked'] = True
    json.dump(cfg, open(cfg_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    path = os.path.join(d, 'index.html')
    page = open(path, encoding='utf-8').read()
    section, toc_group = build(site, cfg, page)
    page = replace_between(page, '<!-- files-css:start -->', '<!-- files-css:end -->', CSS, '</head>')
    page = replace_between(page, '<!-- files-section:start -->', '<!-- files-section:end -->', section, '<footer class="site-footer"')
    page = replace_between(page, '<!-- files-toc:start -->', '<!-- files-toc:end -->', toc_group, '</ul>\n    <div class="toc-note">')
    open(path, 'w', encoding='utf-8').write(page)
    print('files section updated:', site)
    for f in cfg['files']:
        if f.get('kind') == 'slides':
            print(f"  {f['id']:20} slides={f['pages']}, topics={len(f['topics'])}")
            continue
        if f.get('kind') == 'sheet':
            print(f"  {f['id']:20} formula sheet, pages={f['layout']['pages']}")
            continue
        print(f"  {f['id']:20} " + ', '.join(f"{k}={len(v)}" for k, v in parts_of(f['layout']).items()) + f"  links: {sorted(linked_parts(f, cfg)) or '-'}")


if __name__ == '__main__':
    main(sys.argv[1])
