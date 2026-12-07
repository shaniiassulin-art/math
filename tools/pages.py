#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pages.py - עמודי PDF כתמונות webp לקבצי הקורס: <id>-p<N>.webp ליד ה-PDF.
שימוש:  python3 tools/pages.py <site> <id> [<id> ...]   (רוחב 1241 - 150dpi לדף A4; מצגות: --slides, רוחב 1000)"""
import glob, os, subprocess, sys, tempfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def make(site, fid, width):
    d = os.path.join(ROOT, site, 'files')
    pdf = os.path.join(d, fid + '.pdf')
    for old in glob.glob(os.path.join(d, fid + '-p*.webp')):
        if old[len(os.path.join(d, fid + '-p')):-5].isdigit():
            os.remove(old)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-png', '-scale-to-x', str(width), '-scale-to-y', '-1', pdf, os.path.join(t, 'p')], check=True)
        fs = sorted(glob.glob(os.path.join(t, 'p-*.png')), key=lambda f: int(f.rsplit('-', 1)[1][:-4]))
        for i, f in enumerate(fs, 1):
            Image.open(f).convert('RGB').save(os.path.join(d, f'{fid}-p{i}.webp'), 'WEBP', quality=80, method=6)
    return len(fs)


if __name__ == '__main__':
    site, ids = sys.argv[1], [a for a in sys.argv[2:] if not a.startswith('--')]
    w = 1000 if '--slides' in sys.argv else 1241
    for i in ids:
        print(site, i, make(site, i, w), 'pages')
