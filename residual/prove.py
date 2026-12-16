"""Rebuild every closed product box and validate all comparison leaves independently."""
from pathlib import Path
import numpy as np,ctypes as ct,os,sys,lzma,json,time,csv,hashlib
import multiprocessing as mp
from collections import Counter
if not __debug__:raise SystemExit("Assertions required")
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
graphs=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
rows=list(csv.DictReader((base/'stage3/remaining/open.csv').open()))
indices={int(r['queue_index']):r for r in rows}
assert len(graphs)==8746 and len(indices)==len(rows)==129
assert all(graphs[i]==r['graph6'].encode() for i,r in indices.items())
def hashfile(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def load(path):
  i,tree=json.loads(lzma.decompress(path.read_bytes()))
  assert type(i)==int and str(i)==path.stem and i in indices and i!=1755
  def visit(x,grid):
    assert type(x)==list
    if len(x)==4:
      e,m,left,right=x
      assert type(e)==type(m)==int and 0<=e<63 and grid[e,0]<m<grid[e,1]
      a=grid.copy();b=grid.copy()
      a[e,1]=b[e,0]=m
      yield from visit(left,a)
      yield from visit(right,b)
    else:
      assert len(x)==4952 and all(type(z)==int and abs(z)<2**31 for z in x)
      yield grid,np.array(x,dtype='<i4')
  return i,list(visit(tree,np.tile(np.array([319,828],dtype='<i4'),(63,1))))
def init():
 global lib,ev
 lib=ct.CDLL('./cuts.so');ev=lib.onbox
 ev.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];ev.restype=ct.c_int
def check(arg):
    i,j,y,w=arg
    assert y.dtype==w.dtype==np.int32 and y.shape==(63,2) and w.size==4952 and w.flags.c_contiguous and y.flags.c_contiguous
    v=np.zeros(5)
    tick=time.process_time()
    ok=ev(graphs[i],w.ctypes.data,v.ctypes.data,y.ctypes.data)
    dt=time.process_time()-tick
    assert ok and np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0,(i,j,ok,v)
    return i,j,v[0],int(v[2]),int(v[3]),dt
def prove(paths):
    hashes={};out={};tasks=[]
    for p in paths:
      i,leaves=load(p)
      assert i not in hashes and len(leaves)>=1
      hashes[i]=hashfile(p)
      out[i]=[None]*len(leaves)
      tasks.extend((i,j,y,w) for j,(y,w) in enumerate(leaves))
    print("graphs",len(paths),"leaves",len(tasks),flush=True)
    total=0.;n1=0;n2=0;worst=1000
    n=0
    with mp.Pool(int(os.environ.get("JOBS",4)),initializer=init) as pool:
      for i,j,g,f,p,t in pool.imap_unordered(check,tasks):
        assert out[i][j] is None
        out[i][j]=(g,f,p,t);total+=t;n1+=f;n2+=p;worst=min(worst,g);n+=1
        if n%25==0:print("leaves",n,"of",len(tasks),"CPU",round(total,3),flush=True)
        if all(r is not None for r in out[i]):
          m,a,b,c=zip(*out[i])
          print('proved',i,hashes[i],len(m),sum(a)+sum(b),'%.13g'%min(m),round(sum(c),6),flush=True)
    assert n==len(tasks) and n and all(all(r is not None for r in results) for results in out.values())
    print('PASS records',len(hashes),'leaves',n,'face and pair boxes',n1,n2,'least',worst,'CPU',round(total,4),flush=True)
if __name__=='__main__':
    files=sorted(Path('certs').glob('*.xz'),key=lambda f:-f.stat().st_size)
    if len(sys.argv)>1:
       ids=set(map(int,sys.argv[1:]))
       files=[f for f in files if int(f.stem) in ids];assert len(files)==len(ids)
    prove(files)
