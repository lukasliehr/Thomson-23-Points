"""One fixed binary prefix separated from the continuation trees."""
from pathlib import Path
import numpy as np,json,lzma,sys,hashlib
def build(which):
    W=[];pending=[];rem=[]
    def visit(path,t,depth=None):
        p=path/f'n{t}.json'
        if not p.exists():pending.append((path,t));return -1
        z=json.loads(p.read_bytes())
        if depth is None:
            action=z[0];stop=action is None
            if not stop:e,m=action
        else:
            stop,e,m=z[:3]
        if stop:
            w=p.with_suffix('.bin').read_bytes()
            assert len(w)==4952*4
            W.append(w);return 0
        if depth is not None and len(t)==depth:
            rem.append(t);return 1
        return [e,m,visit(path,t+'1',depth),visit(path,t+'0',depth)]
    if which in ('prefix','tails'):
        root=visit(Path('prefix_cache/38'),'',19)
        assert not pending and len(W)==1686 and len(rem)==280
        if which=='tails':
            W.clear();root=[[t,visit(Path('trees')/f'k38_485_19_{t}','')] for t in rem]
    elif which=='case37':
        root=visit(Path('trees/k37_508_485'),'')
    else:raise ValueError(which)
    print(which,'n',len(W),'unresolved',len(pending),'first',pending[:2],flush=True)
    if pending:return False
    raw=json.dumps(dict(stem=which,items=root,n=len(W)),separators=(',',':')).encode()+b'\n'
    raw+=np.frombuffer(b''.join(W),'u1').reshape(-1,4).T.copy().tobytes()
    blob=lzma.compress(raw,preset=3)
    Path(which+'.xz').write_bytes(blob)
    print('compressed',len(blob),'sha256',hashlib.sha256(blob).hexdigest(),flush=True)
    return True
if __name__=="__main__":
 for mode in sys.argv[1:]:
    if not build(mode):raise SystemExit(2)
