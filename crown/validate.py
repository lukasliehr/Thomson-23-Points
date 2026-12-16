"""Verified dyadic improvement of the candidate-hull test using an archived base case."""
from fractions import Fraction
from pathlib import Path
from multiprocessing import Pool
import time,os,json,lzma,sys,hashlib
import numpy as np
import ctypes as ct
BASE=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(BASE/'terminal'))
from candidate_check import line,meta,idx,group,slabs
assert __debug__ and sys.byteorder=='little'
def labels():
    q=json.loads((BASE/'terminal/remaining.json').read_text())
    assert q==[x for x in slabs if x['direction']=='<=' and x['orbit'] in (37,38)]
    assert [x['boundary_e9'] for x in q]==[580598595,591942365]
    h={};r={}
    for k in range(37,48):
        d,=[x for x in slabs if x['direction']=='<=' and x['orbit']==k]
        h[k]=-((-d['boundary_e9']*1024)//10**9)
        r[k]=idx(d['pair'])
        assert r[k] in group[k]
    return q,h,r
original,T,rep=labels()
def root(k,a,b,bound,prev):
    X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    X[list(group[37]),0]=original[0]['boundary_e9']*1024//10**9
    X[list(group[38]),0]=bound
    bonus={39:19,40:9}
    for h in range(39,48):
        assert T[h]+bonus.get(h,0)-319<=420
        X[list(group[h]),0]=max(319,min(T[h]-1,T[h]+bonus.get(h,0)-b))
    X[rep[k],1]=(prev if k==38 else T[k]+bonus.get(k,0)-a)
    assert np.all(X[:,0]<X[:,1])
    return X
def unpack(p):
    raw=lzma.decompress(p.read_bytes());a,b=raw.split(b'\n',1)
    d=json.loads(a)
    n,m=d['n'],d['m']
    assert type(n)==type(m)==int and n>0 and 0<=m<=n and T[38]==607
    r=4*n*4952
    assert len(b)==r+4*m*945
    W=np.frombuffer(b[:r],'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,4952)
    if m:C=np.frombuffer(b[r:],'u1').reshape(4,-1).T.copy().view('<i4').reshape(m,945)
    tasks=[];sums={};count=0
    def visit(t,X):
        nonlocal count
        if type(t)==int:
            assert t in (0,1)
            tasks.append((W[len(tasks)],X,C[count] if t else None));count+=t;return
        assert type(t)==list and len(t)==4
        e,m0,l,h=t
        assert type(e)==type(m0)==int and 0<=e<63 and X[e,0]<m0<X[e,1]
        left=X.copy();right=X.copy();left[e,1]=m0;right[e,0]=m0
        visit(l,left);visit(h,right)
    prev=607
    assert d['stages']
    for lo,hi,cases in d['stages']:
        assert type(lo)==type(hi)==int and 28<=lo<hi<=315 and lo==635-prev
        new=635-hi
        wanted=[(38,lo,hi)]
        stops=[hi]+[v for v in (49,67,100,150,420) if v>hi]
        for k in range(39,48):
            wanted.extend([(k,a,b) for a,b in zip(stops,stops[1:])])
        assert len(wanted)==len(cases)
        for z,o in zip(cases,wanted):
            k,a,b,t=z
            assert all(type(u)==int for u in (k,a,b)) and o==(k,a,b)
            i=len(tasks);visit(t,root(k,a,b,new,prev));sums[(new,*o)]=(i,len(tasks))
        prev=new
    assert n==len(tasks) and m==count
    out=[r.copy() for r in original]
    out[1]['boundary_e9']=-((-prev*10**9)//1024)
    return tasks,sums,out
def load(name,method):
 lib=ct.CDLL(name);op=getattr(lib,method)
 op.argtypes=[ct.c_char_p]+[ct.c_void_p]*(4 if method=='checkcov' else 3);op.restype=ct.c_int
 return op
ops={i:[load(name,'checkcov' if i else 'onbox') for name in (['./metric.so'] if os.getenv('SCALAR') else ['./vector.so','./metric.so'])] for i in [True,False]}
def prove(item):
 w,X,q=item;t=time.process_time()
 assert w.flags.c_contiguous and X.flags.c_contiguous and w.shape==(4952,) and X.shape==(63,2)
 v=np.zeros(5)
 extra=[]
 if q is not None:
    assert q.flags.c_contiguous and q.shape==(945,)
    extra=[q.ctypes.data]
 for j,op in enumerate(ops[q is not None]):
    if op(line,w.ctypes.data,v.ctypes.data,X.ctypes.data,*extra)==1:
       assert np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0
       return v[0],int(v[2]+v[3]),time.process_time()-t,j
 raise AssertionError('unverified leaf '+hashlib.sha256(w.tobytes()+X.tobytes()).hexdigest())
def report(rows,sums,out,p):
    print('sha256',hashlib.sha256(p.read_bytes()).hexdigest())
    print('new group low high leaves excess boxes CPU fallback')
    for key,(a,b) in sums.items():
        z=rows[a:b]
        print(*key,b-a,'%.13g'%min(x[0] for x in z),sum(x[1] for x in z),round(sum(x[2] for x in z),5),sum(x[3] for x in z))
    print('PASS',len(rows),'leaves','minimum','%.13g'%min(x[0] for x in rows),'CPU',round(sum(x[2] for x in rows),5),'fallback',sum(x[3] for x in rows))
    Path('open.json').write_text(json.dumps(out,indent=1)+'\n')
    print(json.dumps(out))
if __name__=='__main__':
    p=Path(sys.argv[1]);items,sums,out=unpack(p)
    with Pool(int(os.getenv('JOBS',8))) as pool:rows=pool.map(prove,items,chunksize=1)
    report(rows,sums,out,p)
