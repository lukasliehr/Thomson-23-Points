"""Generate adaptive supports for angular comparisons with an edge floor."""
from compact import *
def optimize(idx,lo,it,out):
    C=Chart(idx);C.n=len(C.pairs);C.f=len(C.faces);m=C.A@C.A
    cap=min(.53,max(.501,1.032-lo)) if lo>.501 else .53
    for p,o in enumerate(C.pairs):
        i,j=o[0];count=m[i,j]
        C.bound[p]=(lo,B0) if p in C.hinge else ((2*count*lo*lo/(1+(count-1)*B0)-1 if count else -1),[.808+cap-1,min(.515,cap),cap][count])
    C.atom=[np.linspace(l,h,20 if p in C.hinge else 78) for p,(l,h) in enumerate(C.bound)]
    x=np.linspace(lo,B0,8)
    G=np.stack(np.meshgrid(x,x,x,indexing='ij'),axis=-1).reshape(-1,3)
    C.faceatom=[G]*C.f;C.update()
    xx=np.linspace(lo,B0,51)
    X=np.stack(np.meshgrid(xx,xx,xx,indexing='ij'),axis=-1).reshape(-1,3)
    J,a=quantities(X);J=None
    W=poly.polyvander((X-.64)/.17,5)[:,:,1:].reshape(len(X),15)
    best=-1e9
    for it0 in range(it):
        d=solve2(C,lo,5,-1)
        beta=d['beta'];lam=d['lam']
        for f,o in enumerate(C.faces):
            L=lam[[C.vid[r] for r in o[0]]]*len(o)
            Y=a@L+W@beta[f].ravel()
            ids=np.argsort(Y)[:1000]
            prev=C.faceatom[f];Yold=quantities(prev)[1]@L+poly.polyvander((prev-.64)/.17,5)[:,:,1:].reshape(len(prev),15)@beta[f].ravel()
            keep=prev[np.argsort(Yold)[:800]]
            # Use local minima with broad support and the lowest-cost points.
            from scipy.ndimage import minimum_filter
            local=np.where(Y<=minimum_filter(Y.reshape((51,51,51)),5).ravel())[0]
            active=ids[Y[ids]<=Yold.min()+.000015]
            C.faceatom[f]=np.unique(np.vstack([G,keep,X[local],X[active]]).round(11),axis=0)
        d['Q']=np.zeros((C.n,1))
        b,m=inspect(C,d,True)
        if b>best:
            best=b
            dd=dict(index=idx,lo=str(lo),tight=1,verts=C.verts,faces=C.faces,pairs=C.pairs,perms=C.perms)
            for k in ['Z','beta','lam','Q']:
                t=np.rint(d[k]*1e12).astype(np.int64)
                if k=='Z':
                    for z in t:
                        z[:]=(z+z.T)//2
                        z+=np.eye(N,dtype=np.int64)*int(max(50,50-1e12*np.linalg.eigvalsh(z/1e12).min()))
                dd[k]=t.tolist()
            dd['floors']=np.floor(np.array(m)*1e9).astype(np.int64).tolist()
            Path(out+'.json').write_text(json.dumps(dd,separators=(',',':'))+'\n')
        if b>.002 or it0>=4 and b<-.01:break
if __name__=='__main__':optimize(int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
