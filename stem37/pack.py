"""Pack a completed orbit-37 tree or export a partial checkpoint and its exact holes."""
import json,lzma,sys,hashlib,os
import numpy as np
from pathlib import Path
def planes(blocks):
    return np.frombuffer(b''.join(blocks),'u1').reshape(-1,4).T.copy().tobytes()
def pack(path,tag,prev,level,partial=False):
    folder=Path("mtree")/tag
    X=np.fromfile(folder/'root','<i4').reshape(63,2)
    W=[];Q=[];missing=[];stats=[0,0.,0];paths=[]
    def visit(t,X):
       p=folder/f"n{t}"
       f=p.with_suffix(".json")
       if not f.exists():missing.append(t);return -1
       action,raw,v,sec=json.loads(f.read_text())
       stats[0]+=1;stats[1]+=sec;stats[2]=max(stats[2],len(t))
       if action is None:
           w=p.with_suffix('.bin').read_bytes()
           assert len(w) in (4952*4,5897*4)
           W.append(w[:4952*4])
           if len(w)>4952*4:Q.append(w[4952*4:]);return 1
           return 0
       e,m=action;assert X[e,0]<m<X[e,1]
       lo=X.copy();hi=X.copy();lo[e,1]=m;hi[e,0]=m
       return [e,m,visit(t+'1',lo),visit(t+'0',hi)]
    tree=visit('',X)
    print(tag,'nodes',stats[0],'proposal CPU',round(stats[1],3),'depth',stats[2],'leaves',len(W),'unresolved',len(missing),flush=True)
    if missing and not partial:raise SystemExit(2)
    score=int(os.environ.get("SCORE",level))
    assert 38<=score<=level
    header=dict(prev=prev,level=level,n=len(W),m=len(Q),cases=[[37,prev,score,tree]])
    blob=lzma.compress(json.dumps(header,separators=(',',':')).encode()+b'\n'+planes(W)+planes(Q),preset=3)
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_bytes(blob)
    print(path,hashlib.sha256(blob).hexdigest())
if __name__=='__main__':pack(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),'--partial' in sys.argv)
