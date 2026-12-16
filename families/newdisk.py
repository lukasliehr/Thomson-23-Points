"""Generate discovery data for a disk that supports both representations of each key."""
from chart import *
from collections import Counter
import subprocess
ref={key(i,j)for i,j in pairs if C["adjacency"][i][j]}
q=json.loads(Path("five7-0.json").read_text())
removed={(0,2),(0,17),(2,6),(5,7),(14,21),(14,22),(11,19)}
faces=[v for v in choose(range(23),3)if edges(v)<=ref-removed]
x=" ".join(map(str,[len(faces)]+[v for f in faces for v in f]))
cnt,dep,tot,mask=map(int,subprocess.check_output(["./diskfast"],input=x.encode()).split())
print(cnt,dep,tot,mask)
D=[f for j,f in enumerate(faces)if mask>>j&1]
ec=Counter(e for f in D for e in edges(f))
border={x for x,c in ec.items() if c==1}
path=[0]
while len(path)<23:
    path.append(min(v for v in range(23) if v not in path and key(path[-1],v) in border))
code=''.join(str(sum(v in f for f in D)) for v in path)
F=triangulate(code,path);assert {tuple(sorted(v)) for v in F}==set(D)
assert min(order(F,k)[0]for k in range(21))[:2]==(dep,tot)
q.update(code=code,boundary=path)
Path('final8.json').write_text(json.dumps(q,separators=(',',':'),sort_keys=True)+'\n')
