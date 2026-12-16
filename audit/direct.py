"""Cross-check selected narrow-margin exterior leaves using the signed archive alone."""
from pathlib import Path
import numpy as np,sys,json,lzma,time,hashlib,os
from ctypes import CDLL,c_char_p,c_void_p,c_int
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'outer'))
from verify import decode
from candidate_check import line
def load(path):
    lib=CDLL(path);op=lib.onbox
    op.argtypes=[c_char_p,c_void_p,c_void_p,c_void_p];op.restype=c_int;return op
ops=[load(x)for x in ('./vector.so','./metric.so','./tighter.so')]
cases={
 'case37':(2792,1884,603,1872,1851,658,1514,2811),
 'tails':(1164,1091,803,741,4,773,561,549)}
print('archive leaf vector scalar tighter-scalar')
for name,ids in cases.items():
    jobs,missing=decode(name)
    assert not missing
    for i in ids:
       w,X,metric=jobs[i]
       assert metric is None and X.shape==(63,2) and w.size==4952
       assert X.flags.c_contiguous and w.flags.c_contiguous
       scores=[]
       for op in ops:
          z=np.zeros(5)
          res=op(line,w.ctypes.data,z.ctypes.data,X.ctypes.data)
          assert res==1 and np.isfinite(z).all() and z[0]>0
          scores.append(float(z[0]))
       print(name,i,*scores,flush=True)
print('PASS selected exterior leaves',sum(map(len,cases.values())))
