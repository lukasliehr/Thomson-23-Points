"""Verify the single-pair exclusions using rational Bernstein coefficients.
Only graph.json and the integer factors are read. Uses no solver or C++ code.
"""
import numpy as np
from configcuts import *
from math import comb
import lzma,sys
D=8
S=1<<26
scale=1<<30
ranks=[13,7,5,5,4,4,3,3]
U=Q('203.930190663')

def polynomials():
    # r*(1/r) and r*(-2)P_l(1-r^2/2)
    T=[[Q(1)],[Q(1),Q(0),-Q(1,2)]]
    for k in range(1,D):
        new=[Q(0)]*(len(T[-1])+2)
        for i,v in enumerate(T[-1]):
            new[i]+=(2*k+1)*v
            new[i+2]-=Q(2*k+1,2)*v
        for i,v in enumerate(T[-2]):
            new[i]-=k*v
        T.append([v/(k+1) for v in new])
    return [[Q(1)]]+[[Q(0)]+[-2*v for v in row] for row in T[1:]]

def subdivide(p,x,y):
    # Degree elevation to a common degree, followed by de Casteljau.
    n=2*D+1
    z=[sum(p[j]*comb(j,i)*x**(j-i) for j in range(i,len(p)))*
       (y-x)**i/comb(n,i) for i in range(len(p))]
    root=[sum(z[k]*comb(i,k) for k in range(min(i+1,len(z)))) for i in range(n+1)]
    def walk(w,h):
        if h==1:
            yield w
            return
        assert h%2==0
        left,right=[w[0]],[w[-1]]
        while len(w)>1:
            w=[(a+b)/2 for a,b in zip(w,w[1:])]
            left.append(w[0]);right.append(w[-1])
        yield from walk(left,h//2)
        yield from walk(right[::-1],h//2)
    yield from walk(root,steps)

def table(lo,hi):
    x,y=range_chord(lo,hi)
    assert 0<x<y and x*x<=2-2*hi and y*y>=2-2*lo
    blocks=[subdivide(p,x,y) for p in polynomials()+[[Q(0),Q(1)]]]
    out=[]
    for group in zip(*blocks,strict=True):
        row=[]
        for w in zip(*group,strict=True):
            assert w[-1]>0
            v=[(u*S)//w[-1] for u in w[:-1]]
            assert max(map(abs,v))<=1<<28
            row.append(v)
        out.append(row)
    assert len(out)==steps
    return np.array(out,dtype=np.int64)

def integer_bound(factors,locations,matrix,i,high,slot):
    assert len(factors)==sum(ranks)
    assert all(len(row)==23 and all(type(x)==int and -32768<=x<32768 for x in row) for row in factors)
    f=np.array(factors,dtype=np.int64)
    q=np.zeros((len(pairs),D+1),dtype=np.int64)
    q[:,0]=scale
    offset=0
    for degree,r in enumerate(ranks,1):
        m=f[offset:offset+r];offset+=r
        q[:,degree]=(m.T@m)[np.triu_indices(23,1)]
    # Products and sums fit signed int64 by the tested absolute row sums.
    assert max(np.sum(np.abs(q),axis=1))<2**34
    loss=int(np.minimum(q,0).sum())
    out=loss-int((f*f).sum())*S
    for e,loc in locations.items():
        cuts=matrix[e]
        ids=[j for j in loc if j!=i]
        if ids:
            w=q[ids]@cuts.reshape(-1,D+1).T
            out+=sum(map(int,w.min(axis=1)))
        if i in loc:
            chunk=cuts[:slot] if high else cuts[slot:]
            out+=int((chunk@q[i]).min())
    return Q(out,scale*S)

def run():
    assert len(A)==23 and all(len(r)==23 for r in A)
    assert all(A[i][j]==A[j][i] and A[i][j] in (0,1) for i,j in pairs)
    matrix={e:table(*e) for e in set(domain)}
    locations={e:[j for j,q in enumerate(domain) if q==e] for e in matrix}
    assert sorted(j for v in locations.values() for j in v)==list(range(253))
    active=[list(u) for u in domain]
    for p in meta['automorphisms']:
        assert sorted(p)==list(range(23))
        assert all(A[i][j]==A[p[i]][p[j]] for i,j in pairs)
    with lzma.open(HERE/('cuts-'+case+'.xz'),'rt') as f:
        rows=json.load(f)
    floor=Q(1000)
    count=0
    seen=set()
    for k,high,slot,fac in rows:
        assert type(k)==type(high)==type(slot)==int
        assert 0<=k<len(rep) and high in (0,1) and 0<slot<steps
        i=rep[k]
        threshold=variants[domain[i]][slot]
        assert domain[i][0]<threshold<domain[i][1]
        lower=integer_bound(fac,locations,matrix,i,high,slot)
        assert lower>U,(k,high,float(lower))
        floor=min(floor,lower)
        x,y=pairs[i]
        members={pairs.index(tuple(sorted((p[x],p[y])))) for p in meta['automorphisms']}
        for j in members:
            assert domain[i]==domain[j] and (j,high) not in seen
            seen.add((j,high))
            active[j][high]=threshold
        count+=len(members)
        print(k,pairs[i],len(members),'<' if high else '>',round(float(threshold),8),'energy >=',lower*10**10//1/10**10)
    assert rows and all(l<r for l,r in active)
    narrowed=sum(tuple(z)!=e for z,e in zip(active,domain))
    print('PASS',len(rows),'orbit cuts,',count,'individual endpoints on',narrowed,'pairs')
    print('Energy at least',floor*10**10//1/10**10,'before eliminating each forbidden region.')
    print('Boxes use a =',a,'h =',h,'b =',b)
    return active
if __name__=='__main__':run()
