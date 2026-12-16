"""Bound the second smallest of the candidate's 63 hull-edge products."""
from pathlib import Path
import os,sys,json,lzma,hashlib
import numpy as np
from multiprocessing import Pool
sys.path.insert(0,str(Path(os.environ['N23_BASE'])/'crown'))
from validate import prove,rep,group
assert __debug__ and sys.byteorder=='little'
def read(p):
 b=p.read_bytes()
 print('archive',hashlib.sha256(b).hexdigest(),flush=True)
 head,d=lzma.decompress(b).split(b'\n',1)
 head=json.loads(head);n=head['n']
 assert type(n)==int and n>0 and len(d)==4*4952*n
 W=np.frombuffer(d,'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,4952)
 jobs=[];parts=[]
 def visit(t,X):
    if type(t)==int:
        assert t==0
        jobs.append((W[len(jobs)],X,None));return
    assert type(t)==list and len(t)==4
    e,m,L,R=t
    assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
    a=X.copy();a[e,1]=m;b=X.copy();b[e,0]=m
    visit(L,a);visit(R,b)
 assert [k for k,rows in head['tasks']]==[37,38]
 for k,rows in head['tasks']:
    assert type(k)==int and rep[k]in group[k]
    prev=319
    for a,b,f,t in rows:
        assert type(a)==type(b)==type(f)==int and a==prev and a<b<=542 and f==576
        X=np.tile(np.array([f,828],dtype='<i4'),(63,1))
        X[rep[k]]=[a,b]
        before=len(jobs);visit(t,X)
        parts.append([k,a,b,f,before,len(jobs)])
        prev=b
    assert prev==542
 assert len(jobs)==n
 return jobs,parts
if __name__=="__main__":
 jobs,parts=read(Path(sys.argv[1]))
 with Pool(int(os.environ.get("JOBS",5)))as pool:rows=pool.map(prove,jobs,chunksize=1)
 assert len(rows)==len(jobs)
 for k,a,b,f,i,j in parts:
    z=rows[i:j]
    print('orbit',k,'minimum',a,b,'other floor',f,'leaves',j-i,'excess',min(v[0]for v in z),flush=True)
 print('PASS second smallest below',max(r[3] for r in parts),'/1024, leaves',len(rows),'least',min(v[0]for v in rows),'CPU',sum(v[2]for v in rows),'fallback',sum(v[3]for v in rows),flush=True)
