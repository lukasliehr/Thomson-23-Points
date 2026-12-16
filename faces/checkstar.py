"""Interval proof excluding a large link in a spherical hull triangulation.
No sampled-grid hypothesis. Includes matrix, range and triangle checks."""
from flint import arb as R, ctx
from math import comb
from pathlib import Path
import json,sys,time
if not __debug__: raise RuntimeError("Enable assertions")
ctx.prec=80
pi=R.pi()
sc=10**12
def pd(M):
 n=len(M)
 assert all(len(row)==n and all(type(x)==int and x==M[j][i] for j,x in enumerate(row)) for i,row in enumerate(M))
 prev=1
 for i in range(n):
  a=M[i][i];assert a>0
  for j in range(i+1,n):
   for k in range(j,n):
    M[j][k],rem=divmod(a*M[j][k]-M[i][j]*M[i][k],prev);assert rem==0
  prev=a
def poly(co,x):
 v=co[-1]
 for y in co[-2::-1]:v=v*x+y
 return v
def kernel(w,cor=False):
 # Translate near a grid point to reduce interval dependencies
 pp=[[R(1)],[R(0),R(1)]]
 for i in range(1,len(w)):
  aa,bb=2*i+1 if not cor else 2, i if not cor else 1
  cc=i+1 if not cor else 1
  z=[R(0)]+[v*aa for v in pp[-1]]
  for j,y in enumerate(pp[-2]):z[j]-=bb*y
  pp.append([v/cc for v in z])
 H=[R(0)]*len(w)
 for i,c in enumerate(w):
  for j,v in enumerate(pp[i]):H[j]+=v*c
 cache={}
 def ev(t,der=False):
  x=(t-R(56)/100)*50/13 if cor else t
  k=round(float(x.mid())*16)
  y=R(k)/16
  if k not in cache:
   co=[sum(H[j]*comb(j,i)*y**(j-i) for j in range(i,len(H))) for i in range(len(H))]
   cache[k]=[co,[i*z for i,z in enumerate(co) if i]]
  val=poly(cache[k][der],x-y)
  if cor:return val*50/13 if der else val
  r=2-2*t
  return (1/(r*r.sqrt()) if der else 1/r.sqrt())-2*val
 return ev
def oned(g,lo,hi,goal):
 nodes=0
 stack=[(lo,hi,0)]
 while stack:
  a,b,s=stack.pop();nodes+=1
  assert s<32,(a,b,goal,g((a+b)/2))
  y=(a+b)/2;z=(b-a)/2;X=y+R(0,z)
  der=g(X,True)
  l=g(a) if der>0 else g(b) if der<0 else g(y)-abs(der)*z
  if l>goal:continue
  stack.extend([(a,y,s+1),(y,b,s+1)])
 return nodes
def verify(dfile):
 share=dfile=='share'
 geometry=dfile in ('angle','share')
 if share:
  data=json.loads(Path('shared.json').read_text())
  dct=dict(d=11,z=[],lam=sc,corr=data['H'],floors=[0]*8)
 elif geometry:dct=dict(d=11,z=[],lam=sc,corr=[53760000000,-54600000000],floors=[0]*8)
 else:dct=json.loads(Path(dfile).read_text())
 d=dct['d'];assert (d in (9,10) and not geometry) or (d==11 and geometry)
 def rat(x):
  assert type(x)==int
  return R(x)/sc
 r=22-d;Z=dct['z'];q=kernel([rat(z) for z in dct['corr']],True);la=rat(dct['lam'])
 floors=[rat(v) for v in dct['floors']]
 counts=[d,r,d*r,r*(r-1)//2]+[d//2 if i*2==d else d for i in range(2,d//2+1)]
 assert len(floors)==len(counts)
 couplings=[(0,1),(1,2),(0,d+1),(1,d+1),(d+1,d+2)]+[(1,1+j) for j in range(2,d//2+1)]
 for z in Z:
  assert len(z)==23
  cyc=[0]+list(range(2,d+1))+[1]+list(range(d+1,23))
  for i in range(23):
   for j in range(23):
    assert z[i][j]==z[cyc[i]][cyc[j]]
    if j>d and i<j:assert z[i][j]==(z[i][d+1] if i<=d else z[d+1][d+2])
  pd([row.copy() for row in z])
 bound=sum(n*f for n,f in zip(counts,floors))-rat(sum(z[i][i] for z in Z for i in range(23)))
 if not geometry:assert bound>R('203.93019067')
 funcs=[kernel([R(0)]+[rat(z[i][j]) for z in Z]) for i,j in couplings]
 if not geometry:print('Degree',d,'target',bound,flush=True)
 a,b=R(3122)/10000,R(81)/100
 num=oned(q,a,b,R(0))
 for j,g in enumerate([] if geometry else funcs[2:]):num+=oned(g,R(-1),R(541)/1000 if j==0 else b,floors[1+j])
 print('Matrices, hinge weight and other pairs passed.',num,'boxes',flush=True)
 t0=time.monotonic()
 s0=((1-b)/(2*(1-b*b))).sqrt().asin()
 f,g=funcs[:2]
 if geometry:f=g=lambda t,der=False:R(0)
 if share:
  phi=kernel([rat(x) for x in data['F']],True)
  assert len(data['F'])==len(data['H'])==7
 def eval3(p,grad):
  l,x,y=p
  t=pi-3*l
  A=l+t*x;B=l+t*(1-x)*y;C=pi-A-B
  s=l.sin();h=(1-b)/(2*s*s)
  z=(1-h).sqrt()
  ss=[v.sin() for v in [A,B,C]];cs=[v.cos() for v in [A,B,C]]
  if grad and any(not i>0 for i in ss):return None
  w,u,v=T=[1-2*h*i*i for i in ss]
  if grad:
   T=[i.intersection(R(5611)/10000+R(0,R(2489)/10000)) for i in T]
   w,u,v=T
  cot=[r/t for r,t in zip(cs,ss)]
  if not grad:
   if share:
    omega=2*((4*z*h*ss[0]*ss[1]*ss[2])/(1+u+v+w)).atan()
    return omega-4*pi/42-sum(phi(t0) for t0 in T)-(q(u)*cot[1]+q(v)*cot[2]+q(w)*cot[0])/z
   angle=((w-u*v)/((1-u*u)*(1-v*v)).sqrt()).acos()
   return g(w)+(f(u)+f(v))/2+la*(angle-2*pi/d)-(q(u)*cot[1]+q(v)*cot[2])/z
  D=4*z*h*ss[0]*ss[1]*ss[2]
  # Use an independently verified positive interval for the sine denominator.
  if not (D>0 and z>0 and 1-u*u>0 and 1-v*v>0):return None
  Q1,Q2=q(u),q(v)
  sidegrad=[g(w,True)-la/D,
     f(u,True)/2+la*(v-w*u)/((1-u*u)*D)-q(u,True)*cot[1]/z,
     f(v,True)/2+la*(u-w*v)/((1-v*v)*D)-q(v,True)*cot[2]/z]
  if share:
   sidegrad=[-(1+2*e-sum(T))/((1+e)*D)-phi(e,True)-q(e,True)*ct/z for e,ct in zip(T,cot)]
  P=[-4*h*i*j*k for i,j,k in zip(ss,cs,sidegrad)]
  P[1]+=Q1/(ss[1]**2*z);P[2]+=Q2/(ss[2]**2*z)
  dl=h*l.cos()/s*(4*sum(i*i*j for i,j in zip(ss,sidegrad))+(Q1*cot[1]+Q2*cot[2])/(z**3))
  if share:
   P[0]+=q(w)/(ss[0]**2*z)
   dl+=h*l.cos()/s*q(w)*cot[0]/(z**3)
  return [dl+P[0]*(1-3*x)+P[1]*(1-3*(1-x)*y)+P[2]*(1-3*(1-x)*(1-y)),
      t*(P[0]-P[1]*y-P[2]*(1-y)), t*(1-x)*(P[1]-P[2])]
 top=pi/3
 stack=[([(top+s0)/2,R(1)/2,R(1)/4],[(top-s0)/2,R(1)/2,R(1)/4],0)]
 nodes=0
 while stack:
  c,r,dep=stack.pop(); nodes+=1
  if nodes%100000==0:print('boxes',nodes,'stack',len(stack),'sec',round(time.monotonic()-t0,2),flush=True)
  assert dep<80 and nodes<6000000,(dep,c,r,eval3(c,False),floors[0])
  gr=eval3([i+R(0,j) for i,j in zip(c,r)],True)
  if gr is not None:
   err=R(0);ch=False
   for i in range(3):
    if r[i].is_zero():continue
    if gr[i]>0 or gr[i]<0:
     c[i]=c[i]-r[i] if gr[i]>0 else c[i]+r[i]
     r[i]=R(0);ch=True
    else:err+=abs(gr[i])*r[i]
   val=eval3(c,False)
   if val-err>floors[0]:continue
   if val<floors[0]:raise ArithmeticError((c,val,floors[0]))
   if ch:stack.append((c,r,dep+1));continue
  weights=[1,(pi-3*c[0]).mid(),((pi-3*c[0])*(1-c[1])).mid()]
  i=max(range(3),key=lambda j:float((r[j]*weights[j]).mid())+.005*float(r[j].mid()))
  assert r[i]>0
  r[i]/=2
  for e in [-1,1]:
   p=c.copy(); p[i]+=e*r[i]
   stack.append((p,r.copy(),dep+1))
 if share:print('PASS universal edge polynomial. Boxes',nodes,flush=True)
 elif geometry:print('PASS geometric angle obstruction to all degrees >= 11. Boxes',nodes,flush=True)
 else:print('PASS degree',d,'face boxes',nodes,'lower bound',bound,flush=True)
if __name__=='__main__':
 for p in sys.argv[1:]: verify(p)
