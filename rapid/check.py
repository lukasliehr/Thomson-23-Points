"""Reconstruct the full set of leaf domains and recheck all signed integers from the archive."""
import sys,os,ctypes as ct,lzma,json,time,hashlib
import numpy as np
from pathlib import Path
from collections import Counter
import multiprocessing as mp
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
graphs=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
N=4952
def unpack(data,n):
 assert type(n)==int and n>=1 and len(data)==n*4*N
 return np.frombuffer(data,'u1').reshape(4,n,N).transpose(1,2,0).copy().view('<i4').reshape(n,N)
def intervals():
 return np.tile(np.array([319,828],dtype='<i4'),(63,1))
def simple():
 q=Path('simple.g6').read_bytes().splitlines()
 assert len(q)==len(set(q))==5214
 data=unpack(lzma.decompress(Path('simple.xz').read_bytes()),len(q))
 for k,(g,w) in enumerate(zip(q,data)):
    yield ('s',k,g,intervals(),w)
def boxes(z,g,depth=0):
 assert depth<=100
 if z is None:yield g;return
 assert type(z)==list and len(z)==4
 e,m,left,right=z
 assert type(e)==type(m)==int and 0<=e<63 and g[e,0]<m<g[e,1]
 a,b=g.copy(),g.copy();a[e,1]=b[e,0]=m
 yield from boxes(left,a,depth+1)
 yield from boxes(right,b,depth+1)
def tree(path):
 raw=lzma.decompress(path.read_bytes());a,b=raw.split(b'\n',1)
 i,z=json.loads(a)
 assert type(i)==int and 0<=i<len(graphs) and path.stem==str(i)
 domains=list(boxes(z,intervals()))
 data=unpack(b,len(domains))
 for k,(d,w) in enumerate(zip(domains,data)):
    yield (i,k,graphs[i],d,w)
def init():
 global libs,ops
 libs=[];ops=[]
 for name in (['scalar'] if os.getenv('SCALAR') else ['cuts','scalar']):
    lib=ct.CDLL('./'+name+'.so');q=lib.onbox
    q.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];q.restype=ct.c_int
    libs.append(lib);ops.append(q)
def one(row):
 idx,k,graph,b,w=row
 assert len(graph)==44 and graph[0]==86 and all(63<=c<=126 for c in graph)
 assert b.dtype==w.dtype==np.int32 and b.shape==(63,2) and w.size==N
 assert b.flags.c_contiguous and w.flags.c_contiguous
 v=np.zeros(5)
 tic=time.process_time()
 for j,ev in enumerate(ops):
    if ev(graph,w.ctypes.data,v.ctypes.data,b.ctypes.data):
        assert np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0
        return idx,k,v[0],int(v[2]),int(v[3]),time.process_time()-tic,j
 raise RuntimeError(f'unverified leaf {idx},{k} on {graph!r}. Diagnostics {v!r}')
def batch(mode,subset):
 files=sorted(Path('trees').glob('*.xz'),key=lambda f:-f.stat().st_size)
 if subset:
    assert mode=='trees'
    files=[f for f in files if int(f.stem) in subset];assert len(files)==len(subset)
 def tasks():
    if mode=='simple':yield from simple()
    else:
        for path in files:yield from tree(path)
 d={};total=0
 with mp.Pool(int(os.environ.get('JOBS',4)),initializer=init) as p:
    for i,k,g,a,b,t,j in p.imap_unordered(one,tasks(),chunksize=2):
        box=d.setdefault(i,[0,1000.,0,0,0.,0])
        box[0]+=1;box[1]=min(box[1],g);box[2]+=a;box[3]+=b;box[4]+=t;box[5]+=j
        total+=1
        if total%250==0:print('checked',mode,total,round(sum(q[4] for q in d.values()),2),flush=True)
 if mode=='simple':assert set(d)=={'s'} and total==5214
 else:assert set(d)==set(int(f.stem) for f in files)
 for i,(k,g,a,b,t,j) in sorted(d.items()):
    file=Path('simple.xz') if i=='s' else Path('trees')/f'{i}.xz'
    sha=hashlib.sha256(file.read_bytes()).hexdigest()
    print('proved',i,sha,k,a+b,'%.13g'%g,round(t,5),j,flush=True)
 print('PASS',mode,len(d) if mode=='trees' else total,'leaves',total,'least',min(s[1] for s in d.values()),'fallback count',sum(s[5] for s in d.values()),'CPU',round(sum(q[4] for q in d.values()),4),flush=True)
if __name__=='__main__':
 assert sys.argv[1] in ('simple','trees','all')
 for m in ['simple','trees'] if sys.argv[1]=='all' else [sys.argv[1]]:batch(m,set(map(int,sys.argv[2:])))
