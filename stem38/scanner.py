"""Numerical proposal pricing. The verifier still checks every closed child independently."""
from crownspeed import *
libscan=ct.CDLL('./libscanner.so')
scan=libscan.scan
scan.argtypes=[ct.c_int,ct.c_int,ptr,ptr,ptr];scan.restype=None
class Scanner(Quick):
 def scan(self,x,n):
    s=self.s;lim=self.lim;pair=self.pair
    y=expand(x[:-1008])
    fix,(_,L,h,W)=shifted(x[-1008:])
    hh=2*h.transpose(0,2,1)@W@h
    form=fix[:,6:12]-hh[:,q1,q2]
    bb=np.zeros((42,3,3));bb[:,q1,q2]=form;bb[:,q2,q1]=form
    G=h+jac
    M,Z=s.coeff(y);m=M[:,1:].reshape(42,3,32)
    t=np.linspace(*lim.T,n).T
    h0=H(t);B=C(t)
    c=np.einsum('fmj,fmij->fmi',m[:,:,1:7],-Le(t,6)[s.D,: ,1:])+ .5*(2-2*t[s.D])**-.5
    c+=np.einsum('fmj,fmij->fmi',m[:,:,19:29],B[s.D])
    q=-np.einsum('fmj,fmij->fmi',m[:,:,7:13],h0[s.D])
    z=-np.einsum('fmj,fmij->fmi',m[:,:,13:19],h0[s.D])
    u=t[s.D];a0=m[:,:,29,None];b0=m[:,:,30,None];c0=m[:,:,31,None]
    yy=np.clip((.69-u)/.24,0.,1.);yy=yy*yy*(3-2*yy)
    c-=yy*(.75*a0+.5*c0)+(1.-yy)*.6*b0
    data=np.ascontiguousarray(np.stack([u,c,q,z,yy*a0/np.sqrt(2+2*u),(1.-yy)*b0/np.sqrt(1.-u*u)],axis=2))
    case=np.ascontiguousarray(np.c_[G.reshape(42,9),bb.reshape(42,9),W.reshape(42,9),alpha-corr[F],mu,m[:,:,0]])
    vv=np.empty((42,n**3));assert case.shape==(42,36)
    scan(n,int(os.getenv("MASK","0")),case.ctypes.data,data.ctypes.data,vv.ctypes.data)
    h=np.zeros((190,3));h[s.opp>=0]=y[4721:].reshape(63,3)[s.opp[s.opp>=0]]
    coeff=np.c_[np.ones(190),Z[s.R],h]
    cost=np.einsum('ijkl,il->ijk',pair,coeff)
    raw=vv.min(1).sum()+cost.min((1,2)).sum()-U-y[:3312]@y[:3312]-2*np.pi*y[3312:3335].sum()
    goal=vv.min(1)-23*np.pi/63*y[3312:3335][s.F].sum(1)
    return raw,goal,np.c_[M,fix],vv,cost
if __name__=="__main__":
 X=np.fromfile('mtree/j150/root','<i4').reshape((63,2))
 x=np.load('mtree/j150/n.npy')
 a,b=Quick(X),Scanner(X)
 for n in (15,23,30,37,44):
    t0=time.process_time();r=a.scan(x,n)
    t1=time.process_time();v=b.scan(x,n)
    print(n,round(t1-t0,4),round(time.process_time()-t1,4),[np.max(np.abs(u-p))for u,p in zip(r,v)],flush=True)
