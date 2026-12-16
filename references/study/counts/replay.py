"""Rigorous count checks. Run with an integer Bernstein checker compiled from ref/bern.cpp.
For product bound, stationarity and crossing claims see other parts of the study.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from math import isqrt, comb
import sys
from verify import Face, Q

HERE=Path(__file__).resolve().parent
def competitor(n):
    rows=[[Fraction(x) for x in line.split()] for line in (HERE.parent/f'N{n}'/'points.txt').read_text().splitlines() if line.strip()]
    assert len(rows)==n and all(len(row)==3 for row in rows)
    def dot(u,v):
        return sum(x*y for x,y in zip(u,v))
    def sqrt_lo(q):
        return Fraction(isqrt((q.numerator<<144)//q.denominator),1<<72)
    total=0
    for u,v in combinations(rows,2):
        a=dot(u,v)
        z=sqrt_lo(dot(u,u)*dot(v,v))
        assert z>0
        t=a/(z if a>=0 else z+Fraction(1,1<<72))
        assert t<1
        total+=1/sqrt_lo(2-2*t)
    U=Fraction({17:106050404829,18:120084467448}[n],10**9)
    assert total<U
    print(f'N={n}, explicit normalized competitor E < {U}',flush=True)

def cut(exe,cert,n,theta,b=Q(3,4),allow=0,local=False):
    face=Face(HERE/'certs'/f'{cert}.json')
    if local:
        assert face.dmax==5
    else:
        assert not face.factors
    assert face.n==n and face.box==[(Q(-1),theta),(theta,b)]
    print(f'checking {cert}, N={n}, theta={theta}, cap={b}, per-triple allowance {allow}e-9',flush=True)
    if isinstance(allow,list):
        return face.checked(exe,preloss=[Q(z,10**9) for z in allow],weighted=True)
    return face.checked(exe,preloss=Q(allow,10**9))

def replay(exe):
    competitor(18)
    n=18
    a=Q(37,100)
    b=Q(93,125)
    cm,ch,cv,rhs=cut(exe,'dH',n,a,allow=2500)
    assert cv==0 and ch<0
    assert max(Q(0),cm*comb(n,2))+ch<rhs
    print('PASS H <= 0 at 37/100')
    cm,ch,cv,rhs=cut(exe,'gm',n,a,b,allow=2300)
    assert ch==cv==0 and cm>0 and 41*cm<rhs
    print('PASS m >= 42')
    cm,ch,cv,rhs=cut(exe,'hv',n,a,b,allow=1000)
    assert ch==0 and cv<0
    assert max(Q(0),cm*comb(n,2))+7*cv<rhs
    print('PASS V <= 6')
    cm,ch,cv,rhs=cut(exe,'hvm',n,a,b,allow=2650)
    assert ch==0 and cm<0 and cv<0
    for m in range(42,49):
        allowed=[v for v in range(max(0,90-2*m),7) if cm*m+cv*v>=rhs]
        assert max(allowed)<=min(6,52-m)
        print('m',m,'allowed V',allowed)
    # For a noncrossing contact drawing all short triangles are empty.
    # The proof in README.md gives H=0 and at most two common neighbors of an edge.
    # At m=42, V<=6 forces V=6 and every degree in {4,5}.
    cm,ch,cv,rhs=cut(exe,"widemd",n,a,b,allow=770,local=True)
    gap=rhs-42*cm-6*cv
    assert gap>Q(99,10**6)
    print("PASS m >= 43 under the noncrossing hypothesis, excluded m=42 excess",gap)
    cm,ch,cv,rhs=cut(exe,"widev",n,a,b,allow=[1800,800,8300,800])
    assert cv<0
    for m in range(43,49):
        allowed=[v for v in range(max(0,90-2*m),7) if cm*m+cv*v>=rhs]
        assert max(allowed)<={43:6,44:6,45:6,46:5,47:5,48:4}[m]
        print("PASS H=0, m",m,"allowed V",allowed)
    # Independent check at .39.
    cm,ch,cv,rhs=cut(exe,"H39_2",n,Q(39,100),b,allow=3600)
    assert cv==0 and ch<0 and max(Q(0),cm*comb(n,2))+ch<rhs
    print("PASS H <= 0 at 39/100")
    # At .40 the contact graph is a subgraph of that at .37.
    # Thus m<=48 and W<=216, i.e. V<=486-10m. If H>0, then H>=max(1,64-2m).
    cm,ch,cv,rhs=cut(exe,"H40_2",n,Q(2,5),b,allow=[1100,1100,5900,1100])
    assert ch<0
    upper=max(cm*m+ch*max(1,64-2*m)+max(cv,Q(0))*(486-10*m) for m in range(49))
    assert rhs>upper
    print("PASS H <= 0 at 2/5 under the noncrossing hypothesis, excess",rhs-upper)
if __name__=='__main__':
    replay(Path(sys.argv[1]).resolve())
