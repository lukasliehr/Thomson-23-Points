"""Verify every alternative in the higher-score test at one or more levels."""
import sys,os,hashlib,lzma,json
from pathlib import Path
import numpy as np
from multiprocessing import Pool
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'paired'))
from check import floors,T,rep,group,prove
here=Path(__file__).resolve().parent
def read(p):
 raw=p.read_bytes()
 a,b=lzma.decompress(raw).split(b'\n',1)
 head=json.loads(a)
 L=head['level'];n=head['n']
 assert type(n)==int and type(L)==int and 90<L<=316 and p.stem==f'high{L}'
 assert n>0 and len(b)==n*4952*4
 W=np.frombuffer(b,'u1').reshape(4,-1).T.copy().view('<i4').reshape(n,4952)
 pieces=[];work=[]
 def visit(t,X):
    if type(t)==int:
        assert t==0
        work.append((W[len(work)],X,None));return
    assert type(t)==list and len(t)==4
    e,m,l,h=t
    assert type(e)==type(m)==int and 0<=e<63 and X[e,0]<m<X[e,1]
    left=X.copy();right=X.copy();left[e,1]=m;right[e,0]=m
    visit(l,left);visit(h,right)
 stops=[L]+[s for s in (150,420)if s>L]
 expected=[(k,u,v) for k in range(39,48)for u,v in zip(stops,stops[1:])]
 assert len(head['rows'])==len(expected)
 for key,(k,u,v,t) in zip(expected,head['rows']):
    assert key==(k,u,v)and all(type(x)==int for x in key+(k,u,v))
    X=floors(k,u,v,90,L)
    assert all(X[e,0]==max(319,633-L) for e in group[37])
    assert all(X[e,0]==max(319,635-L) for e in group[38])
    start=len(work);visit(t,X)
    pieces.append((k,u,v,start,len(work)))
 assert len(work)==n
 print('level',L,'sha256',hashlib.sha256(raw).hexdigest(),'cases',len(pieces),'leaves',n,flush=True)
 return work,pieces
def run(p):
 tasks,parts=read(p)
 if '--lists' in sys.argv:return
 with Pool(int(os.environ.get("JOBS",5)))as pool:res=pool.map(prove,tasks,chunksize=1)
 assert len(res)==len(tasks)
 for k,a,b,i,j in parts:
    z=res[i:j]
    print('proved',k,a,b,j-i,min(v[0]for v in z),sum(v[1] for v in z),round(sum(v[2]for v in z),4),sum(v[3]for v in z),flush=True)
 print('PASS high',p.stem,len(res),'leaves, least excess',min(v[0]for v in res),'CPU',sum(v[2]for v in res),'fallbacks',sum(v[3]for v in res),flush=True)
if __name__=='__main__':
 for p in sys.argv[1:]:
    if not p.startswith('--'):run(Path(p))
