"""Generate SOS factorizations for the individual hinge Taylor models."""
from testproof import *
import clarabel as cl
import scipy.sparse as sp
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import legvander
def sos(F,degree=3):
    n=maxid[2*degree]
    cost=np.zeros(n)
    for i,v in enumerate(lowpoly(F)):
        if 2<=deg[i]<=2*degree:cost[i]=float(v)*1e6
    mrows=[];cc=[];dd=[];bb=[];cones=[]
    data=[]
    for h in range(-1,5):
        d=degree if h<0 else degree-1
        m=maxid[d]
        data.append((m,len(bb)))
        for i in range(m):
            for j in range(i+1):
                k=pairs[i][j]
                mult=1. if i==j else np.sqrt(2)
                mrows.append(len(bb));cc.append(k);dd.append(-mult)
                if h>=0:
                    u=idx[tuple(2*int(h==j) for j in range(5))]
                    mrows.append(len(bb));cc.append(pairs[k][u]);dd.append(mult)
                bb.append(0.)
        cones.append(cl.PSDTriangleConeT(m))
    mrows.append(len(bb));cc.append(0);dd.append(1.)
    bb.append(1.);cones.append(cl.ZeroConeT(1))
    G=sp.coo_matrix((dd,(mrows,cc)),shape=(len(bb),n)).tocsc()
    cfg=cl.DefaultSettings();cfg.verbose=False;cfg.max_threads=1
    cfg.tol_gap_abs=1e-7;cfg.tol_gap_rel=1.e-8;cfg.tol_feas=1.e-10
    res=cl.DefaultSolver(sp.csc_matrix((n,n)),cost,G,np.array(bb),cones,cfg).solve()
    parts=[]
    for n,start in data:
        i,j=np.tril_indices(n)
        M=np.empty((n,n))
        M[i,j]=M[j,i]=np.array(res.z[start:start+len(i)])/np.where(i==j,1,np.sqrt(2))
        d,V=np.linalg.eigh(M)
        U=(V*np.sqrt(np.maximum(d,0)))
        B=np.rint(U*1e9).astype(np.int64)
        parts.append(B.tolist())
    print('sos',res.status,res.obj_val,res.obj_val_dual,flush=True)
    return parts
def generate(args):
    src,w,c,name=args[:4]
    data=propose(src,float(w),float(c))
    forms,z,lower,c,w=prep(data)
    cert=[]
    for j,F in enumerate(forms):
        cert.append(sos(F,int(args[4]) if len(args)>4 else 3))
    data['squares']=cert
    json.dump(data,lzma.open(name+'.xz','wt'),separators=(',',':'))
if __name__=='__main__':generate(sys.argv[1:])
