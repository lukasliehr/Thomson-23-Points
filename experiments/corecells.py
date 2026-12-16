"""One comparison per core, simultaneous over every choice of k inserted triangular stars.
Search uses a relaxed union of the two allowed pole-to-core intervals.
The checker uses a union of intervals so it need not select boundary faces."""
from sharetest import *
from itertools import combinations
def loadcore(n,data):
 b=np.unpackbits(np.frombuffer(data[1:],dtype=np.uint8)-63).reshape(-1,8)[:,2:].flatten()[:n*(n-1)//2]
 T=np.zeros((23,23),np.int64);T[np.tril_indices(n,-1)]=b
 T+=T.T.copy()
 assert data[0]==n+63 and T.sum()==6*n-12 and np.all((T@T)[T>0]==2) and max(T.sum(0))<=8
 return T
def proposals():
 s=Path('project.cpp').read_text()
 s=s.replace('double s=a+(b-a)*p/(M-1);','''double s=a+(b-a)*p/(M-1);
            bool ext=b>1;
            if(ext)s=p<M/2?-1+1.517*p/(M/2-1):.68+.128*(p-M/2)/(M-M/2-1);''')
 s=s.replace('if(a>0){','if(a>0 || (ext && s>.6)){')
 Path('insert.cpp').write_text(s)
 import subprocess
 subprocess.run('g++ -DSUBDIVIDE -std=c++20 -march=native -O3 -ffast-math -shared -fPIC insert.cpp -o insert.so'.split(),check=True)
def get(n):
 rows=Path('raw%d.g6'%n).read_bytes().splitlines()
 rng=np.random.default_rng(108+n)
 out=[rows[i] for i in rng.choice(len(rows),size=72,replace=False)]
 Path('core%d.g6'%n).write_bytes(b'\n'.join(out)+b'\n')
def samples(n):return [loadcore(n,line) for line in Path('core%d.g6'%n).read_bytes().splitlines()]
def one(n):
 import os
 lib=ct.CDLL('./insert.so')
 lib.minimize.argtypes=kernel()[0].argtypes;lib.minimize.restype=ct.c_double
 F=np.array(json.loads(Path('../faces/shared.json').read_text())['F'])/10**12
 v=np.ascontiguousarray(2*.45*F)
 lib.set(ct.c_void_p(v.ctypes.data))
 sc=[]
 for A in samples(n):
    V=np.empty((sum(RANKS),N))
    grid=np.ascontiguousarray(np.array(types,float)[domains(A,types)])
    grid[J>=n,:]=[-1,2]
    grid[I>=n,:]=[-1,.517]
    scr=lib.minimize(grid.ctypes.data,V.ctypes.data,170,290,400,.025,3)
    sc.append(scr)
 print(n,'sampled positive',sum(v>0 for v in sc),'of',len(sc),'minimum',min(sc),'median',np.median(sc),flush=True)
if __name__=='__main__':
 proposals()
 for n in range(19,23):get(n)
 from multiprocessing import get_context
 with get_context('fork').Pool(4) as pool:pool.map(one,list(range(19,23)))
