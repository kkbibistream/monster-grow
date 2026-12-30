"""列出遊戲裡所有破音字和前後文，用來檢查 PHR。用法：python tools/multi.py <bpmfvs 資料夾>"""
import re,sys,pathlib,collections
t={}
for l in (pathlib.Path(sys.argv[1])/'phonetic/phonic_table_Z.txt').read_text(encoding='utf-8').splitlines():
    a=l.split('\t');t[a[0]]=[x for x in a[3:] if x]
h=(pathlib.Path(__file__).parent.parent/'index.html').read_text(encoding='utf-8')
h=re.sub(r"const (PHR|T4)='[^']*'",'',h);h=re.sub(r'(^|\s)//.*|/\*.*?\*/','',h)
d=collections.defaultdict(set)
for m in re.finditer(r'[\u4e00-\u9fff]+',h):
    s=m[0]
    for i,c in enumerate(s):
        if len(t.get(c,[]))>1 and c not in '一不':d[c].add(s[max(0,i-2):i]+'['+c+']'+s[i+1:i+3])
for c in sorted(d):print(c,' '.join(f'{i}{x}' for i,x in enumerate(t[c])),'|',' '.join(sorted(d[c])))
