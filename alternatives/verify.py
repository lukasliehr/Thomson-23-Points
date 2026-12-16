"""Rigorous angular exclusion on the broad hull graph, with additional edge lower bounds.
The verifier is independent of every search script and uses the original exact angular routines.
"""
import json,sys,itertools
from pathlib import Path
src=Path(__file__).resolve().parent
old=src if (src/'angle_check.py').exists() else src.parent/'maps'
sys.path.insert(0,str(old))
import angle_check as chk
from angle_check import graph,pd,N,R,scale
if not __debug__:raise RuntimeError('Assertions required')
def verify(path,faceerror=90,pairerror=4):
    d=json.loads(Path(path).read_text());idx=d['index']
    assert idx in [744,486]
    A=graph((old/'min5.g6').read_text().splitlines()[idx])
    groups=d['perms'];assert all(sorted(p)==list(range(23)) for p in groups)
    assert groups and all([p[i] for i in q] in groups for p in groups for q in groups)
    for p in groups:assert all({p[j] for j in v}==A[p[i]] for i,v in enumerate(A))
    for name,k in [('verts',1),('pairs',2),('faces',3)]:
        expected=set(t for t in itertools.combinations(range(N),k) if k!=3 or all(i in A[j] for i,j in itertools.combinations(t,2)))
        assert len(expected)=={1:23,2:253,3:42}[k]
        for o in d[name]:
            assert o==sorted([list(t) for t in {tuple(sorted(p[i] for i in o[0])) for p in groups}])
            for t in o:expected.remove(tuple(t))
        assert not expected
    a=R(d['lo']);b=R(808)/1000;assert a>R(47)/100 and a<R(7)/10
    chk.mid=(a+b)/2;chk.rad=(b-a)/2
    Z=d['Z'];cost=R(0)
    for z in Z:
        assert len(z)==N and all(len(row)==N for row in z)
        assert all(type(u)==int and u==z[j][i] for i,row in enumerate(z) for j,u in enumerate(row))
        pd([row.copy() for row in z]);cost-=R(sum(z[i][i] for i in range(N)))/scale
    lam=[R(t)/scale for t in d['lam']]
    assert all(type(t)==int for t in d['lam']) and len(lam)==len(d['verts'])
    vid={i:v for v,o in enumerate(d['verts']) for i, in o}
    pid={tuple(pair):p for p,o in enumerate(d['pairs']) for pair in o}
    cost-=2*R.pi()*sum(len(o)*l for l,o in zip(lam,d['verts']))
    assert len(d['beta'])==len(d['faces'])
    rank=1+len(d['beta'][0][0])
    q=[[R(0)]*rank for _ in d['pairs']];faces=[]
    from math import comb
    def translate(row):
        # x=(mid+rad*y-.64)/.17
        u=(100*chk.mid-64)/17;v=100*chk.rad/17
        return [sum(R(z)*comb(i,j)*u**(i-j)*v**j/scale for i,z in enumerate([0]+row) if i>=j) for j in range(rank)]
    for f,group in enumerate(d['faces']):
        tri=group[0];L=[len(group)*lam[vid[i]] for i in tri]
        assert len(d['beta'][f])==3 and all(len(t)==rank-1 and all(type(x)==int for x in t) for t in d['beta'][f])
        C=[translate(row) for row in d['beta'][f]]
        for k,i in enumerate(tri):
            p=pid[tuple(j for j in tri if j!=i)]
            q[p]=[x+y for x,y in zip(q[p],C[k])]
        faces.append((C,L))
    floors=d['floors'];k=len(q)
    assert len(floors)==k+len(faces) and all(type(t)==int for t in floors)
    from fractions import Fraction
    def charge(x):
        value=1000*Fraction(str(x))
        assert value.denominator==1 and value>=0
        return value.numerator
    floors=[R(t-charge(pairerror if i<k else faceerror))/10**9 for i,t in enumerate(floors)]
    bound=cost+sum(floors)
    print('graph',idx,'edge floor',a,'target',bound,flush=True)
    assert bound>R(203930190663)/10**9
    caps=[R(x)/1000 for x in [338,515,530]]
    if d.get("tight"):
        lo0=Fraction(d["lo"])
        assert lo0>Fraction(501,1000)
        cap=min(Fraction(530,1000),max(Fraction(501,1000),Fraction(1032,1000)-lo0))
        caps=[R(t.numerator)/t.denominator for t in (cap-Fraction(192,1000),min(cap,Fraction(515,1000)),cap)]
    count=0
    for p,o in enumerate(d['pairs']):
        i,j=o[0];m=len(A[i]&A[j])
        lo,hi=(a,b) if j in A[i] else ((2*m*a*a/(1+(m-1)*b)-1 if m else R(-1)),caps[m])
        z=[R(sum(y[r][s] for r,s in o))/scale for y in Z]
        count+=chk.pairbound(lo,hi,len(o),z,q[p],floors[p])
    print('pairs OK',count,'nodes',flush=True)
    # No hinge correction Q is needed in this check. All incidence polynomials cancel in the sum.
    for f,(C,L) in enumerate(faces):
        count=chk.facebound(C,L,floors[k+f])
        print('face OK',f,count,'nodes',flush=True)
    print('verified energy lower bound',bound,flush=True)
if __name__=='__main__':verify(sys.argv[1],*sys.argv[2:])
