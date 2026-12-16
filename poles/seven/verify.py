"""Optional exclusion at degree eight with seven contacts."""
import sys,json,time,math,os
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src))
from dual import Q,add,scale,T,legendre,nonnegative,peak
from angular import R,lo,hi,c,lam,M,old,B,pi,ctx
if not __debug__:raise RuntimeError('Assertions required')
def unit(x):
    assert type(x)==int
    return Q(x,10**11)
def ball(q):return R(q.numerator)/q.denominator
data=json.loads(Path(__file__).with_name('seven.json').read_text())
price,s,k=map(unit,data['a'])
C=list(map(unit,data['c']))
h=list(map(unit,data['h']))
assert len(h)==9 and min(h)>=0 and len(C)==10 and s>=0 and len(data['F'])==12
charges=[6,2,0,15,5,0,14,98,14,91]
result=sum(z*a for z,a in zip(charges,C))-47*price
g={}
for i in range(4):
 for j in range(i,4):g[i,j]=[Q(0)]
for F,p in zip(data['F'],legendre(12)):
 assert len(F)==4 and all(len(row)==4 for row in F)
 for i,j in g:
    z=sum(unit(u)*unit(v) for u,v in zip(F[i],F[j]))
    if i==j:result-=[1,7,1,14][i]*z
    g[i,j]=add(g[i,j],scale(p,-2*z))
def pair():
 corr=add([Q(2*peak['floors'][0],3*10**12)],T(560,260,[Q(2*v,10**12) for v in peak['B'][0]]))
 for i,r in enumerate([(1,1),(1,2),(2,2),(0,3),(1,3),(2,3),(3,3)]):
    if i==2:continue
    V=add(g[r],[-C[3+i]])
    for e in range(2 if i>=4 else 1):
       p=add(V,add(scale(corr,s),[price])) if e else V
       print('ordinary',i,e,nonnegative(p,Q('.3122' if e else '-1'),Q('.808' if e else '.5264')))
 print('bound',result,float(result))
 assert result>Q('203.930190663')
def shift(p):
 center=Q('.56')
 z=[sum(u*math.comb(i,j)*center**(i-j) for i,u in enumerate(p) if i>=j) for j in range(len(p))]
 return list(map(ball,z)),[ball(v*i) for i,v in enumerate(z)][1:]
def poly(v,x):
 t=x-ball(Q('.56'));a=R(0)
 for y in reversed(v):a=a*t+y
 return a
def powi(y,i):
 v=R(1)
 for _ in range(i):v*=y
 return v
def bern(t,d=False):
 y=(t-lo)/(hi-lo);a=1-y
 if d:return sum((ball(h[i+1])-ball(h[i]))*math.comb(7,i)*powi(y,i)*powi(a,7-i) for i in range(8))*8/(hi-lo)
 return sum(ball(h[i])*math.comb(8,i)*powi(y,i)*powi(a,8-i) for i in range(9))
def check(which):
 f=1+which
 u0=ball(Q('.53'));S=ball(s);K=ball(k);F=ball(C[which])
 init=[(u0,hi),(lo,u0) if which else (u0,hi),(lo,hi)]
 G=[shift(g[q]) for q in [(0,1),(0,f),(1,f)]]
 stack=[([(a+b)/2 for a,b in init],[(b-a)/2 for a,b in init],0)]
 ratio=2*c*c/(1-c*c);nodes=0
 def sq(T):
    u,v,w=T;return 1+2*u*v*w-u*u-v*v-w*w
 def eval3(T,der):
    u,v,w=T;d2=sq(T)
    if not d2>0:return None
    d=d2.sqrt()
    A=[1+2*t-sum(T) for t in T]
    hh=[bern(u),bern(v),S*old(w)]
    z=sum(v*y for v,y in zip(A,hh))
    if not der:
       p=sum((poly(poly0[0],t)+1/(2-2*t).sqrt())*(1 if i==2 else R(1)/2) for i,(poly0,t) in enumerate(zip(G,T)))
       a=((w-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
       return p+S*(lam*(2*(d/(1+u+v+w)).atan()-4*pi/42)+B(w)+M/3)-z/d+K*(a-pi/4)-F
    out=[]
    for i,t in enumerate(T):
       j,k0=(i+1)%3,(i+2)%3
       v0=poly(G[i][1],t)+1/((2-2*t)*(2-2*t).sqrt())
       v0=v0+S*B(t,True) if i==2 else v0/2
       da=(T[1-i]-w*t)/(1-t*t) if i<2 else -1
       dh=S*old(t,True) if i==2 else bern(t,True)
       num=-S*lam*A[i]/(1+t)+K*da-dh*A[i]-2*hh[i]+sum(hh)+z*(T[j]*T[k0]-t)/d2
       out.append(v0+num/d)
    return out
 while stack:
    p,r,depth=stack.pop();nodes+=1
    assert depth<95 and nodes<6000000,(p,depth,nodes)
    if nodes%100000==0:print(nodes,depth,p,flush=True)
    X=[u+R(0,q) for u,q in zip(p,r)]
    if not which and X[0]>X[1]:continue
    u,v,w=p
    dg=sq(p)-ratio*(1-u)*(1-v)*(1-w);er=0
    for i,t in enumerate(X):
       y,z=X[(i+1)%3],X[(i+2)%3]
       er+=r[i]*abs(2*(y*z-t)+ratio*(1-y)*(1-z))
    if dg+er<0:continue
    der=eval3(X,True)
    if der and all(d.is_finite() for d in der):
       ep=p.copy();err=R(0)
       for i,d in enumerate(der):
          if d>0:ep[i]-=r[i]
          elif d<0:ep[i]+=r[i]
          else:err+=abs(d)*r[i]
       val=eval3(ep,False)
       if val is not None and val.is_finite() and val-err>0:continue
       if dg>0 and depth>=7:
          v=eval3(p,False)
          if v is not None and v<0:raise ValueError((p,v))
    i=max(range(3),key=lambda j:float(r[j].mid()))
    r[i]/=2
    for sign in (-1,1):
       t=p.copy();t[i]+=sign*r[i]
       stack.append((t,r.copy(),depth+1))
 print('PASS face',which,nodes,flush=True)
if __name__=='__main__':
 pair()
 check(0);check(1)
 print("PASS eight hull neighbors with exactly seven contacts excluded")
