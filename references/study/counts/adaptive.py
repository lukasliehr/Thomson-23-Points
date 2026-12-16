"""Find a supporting affine bound at selected (m,H,V) by varying the statistic in the sampled SDP."""
from search import *
from mine import search
from export import export
def main(argv):
 n,a,b,K,extra,st,rounds,name=argv[:8]
 n,K,extra,st,rounds=map(int,(n,K,extra,st,rounds));a=float(a);b=float(b)
 m=Model(n,a,b,K,'m',L=24,st=st,degree=extra)
 H=np.array([-2.,1.,0.,4*n-8]); v4=np.array([-10.,0.,1.,15*n])
 M=np.array([1.,0.,0.,0.]);R=np.array([0.,0.,0.,1.])
 target_v=float(os.environ.get("COUNT_V",6))
 coeffs=np.stack([.01*H,-.01*H,.003*(target_v*R-v4)])
 goal0=.004*M
 if len(argv)>8 and argv[8]=='v':
  coeffs=np.stack([.01*H,-.01*H,.003*(M-46*R),-.003*(M-46*R)])
  goal0=-.003*v4
 if len(argv)>8 and argv[8]=='flex':
  coeffs=np.stack([.01*H,-.01*H,.003*(6*R-v4),.003*(v4-6*R)])
 t0=time.time()
 p=[m.grid(j,m.K+3) for j in range(4)]
 base=[m.grid(j,8) for j in range(4)]
 nc=len(coeffs);cols=m.gamma+1+nc
 best=-np.inf
 for it in range(rounds):
  rr=[]
  m.goal=goal0
  for j,r in enumerate(p):
   A,bz=m.rows(j,r)
   vals=coeffs@np.array([j/(m.n-2),int(j==3),j*(j-1)/2,1/m.C])
   rr.append((np.column_stack([A,np.broadcast_to(vals,(len(A),nc))]),bz))
  rr.append((-.01*np.eye(cols)[m.gamma:],np.full(1+nc,.02)))
  A=np.vstack([q[0] for q in rr]); bz=np.hstack([q[1] for q in rr])
  tol=[5.e-7,1.e-7,2.e-8,5.e-9,1.e-9][min(it,4)]
  v,z,nst,gap,err,bd=dense.solve(A,bz,m.nk,m.lp+nc,tol=tol,verbose=False,maxiter=96)
  x=v[:-nc]
  m.goal=goal0+v[-nc:]@coeffs
  print(f'it {it} ({time.time()-t0:.2f}s) {A.shape} {nst} err {err:.1e} bound {x[0]*m.C:.7f} dual {bd*m.C:.7f} gamma {x[m.gamma]:.6g}',end=' ',flush=True)
  off=0;worst=0
  for j in range(4):
   i=len(p[j]); add,s=search(m,j,x)
   worst=min(worst,s.min())
   if it==2:
    keep=z[off:off+i]>=np.partition(z[off:off+i],max(0,i-385))[max(0,i-385)]
    p[j]=np.vstack([base[j],p[j][keep]])
   p[j]=np.unique(np.round(np.vstack((p[j],add[s<min(0.,max(-1.e-7,.01*s.min()))])),10),axis=0)
   off+=i
  est=m.C*(x[0]+worst)
  print(f'est {est:.9f} loss {-worst*m.C:.2e} goal {m.goal.tolist()}',flush=True)
  cm,ch,cv,dc=m.goal
  cm+=2*ch+10*cv;dc-=(4*m.n-8)*ch+15*m.n*cv
  if est>best:
   best=est
   y=x.copy(); y[0]-=dc/m.C
   np.savez(name+'.npz',x=y,dmax=m.dmax,wide=m.wide,args=np.array([m.n,m.a,m.b,m.K,m.L,m.st,m.degree]),mode=f'{cm/.004}:{ch/.004}:{cv/.004}')
  if worst>-3.e-9 or err>1.e7:break
 export(name+'.npz')
if __name__=='__main__':main(sys.argv[1:])
