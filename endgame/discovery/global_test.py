from localdual import *
from scipy.linalg import null_space
def edge_blocks():
    edges=[tuple(e) for o in porg[37:] for e in o]
    M=np.eye(63)
    perm=[[edges.index(pair(p[i],p[j])) for i,j in edges] for p in perms]
    h=M[perm[1]];r=M[perm[2]]
    g=2*(M+r+r.T)/3-M
    out=[]
    for a,b in [(1,1),(1,-1),(-1,1)]:
        e,V=np.linalg.eigh((M+a*g)@(M+b*h)/4)
        V=V[:,e>.5];V[abs(V)<1e-10]=0
        out.append(V)
    return edges,out
edges,EV=edge_blocks()
def transport():
    T=[]
    for p in range(37,48):
        i,j=porg[p][0];k=nxt[i,j];l=nxt[j,i]
        tests=[(i,j),(i,k),(j,k),(i,l),(j,l)]
        T.append(np.array([[edges.index(pair(perm[a],perm[b])) for a,b in tests] for perm in perms]))
    return T
transport0=transport()
def aggregate(xs):
    n=xs[0].shape[-1]
    full=np.zeros((63,63,n))
    for k,H in enumerate(xs):
        for ix in transport0[k]:full[np.ix_(ix,ix)]+=H*(len(porg[37+k])/6)
    return full
def reduce(xs,E0=EV):
    out=[]
    for V in E0:
        t=V.T@xs.reshape(63,-1)
        w=t.reshape(V.shape[1],63,-1).transpose(0,2,1)@V
        out.append(w.transpose(0,2,1))
    return out
def zeros():
    A=np.zeros((23,63))
    for i,_,_ in hub['chart']['faces']:pass
    for i,j,k in dof:
        ix=[edges.index(pair(a,b)) for a,b in ((j,k),(i,j),(i,k))]
        x=center[[edge(a,b) for a,b in ((j,k),(i,j),(i,k))]]
        for h,z in enumerate(x):
            A[i,ix[h]]+=np.imag(ang(x+np.eye(3)[h]*1j*1e-16))/1e-16
    return A
class Glob(Direct):
    def __init__(self,L,D=2,closure=False):
        super().__init__(L,D)
        self.closure=closure
    def setup(self):
        super().setup()
        self.hh=self.psd[-11:];self.psd=self.psd[:-11]
        mat=aggregate(self.hh)
        E0=EV
        if self.closure:
            A=zeros()
            E0=[V@null_space(A@V,rcond=1e-9) for V in EV]
        self.psd.extend(reduce(mat,E0))
if __name__=='__main__':
    for close in (False,True):
        for l in (4,6,8,10):
            d=Glob(l,2,close);d.setup();d.solve()
