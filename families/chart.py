"""Rebuild one common, oriented coordinate system. The checks are combinatorial and rational."""
from pathlib import Path
from itertools import combinations as choose
from collections import Counter
import csv,os,lzma,json,sys,hashlib
from fractions import Fraction as Q
if not __debug__:raise SystemExit('enable assertions')
here=Path(__file__).resolve().parent
src=Path(os.environ.get('N23_BASE',here.parent))
queue=(src/'next/queues/order23-through-six.g6').read_text().splitlines()
C=json.loads((src/'candidate/graph.json').read_text())
old={r['queue_index']:r for r in map(json.loads,lzma.open(src/'stage3/remaining/charts.jsonl.xz','rt'))}
pairs=list(choose(range(23),2))
def key(i,j):return (min(i,j),max(i,j))
def edges(f):return {key(i,j) for i,j in choose(f,2)}
def graph(code):
 assert len(code)==44 and code[0]=='V' and all(63<=ord(c)<=126 for c in code)
 s=''.join(format(ord(v)-63,'06b') for v in code[1:])
 assert '1' not in s[253:]
 E={(i,j) for i,j in pairs if s[j*(j-1)//2+i]=='1'}
 assert len(E)==63
 return E
def oriented(E,seed):
 A=[{j for j in range(23) if key(i,j) in E}for i in range(23)]
 faces=[seed];seen={tuple(sorted(seed))}
 for i,j,k in faces:
    for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
        u=A[a]&A[b];assert c in u and len(u)==2
        d,=u-{c};r=tuple(sorted((b,a,d)))
        if r not in seen:seen.add(r);faces.append((b,a,d))
 oriented={(a,b):c for i,j,k in faces for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]}
 assert len(seen)==42 and len(oriented)==126 and set(oriented)=={q for i,j in E for q in [(i,j),(j,i)]}
 return [[i,j,oriented[i,j],oriented[j,i]] for i,j in sorted(E)],oriented
def triangulate(code,vertices):
 assert len(code)==23 and sorted(vertices)==list(range(23))
 v=list(vertices);d=dict(zip(v,map(int,code)));out=[]
 while len(v)>3:
    i=next(i for i,t in enumerate(v) if d[t]==1)
    x,y,z=v[i-1],v[i],v[(i+1)%len(v)]
    out.append((x,y,z));d[x]-=1;d[z]-=1;v.pop(i)
 assert all(d[i]==1 for i in v)
 out.append(tuple(v))
 assert len(set.union(*(edges(f) for f in out)))==43
 return out
def order(F,k):
 t=[k];dep={k:0};done=set(F[k]);S=[];known=set(edges(F[k]))
 for j in t:
    for h,v in enumerate(F):
        if h in dep or len(set(v)&set(F[j]))!=2:continue
        a,=set(v)-set(F[j])
        p=v.index(a);q,r=v[(p+1)%3],v[(p+2)%3]
        assert a not in done and q in done and r in done and key(q,r) in known
        S.append([q,r,a]);dep[h]=dep[j]+1;t.append(h);done.add(a);known|=edges(v)
 assert len(t)==21 and len(done)==23 and len(S)==20 and len(known)==43
 return (max(dep.values()),sum(dep.values()),k),S
def product_caps(idx,P):
 T=old[idx];v=T['chart_to_queue']
 h={key(v[a],v[b]):(lo,hi) for a,b,lo,hi in T['product_bounds_e9']}
 return [h[key(P[a],P[b])] for a,b in pairs]
def construct(ids,maps,cuts):
 F=triangulate(maps['code'],maps['boundary'])
 (depth,total,ik),seq=min(order(F,k)for k in range(21))
 seed=F[ik];inputs=sorted(edges(seed))+[key(x,k) for i,j,k in seq for x in [i,j]]
 assert len(inputs)==len(set(inputs))==43
 records=[];masks=[];bounds=[]
 for i in ids:
    P=maps['embeddings'][str(i)]
    assert sorted(P)==list(range(23))
    A=graph(queue[i]);E={p for p in pairs if key(P[p[0]],P[p[1]]) in A}
    h,w=oriented(E,seed)
    assert all(w[a,b]==c for a,b,c in F)
    assert set(inputs)<=E
    if i==1755:
        assert E=={(a,b)for a,b in pairs if C['adjacency'][a][b]}
        assert P==old[1755]['chart_to_queue']
        assert {w[2,6],w[6,2]}=={13,17} and (13,17) not in E
    else:
        assert {w[13,17],w[17,13]}=={2,6} and (2,6) not in E
    caps=product_caps(i,P)
    assert all((u in E)==(r[1]==808000000) for u,r in zip(pairs,caps))
    if i!=1755:assert caps[pairs.index((2,6))][1]<=526400000
    item=dict(queue_index=i,min5_index=old[i]['min5_index'],label_to_queue=P,hinges=h,closure_edges=sorted(E-set(inputs)),pair_bounds_e9=caps)
    assert len(item['closure_edges'])==20
    if i!=1755:
        a=min(Q(542,1024),Q(*old[i]['min_edge_strict_cap']))
        item['minimum_cap']=[a.numerator,a.denominator]
    masks.append(E);bounds.append(caps);records.append(item)
 common=set.intersection(*masks);union=set.union(*masks);vary=sorted(union-common)
 assert len(common)>=52 and len(vary)<=23
 for E,r in zip(masks,records):r['selected']=[j for j,v in enumerate(vary) if v in E]
 assert len({tuple(r['selected'])for r in records})==len(records)
 I=[E for i,E in zip(ids,masks) if i!=1755]
 only=set.intersection(*I)
 assert (13,17) in only and (2,6) not in set.union(*I)
 assert cuts[0]['orbit']==37 and cuts[0]['pair']==[2,6] and cuts[0]['boundary_e9']>=526400000
 for d in cuts:
    assert d['direction']=='<=' and tuple(d['pair']) in masks[ids.index(1755)]
    assert list(d['pair'])==C['pair_orbits'][d['orbit']]['pair']
    assert sorted({key(a[d['pair'][0]],a[d['pair'][1]])for a in C['automorphisms']})==sorted(tuple(e) for e in C['pair_orbits'][d['orbit']]['entries'])
 print('common disk',len(ids),'cases',len(common),'permanent edges',len(vary),'optional',63-len(common),'per mask','depth',depth)
 print('common triangular faces',sum(edges(f)<=common for f in choose(range(23),3)),'outside union',253-len(union))
 print('PASS 43 products for all masks. Common quadrilateral diagonal changes from 2-6 to 13-17.')
 P=[[a,b,min(v[0] for v in t),max(v[1] for v in t)]for (a,b),t in zip(pairs,zip(*bounds))]
 return dict(boundary=maps['boundary'],disk=F,seed=seed,inputs=inputs,additions=seq,depth=depth,always_edges=sorted(common),optional_edges=vary,all_pair_bounds_e9=P,cases=records,lower_tests=cuts)
def main():
 target=here/'open'
 ids=[int(r['queue_index'])for r in csv.DictReader((target/'graphs.csv').open())]
 assert ids==sorted(set(ids)) and 1755 in ids
 maps=json.loads((here/'disk.json').read_text())
 cuts=json.loads((here.parent/'terminal/remaining.json').read_text())
 obj=construct(ids,maps,cuts)
 obj['second']=maps.get('second',[0,6])
 from quads import verify,tasks
 verify(obj)
 obj['comparisons']=tasks(obj)
 schedule=json.dumps(obj['comparisons'],indent=1)+'\n'
 cou=target/'tests.json'
 if '--write' in sys.argv:cou.write_text(schedule)
 assert cou.read_text()==schedule
 raw=(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
 out=target/'common.json.xz'
 if '--write' in sys.argv:out.write_bytes(lzma.compress(raw,preset=5))
 assert lzma.decompress(out.read_bytes())==raw
 print('common data',hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()
