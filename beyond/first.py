"""Reconstruct a trigger at a specified level and verify the full tree."""
from high import *

def trigger(path,previous,level,orbit=37):
    assert orbit in (37,38)
    assert path.stem==f'trigger{orbit}-{previous}-{level}' and 90<=previous<level<=316
    line,raw=lzma.decompress(path.read_bytes()).split(b'\n',1)
    info=json.loads(line)
    assert type(info['prev'])==type(info['level'])==int
    assert (info['prev'],info['level'])==(previous,level)
    n,m=info['n'],info['m']
    assert type(n)==type(m)==int and n>0 and 0<=m<=n
    size=n*4952*4
    assert len(raw)==size+m*945*4
    def ints(v,count,width):
        return np.frombuffer(v,'u1').reshape(4,-1).T.copy().view('<i4').reshape(count,width)
    W=ints(raw[:size],n,4952);Q=ints(raw[size:],m,945)
    (k,a,b,tree),=info['cases']
    assert type(k)==type(a)==type(b)==int and (k,a,b)==(orbit,previous,level)
    X=floors(k,a,b,previous,level)
    assert all(X[e,0]==max(319,633-(level if k==37 else previous)) for e in group[37])
    assert all(X[e,0]==max(319,635-level) for e in group[38])
    assert X[rep[k],1]==(633 if k==37 else 635)-previous
    tasks=[];count=0
    def visit(t,X):
        nonlocal count
        if type(t)==int:
            assert t in (0,1)
            tasks.append((W[len(tasks)],X,Q[count] if t else None));count+=t
            return
        assert type(t)==list and len(t)==4
        e,j,left,right=t
        assert type(e)==type(j)==int and 0<=e<63 and X[e,0]<j<X[e,1]
        l=X.copy();r=X.copy();l[e,1]=j;r[e,0]=j
        visit(left,l);visit(right,r)
    visit(tree,X)
    assert len(tasks)==n and count==m
    print('trigger',k,previous,level,'leaves',n,'metric',m,'sha256',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    return tasks

def verify(P,L,orbit=37):
    work=trigger(here/'blocks'/f'trigger{orbit}-{P}-{L}.xz',P,L,orbit)
    with Pool(int(os.environ.get("JOBS",5))) as pool:
        out=pool.map(prove,work,chunksize=1)
    assert len(out)==len(work)
    print('PASS',orbit,P,L,'leaves',len(out),'boxes',sum(v[1] for v in out),'minimum excess',min(v[0] for v in out),'CPU',round(sum(v[2] for v in out),4),'fallback',sum(v[3] for v in out),flush=True)
if __name__=='__main__':verify(*map(int,sys.argv[1:]))
