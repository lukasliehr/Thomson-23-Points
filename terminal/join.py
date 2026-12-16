"""Audit the all-contact implication relative to the archived conditional comparisons."""
from pathlib import Path
import sys,os,csv,json
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ['N23_BASE'])
graphs=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
regular=(base/'maps/min5.g6').read_bytes().splitlines()
def rows(path):
 with open(path,newline='') as f:return list(csv.DictReader(f))
remaining=rows(base/'stage3/remaining/open.csv')
assert len(remaining)==129
g={int(r['queue_index']):r for r in remaining}
assert len(g)==129 and all(graphs[i]==r['graph6'].encode() for i,r in g.items())
index=json.loads((base/'regular/index.json').read_text())
def graph(code):
 assert len(code)==44 and code[0]==86
 z=[[0]*23 for _ in range(23)]
 for j in range(23):
   for i in range(j):
    k=j*(j-1)//2+i
    z[j][i]=z[i][j]=(code[1+k//6]-63)>>(5-k%6)&1
 return z
def mapped(k):
 i,p=index[str(k)]
 assert g[i]['min5_index']==str(k)
 assert sorted(p)==list(range(23))
 A,B=graph(graphs[i]),graph(regular[k])
 assert all(A[a][b]==B[p[a]][p[b]] for a in range(23) for b in range(23))
 return i
def thresholds(path):
 return {int(r['queue_index']) for r in rows(path) if int(r['upper_numerator'])*100<=53*1024}
prior=thresholds(base/'link/caps.csv')|thresholds(base/'link/conditional.csv')
prior.add(mapped(744)) # separate .520 witness
alternatives={mapped(k) for k in (130,486,800,1049)}
candidate=mapped(600)
assert set(g)-prior==alternatives|{candidate}
current=rows(sys.argv[1])
proven={int(r['queue_index']) for r in current if int(r['upper_numerator'])<=542}
assert len(proven)==len(current) and proven==alternatives
assert set(g)-prior-proven=={candidate}
print('PASS all-contact implication from the 129-key archive')
print('remaining queue',candidate,'min5',g[candidate]['min5_index'])
