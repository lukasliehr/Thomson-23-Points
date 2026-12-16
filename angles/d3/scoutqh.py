from scout47 import *
from numpy.polynomial.chebyshev import chebvander as Ch
def opt(d,n=6,weak=0):
 u,v,w=T.T
 D=np.sqrt(1-(T*T).sum(1)+2*T.prod(1))
 J=(1+2*T-T.sum(1)[:,None])/D[:,None]
 H=basis(T)@(np.array(p['H'][0])/1e12)
 RHS=r+(J[:,:2]*H[:,:2]).sum(1)
 B=(Ch((T[:,:2]-.56)/.26,n)*J[:,:2,None]).sum(1)
 An=np.stack([np.ones(len(r)),2*np.pi/d-a],axis=-1)
 A=np.c_[An,B]
 sign=np.linspace(.312,.808,500)
 A0=np.c_[np.zeros((len(sign),2)),-Ch((sign-.56)/.26,n)]
 V=np.vstack([A0,A]); b=np.r_[np.zeros(len(sign)),RHS]
 idx=np.r_[np.arange(len(A0)),np.arange(len(A0),len(V),200)]
 for it in range(10):
    res=linprog(np.r_[-1,np.zeros(n+2)],A_ub=V[idx],b_ub=b[idx],bounds=[(-2,2)]*(n+3),method='highs',options={'threads':1})
    Z=b-V@res.x
    if min(Z)>-1e-7:break
    idx=np.unique(np.r_[idx,np.argsort(Z)[:200]])
 print('OPT',d,res.x,'score',d*res.x[0],T[Z[len(sign):].argmin()])
 np.save(f'q{d}.npy',res.x)
for d in [4,5,6,7,8]:opt(d)
