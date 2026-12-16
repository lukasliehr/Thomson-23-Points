"""Pack full or partial extensions. The proof uses check.py and unfinished.py, independently of discovery."""
from partial import *
def process(i,workers):
 file=d/'trees'/f'{i}.xz'
 if file.exists():
    j,tree,items=readtree(file)
    assert i==j
    dest=Path("trees")/file.name
 else:
    tree,items=archive(i)
    dest=Path("partial")/file.name
 # Only change the integer representation if a new continuous proof succeeds.
 A=[(i,j,g,w)for j,(g,w)in enumerate(items)]
 print('destination',dest,'leaves',len(A),flush=True)
 counts=Counter();elapsed=0.;ans=[None]*len(A)
 with mp.Pool(workers,initializer=init) as p:
    for n,(ii,j,prec,w,v,dt) in enumerate(p.imap_unordered(attempt,A),1):
        assert ii==i and ans[j] is None
        ans[j]=w;counts[prec]+=1;elapsed+=dt
        if n%100==0:print('checked',n,'of',len(A),round(elapsed,2),flush=True)
 assert all(u is not None for u in ans)
 raw=np.stack(ans).view('u1').reshape(len(ans),-1,4).transpose(2,0,1).copy().tobytes()
 header=json.dumps([i,tree],separators=(',',':')).encode()+b'\n'
 temp=dest.with_suffix('.tmp')
 temp.write_bytes(lzma.compress(header+raw,preset=2));temp.rename(dest)
 print('done',counts,round(elapsed,2),flush=True)
if __name__=='__main__':
 for i in map(int,sys.argv[2:]):process(i,int(sys.argv[1]))
