"""Look for near-candidate graph labels among the difficult triangulations."""
from candidate import *
import itertools as it
for n in (17,18):
    x=np.loadtxt(f'min{n}/0.txt')
    g=x@x.T
    a=(g>=.37).astype('u1')-np.eye(n,dtype='u1')
    keys=Path(f'full/{n}-37-d0.after').read_bytes().splitlines()
    def pairs(v):
        return list(zip(*np.where(np.triu(abs(g-v)<.00001,1))))
    def diag(i,j):
        return tuple(sorted(np.where((a[i]>0)&(a[j]>0))[0]))
    def trials():
        if n==17:
            pairs0=pairs(.30902)
            for pick in it.product([0,1],repeat=5):
                b=a.copy()
                for p,flag in zip(pairs0,pick):
                    i,j=diag(*p) if flag else p
                    assert not b[i,j]
                    b[i,j]=b[j,i]=1
                yield b,pick
        if n==18:
            for e in [0,1,2]:
                for chosen in it.combinations(pairs(.45582),e):
                    b=a.copy()
                    for i,j in chosen:
                        h,k=diag(i,j)
                        b[i,j]=b[j,i]=0
                        b[h,k]=b[k,h]=1
                    if min(b.sum(axis=0))>=4 and max(b.sum(axis=0))<=6:
                        yield b,tuple((int(i),int(j),round(float(g[diag(i,j)]),6)) for i,j in chosen)
    for key in keys:
        b=adj(key)
        for c,changes in trials():
            p=iso(c,b)
            if p is not None:
                print(n,key.decode(),changes,p.tolist(),flush=True)
                break
        else: print(n,key.decode(),'none',flush=True)
