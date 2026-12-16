"""Training and diagnostic helpers, not trusted by the certificate verifier."""
import os,sys,json,time,ctypes as ct,math
from pathlib import Path
src=Path(os.environ.get("src",Path(__file__).resolve().parents[1]))
for sub in ('maps','faces','references/study/zonal','angles'):
 sys.path.insert(0,str(src/sub))
from probe import *
from itertools import combinations,combinations_with_replacement,permutations
from numpy.polynomial.chebyshev import chebvander as Ch
from numpy.polynomial.legendre import legvander as Le
import faceLP
faceLP.b=.808
faceLP.c=.81
types=np.array(table_types(.3122,.5264,.808,.105,.460),float)
queue=(src/'next/queues/order23-through-six.g6').read_bytes().splitlines()
peak=json.loads((src/'angles/peak.json').read_text())
peakcoef=np.r_[peak['floors'][0]*2/3,2*np.array(peak['B'][0])]/1e12
def gr(A):
    B=A@A
    edges=np.flatnonzero(A[I,J])
    assert len(edges)==63 and np.all(B[I[edges],J[edges]]==2)
    op=[]
    idx=np.zeros_like(A)
    idx[I,J]=np.arange(253);idx+=idx.T
    for p in edges:op.append(idx[tuple(np.flatnonzero(A[I[p]]*A[J[p]]))])
    op=np.array(op)
    assert np.all(A[I[op],J[op]]==0)
    opp=np.bincount(op,minlength=253)
    m=np.minimum(B[I,J],4)
    d=types[m].copy()
    d[(m>0)&(opp==0),1]=.460
    d[edges]=types[5]
    d[(m>=3)&(opp>0),1]=np.minimum(d[(m>=3)&(opp>0),1],.5264)
    cube=B@A
    q=cube[I,J]
    w=B@B
    v=w[I,J]
    h=(w@A)[I,J]
    free=(A[I,J]==0)&(m==0)
    d[free&(q==1),1]=0
    d[free&(q==0),1]=-.259
    d[free&(q==0)&(v==0),1]=-.690
    d[free&(q==0)&(v==0)&(h==0),1]=-.950
    return d,edges,op,opp
def defect(A):
    d=A.sum(1)
    return int(np.sum(d==4)+np.sum(np.maximum(d-6,0)))
def base(S):return Ch((S-.56)/.26,6)
def getter(name):
    z=json.loads((src/'angles'/(name+'.json')).read_text())
    labels=z['degrees']
    if labels==[0]:
       coeff=np.r_[z['floors'][0]*2/3,2*np.array(z['B'][0])]/1e12
       return lambda A,e:(np.stack([coeff]*63),0.)
    pairs=list(combinations_with_replacement(labels,2))
    ts=list(combinations_with_replacement(labels,3))
    def fun(A,edges):
        d=A.sum(1);c=np.clip(d,labels[0],labels[-1])
        const=2*np.pi*np.sum((d/c-1)*np.array(z['lam'])[c-labels[0]])/1e12
        C=[]
        for p in edges:
            i,j=I[p],J[p]
            q=pairs.index(tuple(sorted((c[i],c[j]))))
            r=np.zeros(7)
            for k in np.flatnonzero(A[i]*A[j]):
                r[0]+=z['floors'][ts.index(tuple(sorted((c[i],c[j],c[k]))))]/3
                r[1:]+=np.array(z['B'][q*len(labels)+c[k]-labels[0]])
            C.append(r/1e12)
        return np.array(C),const
    return fun
def proposal(gr,C,init=None,steps=(175,300,480)):
    lib=libs()
    F=np.empty((34,23)) if init is None else init.copy()
    score=lib.minimize(gr.ctypes.data,F.ctypes.data,*steps,.025,3 if init is None else 0,C.ctypes.data)
    return score,F
@functools.lru_cache(None)
def libs():
    lib=ct.CDLL('./time.so')
    lib.joint.argtypes=[ct.c_void_p]*4+[ct.c_double]
    lib.joint.restype=ct.c_double
    lib.minimize.argtypes=[ct.c_void_p]*2+[ct.c_int]*3+[ct.c_double,ct.c_int,ct.c_void_p]
    lib.minimize.restype=ct.c_double
    return lib
def inspect(A,C,add=0,steps=(175,300,480),init=None):
    G,e,op,m=gr(A)
    s,F=proposal(G,C,init,steps)
    x=np.linspace(*G.T,200).T
    V=Ch(x,6)
    V[e]=base(x[e])
    P=Le(x,6)[:,:,1:]
    z=np.rint(F*32768)/32768
    gg=np.array([(f.T@f)[I,J] for f in np.split(z,np.cumsum(list(RANKS))[:-1])])
    scores=(2-2*x)**(-.5)+np.einsum('ijk,ik->ij',V,C)-2*np.einsum('ijk,ki->ij',P,gg)
    bound=scores.min(1).sum()-float(U)-np.sum(z*z)+add
    return s+add,bound,F
def sample(name,n,seed=10):
    t0=time.time();fn=getter(name);scores=[]
    for j in np.random.default_rng(seed).choice(len(queue),size=n,replace=False):
        A=adj(queue[j])
        g,e,op,m=gr(A)
        C=np.zeros((253,7))
        C[e],off=fn(A,e)
        s,bound,F=inspect(A,C,off)
        scores.append((j,defect(A),s,bound))
        print(j,defect(A),s,bound,flush=True)
    np.save('baseline_'+name,np.array(scores))
    print(name,n,'seconds',time.time()-t0,'percentiles',np.percentile(np.array(scores)[:,3],[0,10,25,50,75,90,100]))
if __name__=='__main__':sample(sys.argv[1],int(sys.argv[2]))
