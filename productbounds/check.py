"""Two independent refinements of the unconditional orbit floors."""
from fractions import Fraction as Q
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import hashlib,json,lzma,os,sys
import numpy as np
assert __debug__ and sys.byteorder=='little'
sys.path.insert(0,str(Path(os.environ['N23_BASE'])/'crown'))
from validate import prove,rep,group
from candidate_check import A,edges

TARGET=520
floors=[400,400,410,438,432,456,494,552,570,622,611]
def root():
    X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    for k,L in enumerate(floors,37):
        X[list(group[k]),0]=L
    return X

def unpack(source):
    raw=Path(source).read_bytes()
    print('sha256',hashlib.sha256(raw).hexdigest(),flush=True)
    head,payload=lzma.decompress(raw).split(b'\n',1)
    assert payload and len(payload)%(4952*4)==0
    data=np.frombuffer(payload,'u1').reshape(4,-1).T.copy().view('<i4').reshape(-1,4952)
    tasks=[];parts=[]
    def visit(t,X):
        if type(t)==int:
            assert t==0
            tasks.append((data[len(tasks)],X,None))
            return
        assert type(t)==list and len(t)==4
        e,m,a,b=t
        assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
        l=X.copy();l[e,1]=m
        r=X.copy();r[e,0]=m
        visit(a,l);visit(b,r)
    def add(key,t,X):
        first=len(tasks)
        visit(t,X)
        parts.append([key,first,len(tasks)])
    table=json.loads(head)
    if Path(source).name=='orbit37.xz':
        assert type(table)==list and [h for h,t in table]==[420,432]
        lo=400
        for h,t in table:
            assert type(h)==int
            X=root();X[list(group[37]),0]=lo;X[rep[37],1]=h
            add(('orbit37',lo,h),t,X)
            lo=h
    else:
        assert Path(source).name=='nonedges.xz'
        qn,cut,rows=table
        assert type(qn)==int and qn==TARGET
        assert len(cut)==5 and all(type(y)==int for y in cut)
        L,H,U,G,M=cut
        q=Q(qn,1000);b=Q(808,1000);r=(1+q)/2
        top=Q(5264,10000);bot=Q(46,100)
        lo=Q(min(floors),1024)
        assert bot<q<top and lo>top+b-1 and top<2*b-1
        for t,a,v in product((bot,top),(lo,b),(lo,b)):
            assert 1-t*t-a*a-v*v+2*t*a*v>0
        high=Q(102552,100000)-q
        assert q>=Q(498,1000) and Q(498,1000)<=high<q and r>b*b
        assert q>4*b-3 and Q(L,1024)<=(q-(2*b-1)**2)/(q-(4*b-3))
        assert high<=Q(H,1024)
        assert Q(U,1024)<=1-(b-q)**2/(1-b)
        delta2=(r-b*b)*(q-high)/(1+high)
        assert Q(G,1024)+b<=2*r or (Q(G,1024)+b-2*r)**2<=4*delta2
        assert Q(M,1024)<=r or (Q(M,1024)-r)**2<=delta2
        want={(k,d) for k,l in enumerate(floors,37) if l<=H for d in (0,1)}
        assert type(rows)==list and len(rows)==len(want)
        for k,d,items in rows:
            assert type(k)==type(d)==int and (k,d) in want
            want.remove((k,d))
            assert [o for o,t in items] in ([-1],[0,1])
            e=rep[k]
            z,w=edges[e]
            if d:z,w=w,z
            xy=[int(j)for j in np.flatnonzero(A[z]*A[w])]
            assert len(xy)==2 and not A[xy[0],xy[1]]
            for o,t in items:
                assert type(o)==int
                X=root()
                X[e,0]=max(L,X[e,0]);X[e,1]=H
                for j,p in enumerate(xy):
                    for y,m in ((z,max(M,G) if j==o else G),(w,U)):
                        a=edges.index(tuple(sorted((p,y))))
                        X[a,0]=max(m,X[a,0])
                assert (X[:,0]<X[:,1]).all()
                add(('nonedge',qn,k,d,o),t,X)
        assert not want
    assert len(tasks)==len(data)
    return tasks,parts

if __name__=='__main__':
    tasks,parts=unpack(sys.argv[1])
    with Pool(int(os.environ.get('JOBS',4))) as pool:
        rows=pool.map(prove,tasks,chunksize=1)
    assert len(rows)==len(tasks)
    print('case leaves minimum CPU',flush=True)
    for key,i,j in parts:
        z=rows[i:j]
        print(*key,j-i,'%.13g'%min(x[0]for x in z),round(sum(x[2]for x in z),5),flush=True)
    print('PASS',Path(sys.argv[1]).name,'leaves',len(rows),'minimum','%.13g'%min(x[0]for x in rows),'CPU',round(sum(x[2]for x in rows),5),'fallback',sum(x[3]for x in rows),flush=True)
