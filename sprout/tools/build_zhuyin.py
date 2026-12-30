"""改了 index.html 的中文字以後，要再跑一次，重新做注音字型 zhuyin.woff2。
用法：python tools/build_zhuyin.py <bpmfvs 資料夾>
  bpmfvs 來自 https://github.com/ButTaiwan/bpmfvs；需要 pip install fonttools brotli
"""
import re, sys, pathlib
from fontTools import subset
from fontTools.ttLib import TTFont

src = pathlib.Path(sys.argv[1]); root = pathlib.Path(__file__).resolve().parent.parent
page = root / 'index.html'; html = page.read_text(encoding='utf-8')
table = {}
for line in (src / 'phonetic/phonic_table_Z.txt').read_text(encoding='utf-8').splitlines():
    a = line.split('\t'); table[a[0]] = a[3:]
html = re.sub(r"const T4='[^']*'", "const T4=''", html)
used = sorted({c for c in html if '\u4e00' <= c <= '\u9fff'})
t4 = ''.join(c for c in used if table.get(c, [''])[0].endswith('ˋ'))
page.write_text(html.replace("const T4=''", f"const T4='{t4}'"), encoding='utf-8')

opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = []; opt.name_IDs = ['*']
opt.hinting = False
font = TTFont(src / 'fonts/BpmfHuninn-Regular.ttf')
s = subset.Subsetter(opt)
extra = set(range(0x20, 0x7f)) | set(range(0x3105, 0x312a)) | set(map(ord, 'ˊˇˋ˙×÷：，。！？、「」（）　＝《》＿')) | set(range(0xE01E0, 0xE01E5))
s.populate(unicodes={ord(c) for c in used} | extra)
s.subset(font); subset.save_font(font, str(root / 'zhuyin.woff2'), opt)
print(len(used), '個字；缺字：', [c for c in used if c not in table])
