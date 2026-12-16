import numpy as np,json
x=np.load('dense12-7-1.npz')['v']
D=10**11
def sc(r):return np.rint(D*np.array(r)).astype('int64').tolist()
def gram(row):
    i,j=np.tril_indices(4)
    M=np.zeros((4,4));M[i,j]=M[j,i]=row/np.where(i==j,1,np.sqrt(2))
    e,v=np.linalg.eigh(M)
    return sc(v*np.sqrt(np.maximum(0,e))/np.sqrt([[1],[7],[1],[14]]))
d=dict(a=sc(x[:3]),c=sc(x[3:13]-np.r_[[.003,.003,0],np.full(7,5e-6)]),h=sc(x[-9:]),F=[gram(row) for row in x[13:-9].reshape(-1,10)])
open('seven.json','w').write(json.dumps(d,separators=(',',':'))+'\n')
