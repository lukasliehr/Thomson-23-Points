"""Find a common disk and choose compatible labelings, optimizing the size of the union of possible edges."""
from pathlib import Path
import numpy as np,sys,json,csv,os,itertools
from collections import defaultdict,Counter
from itertools import combinations as choose
src=Path(os.environ['N23_BASE'])
N=23
def read(g):
 assert len(g)==44 and g[0]=='V'
 b=''.join(format(ord(v)-63,'06b') for v in g[1:])
 a=[set() for i in range(N)]
 for j in range(N):
    for i in range(j):
        if b[j*(j-1)//2+i]=='1':a[j].add(i);a[i].add(j)
 return a
def edge(i,j):
 if i>j:i,j=j,i
 return 1<<(j*(j-1)//2+i)
def decode(a):
 return {(i,j)for j in range(N) for i in range(j) if a&edge(i,j)}
def bits(A,p):
 return sum(edge(i,j) for i,j in choose(range(N),2) if p[i] in A[p[j]])
def disk(s):
 d=list(map(int,s));q=list(range(N))
 F=[]
 while len(q)>3:
    v=next((x for x in q if d[x]==1),-1)
    if v<0:return []
    j=q.index(v);a=q[j-1];b=q[(j+1)%len(q)];F.append((a,v,b))
    d[a]-=1;d[b]-=1;q.remove(v)
 if any(d[t]!=1 for t in q):return []
 return F+[tuple(q)]
def statistics(s):
 T=[set(t)for t in disk(s)];keys=[]
 for k,A in enumerate(T):
    q=[(k,0)];seen={k}
    for i,d in q:
        for j,B in enumerate(T):
            if j not in seen and len(B&T[i])>=2:
                q.append((j,d+1));seen.add(j)
    assert len(seen)==21
    keys.append((q[-1][1],sum(t for i,t in q)))
 return min(keys)
def best(s,A,width):
 k,D=statistics(s)
 order=sorted(A,key=lambda i:(len(A[i]),i))
 out=[(0,(1<<253)-1,())]
 for i in order:
    states={}
    for u,v,p in out:
        for e,w in A[i].items():
            states[u|e,v&e]=p+(w,)
    def cost(z):
        u,v=z;return u.bit_count()-v.bit_count()
    out=[(u,v,states[u,v]) for u,v in sorted(states,key=cost)[:width]]
 u,v,p=out[0]
 choices=dict(zip(order,p))
 allset={i:set(A[i].keys()) for i in A}
 def edge_overlap(k,p):return 63-(bits(g[k],p)&bits(g[1755],choices[1755])).bit_count()
 moved=[edge_overlap(j,r) for j,r in choices.items()]
 return (u.bit_count()-v.bit_count(),k,D,u.bit_count(),-v.bit_count(),max(moved),sum(moved)),choices
if __name__=='__main__':
 g={int(i):read(l) for i,l in map(str.split,Path('stage').read_text().splitlines())}
 data=defaultdict(lambda:defaultdict(dict))
 for r in Path('option').read_text().splitlines():
    s,i,*p=r.split();i=int(i)
    p=list(map(int,p));e=bits(g[i],p);data[s][i].setdefault(e,p)
 res=[]
 for s,P in data.items():
    assert len(P)==len(g)
    f=disk(s)
    if len(f)!=21:continue
    D=set(tuple(sorted(t)) for x in f for t in choose(x,2))
    if len(D)!=43 or any(not D<=decode(e) for idx in P for e in P[idx]):continue
    cost,Q=best(s,P,60)
    res.append((list(cost),s,Q))
 print('valid',len(res),'of',len(data))
 for fn in [lambda c:c[0],lambda c:(c[0][1],*c[0]),lambda c:(4*c[0][1]+c[0][0],*c[0]),lambda c:(c[0][-2],c[0][-1],*c[0])]:
    score,s,P=min(res,key=fn)
    print(score,s)
 Path('families.json').write_text(json.dumps(sorted(res),separators=(',',':'))+'\n')
