"""Recheck explicit closed boxes in the order of graph 1755 of the proof queue."""
import sys,json,lzma
from pathlib import Path
import numpy as np
from replay import verify,wsize,csize,vector,scalar
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
def check(folder):
    boxes=json.loads((folder/'boxes.json').read_text())
    assert len(boxes)>0
    data=lzma.decompress((folder/'samples.xz').read_bytes())
    assert len(data)==4*(wsize+csize)*len(boxes)
    rows=np.frombuffer(data,'u1').reshape(4,-1).T.copy().view('<i4').reshape(len(boxes),-1)
    worst=1.;negtests=0
    for i,rec in enumerate(boxes):
        assert set(rec)=={'X','sample'}
        assert len(rec['X'])==63 and all(len(t)==2 and all(type(j)==int for j in t) and 319<=t[0]<t[1]<=828 for t in rec['X'])
        X=np.array(rec['X'],'<i4')
        w=rows[i,:wsize];d=rows[i,wsize:]
        for name,ev in [('vector',vector),('scalar',scalar)]:
            ok,z=verify(X,w,d,ev)
            assert ok==1 and np.isfinite(z[0]) and z[0]>0
            print(name,rec['sample'],'margin',float(z[0]),'boxes',int(z[2]),'+',int(z[3]),flush=True)
            worst=min(worst,z[0])
            if not i:
                # A negative cross term invalidates the nonnegative part.
                broken=d.copy();broken[-1]=-1
                assert verify(X,w,broken,ev)[0]==-1
                # A large negative weight also destroys the quadratic certificate.
                broken=d.copy();broken[63+42*39]=-(1<<30)
                assert verify(X,w,broken,ev)[0]==-1
                negtests+=2
    print('PASS',len(boxes),'conditional exclusions, minimum margin',float(worst),'rejection tests',negtests)
if __name__=="__main__":check(Path(sys.argv[1]))
