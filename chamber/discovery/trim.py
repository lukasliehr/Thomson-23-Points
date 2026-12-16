"""Optional proposal compression by QR. Only subsequent integer replay certifies positivity."""
import numpy as np
from scipy.linalg import qr
import json,lzma,sys
def column(B):
    X=np.array(B,dtype=float)
    _,R,p=qr(X.T,mode='economic',pivoting=True)
    return R.T[np.argsort(p)]
def run(src,dst,log):
    d=json.load(lzma.open(src))
    slack=[float(l.split()[-1]) for l in open(log) if 'surplus' in l]
    assert len(slack)==len(d['squares'])
    for j,row in enumerate(d['squares']):
        orig=[np.array(B,dtype=float) for B in row]
        truth=[B@B.T for B in orig]
        R=[column(B) for B in orig]
        for step in (10**8,2*10**7,10**7,2*10**6,10**6,2*10**5,10**5,10**4):
            q=[np.rint(B/step)*step for B in R]
            score=sum((1 if i==0 else 2)*np.abs(B@B.T-C).sum() for i,(B,C) in enumerate(zip(q,truth)))/1.e18
            if score<.65*slack[j]:
                d['squares'][j]=[B[:,np.any(B!=0,axis=0)].astype(np.int64).tolist() for B in q]
                break
    with lzma.open(dst,'wt') as f:json.dump(d,f,separators=(',',':'))
if __name__=='__main__':run(*sys.argv[1:])
