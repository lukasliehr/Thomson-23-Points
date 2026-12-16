from design import *
from functools import lru_cache
proof=ct.CDLL('./check.so')
proof.check.argtypes=[ct.c_char_p,ptr,ptr,ct.c_double,ct.c_int];proof.check.restype=ct.c_int
@lru_cache(None)
def mesh(n):
 p=space(n);F=shape(p)
 Gm=np.c_[F[:,:39],-F[:,39:],-Le(p,6)[...,1:].reshape(-1,18)]
 rhs=.5*((2-2*p)**(-.5)).sum(1)
 return Gm,rhs
def cert(name,n=22):
 s=np.load(name+'.npz') if type(name)==str else name
 d=s['x'];line=bytes(s['line']);A=adj(line).astype(np.int32)
 tri,ee,te,fs=mat(A)
 f=np.rint(d[2039:].reshape(6,24,23)*2**25).astype(np.int64)
 Z=f.transpose(0,2,1)@f
 G=Z[:,I,J].T
 b0=d[779:2039].reshape(126,10)
 beta=np.rint((b0[fs[:,1]]-b0[fs[:,0]])*2**27).astype(np.int64)
 lam=np.rint(d[:23]*2**28).astype(np.int64)
 Hq=np.rint(d[23:779].reshape(63,12)*2**28).astype(np.int64)
 Gm,rhs=mesh(n)
 y=np.where(np.arange(126).reshape(-1,3)==fs[te,0],1,-1)
 dB=y[...,None]*beta[te]
 M=np.c_[lam[tri]/2**28,Hq[te].reshape(-1,36)/2**28,dB.reshape(-1,30)/2**28,G[ee[te]].reshape(-1,18)/2**50]
 floor=np.min(M@Gm.T+rhs,axis=1)
 X=np.r_[f.ravel(),lam,Hq.ravel(),beta.ravel(),np.rint(floor*2**28)]
 assert abs(X).max()<2**31
 return line,X.astype('<i4')
def check(line,x,r=.05,show=0):
 v=np.zeros(5)
 ok=proof.check(line,x.ctypes.data,v.ctypes.data,r,show)
 return ok,v
if __name__=='__main__':
 t0=time.process_time()
 for path in sys.argv[1:]:
    line,w=cert(path)
    ok,v=check(line,w,show=int(os.environ.get("SHOW",0)))
    t1=time.process_time()
    print(path,ok,v,round(t1-t0,3),flush=True)
    t0=t1
    if ok:Path(path+'.bin').write_bytes(w.tobytes())
