"""Exact verifier for a degree-three star of N=23. No graph input."""
from fractions import Fraction as Q
import math,json,sys,os
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions required')
root=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
peak=json.loads((root/'angles'/'peak.json').read_text())
assert peak['degrees']==[0] and peak['shape']=='trunc'
def scale(p,x): return [x*t for t in p]
def add(p,q):
    r=[Q(0)]*max(len(p),len(q))
    for poly in (p,q):
        for i,v in enumerate(poly):r[i]+=v
    return r
def mul(p,q):
    r=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return r
def T(c,h,coeff):
    a=[Q(1)]
    b=x=[-Q(c,h),Q(1000,h)]
    p=[Q(0)]
    for v in coeff:
        p=add(p,scale(b,v))
        a,b=b,add(scale(mul(b,x),2),scale(a,-1))
    return p
def legendre(d):
    p=[[Q(1)],[Q(0),Q(1)]]
    for j in range(2,d+1):
        p.append(add(scale([Q(0)]+p[-1],Q(2*j-1,j)),scale(p[-2],Q(1-j,j))))
    return p[1:]
def nonnegative(poly,lo,hi):
    # Test 1/r + poly(1-r^2/2) on the closed interval of products.
    def chord(t):return math.isqrt(int((2-2*t)*10**24))
    a=Q(chord(hi),10**12); b=Q(chord(lo)+1,10**12)
    assert 0<a<b and a*a<=2-2*hi and b*b>=2-2*lo
    q=[]
    for v in reversed(poly):q=add([v],mul(q,[1,0,Q(-1,2)])) if q else [v]
    q=[Q(1)]+q
    n=len(q)-1
    # Degree-n Bernstein coefficients on [a,b].
    c=[sum(q[j]*math.comb(j,i)*a**(j-i) for j in range(i,n+1))*(b-a)**i/math.comb(n,i) for i in range(n+1)]
    h=[sum(c[i]*math.comb(k,i) for i in range(k+1)) for k in range(n+1)]
    def test(v,depth):
        if min(v)>=0:return 1
        assert depth>0 and min(v[0],v[-1])>=0,('failed',float(min(v)),lo,hi)
        l=[];r=[]
        while v:
            l.append(v[0]);r.append(v[-1])
            v=[(a+b)/2 for a,b in zip(v,v[1:])]
        return test(l,depth-1)+test(r[::-1],depth-1)
    return test(h,32)
def dy(x):
    assert type(x)==int
    return Q(x,10**10)
def check(data):
    x=list(map(dy,data['x']))
    beta=dy(data['price']);s=dy(data['scale'])
    assert len(x)==19 and s>=0 and len(data['gain'])==2 and all(type(v)==int for v in data['gain'])
    g=sum(data['gain'])*Q(3,10**6)
    c=list(map(dy,data['lower']));assert len(c)==6
    k=len(data['factors']);assert 1<=k<=24
    L=legendre(k)
    P=[[-a] for a in c]
    counts=[3,19,3,6,51,171]
    bound=s*g-51*beta+sum(q*r for q,r in zip(c,counts))
    for raw,p in zip(data['factors'],L):
        o,a,b=map(dy,raw)
        bound-=o*o+3*a*a+19*b*b
        row=[o*a,o*b,a*a,a*b,a*b,b*b]
        P=[add(poly,scale(p,-2*q)) for poly,q in zip(P,row)]
    C=add([Q(2*peak['floors'][0],3*10**12)],T(560,260,[Q(2*v,10**12) for v in peak['B'][0]]))
    extra={0:scale(T(744,64,x[4:7]),2),2:T(437,79,[i+j for i,j in zip(x[7:10],x[10:13])]),3:T(560,260,x[13:19])}
    def test(i,lo,hi,edge):
        p=P[i]
        if edge:
            p=add(p,scale(add(C,extra.get(i,[])),s))
            if i>=4:p=add(p,[beta])
        print('type',i,'edge',int(edge),'pieces',nonnegative(p,Q(lo),Q(hi)),flush=True)
    test(0,'.68','.808',True)
    test(1,'-1','.808',False)
    test(2,'.3122','.560',True);test(3,'.3122','.808',True)
    for i in (4,5):
        test(i,'.3122','.808',True);test(i,'-1','.808',False)
    U=Q(203930190663,10**9)
    print('Bound',bound,'excess',float(bound-U),flush=True)
    assert bound>U
    print('PASS degree-three vertex excluded using order',k,'and integer bound in 1e-12 units',int(bound*10**12))
if __name__=='__main__':check(json.loads(Path(sys.argv[1]).read_text()))
