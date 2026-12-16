"""Consecutive exclusions at the lower ends of the eleven candidate edge orbits."""
from pathlib import Path
from multiprocessing import Pool
import hashlib,json,lzma,os,sys
import numpy as np
assert __debug__ and sys.byteorder=='little'
sys.path.insert(0,str(Path(os.environ['N23_BASE'])/'crown'))
from validate import prove,rep,group

def unpack(source):
    raw=Path(source).read_bytes()
    print('sha256',hashlib.sha256(raw).hexdigest(),flush=True)
    head,payload=lzma.decompress(raw).split(b'\n',1)
    rec=json.loads(head)
    assert type(rec)==list and rec
    assert len(payload)%4==0
    data=np.frombuffer(payload,'u1').reshape(4,-1).T.copy().view('<i4').reshape(-1)
    lo=[319]*11
    tasks=[];parts=[];cursor=0
    def tree(t,X):
        nonlocal cursor
        if type(t)==int:
            assert t in (0,1)
            w=data[cursor:cursor+4952];cursor+=4952
            q=None
            if t:
                q=data[cursor:cursor+945];cursor+=945
            assert cursor<=len(data)
            tasks.append((w,X,q))
            return
        assert type(t)==list and len(t)==4
        e,m,a,b=t
        assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
        l=X.copy();l[e,1]=m
        r=X.copy();r[e,0]=m
        tree(a,l);tree(b,r)
    for k,H,L,t in rec:
        assert type(k)==type(H)==int and 37<=k<=47 and lo[k-37]<H<828
        assert type(L)==list and len(L)==11
        assert all(type(u)==int and 319<=u<=v for u,v in zip(L,lo))
        X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
        for p,a in enumerate(L,37):
            X[list(group[p]),0]=a
        assert rep[k] in group[k]
        X[rep[k],1]=H
        start=len(tasks)
        tree(t,X)
        parts.append([k,lo[k-37],H,start,len(tasks)])
        lo[k-37]=H
    assert cursor==len(data)
    return tasks,parts,lo

if __name__=='__main__':
    tasks,parts,lo=unpack(sys.argv[1])
    assert lo==[400,400,410,438,432,456,494,552,570,622,611]
    with Pool(int(os.environ.get('JOBS',4))) as pool:
        rows=pool.map(prove,tasks,chunksize=1)
    assert len(rows)==len(tasks)
    print('orbit previous new leaves minimum CPU',flush=True)
    for k,a,b,i,j in parts:
        z=rows[i:j]
        print(k,a,b,j-i,'%.13g'%min(x[0]for x in z),round(sum(x[2]for x in z),5),flush=True)
    print('PASS lower endpoints in units of 1/1024, orbits 37 through 47',lo,flush=True)
    print('leaves',len(rows),'minimum','%.13g'%min(x[0]for x in rows),'CPU',round(sum(x[2]for x in rows),5),'fallback',sum(x[3]for x in rows),flush=True)
