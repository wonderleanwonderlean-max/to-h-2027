# 从 Noto Serif SC（SIL OFL 1.1）裁出 index.html 用到的字，生成 serif.woff。改了文案后重跑：
#   python tools/mkfont.py
import re, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
root = pathlib.Path(__file__).resolve().parent.parent
html = ''.join((root / p).read_text(encoding='utf-8') for p in ('index.html', 'tools/build_preview.py', 'tools/v9/script.js'))
chars = {c for c in html if ord(c) > 0x2000} | {chr(i) for i in range(32, 127)} | set('·×')
f = TTFont('C:/Windows/Fonts/NotoSerifSC-VF.ttf')
o = subset.Options(); o.layout_features = ['kern']; o.hinting = False; o.name_IDs = [0, 1, 2, 13, 14]
s = subset.Subsetter(o); s.populate(unicodes=[ord(c) for c in chars]); s.subset(f)
instantiateVariableFont(f, {'wght': 400}, inplace=True)
f.flavor = 'woff'; f.save(root / 'serif.woff')
print(len(chars), 'chars,', (root / 'serif.woff').stat().st_size, 'bytes; missing:', [hex(ord(c)) for c in chars if ord(c) not in f.getBestCmap()])
