"""Independent reconstruction of the outer two weak-edge problems."""
import sys,os,hashlib,lzma,json
from pathlib import Path
from multiprocessing import Pool
import numpy as np
if __debug__ is False or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'crown'))
from validate import prove,rep,group
here=Path(__file__).resolve().parent
def narrow():
    X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    for k,b in enumerate([400,400,410,438,432,456,494,552,570,622,611],37):
        X[list(group[k]),0]=b
    return X
def decode(which):
    path=here/'blocks'/(which+'.xz')
    raw=path.read_bytes()
    top,b=lzma.decompress(raw).split(b'\n',1)
    head=json.loads(top);n=head['n']
    assert head['stem']==which and type(n)==int and n>0 and len(b)==4*4952*n
    W=np.frombuffer(b,'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,4952)
    jobs=[];todo=[]
    def visit(t,X,trace):
        if type(t)==int:
            if t==1:
                assert which=='prefix' and len(trace)==19
                todo.append((trace,X));return
            assert t==0
            jobs.append((W[len(jobs)],X,None));return
        assert type(t)==list and len(t)==4
        e,m,l,h=t
        assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
        left=X.copy();right=X.copy();left[e,1]=m;right[e,0]=m
        visit(l,left,trace+'1');visit(h,right,trace+'0')
    t=head['items']
    if which=='prefix':
        X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
        X[rep[38],1]=545
        visit(t,X,'')
        assert len(todo)==280
    elif which=='tails':
        _,front=decode('prefix')
        assert len(t)==len(front)
        for (u,r),(v,X) in zip(t,front):
            assert u==v
            A=narrow()
            A[rep[38],1]=485
            A[:,0]=np.maximum(A[:,0],X[:,0])
            A[:,1]=np.minimum(A[:,1],X[:,1])
            assert np.all(A[:,0]<A[:,1])
            visit(r,A,'')
    elif which=='case37':
        X=narrow()
        X[rep[37],1]=508
        X[list(group[38]),0]=485
        visit(t,X,'')
    else:raise ValueError(which)
    assert n==len(jobs)
    print(which,'leaves',n,'continuations',len(todo),'sha256',hashlib.sha256(raw).hexdigest(),flush=True)
    return jobs,todo
def verify(which):
    work,_=decode(which)
    with Pool(int(os.environ.get("JOBS",5))) as pool:
        out=pool.map(prove,work,chunksize=1)
    assert len(out)==len(work)
    print('PASS',which,'leaves',len(out),'boxes',sum(v[1] for v in out),'minimum excess',min(v[0] for v in out),'CPU',round(sum(v[2] for v in out),4),'fallback',sum(v[3] for v in out),flush=True)
if __name__=='__main__':
    assert len(sys.argv)>1
    for mode in sys.argv[1:]:verify(mode)
