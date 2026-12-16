"""Directed Arb replay of a correction shared by any hull triangulation.
The geometric interval parameterization follows faces/checkstar.py.
"""
from pathlib import Path
import json,sys,os,time
from itertools import combinations_with_replacement
from flint import arb as R,ctx
src=Path(os.environ.get("src",Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(src/'faces'))
from checkstar import kernel
if not __debug__:raise RuntimeError('Assertions required')
ctx.prec=84
pi=R.pi()
sc=10**12
b=R(808)/1000
lo=R(3122)/10000
c=R(81)/100
powers=[0,1,2,4,7,10]
def rat(v):
    assert type(v)==int
    return R(v)/sc
sys.path.insert(0,str(src/'angles'))
from anglecheck import hinge
ctx.prec=88
def proof(dct,which):
    deg=tuple(dct['degrees']);n=len(deg)
    assert deg==(0,) or (len(set(deg))==n and set(deg)<=set(range(3,9)))
    cases=list(combinations_with_replacement(deg,3))
    pairs=list(combinations_with_replacement(deg,2))
    assert len(dct['H'])==len(pairs) and len(dct['lam'])==n
    assert len(dct['B'])==n*len(pairs) and len(dct['floors'])==len(cases)
    m=dct['mode'];K=dct['K']
    assert isinstance(m,int) and 0<=m<=1000 and isinstance(K,int) and 1<=K<=20
    assert all(len(r)==K for r in dct['B'])
    assert all(len(r)==(12 if m else 6) for r in dct['H'])
    dd=cases[which]; floor=rat(dct['floors'][which])
    # Interchange the last two positions when their degrees coincide.
    if dd[0]==dd[1]: dd=dd[::-1]
    aa=[deg.index(t) for t in dd]
    pp=[pairs.index(tuple(sorted(dd[:i]+dd[i+1:]))) for i in range(3)]
    H=[hinge(list(map(rat,dct['H'][p][:6])),'trunc') for p in pp]
    G=[hinge(list(map(rat,dct['H'][p][6:])),'trunc') for p in pp] if m else None
    B=[kernel([R(0)]+list(map(rat,dct['B'][p*n+a])),True) for a,p in zip(aa,pp)]
    L=[rat(dct['lam'][a]) for a in aa]
    refs=[2*pi/k if k else 23*pi/63 for k in dd]
    def ev(p,grad):
        l,x,y=p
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
        if m:
            # 1/(1+m*abs(J)) is positive and never larger than one.
            J=[v/z for v in cot]
            Rj=[1+m*abs(y) for y in J]
            if grad and not all(y>0 for y in Rj):
                # Intersect with [1,+inf) by a verified finite upper bound.
                Rj=[y.intersection(1+R(0,y.abs_upper())+y.abs_upper()) if not y>0 else y for y in Rj]
            gg=[g(t) for g,t in zip(G,T)]
            if grad:
                Q=[q+e/(y*y) for q,e,y in zip(Q,gg,Rj)]
            else:Q=[q+e/y for q,e,y in zip(Q,gg,Rj)]
        denom=4*z*h*ss[0]*ss[1]*ss[2]
        if not grad:
            omega=2*(denom/(1+sum(T))).atan()
            val=L[0]*(omega+pi)-sum(k*v for k,v in zip(refs,L))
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
            dh=H[i](a,True)
            if m:dh+=G[i](a,True)/Rj[i]
            g.append(da/denom-B[i](a,True)-dh*cot[i]/z)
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
    print("PASS",cases[which],dct['floors'][which],nodes,flush=True)
if __name__=='__main__':
    data=json.loads(Path(sys.argv[1]).read_text())
    if len(sys.argv)>2:proof(data,int(sys.argv[2]))
    else:
        for i in range(len(data['floors'])):proof(data,i)
