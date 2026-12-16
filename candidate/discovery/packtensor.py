"""Optional D3 compression of the numerical tensor proposals."""
import numpy as np
from scipy.spatial.transform import Rotation
import lzma,json,sys
from pathlib import Path
from symmetry import *
here=Path(__file__).resolve().parent
def rotation():
    P=np.loadtxt(here/'points.txt')
    V=np.array([[0,1,-1],[-1,0,1],[1,1,1]],float)
    V/=np.linalg.norm(V,axis=1)[:,None]
    X=P[[0,4,6]]
    if np.linalg.det(X)*np.linalg.det(V)<0: V[-1]*=-1
    O=np.linalg.solve(X,V)
    q=np.rint(Rotation.from_matrix(O).as_quat()*10**10).astype(np.int64)
    return q,Rotation.from_quat(q).as_matrix()
def getdata(name):
    q,O=rotation()
    Y=np.kron(np.eye(23),O)
    v=np.loadtxt(here/(name+'.gz'))/1.e8
    Z=np.zeros((70,69,69))
    j,k=np.tril_indices(69)
    Z[:,j,k]=Z[:,k,j]=v
    Z=Y.T@Z@Y
    Z[1:]=np.einsum('ijk,il->ljk',Z[1:],Y)
    reps,rec=locations()
    idx,sign=np.array(rec).T
    values=np.bincount(idx,weights=sign*Z[:,j,k].ravel())/np.bincount(idx)
    print("error",np.linalg.norm(Z[:,j,k].ravel()-sign*values[idx]),len(values))
    return q,values
if __name__=='__main__':
    q,values=getdata(sys.argv[1])
    scale=int(sys.argv[2])
    z=np.rint(values*scale).astype(np.int64).tolist()
    with lzma.open(here/(sys.argv[3]+'.xz'),'wt') as f:
        json.dump([q.tolist(),scale,z],f,separators=(',',':'))
