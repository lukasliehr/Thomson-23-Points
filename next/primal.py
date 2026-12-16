from prox import *
import clarabel as cl
import scipy.sparse as sp
from time import time
def solve(A,w=.45, K=8, bins=32, labels=(1,),filter_l=True):
 s=domains(A[None])[0]; V=[]
 L=np.arange(1,K+1)
 t=np.concatenate([space(i,bins) for i in s])
 indices=np.repeat(np.arange(253),[len(space(i,bins)) for i in s])
 score=fe(t,s[indices],w)
 n=len(t)
 G=sp.coo_matrix((np.ones(n),(indices,np.arange(n))),shape=(253,n)).tocsc()
 q=score
 rows=[G,-sp.eye(n,format='csc')]
 rhs=[np.ones(253),np.zeros(n)]
 cones=[cl.ZeroConeT(253),cl.NonnegativeConeT(n)]
 LP=[l for l in L if l not in labels]
 P=legs(t,K)
 rows.append(sp.csc_matrix(-P[:,LP].T));rhs.append(np.full(len(LP),11.5));cones.append(cl.NonnegativeConeT(len(LP)))
 z=I+J*(J+1)//2
 di=np.arange(N);di=di*(di+3)//2
 for l in labels:
  rows.append(sp.coo_matrix((-np.sqrt(2)*P[:,l],(z[indices],np.arange(n))),shape=(276,n)).tocsc())
  b=np.zeros(276); b[di]=1;rhs.append(b);cones.append(cl.PSDTriangleConeT(N))
 cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
 r=cl.DefaultSolver(sp.csc_matrix((n,n)),q,sp.vstack(rows,format='csc'),np.concatenate(rhs),cones,cfg).solve()
 sol=np.array(r.z);h=np.zeros(K)
 h[np.array(LP)-1]=sol[253+n:253+n+len(LP)]
 vals=np.array(r.x)
 M=r.obj_val-U
 for i,j in enumerate(labels):
  H=np.zeros((N,N));q=sol[253+n+len(LP)+276*i:][:276]
  H[I,J]=H[J,I]=q[z]/np.sqrt(2);H[range(N),range(N)]=q[di]
  h[j-1]=2*H.mean()
 return M,h
if __name__=='__main__':
 A=data(4)
 for i in [0,1,2,4,8,12,16]:
  for label in [(1,),(1,2),(1,4)]:
   t0=time()
   val,h=solve(A[i],.45,8,20,label)
   print(i,label,'gap',val,'h',h.round(5),round(time()-t0,2),flush=True)
   if len(label)==1:np.save(f'h{i}.npy',h)
