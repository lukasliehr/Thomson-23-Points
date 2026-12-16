"""Directed proof of additional peak slack on one face at a degree-three center."""
from pathlib import Path
import sys,json,time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from anglecheck import R,ctx,pi,kernel,hinge,rat
if not __debug__:raise RuntimeError('Assertions required')
src=Path(__file__).resolve().parents[1]/'peak.json'
d=json.loads(src.read_text())
assert d['degrees']==[0] and d['shape']=='trunc'
L=rat(d['lam'][0]);M=rat(d['floors'][0])
B=kernel([R(0)]+list(map(rat,d['B'][0])),True)
H=hinge(list(map(rat,d['H'][0])),d['shape'])
def eval3(P,k,grad):
    u,v,w=P
    d2=(1-u*u)*(1-v*v)-(u*v-w)*(u*v-w)
    if not d2>0:
        assert grad
        return None
    d=d2.sqrt()
    A=[1+2*t-sum(P) for t in P]
    h=[H(t) for t in P]
    S=sum(i*j for i,j in zip(h,A))
    if not grad:
        omega=2*(d/(1+u+v+w)).atan()
        angle=((w-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
        return L*(omega-4*pi/42)-S/d-M-sum(B(t) for t in P)+k*(angle-2*pi/3)
    g=[]
    for i,t in enumerate(P):
        j,r=(i+1)%3,(i+2)%3
        da=(P[1-i]-t*P[2])/(1-t*t) if i<2 else -1
        z=-L*A[i]/(1+t)+k*da
        z-=H(t,True)*A[i]+2*h[i]-sum(h)
        z+=S*(P[j]*P[r]-t)/d2
        g.append(z/d-B(t,True))
    return g
def prove(floor,k,quadratic=None):
    a=R(68)/100;b=R(808)/1000;l=R(358)/1000;r=R(516)/1000
    stack=[([(a+b)/2,(a+b)/2,(l+r)/2],[(b-a)/2,(b-a)/2,(r-l)/2],0)]
    nodes=0
    while stack:
        p,r,depth=stack.pop();nodes+=1
        assert depth<95 and nodes<12000000
        X=[u+R(0,h) for u,h in zip(p,r)]
        g=eval3(X,k,True)
        if g is not None and all(j.is_finite() for j in g):
            if quadratic:g=[j-q(t,True) for j,t,q in zip(g,X,quadratic)]
            err=R(0);ch=False
            for i,z in enumerate(g):
                if r[i].is_zero():continue
                if z>0 or z<0:
                    p[i]=p[i]-r[i] if z>0 else p[i]+r[i]
                    r[i]=R(0);ch=True
                else:err+=abs(z)*r[i]
            val=eval3(p,k,False)
            if quadratic:val-=sum(q(t,False) for t,q in zip(p,quadratic))
            assert val.is_finite() and err.is_finite()
            if val-err>floor:continue
            if val<floor:raise ArithmeticError((p,val,floor))
            if ch:stack.append((p,r,depth+1));continue
        i=max(range(3),key=lambda j:float(r[j].mid()))
        assert r[i]>0
        r[i]/=2
        for sign in (-1,1):
            q=p.copy();q[i]+=sign*r[i]
            stack.append((q,r.copy(),depth+1))
    print('PASS',nodes,'boxes, face gain',floor,'angle multiplier',k,'star gain',floor*3,flush=True)
if __name__=='__main__':prove(R(658)/100000,-R(48)/1000)
