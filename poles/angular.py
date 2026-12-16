"""Directed Arb check of the six local angular replacements, in product coordinates."""
import os,sys,json,time
from pathlib import Path
from flint import arb as R,ctx
if not __debug__:raise RuntimeError('Assertions required')
root=Path(os.environ.get("N23_BASE",Path(__file__).resolve().parents[1]))
ctx.prec=88
pi=R.pi()
def q(i,d=10**12):
    assert type(i)==int
    return R(i)/d
def poly(coef,center,scale):
    def f(t,diff=False):
        y=(t-center)/scale
        a,b=R(1),y
        u,v=R(0),1/scale
        value=R(0)
        for c in coef:
            value+=c*(v if diff else b)
            a,b,u,v=b,2*y*b-a,v,2*b/scale+2*y*v-u
        return value
    return f
base=json.loads((root/'angles'/'peak.json').read_text())
assert base['shape']=='trunc' and base['degrees']==[0]
lam=q(base['lam'][0]);M=q(base['floors'][0])
B=poly(list(map(q,base['B'][0])),q(56,100),q(26,100))
H=list(map(q,base['H'][0]))
assert len(H)==6 and min(H)>=0
lo=q(3122,10000);hi=q(808,1000);c=q(81,100)
def old(t,diff=False):
    a=(hi-t)/(hi-lo)
    v=H[0]*a*a+H[1]*a*a*a*a if not diff else -(2*H[0]*a+4*H[1]*a*a*a)/(hi-lo)
    for h,k in zip(H[2:],[47,51,56,63]):
        k=q(k,100);y=(k-t)/(k-lo)
        if y<0:continue
        if not y>0:y=(abs(y)+y)/2
        v+=h*y*y if not diff else -2*h*y/(k-lo)
    return v
def check(data,pole):
    assert len(data['x'])==19 and len(data['gain'])==2
    x=[q(i,10**10) for i in data['x']]
    assert min(x[1:4])>=0 and 158*x[1]>=44*x[2]
    k=x[0] if pole else R(0)
    floor=q(data['gain'][0 if pole else 1],10**6)
    S=poly(x[4:7],q(744,1000),q(64,1000)) if pole else poly(x[13:],q(56,100),q(26,100))
    W=poly(x[7:10] if pole else x[10:13],q(437,1000),q(79,1000))
    def rim(t,diff=False):
        z=(q(516,1000)-t)/q(158,1000)
        if diff:return -(x[2]+2*x[3]*z)/q(158,1000)
        return x[1]+x[2]*z+x[3]*z*z
    def zero(t,diff=False):return R(0)
    h=[zero if pole else old]*2+[rim]
    b=[S,S,W]
    def d2(T):
        u,v,w=T
        return 1-u*u-v*v-w*w+2*u*v*w
    def ev(T,grad):
        u,v,w=T
        g=d2(T)
        if not g>0:return None
        D=g.sqrt()
        A=[1+2*t-sum(T) for t in T]
        coef=[f(t) for f,t in zip(h,T)]
        L=sum(a*i for a,i in zip(A,coef))
        if not grad:
            a=lam*(2*(D/(1+u+v+w)).atan()-4*pi/42)-M-L/D-sum(B(t)+f(t) for t,f in zip(T,b))
            if pole:a+=k*(((w-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()-2*pi/3)
            return a
        out=[]
        for i,t in enumerate(T):
            z=-lam*A[i]/(1+t)
            if pole:z+=k*((T[1-i]-w*t)/(1-t*t) if i<2 else -1)
            z-=h[i](t,True)*A[i]+2*coef[i]-sum(coef)
            z+=L*(T[(i+1)%3]*T[(i+2)%3]-t)/g
            out.append(z/D-B(t,True)-b[i](t,True))
        return out
    a=q(68,100) if pole else lo
    L=lo;U=q(560,1000)
    stack=[([(a+hi)/2]*2+[(L+U)/2],[(hi-a)/2]*2+[(U-L)/2],0)]
    nodes=0;start=time.time()
    ratio=2*c*c/(1-c*c)
    while stack:
        p,r,depth=stack.pop();nodes+=1
        if nodes%100000==0:print("boxes",nodes,"depth",depth,round(time.time()-start,1),flush=True)
        assert depth<95 and nodes<8000000,(p,r,depth)
        X=[u+R(0,h0) for u,h0 in zip(p,r)]
        if X[0]>X[1]:continue
        if not pole:
            u,v,w=p
            dg=d2(p)-ratio*(1-u)*(1-v)*(1-w)
            er=0
            for i,t in enumerate(X):
                y,z=X[(i+1)%3],X[(i+2)%3]
                er+=r[i]*abs(2*(y*z-t)+ratio*(1-y)*(1-z))
            if dg+er<0:continue
        der=ev(X,True)
        if der and all(d.is_finite() for d in der):
            ep=p.copy()
            err=R(0)
            for i,d in enumerate(der):
                if d>0:ep[i]-=r[i]
                elif d<0:ep[i]+=r[i]
                else:err+=abs(d)*r[i]
            val=ev(ep,False)
            if val is not None and val.is_finite() and val-err>floor:continue
            if (pole or dg>0) and depth>=7:
                v=ev(p,False)
                if v is not None and v<floor:raise ValueError((p,v,floor))
        i=max(range(3),key=lambda j:float(r[j].mid()))
        r[i]/=2
        for sign in (-1,1):
            t=p.copy();t[i]+=sign*r[i]
            stack.append((t,r.copy(),depth+1))
    print("PASS",("pole" if pole else "outer"),"gain",floor,"boxes",nodes,flush=True)
if __name__=="__main__":
 data=json.loads(Path(sys.argv[1]).read_text())
 for z in sys.argv[2:] or ['1','0']:check(data,int(z))
