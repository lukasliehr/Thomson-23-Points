"""Exploratory one-site zonal dual with unknown ambient edge labels."""
from freefit import *
import clarabel as cl,scipy.sparse as sp
def solve(d,name,mix=0,grid=39):
 # Minima split into ten subtypes. Equal coefficients reduce these to six in the witness.
 nz=23;gbase=0
 counts=np.array([3,3,16,3,6,3,48,3,48,120])
 assert sum(counts)==253
 first=nz+len(counts)
 n=first+d*6
 E=np.eye(n)
 M=E[first:first+d*6].reshape(d,6,n)
 def m(i,j):
  c=[1,3,19]
  if i>j:i,j=j,i
  return M[:,j*(j+1)//2+i]/np.sqrt(c[i]*c[j]*(1+(i!=j)))
 Z=[m(0,1),m(0,2),m(0,2),m(1,1),m(1,2),m(1,2),m(1,2),m(2,2),m(2,2),m(2,2)]
 tr=M[:,0]+M[:,2]+M[:,5]
 obj=tr.sum(0)+51*E[0]-counts@E[nz:first]
 obj-=gbase*E[1]+3*(E[21]+E[22])
 rows=[]; rhs=[]
 def add(i,l,r,role):
  t=np.linspace(l,r,1601)
  A=E[i+nz]+2*np.polynomial.legendre.legvander(t,d)[:,1:]@Z[i]
  v=(2-2*t)**-.5;delta=np.zeros_like(v)
  if role:
    delta=C(t)
    if i==0:A[:,6:9]-=2*cheb(t,3,.744,.064)
    if i==3:
      A[:,9:12]-=cheb(t,3,.437,.079);A[:,12:15]-=cheb(t,3,.437,.079)
    if i==4:A[:,15:21]-=cheb(t,6)
    if i>=5:A-=E[0]
  if mix:A-=delta[:,None]*E[1]
  else:v+=delta
  rows.append(A);rhs.append(v)
 add(0,.68,.808,1);add(1,-1,.808,0);add(2,-1,.808,0)
 add(3,.3122,.560,1);add(4,.3122,.808,1);add(5,-1,.808,0);add(5,.3122,.808,2)
 for i in [6,7,8,9]:
  add(i,.3122,.808,1);add(i,-1,.808,0)
 A=np.vstack(rows);b=np.concatenate(rhs)
 cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
 idx=np.unique(np.r_[np.arange(len(A))[::24],np.arange(len(rows))*1601,np.arange(1,len(rows)+1)*1601-1])
 P,Q=sample(grid,0)
 faces=[]
 for f_idx,seq in enumerate([P,Q]):
  A0,b0=mat(seq,not f_idx)
  R=np.zeros((len(seq),23));R[:,2:21]=-A0;R[:,1]=-b0;R[:,21+f_idx]=1
  faces.append(R)
 selected=[np.unique(np.r_[np.arange(len(r))[::max(len(r)//300,1)],0,len(r)-1]) for r in faces]
 signs=[1,3,4,5]
 penalties=np.zeros(n);penalties[2:21]=.0001
 for it in range(25):
  ff=np.vstack([R[u] for R,u in zip(faces,selected)])
  c0=sp.hstack([sp.csc_matrix(ff),sp.csc_matrix((len(ff),n-23))])
  M0=sp.vstack([c0,sp.csc_matrix(A[idx]),sp.csc_matrix(-E[first:]),sp.csc_matrix(-E[signs])],format='csc')
  bb=np.r_[np.zeros(len(ff)),b[idx],np.zeros(n-first+len(signs))]
  sol=cl.DefaultSolver(sp.diags(penalties,format='csc'),obj,M0,bb,[cl.NonnegativeConeT(len(ff)+len(idx))]+[cl.PSDTriangleConeT(3)]*d+[cl.NonnegativeConeT(len(signs))],cfg).solve()
  v=np.array(sol.x)
  sl=b-A@v
  z=[k+np.argsort(sl[k:k+1601])[:9] for k in range(0,len(A),1601)]
  idx=np.unique(np.r_[idx,np.concatenate(z)])
  sl2=[-R@v[:23] for R in faces]
  selected=[np.unique(np.r_[u,np.argsort(sl)[:35]]) for u,sl in zip(selected,sl2)]
  print(d,it,sol.status,round(-obj@v-203.930190663,8),len(idx),len(ff),np.round([sl.min(),*(s.min() for s in sl2)],8),v[:2],v[21:23],flush=True)
  np.savez(name+'.npz',v=v,obj=obj,s=sl,slP=sl2[0],slQ=sl2[1],L=d,x=v[2:21]/v[1],mins=v[21:23]/v[1])
  if min([sl.min(),*(s.min() for s in sl2)])>-1e-8: break
if __name__=='__main__':solve(int(sys.argv[1]),sys.argv[2],1,int(sys.argv[3]))
