"""Oriented realization charts and minimum-edge orbits for the explicitly unresolved graphs."""
import json,sys,lzma,csv,os,itertools,hashlib
from collections import Counter,deque
from fractions import Fraction as Q
from pathlib import Path
from domain import adj
import numpy as np
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
pairs=list(itertools.combinations(range(23),2))
def key(i,j):return tuple(sorted([i,j]))
def connect(A):
 triangles=[(i,j,k) for i,j,k in itertools.combinations(range(23),3) if j in A[i] and k in A[i]&A[j]]
 assert len(triangles)==42
 def turn(seed):
    q=deque([(seed,0)]);F={};seq=[];done=set();depth=[]
    while q:
        (i,j,k),d=q.popleft()
        t=tuple(sorted((i,j,k)))
        if t in F:
            assert F[t] in [(i,j,k),(j,k,i),(k,i,j)]
            continue
        if not done:done.update((i,j,k))
        else:
            assert i in done and j in done
            if k not in done:done.add(k);seq.append((i,j,k))
        F[t]=(i,j,k);depth.append(d)
        for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
            W=A[a]&A[b];assert len(W)==2 and c in W
            r,=W-{c}
            q.append(((b,a,r),d+1))
    assert len(done)==23 and len(F)==42 and len(seq)==20
    return (max(depth),sum(depth),seed),list(F.values()),seq
 val,F,S=min(map(turn,triangles))
 seed=F[0]
 roots=[key(i,j) for i,j in itertools.combinations(seed,2)]+[key(v,k) for i,j,k in S for v in (i,j)]
 assert len(set(roots))==len(roots)==43
 ori={(u,v):w for i,j,k in F for u,v,w in [(i,j,k),(j,k,i),(k,i,j)]}
 E=[(i,j) for i,j in pairs if j in A[i]]
 assert len(ori)==126 and len(E)==63 and set(roots)<=set(E)
 # Images of one directed face uniquely prescribe an automorphism, propagated through the dual.
 def lift(dst):
    M=dict(zip(seed,dst))
    for i,j,k in S:
        candidates=(A[M[i]]&A[M[j]])-set(M.values())
        if len(candidates)!=1:return None
        M[k],=candidates
    if len(set(M.values()))!=23 or any(M[j] not in A[M[i]] for i,j in E):return None
    return [M[i] for i in range(23)]
 perms=[p for f in triangles for image in itertools.permutations(f) if (p:=lift(image)) is not None]
 assert len(perms)>0 and list(range(23)) in perms
 orbits={}
 for i,j in E:
    z=sorted({key(p[i],p[j]) for p in perms})
    orbits[z[0]]=z
 assert sum(len(z) for z in orbits.values())==63 and set().union(*(set(z) for z in orbits.values()))==set(E)
 return dict(seed=seed,inputs=roots,additions=S,faces=F,closure_edges=sorted(set(E)-set(roots)),hinges=[(i,j,ori[i,j],ori[j,i]) for i,j in E],automorphisms=perms,edge_orbits=list(orbits.values()))
def ranges(A):
 a=Q('.3122');b=Q('.808')
 def bound(i,j):
    if j in A[i]:return a,b
    m=len(A[i]&A[j])
    low=2*m*a*a/(1+(m-1)*b)-1
    if m:return low,Q('.5264') if any(A[u]&A[i]&A[j] for u in A[i]&A[j]) else Q('.460')
    h=sum(len(A[k]&A[j]) for k in A[i])
    if h:return low,Q('.105') if h>1 else Q(0)
    B=A[i]|{i}
    for l in range(2,7):
        B=B|set.union(*(A[k] for k in B))
        if j in B:
            assert l>=4
            return low,Q({4:'-.259',5:'-.690',6:'-.950'}[l])
    raise ValueError('diameter')
 out=[]
 for i,j in pairs:
    l,h=bound(i,j)
    out.append([i,j,l*10**9//1,-((-h*10**9)//1)])
 return out
def run():
 p=Path('remaining')
 caps={}
 for r in csv.DictReader(open('../link/caps.csv')):
    i=int(r['queue_index']);f=Path(f'../link/ceilings/{i}.xz')
    assert i not in caps and hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    k,m,_=json.loads(lzma.decompress(f.read_bytes()));assert i==k and m==int(r['upper_numerator'])
    caps[i]=Q(m,1024)
 used=set()
 for r in csv.DictReader(open('../link/conditional.csv')):
    i=int(r['queue_index']);f=Path(f'../link/conditional/{i}.xz')
    assert i in caps and i not in used and hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    k,m,_=json.loads(lzma.decompress(f.read_bytes()));assert i==k and m==int(r['upper_numerator'])
    caps[i]=min(caps[i],Q(m,1024));used.add(i)
 tables=[]
 min5=json.loads(Path('../regular/index.json').read_text())
 cases=list(csv.DictReader((p/'open.csv').open()))
 assert set(caps)=={int(r['queue_index']) for r in cases if r['min5_index']!='600'}
 for row in cases:
    i=int(row['queue_index']);g=row['graph6'];m=row['min5_index']
    perm=list(range(23))
    if m=='600':
        r=json.loads((base/'targets/hull-600.json').read_text())
        y=min5[m][1]
        perm=[y.index(v) for v in r['local_to_graph6']]
    a=adj(g.encode())[perm][:,perm];A=[set(map(int,np.flatnonzero(q))) for q in a]
    chart=connect(A)
    if m=='600':assert a.tolist()==json.loads((base/'candidate/graph.json').read_text())['adjacency']
    item=dict(queue_index=i,min5_index=int(m) if m else None,graph6=g,chart_to_queue=perm,product_bounds_e9=ranges(A),chart=chart)
    if m=='600':item['exterior']=json.loads(Path('../chamber/open-slabs.json').read_text())
    else:
        z=caps[i]
        if m=='486':z=min(z,Q('.545'))
        if m=='744':z=min(z,Q('.520'))
        item['min_edge_strict_cap']=[z.numerator,z.denominator]
    tables.append(item)
 def export(x):return json.dumps(x,separators=(',',':'),sort_keys=True)
 raw=('\n'.join(map(export,tables))+'\n').encode()
 out=p/'charts.jsonl.xz'
 if '--write' in sys.argv:out.write_bytes(lzma.compress(raw,preset=5))
 assert lzma.decompress(out.read_bytes())==raw
 other=[q for q in tables if 'min_edge_strict_cap' in q]
 vals=[Q(*q['min_edge_strict_cap']) for q in other]
 print('charts',len(tables),'43 inputs each. Alternative minimum-edge upper bounds',sorted(Counter(map(float,vals)).items()))
 print('alternatives requiring weak edge',sum(z<=Q('.53') for z in vals),'total',len(other),'largest bound',float(max(vals)))
 print('all-contact alternatives',[(q['queue_index'],q['min5_index'],float(v)) for q,v in zip(other,vals) if v>Q('.53')])
 print('alternative edge representatives' ,sum(len(q['chart']['edge_orbits']) for q in other))
 print('PASS SHA256 of uncompressed charts',hashlib.sha256(raw).hexdigest())
if __name__=='__main__':run()
