"""Export complete trees only. All thresholds and arithmetic are reconstructed independently."""
from pathlib import Path
import numpy as np,sys,json,lzma
def extract(root):
    W=[];Q=[];missing=[]
    def visit(path,t):
        filename=path/f'n{t}.json'
        if not filename.is_file():missing.append(t);return False
        action=json.loads(filename.read_text())[0]
        if action is None:
            v=(path/f'n{t}.bin').read_bytes()
            assert len(v) in (4952*4,5897*4)
            W.append(v[:4952*4])
            if len(v)>4952*4:Q.append(v[4952*4:]);return 1
            return 0
        e,m=action
        return [e,m,visit(path,t+'1'),visit(path,t+'0')]
    t=visit(root,'')
    return t,W,Q,missing
def archive(a,b,low,other):
    name=f'level{b}'
    path=Path(name+'.xz')
    stages=[(37,a,b,Path(low))]
    if a>38:stages.append((38,a,b,Path(other)))
    breaks=[b]+[j for j in [60,76,100,150,420]if j>b]
    for k in range(39,48):
        for u,v in zip(breaks,breaks[1:]):stages.append((k,u,v,Path(f'trees/d{633-b}_{k}_{u}_{v}')))
    rows=[];W=[];Q=[];holes=0
    for k,u,v,p in stages:
        t,w,q,missing=extract(p)
        if missing:print('holes',p,len(missing),missing[:4]);holes+=len(missing)
        W+=w;Q+=q;rows.append((k,u,v,t))
    print(name,len(W),len(Q),holes,flush=True)
    if holes:raise SystemExit(1)
    def planes(Z):return np.frombuffer(b''.join(Z),'u1').reshape(-1,4).T.copy().tobytes()
    meta=dict(prev=a,level=b,n=len(W),m=len(Q),cases=rows)
    raw=json.dumps(meta,separators=(',',':')).encode()+b'\n'+planes(W)+planes(Q)
    path.write_bytes(lzma.compress(raw,preset=3))
if __name__=="__main__":archive(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4] if len(sys.argv)>4 else '')
