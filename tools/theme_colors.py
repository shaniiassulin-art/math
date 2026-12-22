# -*- coding: utf-8 -*-
"""מיישם את פלטת הצבעים של מפרט העיצוב (Swiss Modernist × Editorial) על כל ה-CSS הפנימי של הדפים.
עובר רק על בלוקי <style> (לא על תוכן, מזהים, קישורים או JavaScript), ממפה כל צבע לצבע הקרוב בפלטה
לפי גוון ובהירות, ומחליף את הגופן הסריפי בגופן אחד (Assistant). הפעלה חוזרת לא משנה כלום (הפלטה היא נקודת שבת)."""
import colorsys, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['calculus-1/index.html', 'algebra-solutions/index.html', 'algebra-theory/index.html', 'index.html', 'hub_template.html']

NEUTRAL = [(0.985, '#FFFFFF'), (0.955, '#F6F7F9'), (0.92, '#EDF2F7'), (0.88, '#E2E7ED'), (0.76, '#CBD3DD'),
           (0.58, '#98A2B3'), (0.40, '#667085'), (0.22, '#344054'), (-1, '#202B38')]
BUCKET = {  # בהיר מאוד, בהיר, בינוני, כהה
    'red':   ('#FCF1F1', '#F0D3D3', '#B54747', '#7A2E2E'),
    'amber': ('#FBF6EC', '#EAD7B0', '#A66A18', '#6E470F'),
    'green': ('#EFF6F1', '#CFE3D6', '#34745B', '#24533F'),
    'blue':  ('#EDF2F7', '#CBD8E6', '#365B7D', '#263B55'),
}
PALETTE = {c for _, c in NEUTRAL} | {c for v in BUCKET.values() for c in v} | {'#202B38', '#667085', '#98A2B3', '#263B55', '#365B7D', '#EDF2F7', '#E2E7ED', '#CBD3DD', '#F6F7F9', '#FFFFFF', '#000000', '#FCEFC7'}


def rgb(h):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def map_rgb(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    chroma = max(r, g, b) - min(r, g, b)
    hue = h * 360
    warm = 15 <= hue < 70
    if chroma < 0.06 or (s < 0.22) or (warm and chroma <= 0.11 and l > 0.6):
        return next(c for t, c in NEUTRAL if l > t)
    if hue < 15 or hue >= 345: k = 'red'
    elif hue < 70: k = 'amber'
    elif hue < 165: k = 'green'
    else: k = 'blue'                       # טורקיז, כחול וסגול - הכול כחול (לפי המפרט: בלי טורקיז ובלי סגול)
    if k == 'amber' and 0.5 < l <= 0.9 and s > 0.5:
        return '#FCEFC7' if hue >= 46 else '#365B7D'   # צהוב הדגשה עדין; זהב קישוטי -> כחול
    vl, lt, md, dk = BUCKET[k]
    return vl if l > 0.9 else lt if l > 0.72 else dk if l < 0.3 else md


def map_rgb_data(r, g, b):
    """לאיורים ולגרפים (SVG, style בתוך תגיות): אותה פלטה, אבל שומרים הבחנה בין עקומות -
    טורקיז הולך לירוק וסגול לסגול-אפור מעומעם, כדי ששני קווים לא יתמזגו לאותו כחול."""
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    hue = h * 360
    if max(r, g, b) - min(r, g, b) >= 0.06 and s >= 0.22:
        if 160 <= hue < 195: return (BUCKET['green'][0] if l > 0.9 else BUCKET['green'][1] if l > 0.72 else BUCKET['green'][3] if l < 0.3 else BUCKET['green'][2])
        if 255 <= hue < 330: return '#F1EFF6' if l > 0.9 else '#D6D2E4' if l > 0.72 else '#5E5A8A'
    return map_rgb(r, g, b)


def map_hex_data(m):
    x = m.group(0); up = x.upper()
    full = '#' + ''.join(c * 2 for c in up[1:]) if len(up) == 4 else up
    if full in PALETTE or full in DATA_EXTRA: return x
    return map_rgb_data(*rgb(full))


DATA_EXTRA = {'#F1EFF6', '#D6D2E4', '#5E5A8A'}
HEX = r'#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b'


def fix_markup(html):
    """צבעים בתוך style="..." ובתכונות SVG (fill/stroke/stop-color) - מחוץ ל-<style> ול-<script>."""
    def attr(m): return m.group(1) + re.sub(HEX, map_hex_data, m.group(2)) + m.group(3)
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', html, flags=re.S)
    for i in range(1, len(parts), 2):          # בתוך סקריפטים: רק מחרוזות צבע מפורשות
        if parts[i].startswith('<script'):
            parts[i] = re.sub(r"(['\"])(#[0-9A-Fa-f]{6})\1", lambda m: m.group(1) + map_hex_data(re.match(HEX, m.group(2))) + m.group(1), parts[i])
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'(\b(?:style|fill|stroke|stop-color|color)=")([^"]*)(")', attr, parts[i])
    return ''.join(parts)


def map_hex(m):
    x = m.group(0)
    up = x.upper()
    full = '#' + ''.join(c * 2 for c in up[1:]) if len(up) == 4 else up
    if full in PALETTE: return x
    return map_rgb(*rgb(full))


def map_rgba(m):
    r, g, b = (int(m.group(i)) / 255 for i in (1, 2, 3))
    if (r, g, b) in ((0, 0, 0), (1, 1, 1)): return m.group(0)
    if '#%02X%02X%02X' % tuple(int(m.group(i)) for i in (1, 2, 3)) in PALETTE: return m.group(0)
    c = rgb(map_rgb(r, g, b))
    return f'rgba({round(c[0] * 255)},{round(c[1] * 255)},{round(c[2] * 255)},{m.group(4)})'


SERIF = re.compile(r"""['"]?Frank Ruhl Libre['"]?\s*,\s*(?:['"]?David['"]?\s*,\s*)?(?:['"]?Times New Roman['"]?\s*,\s*)?serif""")
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;500;600;700&display=swap" rel="stylesheet">'


def _r(v):
    m = re.fullmatch(r'(\d+(?:\.\d+)?)px', v)
    if not m: return v
    n = float(m.group(1))
    if n >= 30: return '6px'          # גלולות -> פינה של פעולה (6px)
    if n > 10: return '10px' if n >= 15 else '8px'
    return v


def fix_radius(m):
    val = m.group(1)
    imp = '!important' if '!important' in val else ''
    parts = val.replace('!important', '').split()
    return 'border-radius:' + ' '.join(_r(x) for x in parts) + imp


def fix_css(css):
    css = re.sub(r'#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b', map_hex, css)
    css = re.sub(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)', map_rgba, css)
    css = re.sub(r'border-radius\s*:\s*([^;}]+)', fix_radius, css)
    css = re.sub(r'(border(?:-(?:top|bottom|left|right|inline-start|inline-end))?\s*:\s*)1\.5px', r'\g<1>1px', css)
    css = SERIF.sub('"Assistant","Heebo",system-ui,sans-serif', css)
    return css


def apply(page):
    page = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + fix_css(m.group(2)) + m.group(3), page, flags=re.S)
    page = fix_markup(page)
    page = re.sub(r'(<meta name="theme-color" content=")[^"]*', r'\g<1>#263B55', page)
    page = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?family=[^"]*" rel="stylesheet">', FONTS, page)
    return page


def main():
    for p in PAGES:
        f = os.path.join(ROOT, p)
        if not os.path.exists(f): continue
        s = open(f, encoding='utf-8').read()
        t = apply(s)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t)
            print('צבעים וגופן:', p)


if __name__ == '__main__':
    main()
