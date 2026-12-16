import os,sys,ctypes as ct,numpy as np,time
from pathlib import Path
src=Path(os.environ['N23_BASE'])
line=(src/'next/queues/order23-through-six.g6').read_bytes().splitlines()[1755]
def load(name):
 lib=ct.CDLL(name);check=lib.checkcov
 check.argtypes=[ct.c_char_p]+[ct.c_void_p]*4;check.restype=ct.c_int
 return check
scalar=load("./vector.so")
def verify_cov(X,w,d,ev=scalar):
    X=np.ascontiguousarray(X,'<i4')
    assert w.dtype==d.dtype==X.dtype==np.dtype('<i4') and X.shape==(63,2)
    assert w.flags.c_contiguous and d.flags.c_contiguous and w.size==4952 and d.size==945
    z=np.zeros(5)
    ok=ev(line,w.ctypes.data,z.ctypes.data,X.ctypes.data,d.ctypes.data)
    return ok,z
