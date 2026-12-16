"""Inductively check two further maximum-score comparisons at the joint 483/485 floors."""
from high import *
# All entries are checked before this step by floors/check.py. The first comparison
# deliberately uses weaker domain bounds to reproduce its signed interval tests.
established=[400,400,410,438,432,456,494,552,570,622,611]
earlier=[380,380,388,414,410,438,476,530,552,604,594]
assert len(established)==len(earlier)==11 and all(319<=a<=b for a,b in zip(earlier,established))
def decode(mode):
    assert mode in ('march','mid')
    path=here/'blocks'/f'{mode}150.xz'
    raw=path.read_bytes()
    top,b=lzma.decompress(raw).split(b'\n',1)
    head=json.loads(top);n=head['n']
    assert head['stem']==mode+'_150' and type(n)==int and n>0 and len(b)==4*4952*n
    W=np.frombuffer(b,'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,4952)
    a,d,B=(150,420,earlier) if mode=='march' else (125,150,established)
    expected=[]
    for k in range(39,48):
        q=T[k]+{39:19,40:9}.get(k,0)
        if q-a>established[k-37]:expected.append(k)
    assert expected==list(range(39,46))
    jobs=[];parts=[];prior=0
    def visit(t,X):
        nonlocal prior
        if type(t)==int:
            if t==1:
                # The marked score is >=125. A previous proof excludes this case.
                assert all(X[e,0]>=508 for e in group[37])
                assert all(X[e,0]>=510 for e in group[38])
                prior+=1
                return
            assert t==0
            jobs.append((W[len(jobs)],X,None));return
        assert type(t)==list and len(t)==4
        e,m,l,h=t
        assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
        left=X.copy();right=X.copy();left[e,1]=m;right[e,0]=m
        visit(l,left);visit(h,right)
    assert len(head['items'])==len(expected)
    for k0,(k,t) in zip(expected,head['items']):
        assert type(k)==int and k==k0
        X=floors(k,a,d,125,150)
        for j,h in enumerate(B,37):
            es=list(group[j])
            X[es,0]=np.maximum(X[es,0],h)
        assert np.all(X[:,0]<X[:,1])
        assert all(X[e,0]==483 for e in group[37]) and all(X[e,0]==485 for e in group[38])
        start=len(jobs);visit(t,X)
        parts.append((k,start,len(jobs)))
    assert n==len(jobs)
    print(mode,a,d,'records',n,'recursive calls',prior,'sha256',hashlib.sha256(raw).hexdigest(),flush=True)
    return jobs,parts
def verify(mode):
    work,parts=decode(mode)
    with Pool(int(os.environ.get("JOBS",5))) as pool:
        out=pool.map(prove,work,chunksize=1)
    assert len(out)==len(work)
    for k,i,j in parts:
        z=out[i:j]
        print('proved',k,'leaves',j-i,'minimum',min(v[0]for v in z),flush=True)
    print('PASS',mode,'leaves',len(out),'boxes',sum(v[1] for v in out),'minimum excess',min(v[0] for v in out),'CPU',round(sum(v[2] for v in out),4),'fallback',sum(v[3] for v in out),flush=True)
if __name__=='__main__':verify(*sys.argv[1:])
