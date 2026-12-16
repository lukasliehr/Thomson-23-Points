"""Generate the remaining 22 closed *open proof obligations*.
Use from the candidate directory. A '-' or '+' denotes t <= cut or t >= cut.
This only proves the covering implication. No exclusion is claimed here.
"""
from pathlib import Path
import json,sys
from itertools import combinations
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'references/study/study'))
from local import A,M,normed,ctx

if not __debug__: raise RuntimeError("Run without -O")
ctx.prec=220
n=23
data=json.loads((here/'graph.json').read_text())
adj=data['adjacency']
pairs=list(combinations(range(n),2))
edges={(i,j) for i,j in pairs if adj[i][j]}
rows=[[A(int(v)) for v in s.split()] for s in (here/'reference.txt').read_text().splitlines()]
X=M([[v+A(0,'1e-43') for v in row] for row in normed(rows)])
G=X*X.transpose()
scale=10**9
w=6499999
assert len(edges)==63
assert all(G[i,j]>A('.53') if (i,j) in edges else G[i,j]<A('.46') for i,j in pairs)
for p in data['automorphisms']:
    assert sorted(p)==list(range(n))
    assert all(adj[i][j]==adj[p[i]][p[j]] for i,j in pairs)
seen=set()
slabs=[]
for k,o in enumerate(data['pair_orbits']):
    i,j=o['pair']
    if (i,j) not in edges:continue
    orbit={tuple(sorted((p[i],p[j]))) for p in data['automorphisms']}
    assert orbit=={tuple(e) for e in o['entries']}
    assert orbit<=edges and seen.isdisjoint(orbit)
    seen.update(orbit)
    center=int((G[i,j]*scale+A('.5')).floor().unique_fmpz())
    assert all(abs(G[x,y]*scale-center)<1 for x,y in orbit)
    for sign in (-1,1):
        slabs.append({'orbit':k,'pair':[i,j],'direction':'<=' if sign<0 else '>=',
                      'boundary_e9':center+sign*w})
assert seen==edges and len(slabs)==22
assert A(w+1)/scale<A('.00650000001') and (w+1)*10000==65*scale
if __name__=='__main__':
    target=here/'open-slabs.json'
    if '--write' in sys.argv:
        target.write_text(json.dumps(slabs,indent=1)+'\n')
    assert json.loads(target.read_text())==slabs
    print('PASS cover only. All 63 contacts, 11 orbits, 22 remaining slabs.')
