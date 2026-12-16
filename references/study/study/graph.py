"""Finite permutation check. Run after local.py. No graph library required."""
from pathlib import Path
from flint import arb as A, arb_mat as M, ctx
from local import normed
from itertools import combinations
from collections import Counter
import json,sys
if not __debug__: raise RuntimeError('Assertions must be enabled')
ctx.prec=420
def automorphisms(g):
    n=len(g)
    def recurse(c,d):
        while True:
            l,r=[],[]
            for colors,sigs in ((c,l),(d,r)):
                for i,row in enumerate(g):
                    sigs.append((colors[i],tuple(sorted((b,colors[j]) for j,b in enumerate(row)))))
            if Counter(l)!=Counter(r): return
            rank={v:i for i,v in enumerate(sorted(set(l)))}
            old=len(set(c))
            c,d=([rank[v] for v in arr] for arr in (l,r))
            if len(rank)==old: break
        if old==n:
            p=[d.index(k) for k in c]
            assert all(g[i][j]==g[p[i]][p[j]] for i in range(n) for j in range(n))
            yield tuple(p)
            return
        _,k=min((a,k) for k,a in Counter(c).items() if a>1)
        i=c.index(k)
        for j in range(n):
            if d[j]==k: yield from recurse(c[:i]+[old]+c[i+1:],d[:j]+[old]+d[j+1:])
    yield from recurse([0]*n,[0]*n)
def describe(n):
    folder=Path(f'N{n}') if n>=17 else Path('study')/f'N{n}'
    x=normed([[A(int(v)) for v in line.split()] for line in (folder/'reference.txt').read_text().splitlines()])
    assert len(x)==n
    G=(M(x)*M(x).transpose()).tolist()
    pairs=list(combinations(range(n),2))
    t=sorted([float(G[i][j]) for i,j in pairs],reverse=True)
    if n in (15,16,17,18):
        theta={15:200,16:300,17:370,18:370}[n]
    else:
        # Exploratory choice only. Search wide splits near triangulation size.
        options=[]
        for k in range(3*n-12,3*n-5):
            if t[k-1]-t[k]<.0011: continue
            cut=round(500*(t[k-1]+t[k]))
            deg=[sum(i!=j and float(G[i][j])>=cut/1000 for j in range(n)) for i in range(n)]
            options.append((min(deg)>=4 and max(deg)<=6,t[k-1]-t[k],cut))
        theta=max(options)[2]
    graph=[[0]*n for _ in range(n)]
    for i,j in pairs:
        assert abs(G[i][j]-A(theta)/1000)>A('1e-12')
        graph[i][j]=graph[j][i]=int(G[i][j]>A(theta)/1000)
    perms=sorted(set(automorphisms(graph)))
    sym=[]
    for p in perms:
        err=[abs(G[i][j]-G[p[i]][p[j]]) for i,j in pairs]
        if all(e<A('1e-80') for e in err): sym.append(p)
        else: assert any(e>A('1e-20') for e in err)
    def orbit(i,j):
        return sorted({tuple(sorted((p[i],p[j]))) for p in sym})
    orbs=[]
    for i,j in pairs:
        o=orbit(i,j)
        if o[0]==(i,j):
            orbs.append(dict(pair=[i,j],size=len(o),t=G[i][j].str(19,radius=False),entries=o))
    assert sum(o['size'] for o in orbs)==len(pairs)
    m=sum(map(sum,graph))//2
    tr=sum(graph[i][j]*graph[j][k]*graph[i][k] for i,j,k in combinations(range(n),3))
    intervals=[]
    for val in [t[m],t[m-1]]:
        k=round(val*10**10)
        intervals.append(k)
    for i,j in pairs:
        if graph[i][j]: assert G[i][j]>A(intervals[1]-1)/10**10
        else: assert G[i][j]<A(intervals[0]+1)/10**10
    data=dict(threshold_milli=theta,edges=m,triangles=tr,degrees=sorted(map(sum,graph)),
              max_nonedge_upper_e10=intervals[0]+2,min_edge_lower_e10=intervals[1]-2,
              graph_order=len(perms),symmetry_order=len(sym),vertex_orbits=sorted({tuple(sorted({p[i] for p in sym})) for i in range(n)}),
              pair_orbits=sorted(orbs,key=lambda e:float(e['t'])),adjacency=graph,automorphisms=perms,symmetry=sym)
    if n in (17,18):
        assert len(perms)==len(sym)==(20 if n==17 else 16)
        # Indices are in the order of the ring model. Each ring contains
        # successive vertices with azimuthal spacing 2*pi/q.
        poles,rings,phase,heights=(
           ([4,5],[[15,14,1,8,16],[6,7,2,3,9],[13,12,0,11,10]],[0,1,0],['.60955759905548','0','-.60955759905548'])
           if n==17 else
           ([1,16],[[12,6,0,17],[14,15,3,13],[7,4,11,8],[9,10,5,2]],[0,1,0,1],
           ['.67514716845030','.20341042434316','-.20341042434316','-.67514716845030']))
        q=len(rings[0]); zz=[None]*n; zz[poles[0]]=[0,0,1];zz[poles[1]]=[0,0,-1]
        for r,ph,h in zip(rings,phase,heights):
            a=A(h); b=(1-a*a).sqrt()
            for j,i in enumerate(r):
                u=A.pi()*(2*j+ph)/q
                zz[i]=[b*u.cos(),b*u.sin(),a]
        G0=M(zz)*M(zz).transpose()
        assert all(abs(G0[i,j]-G[i][j])<A('1e-13') for i,j in pairs)
        data.update(poles=poles,rings=rings,phase_pi_over_q=phase,heights=heights)
        # Check generating permutations in the ring indexing.
        def generator(step=1,sign=1,flip=False):
            p=list(range(n))
            if flip: p[poles[0]],p[poles[1]]=poles[1],poles[0]
            for k,ring in enumerate(rings):
                o=len(rings)-1-k if flip else k
                for j,i in enumerate(ring):
                    az=(sign*(2*j+phase[k])+step-phase[o])%(2*q)
                    assert az%2==0
                    p[i]=rings[o][az//2]
            assert tuple(p) in sym
            return p
        data['generators']=[generator(2),generator(0,-1),generator(int(n==18),1,True)]
    if '--record' in sys.argv:
        (folder/'graph.json').write_text(json.dumps(data,indent=1)+'\n')
    else:
        saved=json.loads((folder/'graph.json').read_text())
        assert saved==json.loads(json.dumps(data))
    print(n,theta,m,tr,sorted(Counter(map(sum,graph)).items()),round(t[m],6),round(t[m-1],6),len(perms),len(sym),len(orbs),flush=True)
if __name__=='__main__':
    for n in [int(s) for s in sys.argv[1:] if s!='--record'] or range(15,33):describe(n)
