"""Numerical proposal export. The checked witness uses only one row per degree."""
import numpy as np,json,sys
D=10**10
def dy(a):return np.rint(D*np.array(a)).astype('int64').tolist()
def factor(row):
    j,i=np.tril_indices(3)
    M=np.zeros((3,3));M[i,j]=M[j,i]=row/np.where(i==j,1,np.sqrt(2.))
    e,u=np.linalg.eigh(M)
    return dy(u[:,-1]*np.sqrt(max(e[-1],0))/np.sqrt([1,3,19]))
def export(name,target):
    f=np.load(name+'.npz');v=f['v'];d=int(f['L'])
    A=v[33:].reshape(d,6)
    lower=[v[23],min(v[24:26]),v[26],v[27],min(v[28:30]),min(v[30:33])]
    out={'x':dy(f['x']),'gain':np.floor((f['mins']-.0003)*10**6).astype(int).tolist(),
         'price':dy(v[0]),'scale':dy(v[1]),'lower':dy(np.array(lower)-2e-6),
         'factors':[factor(row) for row in A]}
    open(target,'w').write(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':export(*sys.argv[1:])
