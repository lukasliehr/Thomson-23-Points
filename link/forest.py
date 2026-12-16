"""Branch proof on dyadic intervals for single edges. Keep one selected opposite per nonedge."""
from itertools import combinations as choose
from couple import *
import json,lzma
lib=ct.CDLL('./cuts.so');tester=lib.onbox
tester.argtypes=[ct.c_char_p,ptr,ptr,ptr];tester.restype=ct.c_int
def domain(cuts):
 q=np.tile(np.array([319,828],dtype='<i4'),(63,1))
 for e,k,t in cuts:
  assert 0<=e<63 and k in [0,1] and q[e,0]<t<q[e,1]
  q[e,k]=t
 return q
def verify(i,w,cuts):
 v=np.zeros(5)
 d=domain(cuts)
 assert 0<=i<len(src0) and w.size==4952 and w.dtype==np.int32 and w.flags.c_contiguous
 ok=tester(src0[i],w.ctypes.data,v.ctypes.data,d.ctypes.data)
 return ok,v
@lru_cache(None)
def dense(n):return space(n)
class Box(Instance):
 def __init__(s,line,cuts):
  super().__init__(line)
  s.limits=domain(cuts)/1024
  s.limits[:,0]=np.maximum(s.limits[:,0],.3122)
  s.limits[:,1]=np.minimum(s.limits[:,1],.808)
  s.narrow={}
  for e,w,val in cuts:
   for j,k in np.argwhere(s.D==e):
    s.narrow[j]=s.limits[s.D[j]]
  # improve the necessary ranges of common-neighbor pairs
  low=np.zeros_like(s.A,dtype=float);low[I[s.E],J[s.E]]=s.limits[:,0];low+=low.T.copy()
  for k,p in enumerate(s.R):
    a=I[p];b=J[p];nn=np.flatnonzero(s.A[a]*s.A[b]);m=len(nn)
    if m:
     coef=(low[a,nn]+low[b,nn]).sum()
     s.bounds[k,0]=max(s.bounds[k,0],coef**2/(2*m*(1+.808*(m-1)))-1)
     if all(low[x,y]>=.528 for x,y in choose(nn,2) if s.A[x,y]):s.bounds[k,1]=min(s.bounds[k,1],.498)
 def subtables(s,n):
    out={}
    for f,q in s.narrow.items():
     u=dense(n)
     ok=np.all((u>=q[:,0]-1.e-10)&(u<=q[:,1]+1.e-10),axis=1)
     z=np.stack(np.meshgrid(*[np.linspace(*r,n) for r in q]),-1).reshape(-1,3)
     D=1-(z*z).sum(1)+2*z.prod(1)
     z=z[.3439*D>=1.3122*np.prod(1-z,axis=1)-1e-11]
     out[f]=compact(np.vstack([u[ok],z]))
    return out
 def price(s,x,M,Z,n=23,num=241):
  raw,v=super().price(x,M,Z,n,num)
  for f,A in s.subtables(n).items():
    y=(A@M[f]).min()-23*np.pi/63*x[3312:3335][s.F[f]].sum()
    raw+=y-v[f];v[f]=y
  return raw,v
def select(s,w,exclude,style=0):
 t=dense(22);v=s.coeff(s.setup(w))[0]@pts(22).T
 v-=v.min(1)[:,None]
 out=np.zeros((63,3))
 for k in range(3):
  z=t[:,k]
  for i,q in enumerate([z<=.537,z>=.62,(z>.537)&(z<.615)]):
   np.add.at(out[:,i],s.D[:,k],v[:,q].min(1))
 G=s.setup(w)[4721:].reshape(63,3)
 # favor a hinge displaying two competitive separated minima
 scores=out[:,2]-4*np.max(out[:,:2],1)+(.25 if not style else .08)*np.abs(G[:,0])
 candidates=[int(i) for i in np.argsort(-scores) if i not in exclude]
 return candidates
def run(i,w,bu,stage=5,style=0,rank=0):
 start=time.process_time();used=0
 def visit(w,cuts):
  nonlocal used
  if used>=bu or len(cuts)>9:return None
  used+=1;s=Box(src0[i],cuts)
  if cuts:
    raw,w=refit(s,w,stage)
    ok,v=verify(i,w,cuts)
    print('node',i,used,cuts,ok,round(raw,6),round(v[0],6),round(time.process_time()-start,2),flush=True)
    if ok:return w.tolist()
  exclude={e for e,a,t in cuts}
  for e,a,t in cuts:
    for row in s.D:
     if e in row:exclude.update(row)
  choices=select(s,w,exclude,style)
  if not choices:return None
  e=choices[0 if cuts else rank];t=576
  left=visit(w,cuts+[(e,1,t)])
  if left is None:return None
  right=visit(w,cuts+[(e,0,t)])
  if right is None:return None
  return [e,t,left,right]
 tree=visit(w,[])
 if tree is not None:
    Path(f'trees/{i}.xz').write_bytes(lzma.compress(json.dumps([i,tree],separators=(',',':')).encode(),preset=2))
 print('finish',i,used,tree is not None,round(time.process_time()-start,3),flush=True)
 return tree

def refit(s,X,steps=4,verbose=False):
 tic=time.process_time()
 fac=np.full((6,24,23),.8)
 fac[:,0]=np.array([.047,.057,.08,.106,.18,.31])[:,None]
 l,h,b,m,r=map(float,os.getenv('SC','0.52,0.77,0.055,0.83,0.165').split(','))
 scale=np.r_[fac.ravel(),np.repeat(l,23),np.tile(np.r_[np.repeat(h,6),np.repeat(h*1.6,6)],63),np.tile(np.r_[np.repeat(b,6),np.repeat(.42*b,4)],63),np.tile([m,m,r],63)]
 bounds=[(None,None)]*3312+[(-3/l,3/l)]*23+[(0,1.1/h)]*756+[(-.5/b,.5/b)]*630
 for ok in s.active:bounds+=[(0,1.8/m),(0,1.8/m),(-1/r,1/r)] if ok else [(0,0)]*3
 v0=pts(5)[::3]
 evergreen=np.tile(v0[None,:],(42,1,1))
 for f,Z in s.subtables(5).items():evergreen[f]=Z[np.arange(len(v0))%len(Z)]
 active=evergreen.copy()
 x=s.setup(X)
 gf=np.zeros_like(x);out=ct.c_double()
 ev=func();V=s.ids
 for it,(n,num,mu,ni) in enumerate([(14,80,.000082,300),(17,92,.000039,350),(20,120,.000017,420),(24,144,.000007,460),(28,165,.0000036,540),(32,185,.0000020,670),(35,210,.000001,810)][:steps]):
  pair=s.pairs(num)
  M,Z=s.coeff(x);A=pts(n)
  vv=M@A.T
  good=np.argpartition(vv,110,axis=1)[:,:110]
  chosen=A[good]
  for f,T in s.subtables(n).items():
   u=np.argsort(T@M[f]);chosen[f]=T[u[np.arange(110)%len(u)]]
  prior=np.einsum('ijk,ik->ij',active,M)
  near=np.argsort(prior,axis=1)[:,:64]
  active=np.ascontiguousarray(np.concatenate([evergreen,chosen,active[np.arange(42)[:,None],near]],axis=1))
  offsets=np.arange(43,dtype=np.int32)*active.shape[1]
  assert x.size==4910 and active.shape[2]==97
  def obj(xx):
   u=xx*scale
   v=ev(V.ctypes.data,u.ctypes.data,gf.ctypes.data,active.ctypes.data,offsets.ctypes.data,pair.ctypes.data,num,mu,ct.byref(out))
   gf[3312:3335]-=2*np.pi
   return -v+2*np.pi*u[3312:3335].sum(), -gf*scale
  xi,c,info=fmin_l_bfgs_b(obj,x/scale,maxiter=int(ni*float(os.getenv('ITS',1))),m=16,bounds=bounds,factr=1e5,pgtol=1.e-10)
  x=xi*scale
  if verbose:
   raw,_=s.price(x,*s.coeff(x))
   print('st',it,info['nit'],round(-c,7),round(raw,7),round(time.process_time()-tic,3),flush=True)
 x[:3312]=np.rint(x[:3312]*2**25)/2**25
 x[3312:]=np.rint(x[3312:]*2**28)/2**28
 raw,goal=s.price(x,*s.coeff(x),n=29,num=360)
 arr=np.r_[x[:3312]*2**25,x[3312:]*2**28,goal*2**28]
 assert abs(arr).max()<2**31
 return raw,np.rint(arr).astype('<i4')
if __name__=='__main__':
 Path('trees').mkdir(exist_ok=True)
 for i in map(int,sys.argv[2:]):
    w=np.fromfile(f'records/{i}.bin',dtype='<i4')
    run(i,w,int(sys.argv[1]),int(os.getenv('STEPS',5)),int(os.getenv('STYLE',0)),int(os.getenv('RANK',0)))
