"""Pack the high-score refinements. The tiny value 1 means recurse to a proven rectangle."""
from pathlib import Path
import numpy as np,json,lzma,sys,hashlib
def build(src,keys,out):
 roots=[];W=[];prior=[];missing=[]
 def node(path,t):
    p=path/f'n{t}.json'
    if not p.exists():missing.append((path,t));return -1
    action=json.loads(p.read_bytes())[0]
    if action is None:
        w=p.with_suffix('.bin').read_bytes()
        if w==b'prior':prior.append((path,t));return 1
        assert len(w)==4952*4
        W.append(w);return 0
    e,m=action
    return [e,m,node(path,t+'1'),node(path,t+'0')]
 for name in keys:
    path=Path(f'trees/{src}_{name}')
    roots.append([name,node(path,'')])
 print('roots',src,'rows',len(W),'prior',len(prior),'unresolved',len(missing),missing[:2],flush=True)
 if missing:return False
 raw=json.dumps(dict(stem=src,items=roots,n=len(W)),separators=(',',':')).encode()+b'\n'
 raw+=np.frombuffer(b''.join(W),'u1').reshape(-1,4).T.copy().tobytes()
 blob=lzma.compress(raw,preset=3)
 Path(out).write_bytes(blob)
 print('compressed',len(blob),'sha256',hashlib.sha256(blob).hexdigest(),flush=True)
 return True
if __name__=="__main__":
 for mode in sys.argv[1:]:
    if not build(mode+'_150',list(range(39,46)),mode+'150.xz'):raise SystemExit(2)
