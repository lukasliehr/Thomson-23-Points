"""Exact additional slack using the sum of residuals at one vertex.
Shared interval parameterization from ../anglecheck.py.
"""
from pathlib import Path
import sys,json,time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from anglecheck import R,ctx,pi,kernel,hinge,rat,b,lo,c
from checkstar import oned
if not __debug__:raise RuntimeError('Assertions required')
src=Path(__file__).resolve().parents[1]/'peak.json'
d=json.loads(src.read_text())
assert d['degrees']==[0] and d['shape']=='trunc'
la=rat(d['lam'][0]);M=rat(d['floors'][0])
B=[kernel([R(0)]+list(map(rat,d['B'][0])),True)]*3
orig=hinge(list(map(rat,d['H'][0])),d['shape'])
def certify(degree,facegain,scal,line):
    floor=M+rat(facegain)
    k=rat(scal)
    L=[la+k,la,la]
    dd=(0,1,1)
    q=orig if line is None else kernel(list(map(rat,line)),True)
    N=0 if line is None else oned(q,lo,b,R(0))
    H=[orig,q,q]
    print('degree',degree,'hinge sign',N,'gain units',facegain*degree,flush=True)
    def ev(p,grad):
        l,x,y=p
        shift=rat(scal)
        t=pi-3*l;A=l+t*x;D=l+t*(1-x)*y;C=pi-A-D
        s=l.sin();h=(1-b)/(2*s*s)
        z=(1-h).sqrt()
        ss=[v.sin() for v in (A,D,C)];cs=[v.cos() for v in (A,D,C)]
        if grad and any(not i>0 for i in ss):return None
        T=[1-2*h*i*i for i in ss]
        if grad:
            domain=(lo+b)/2+R(0,(b-lo)/2)
            T=[i.intersection(domain) for i in T]
        cot=[r/t for r,t in zip(cs,ss)]
        Q=[g(t) for g,t in zip(H,T)]
        denom=4*z*h*ss[0]*ss[1]*ss[2]
        if not grad:
            omega=2*(denom/(1+sum(T))).atan()
            val=L[0]*(omega+pi)-la*(pi+4*pi/42)-shift*2*pi/degree
            for i in (1,2):
                if dd[i]==dd[0]:continue
                a,u,v=T[i],T[(i+1)%3],T[(i+2)%3]
                val+=(L[i]-L[0])*((a-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
            return val-sum(B[i](T[i])+Q[i]*cot[i]/z for i in range(3))
        if not (denom>0 and z>0 and all(1-t*t>0 for t in T)):return None
        g=[]
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            a,u,v=T[i],T[j],T[k]
            da=-L[i]*(1+a-u-v)/(1+a)
            if dd[j]!=dd[i]:da+=(L[j]-L[i])*(v-a*u)/(1-a*a)
            if dd[k]!=dd[i]:da+=(L[k]-L[i])*(u-a*v)/(1-a*a)
            g.append(da/denom-B[i](a,True)-H[i](a,True)*cot[i]/z)
        P=[-4*h*a*b1*d+q/(a*a*z) for a,b1,d,q in zip(ss,cs,g,Q)]
        dl=h*l.cos()/s*(4*sum(a*a*d for a,d in zip(ss,g))+sum(q*k for q,k in zip(Q,cot))/(z**3))
        return [dl+P[0]*(1-3*x)+P[1]*(1-3*(1-x)*y)+P[2]*(1-3*(1-x)*(1-y)),
                t*(P[0]-P[1]*y-P[2]*(1-y)), t*(1-x)*(P[1]-P[2])]
    l0=((1-b)/(2*(1-c*c))).sqrt().asin()
    top=pi/3
    yr=R(1)/(4 if dd[1]==dd[2] else 2)
    stack=[([(top+l0)/2,R(1)/2,yr],[(top-l0)/2,R(1)/2,yr],0)]
    nodes=0
    while stack:
        p,r,dep=stack.pop()
        nodes+=1
        assert dep<92 and nodes<12000000,(dep,p,r,ev(p,False),floor)
        gr=ev([i+R(0,j) for i,j in zip(p,r)],True)
        if gr is not None and all(v.is_finite() for v in gr):
            err=R(0);ch=False
            for i in range(3):
                if r[i].is_zero():continue
                if gr[i]>0 or gr[i]<0:
                    p[i]=p[i]-r[i] if gr[i]>0 else p[i]+r[i]
                    r[i]=R(0);ch=True
                else:err+=abs(gr[i])*r[i]
            val=ev(p,False)
            assert val.is_finite() and err.is_finite()
            if val-err>floor:continue
            if val<floor:raise ArithmeticError((p,val,floor))
            if ch:stack.append((p,r,dep+1));continue
        weights=[1,(pi-3*p[0]).mid(),((pi-3*p[0])*(1-p[1])).mid()]
        i=max(range(3),key=lambda j:float((r[j]*weights[j]).mid())+.005*float(r[j].mid()))
        assert r[i]>0
        r[i]/=2
        for sign in (-1,1):
            q=p.copy();q[i]+=sign*r[i]
            stack.append((q,r.copy(),dep+1))
    print("PASS degree",degree,"gain units 1e-12",facegain*degree,"boxes",nodes,flush=True)
if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('star.json').read_text())
    for key in sys.argv[1:] or data:certify(int(key),*data[key])
