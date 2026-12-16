"""Sharp hull consequences from the continued graph ledger. Every match uses full adjacency."""
import sys,lzma,json,os
from pathlib import Path
from itertools import combinations as choose
from collections import Counter
if not __debug__:raise SystemExit("enable assertions")
root=Path(__file__).resolve().parent
base=Path(os.environ.get("N23_BASE",root.parent)).resolve()
os.environ['N23_BASE']=str(base)
sys.path.insert(0,str(base/'families'))
from flip import adj,match
from chart import C,key,graph,old,queue,pairs,edges,oriented,triangulate,order,product_caps
def read(n):return json.load(lzma.open(base/'families/open'/n))
def classes():
 evidence=json.load(lzma.open(root/'coverage.json.xz'))
 ids=evidence['remaining']
 assert 1755 in ids and set(ids)<={1755,2458,530}
 return ids,evidence['assignments']
def face(t):
 i,j,k=t
 return min((i,j,k),(j,k,i),(k,i,j))
def coordinates(ids):
 code=json.loads((root/'two-disk.json').read_text())
 disk=triangulate(code["code"],code["boundary"])
 (depth,_,seed),seq=min(order(disk,k)for k in range(21))
 seed=disk[seed]
 inputs=sorted(edges(seed))+[key(x,k)for i,j,k in seq for x in [i,j]]
 assert len(inputs)==len(set(inputs))==43
 G={e for e in pairs if C["adjacency"][e[0]][e[1]]}
 fixed=G-{(2,6),(11,21)}
 assert len(fixed)==61 and set(inputs)<=fixed
 W=oriented(G,seed)[1]
 quads=[]
 for a,c in [(2,6),(11,21)]:
    b,d=W[c,a],W[a,c]
    assert [a,c] in C['pair_orbits'][37]['entries']
    assert {key(i,j)for i in [a,c]for j in [b,d]}<=fixed
    quads.append(dict(rim=[a,b,c,d],zero=[a,c],one=list(key(b,d))))
 assert [v['one'] for v in quads]==[[13,17],[15,20]]
 assert len(set(q for p in quads for q in p['rim']))==8
 F={face((i,j,k))for (i,j),k in W.items()if edges((i,j,k))<=fixed}
 assert len(F)==38 and {face(t)for t in disk}<=F
 near={m['queue_index']:m for m in read('near.json.xz')}
 secondary=json.load(open(base/'families/open/second.json'))
 result=[]
 for mask,i in enumerate([1755,2458,2458,530]):
    E=fixed.copy();T=F.copy()
    for j,q in enumerate(quads):
        a,b,c,d=q['rim']
        if mask>>j&1:a,b,c,d=b,c,d,a
        E.add(key(a,c));T.update([face((a,b,c)),face((a,c,d))])
    target=graph(queue[i])
    P=match(adj(E),adj(target)) if mask else old[1755]['chart_to_queue']
    assert sorted(P)==list(range(23)) and {key(P[x],P[y]) for x,y in E}==target
    h,z=oriented(E,seed)
    assert len(T)==42 and T=={face((a,b,c))for (a,b),c in z.items()}
    assert all(z[a,b]==c for a,b,c in disk)
    if i not in ids or mask==2:continue
    caps=product_caps(i,P)
    record=dict(queue_index=i,min5_index=old[i]['min5_index'],code=mask,label_to_queue=P,
         hinges=h,pair_bounds_e9=caps,closure_edges=sorted(E-set(inputs)))
    assert len(record['closure_edges'])==20
    if mask:
        assert caps[pairs.index((2,6))][1]<=526400000
        if mask==3:assert caps[pairs.index((11,21))][1]<=526400000
        o=near[i]['label_to_queue']
        cap={key(o[x],o[y]):t for x,y,t in secondary[str(i)]['near']}
        record["second"]=[[x,y,cap[key(P[x],P[y])]]for x,y,k,l in h]
        record["minimum_cap"]=near[i]["minimum_cap"]
        assert record["minimum_cap"][0]*1024<=542*record["minimum_cap"][1]
    result.append(record)
 assert {m['queue_index'] for m in result}==set(ids)
 print('PASS two disjoint patches',quads,'codes',[m['code']for m in result],'depth',depth)
 return dict(**code,quadrilaterals=quads,seed=seed,disk=disk,inputs=inputs,additions=seq,
             common_edges=sorted(fixed),common_faces=sorted(F),cases=result)
def flats(ids):
 # In a physical quadrilateral changing the diagonal is always possible.
 # The degree theorem implies that distinct such quadrilaterals are vertex-disjoint.
 G={i:graph(queue[i])for i in ids}
 A={i:adj(g)for i,g in G.items()}
 def known(E):
    H=adj(E)
    for i in ids:
        p=match(H,A[i])
        if p:
            assert sorted(p)==list(range(23)) and {key(p[x],p[y])for x,y in E}==G[i]
            return i
    return None
 data={}
 for i,g in G.items():
    opt=[]
    for a,b in sorted(g):
        c,d=sorted(A[i][a]&A[i][b]);assert (c,d)not in g
        target=known(g-{(a,b)}|{(c,d)})
        if target:opt.append(((a,b),(c,d),target))
    allowed=[]
    for k in range(1,len(opt)+1):
       group=[]
       for z in choose(opt,k):
          if len({v for e,f,j in z for v in e+f})!=4*k:continue
          if all(known(g-{e for e,f,j in q}|{f for e,f,j in q})for l in range(2,k+1)for q in choose(z,l)):
              group.append([e for e,f,j in z])
       if not group:break
       allowed.extend(group)
    data[i]=dict(single=opt,possible=allowed)
    print(i,'eligible',len(opt),'simultaneous',max(map(len,allowed),default=0))
 bound=max([len(y)for d in data.values()for y in d['possible']]+[0])
 assert bound<=2
 print('PASS maximum quadrilateral facets',bound)
 return dict(maximum=bound,cases=data)
def main():
 ids,assignments=classes()
 data=coordinates(ids)
 data['flats']=flats(ids)
 out=root/'two.json.xz'
 raw=(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode()
 if '--write' in sys.argv:out.write_bytes(lzma.compress(raw))
 assert lzma.decompress(out.read_bytes())==raw
if __name__=="__main__":main()
