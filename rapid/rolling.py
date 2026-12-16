"""Incremental compression of long trees, independent of final replay."""
from partial import *
def prepare():
 init()
def memo(item):
 i,j,g,w=item
 name=Path("cached")/hashlib.sha256(str(i).encode()+g.tobytes()+w.tobytes()).hexdigest()
 if name.is_file():return i,j,0,np.fromfile(name,dtype='<i4'),0.,0.
 ans=attempt(item)
 tmp=name.with_suffix('.tmp')
 ans[3].tofile(tmp);tmp.rename(name)
 return ans
def replayrolling(n,write,i):
 Path('cached').mkdir(exist_ok=True)
 tree,items=archive(i)
 def incomplete(x):
    if x is False:return True
    if x is None:return False
    return incomplete(x[2]) or incomplete(x[3])
 part=incomplete(tree)
 A=[(i,j,g,w)for j,(g,w)in enumerate(items)]
 print('leaves',len(A),'partial',part,flush=True)
 counts=Counter();elapsed=0.;ans=[None]*len(A)
 with mp.Pool(n,initializer=prepare) as p:
    for m,(ii,j,prec,w,v,dt) in enumerate(p.imap_unordered(memo,A),1):
        assert ii==i and ans[j] is None
        ans[j]=w;counts[prec]+=1;elapsed+=dt
        if m%250==0:print('checked',m,'of',len(A),round(elapsed,2),flush=True)
 assert all(u is not None and len(u)==4952 for u in ans)
 if write:
    dest=Path('partial' if part else 'trees')/f'{i}.xz'
    raw=np.stack(ans).view('u1').reshape(len(ans),-1,4).transpose(2,0,1).copy().tobytes()
    header=json.dumps([i,tree],separators=(',',':')).encode()+b'\n'
    temp=dest.with_suffix('.tmp')
    temp.write_bytes(lzma.compress(header+raw,preset=2));temp.rename(dest)
 print('done',counts,round(elapsed,2),flush=True)
if __name__=="__main__":
 for i in [int(k)for k in sys.argv[2:] if k.isnumeric()] or [516]:replayrolling(int(sys.argv[1]),"--write" in sys.argv,i)
