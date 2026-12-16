import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from replay import *
def propose(src,w,c):
    data=np.load(src+'.npz')
    def inp(t):return np.rint(t*scale).astype(np.int64)
    Z=inp(data['Z'])
    for z in Z:
        z[:]=(z+z.T)//2
        z+=np.eye(23,dtype=np.int64)*int(max(50,50-scale*np.linalg.eigvalsh(z/scale).min()))
    H=inp(data['H'])
    for h in H:h[:]=(h+h.T)//2
    obj=dict(c=int(inp(c)),w=int(inp(w)),Z=Z.tolist(),H=H.tolist(),lam=inp(data['lam']).tolist(),theta=int(inp(data['theta'])))
    if src.startswith("c"):
        obj["transfer"]=inp(data["vals"][:14*19].reshape(7,2,19)[:,:,9:]).tolist()
    return obj
if __name__=='__main__':
    obj=propose(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]))
    forms,z,low,c,w=prep(obj)
    print('total tails',sum(float(g.r)*len(porg[i+37]) for i,g in enumerate(forms)))
    print('linear',sum([float(weights(g.v)[1])*len(porg[i+37]) for i,g in enumerate(forms)]))
