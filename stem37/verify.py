"""Reconstruct the first trigger at a coupled level and check all signed leaves."""
import os,sys,lzma,json,hashlib
from pathlib import Path
from multiprocessing import Pool
import numpy as np
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'paired'))
from check import floors,prove,rep,group,T
def unpack(path,allow_open=False):
    a,d=lzma.decompress(path.read_bytes()).split(b'\n',1)
    header=json.loads(a)
    n,m=header['n'],header['m']
    assert type(n)==type(m)==int and n>0 and 0<=m<=n and len(d)==4*(4952*n+945*m)
    def ints(raw,count,width):
        return np.frombuffer(raw,'u1').reshape(4,-1).T.copy().view('<i4').reshape(count,width)
    W=ints(d[:4*n*4952],n,4952)
    Q=ints(d[4*n*4952:],m,945)
    prev,level=header['prev'],header['level']
    assert type(prev)==type(level)==int and 38<=prev<level<=314
    (k,a,b,tree),=header['cases']
    assert type(k)==type(a)==type(b)==int and (k,a)==(37,prev) and 38<=b<=level
    prefix='partial' if allow_open else 'trigger'
    suffix='' if b==level else f'-m{b}'
    assert path.stem==f'{prefix}37-{prev}-{level}{suffix}'
    root=floors(k,a,b,prev,level)
    assert T[37]==595 and T[38]==607 and len(group[37])==len(group[38])==6
    assert (root[list(group[37]),0]==633-level).all() and (root[list(group[38]),0]==635-level).all()
    assert root[rep[37],1]==633-prev
    tasks=[];missing=[];metric=0
    def visit(t,X):
        nonlocal metric
        if type(t)==int:
            if t==-1 and allow_open:missing.append(X.tolist());return
            assert t in (0,1)
            tasks.append((W[len(tasks)],X,Q[metric] if t else None));metric+=t;return
        assert type(t)==list and len(t)==4
        e,j,left,right=t
        assert type(e)==type(j)==int and 0<=e<63 and X[e,0]<j<X[e,1]
        l=X.copy();r=X.copy();l[e,1]=j;r[e,0]=j
        visit(left,l);visit(right,r)
    visit(tree,root)
    assert len(tasks)==n and metric==m
    return (prev,level,b),tasks,missing
def verify(path,allow_open=False):
    (prev,level,b),tasks,missing=unpack(path,allow_open)
    print('sha256',hashlib.sha256(path.read_bytes()).hexdigest(),path.name,flush=True)
    print('orbit-37 interval',633-level,633-prev,'orbit-38 floor',635-level,'score upper bound',b,flush=True)
    with Pool(int(os.environ.get("JOBS",5))) as pool:
        out=pool.map(prove,tasks,chunksize=1)
    assert len(out)==len(tasks)
    if allow_open:Path(f"pending-{prev}-{level}.json").write_text(json.dumps(missing,separators=(',',':'))+'\n')
    else:assert not missing
    print('PASS',('partial' if missing else 'complete'),'leaves',len(out),'boxes',sum(v[1] for v in out),'minimum excess','%.15g'%min(v[0] for v in out),'CPU',round(sum(v[2] for v in out),4),'fallback',sum(v[3] for v in out),'unresolved',len(missing),flush=True)
if __name__=='__main__':
    args=[Path(x) for x in sys.argv[1:] if x!='--partial']
    assert args
    for p in args:verify(p,'--partial' in sys.argv)
