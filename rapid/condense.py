"""Recombine factored proofs as small, independently recheckable integer streams."""
from merge import *
import merge as core
from array import array
def readtree(f):
 i,T=json.loads(lzma.decompress(f.read_bytes()))
 assert i==int(f.stem)
 items=[]
 def go(x,g):
    if len(x)==4:
      e,m,l,h=x;assert type(e)==type(m)==int and 0<=e<63 and g[e,0]<m<g[e,1]
      a=g.copy();b=g.copy();a[e,1]=b[e,0]=m
      return [e,m,go(l,a),go(h,b)]
    else:
      assert len(x)==4952 and all(abs(v)<2**31 for v in x)
      items.append((g,np.array(x,dtype='<i4')))
      return None
 tree=go(T,np.tile(np.array([319,828],dtype='<i4'),(63,1)))
 return i,tree,items
def attempt(a):
 i,j,box,w=a;tic=time.process_time()
 v=np.zeros(5)
 for precision in [0,1,3]:
    X=trysmall(w,precision) if precision!=3 else w
    ok=core.ev(graphs[i],X.ctypes.data,v.ctypes.data,box.ctypes.data)
    if ok:
       return i,j,precision,X,round(v[0],13),round(time.process_time()-tic,4)
 # Retain exact record for the scalar checker if vector packing couldn't meet the goal.
 return i,j,4,w,0,round(time.process_time()-tic,4)
def tasks():
 f=sorted(list((base/'link/certs').glob('*.xz'))+list(Path('../residual/certs').glob('*.xz')),key=lambda z:z.stat().st_size,reverse=True)
 assert len(f)==len(set(p.stem for p in f))
 A=[];B={}
 for p in f:
    target=Path('trees')/f'{p.stem}.xz'
    if target.exists():continue
    i,tree,items=readtree(p)
    A.extend((i,j,g,w)for j,(g,w)in enumerate(items))
    B[i]=(tree,[None]*len(items))
 return A,B
def main():
 Path('trees').mkdir(exist_ok=True)
 A,B=tasks()
 print('trees',len(B),'leaves',len(A),flush=True)
 counts=Counter();elapsed=0.;n=0
 with mp.Pool(int(sys.argv[1]),initializer=init) as p:
    for i,j,precision,X,v,t in p.imap_unordered(attempt,A):
       tree,stack=B[i];assert stack[j] is None
       stack[j]=X;counts[precision]+=1;n+=1;elapsed+=t
       if precision>=4:print('scalar',i,j,flush=True)
       if n%100==0:print('leaves',n,'/ ',len(A),'CPU',round(elapsed,3),flush=True)
       if all(x is not None for x in stack):
          header=json.dumps([i,tree],separators=(',',':')).encode()+b'\n'
          raw=np.stack(stack).view('u1').reshape(len(stack),-1,4).transpose(2,0,1).copy().tobytes()
          dest=Path('trees')/f'{i}.xz'
          tmp=dest.with_suffix('.partial')
          tmp.write_bytes(lzma.compress(header+raw,preset=2));tmp.rename(dest)
          del B[i]
 assert not B
 print('done',counts,round(elapsed,3),flush=True)
if __name__=='__main__':main()
