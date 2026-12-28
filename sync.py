from pathlib import Path
import json
p = Path(__file__).with_name('index.html')
a, tail = p.read_text(encoding='utf8').split('const full=', 1)
_, b = tail.split('\nconst link=', 1)
data = json.dumps(p.with_name('read.md').read_text(encoding='utf8'),ensure_ascii=False).replace('<',r'\u003c')
p.write_text(a+'const full='+data+'\nconst link='+b,encoding='utf8')
