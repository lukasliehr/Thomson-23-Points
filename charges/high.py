"""Diagnostic holdout tests with stronger comparison kernels."""
from enhanced import *
def predictor(name):
    if name in ('peak','low','high','deg'):
        get=getter(name)
        def fun(A):
            G,e,op,m=gr(A)
            C=np.zeros((253,7))
            C[e],offset=get(A,e)
            C[e,0]+=offset/63
            return C
        return fun
    raw=np.load(name+'.npz');x=raw['x'];floor=raw['floor']-.000042
    bank=Wider(tuple(raw['degrees'].tolist()),int(raw['K']),int(raw['mode']))
    def f(A):return bank.coefs(A,x,floor)
    return f
@functools.lru_cache(None)
def loader():
    lib=ct.CDLL('./high.so')
    lib.minimize.argtypes=[ct.c_void_p]*2+[ct.c_int]*3+[ct.c_double,ct.c_int,ct.c_void_p]
    lib.minimize.restype=ct.c_double
    return lib
def proposal2(gr,C,init=None,steps=(175,300,480)):
    F=np.empty((34,23)) if init is None else init.copy()
    coeff=np.zeros((253,17))
    coeff[:,:C.shape[1]]=C
    score=loader().minimize(gr.ctypes.data,F.ctypes.data,*steps,.025,3 if init is None else 0,coeff.ctypes.data)
    return score,F
def inspect2(A,C,steps=(175,300,480),init=None):
    G,e,op,m=gr(A)
    s,F=proposal2(G,C,init,steps)
    x=np.linspace(*G.T,200).T
    V=Ch(x,C.shape[1]-1)
    V[e]=Ch((x[e]-.56)/.26,C.shape[1]-1)
    P=Le(x,6)[:,:,1:]
    z=np.rint(F*32768)/32768
    gg=np.array([(f.T@f)[I,J] for f in np.split(z,np.cumsum(list(RANKS))[:-1])])
    scores=(2-2*x)**(-.5)+np.einsum('ijk,ik->ij',V,C)-2*np.einsum('ijk,ki->ij',P,gg)
    bound=scores.min(1).sum()-float(U)-np.sum(z*z)
    return s,bound,F
def score(keys,names,path):
    fs=list(map(predictor,names))
    out=[]
    for j in keys:
        A=adj(queue[j])
        scores=[]
        for f in fs:
            c=f(A)
            s,b,F=inspect2(A,c,steps=(175,300,460))
            scores.append(b)
        print(j,defect(A),*['%.6f'%v for v in scores],flush=True)
        out.append([j,defect(A)]+scores)
    np.save(path,np.array(out))
    for k,name in enumerate(names):
        y=np.array(out)[:,2+k]
        print('summary',name,len(keys),np.sum(y>0),np.percentile(y,[0,20,50,80,100]),flush=True)
if __name__=='__main__':
    tags=sys.argv[3:]
    ids=np.random.default_rng(42).choice(len(queue),int(sys.argv[1]),replace=False)
    score(ids,tags,sys.argv[2])
