"""Directed interval checks for the split-edge angular witness."""
import os,sys,ctypes as ct,numpy as np,time
from pathlib import Path
src=Path(os.environ['N23_BASE'])
line=(src/'next/queues/order23-through-six.g6').read_bytes().splitlines()[1755]
wsize=4952
csize=63+42*45+7875
def load(name):
 lib=ct.CDLL(name);check=lib.checkcone
 check.argtypes=[ct.c_char_p]+[ct.c_void_p]*4;check.restype=ct.c_int
 return check
scalar=load('./orth_scalar.so')
vector=load('./orth_vector.so')
def verify(X,w,d,ev=vector):
    X=np.ascontiguousarray(X,'<i4')
    assert w.dtype==d.dtype==X.dtype==np.dtype('<i4') and X.shape==(63,2)
    assert w.flags.c_contiguous and d.flags.c_contiguous and w.size==wsize and d.size==csize
    z=np.zeros(5)
    ok=ev(line,w.ctypes.data,z.ctypes.data,X.ctypes.data,d.ctypes.data)
    return ok,z
if __name__=="__main__":
 for name in sys.argv[1:]:
    record=np.fromfile(name,'<i4')
    assert len(record)==126+wsize+csize
    X=record[:126].reshape(63,2);w=record[126:126+wsize];d=record[126+wsize:]
    for ev in (vector,scalar):
       t=time.process_time()
       ok,z=verify(X,w,d,ev)
       print(name,ok,z,round(time.process_time()-t,4),flush=True)
       assert ok==1 and z[0]>0
