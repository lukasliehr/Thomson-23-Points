"""Necessary closure under retriangulation of flat facets, with no numerical assumptions."""
from flip import *
from functools import lru_cache
import itertools
def closure():
 rows=list(csv.DictReader((here/'open/graphs.csv').open()))
 G={int(r['queue_index']):graph(r["graph6"]) for r in rows}
 A={i:adj(g) for i,g in G.items()}
 def signature(a):
    return tuple(sorted(sum(32**len(a[k]) for k in q) for q in a))
 sig={j:signature(a) for j,a in A.items()}
 @lru_cache(None)
 def known(g):
    B=adj(g);v=signature(B)
    for j in G:
        if v!=sig[j]:continue
        p=match(B,A[j])
        if p:
            assert sorted(p)==list(range(23)) and {key(p[x],p[y])for x,y in g}==G[j]
            return j
    return None
 result={}
 for i,g in G.items():
    pairs={}
    for e in sorted(g):
        a,b=e
        x,y=sorted(A[i][a]&A[i][b])
        assert (x,y) not in g
        f=(x,y)
        target=known(frozenset(g-{e}|{f}))
        if target is not None:pairs[e]=(f,target)
    touching=[]
    def hits(e,f):
        e2=pairs[e][0]
        return bool(set(e)&set(f) and set(f)&set(e2))
    for e,f in itertools.combinations(pairs,2):
        assert hits(e,f)==hits(f,e)
        if hits(e,f):touching.append([e,f])
    def search(selected,rest,family):
        yield selected
        for j,e in enumerate(rest):
            new=[]
            for b in family:
                other=pairs[e][0]
                if e not in b or other in b:break
                u=frozenset(b-{e}|{other})
                if known(u) is None:break
                new.append(u)
            else:
                yield from search(selected+[e],[z for z in rest[j+1:] if not hits(z,e)],family+new)
    choices=list(search([],list(pairs),[frozenset(g)]))
    mx=max(map(len,choices))
    print(i,'eligible',len(pairs),'adjacent',len(touching),'max independent',mx,'targets',Counter(j for f,j in pairs.values()),flush=True)
    result[i]=dict(single=[[e,*pairs[e]]for e in pairs],touching=touching,separate=choices)
 assert max(len(S)for v in result.values()for S in v["separate"])<=3
 assert not any(v["touching"]for v in result.values())
 print("All simultaneous flat facets are quadrilaterals, at most three")
 p=here/'open/ties.json'
 s=json.dumps(result,separators=(',',':'),sort_keys=True)+'\n'
 if '--write' in sys.argv:p.write_text(s)
 assert p.read_text()==s
 print('PASS flip constraints',len(G),'keys')
if __name__=="__main__":closure()
