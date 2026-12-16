"""Prove the all-strong implication on graph 600, using only two small extra ranges."""
import os,sys,lzma,json,hashlib
from pathlib import Path
import numpy as np
from multiprocessing import Pool
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'paired'))
from check import floors,T,rep,group,prove
def initial():return np.tile(np.array([542,828],dtype='<i4'),(63,1))
def decode(x,n,l):
    assert len(x)==4*n*l
    return np.frombuffer(x,'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,l)
def collect(p):
    data=p.read_bytes()
    print('sha256',hashlib.sha256(data).hexdigest())
    a,d=lzma.decompress(data).split(b'\n',1);H=json.loads(a)
    k=H['n'];assert type(k)==int and k>0
    size=k*4*4952
    W=decode(d[:size],k,4952)
    names=H['replace']; assert len(names)==len(set(names))
    extra=dict(zip(names,decode(d[size:],len(names),5897)))
    level=base/'paired/level90.xz'
    assert hashlib.sha256(level.read_bytes()).hexdigest()=='43000922d07c16f75bb22c6e42696a0fcf2236fdfa18998ae2914e81ca41cf7c'
    a,d=lzma.decompress(level.read_bytes()).split(b'\n',1);h=json.loads(a)
    n,m=h['n'],h['m'];j=n*4*4952
    V=decode(d[:j],n,4952);Q=decode(d[j:],m,945)
    g,lo,hi,tree=h['cases'][0];assert (g,lo,hi)==(37,74,90)
    t0=floors(37,74,90,74,90)
    t0[list(group[37]|group[38]),0]=542;t0[rep[37],1]=543
    assert (t0[:,0]>=542).all()
    tasks=[];parts=[];count=0;direct=0
    def visit(t,X,old=False,path=''):
        nonlocal count,direct
        if type(t)==int:
            if old:
                assert t==1
                w,q=V[count],Q[count];count+=1
                if path in extra:
                    r=extra.pop(path);w,q=r[:4952],r[4952:]
            else:
                assert t==0
                w,q=W[direct],None;direct+=1
            tasks.append((w,X,q));return
        assert type(t)==list and len(t)==4
        e,v,L,R=t
        assert type(e)==type(v)==int and 0<=e<63 and X[e,0]<v<X[e,1]
        l=X.copy();r=X.copy();l[e,1]=v;r[e,0]=v
        visit(L,l,old,path+'1');visit(R,r,old,path+'0')
    visit(tree,t0,True)
    assert not extra and count==292
    parts.append(('37 under score 90',0,len(tasks)))
    for label,weak,score in [('a',37,90),('i',38,105)]:
        before=len(tasks)
        wanted=[(g,j)for g in range(39,48) if T[g]+{39:19,40:9}.get(g,0)-score>=542
                for j in (sorted(group[weak])if g<=42 else [-1])]
        rows=H[label]
        assert len(wanted)==len(rows)
        for (g,j,t),key in zip(rows,wanted):
            assert type(g)==type(j)==int and (g,j)==key
            X=initial()
            if weak==38:X[list(group[37]),0]=543
            X[rep[g],1]=T[g]+{39:19,40:9}.get(g,0)-score
            if j!=-1:X[j,1]=543 if weak==37 else 545
            assert np.all(X[:,0]<X[:,1])
            visit(t,X)
        parts.append((f'{weak} above score {score}',before,len(tasks)))
    assert direct==k
    return tasks,parts
if __name__=="__main__":
    tasks,parts=collect(Path(__file__).resolve().with_name('intact.xz'))
    with Pool(int(os.environ.get("JOBS",6)))as pool:ans=pool.map(prove,tasks,chunksize=1)
    assert len(ans)==len(tasks)
    for label,a,b in parts:
        q=ans[a:b]
        print('PASS',label,b-a,'leaves',min(z[0]for z in q),'excess',sum(z[1] for z in q),'boxes',round(sum(z[2]for z in q),5),'CPU',flush=True)
    print('PASS extra all-strong leaves',len(ans),'minimum',min(q[0]for q in ans),'fallback',sum(q[3]for q in ans))
