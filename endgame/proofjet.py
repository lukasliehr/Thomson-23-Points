"""Truncated Taylor expansions on a five-dimensional unit cube.
The final entry bounds the discarded absolute coefficient sum.
"""
import itertools
from flint import arb as A,ctx
ctx.prec=130
D=8
zero=A(0);one=A(1)
def allx(n,d):
    if n==1:yield (d,);return
    for i in range(d+1):
        for h in allx(n-1,d-i):yield (i,)+h
X=[h for d in range(D+1) for h in allx(5,d)]
idx={h:i for i,h in enumerate(X)}
deg=list(map(sum,X));sel=[[i for i,d0 in enumerate(deg) if d0==d] for d in range(D+1)]
maxid=[1+max(s) for s in sel]
pairs=[]
for i,x in enumerate(X):
    pairs.append([idx[tuple(a+b for a,b in zip(x,y))] for y in X[:maxid[D-deg[i]]]])
def norm(y):
    return sum((abs(v) for v in y.values()),zero)
def weights(y):
    z=[zero]*(D+1)
    for i,x in y.items():z[deg[i]]+=abs(x)
    return z
class J:
    def __init__(self,val=0,rem=zero):
        self.v=val if type(val)==dict else {0:A(val)}
        self.r=rem
    def __add__(self,Y):
        if not isinstance(Y,J):Y=J(Y)
        t=self.v.copy()
        for i,v in Y.v.items():t[i]=t.get(i,zero)+v
        return J(t,self.r+Y.r)
    __radd__=__add__
    def __neg__(self):
        return J({i:-x for i,x in self.v.items()},self.r)
    def __sub__(self,y):
        return self+(-y)
    def __rsub__(self,y):
        return (-self)+y
    def __mul__(self,y):
        if not isinstance(y,J):
            return J({i:x*y for i,x in self.v.items()},self.r*abs(y))
        t={}
        q=weights(self.v);p=weights(y.v)
        tail=(sum(q)+self.r)*y.r+self.r*sum(p)
        for i in range(1,D+1):tail+=q[i]*sum(p[D+1-i:])
        if len(y.v)>len(self.v):y,self=self,y
        if len(y.v)>D+1:
            w=sorted(y.v.items())
            for i,v in self.v.items():
                pr=pairs[i]
                for j,u in w:
                    if j>=len(pr):break
                    l=pr[j]
                    t[l]=t.get(l,zero)+v*u
        else:
            for i,v in self.v.items():
                pr=pairs[i]
                for j,u in y.v.items():
                    if j<len(pr):
                        l=pr[j]
                        t[l]=t.get(l,zero)+v*u
        return J(t,tail)
    __rmul__=__mul__
    def pow(self,n):
        c=self.v[0]
        assert n in (.5,-.5,-1)
        assert c>0
        z=J({i:x/c for i,x in self.v.items() if i},self.r/c)
        t=norm(z.v)+z.r
        assert t<1
        b=one;v=J(1);out=J(1)
        for i in range(1,D+1):
            b=b*(n+1-i)/i
            v=v*z
            out=out+v*b
        out.r+=abs(b)*t**(D+1)/(1-t)
        s={-1:1/c,.5:c.sqrt(),-.5:1/c.sqrt()}[n]
        return out*s
    def divdegree(self):
        return J({i:x/deg[i] for i,x in self.v.items() if i},self.r/(D+1))
def variable(i,w):return J({idx[tuple(int(i==j) for j in range(5))]:w})
def tri(t,u,v,dt,du,dv):
    D2=1+2*t*u*v-t*t-u*u-v*v
    num=-dt+(v-u*t)*du*(1-u*u).pow(-1)+(u-v*t)*dv*(1-v*v).pow(-1)
    angle=(num*D2.pow(-.5)).divdegree()
    return D2.pow(.5),angle
def leg(t,z,T,c):
    res=(2-2*t).pow(-.5)-c*(t-T)*(t-T)
    a=1;b=t
    for k,j in enumerate(z,1):
        res=res-2*j*b
        if k<len(z):a,b=b,((2*k+1)*t*b-k*a)*(one/(k+1))
    return res
def form(w,center,opposite,z1,z2,L,degs,theta,c,B,angles,resids):
    d=[variable(i,w) for i in range(5)]
    s,u,v,y,z=[a+b for a,b in zip(d,center)]
    D1,a=tri(s,u,v,*d[:3]);D2,b=tri(s,y,z,d[0],d[3],d[4])
    r=(u*y+v*z-s*(u*z+v*y)-D1*D2)*(1-s*s).pow(-1)
    F=leg(s,z1,center[0],c)+leg(r,z2,opposite,c)+L[0]*a+L[1]*b
    F=F+L[0]*angles[0]+L[1]*angles[1]
    for l,t in enumerate((a,b)):
        R=J({i:x for i,x in t.v.items() if deg[i]>1},t.r)+resids[l]
        F=F-theta*degs[l]*R*R
    for i in range(5):
        for j in range(5):F=F-d[i]*d[j]*(B[i][j]/2)
    return F
