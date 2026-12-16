"""Audit the candidate input through both kernels on cells where vector refinement falls short."""
from pathlib import Path
import sys,ctypes as ct,os,time
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'terminal'))
from inner import *
scalar=ct.CDLL('./scalar.so');second=scalar.onbox
second.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];second.restype=ct.c_int
def both(item):
 n,(a,x)=item
 assert x.flags.c_contiguous and a.flags.c_contiguous and a.dtype==x.dtype==np.int32
 z=np.zeros(5);ti=time.process_time()
 first=tester(line,a.ctypes.data,z.ctypes.data,x.ctypes.data)
 q=z.copy()
 if not first:
    assert second(line,a.ctypes.data,z.ctypes.data,x.ctypes.data)
    assert q[1]==z[1]
    print('fallback',n,q[0],z[0],q[1],int(q[2]),int(z[2]),flush=True)
 assert z[0]>0
 return z[0],1-first,time.process_time()-ti
if __name__=='__main__':
 path=Path(__file__).resolve().parents[1]/'terminal/inner.xz'
 data=json.loads(lzma.decompress(path.read_bytes()))
 tasks=[z for *_,batch in schedule(data)for z in batch]
 with Pool(int(os.environ.get("JOBS",4))) as pool:
    results=pool.map(both,enumerate(tasks),chunksize=2)
 m,b,t=zip(*results)
 print('PASS',len(results),'leaves','scalar fallbacks',sum(b),'minimum',min(m),'CPU',sum(t))
