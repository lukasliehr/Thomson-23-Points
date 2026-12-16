"""Reconstruct every dyadic subdomain and independently validate each signed-integer leaf."""
import ctypes as ct
import sys,time,lzma,json,os
from pathlib import Path
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
graphs=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
before=Path('../stage3/proofs/open-base.g6').read_bytes().splitlines()
assert len(set(graphs))==len(graphs)==8746 and len(set(before))==len(before)==378
lib=ct.CDLL('./cuts.so');tester=lib.onbox
tester.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];tester.restype=ct.c_int
def runone(file):
    start=time.process_time()
    i,tree=json.loads(lzma.decompress(file.read_bytes()))
    assert type(i)==int and file.stem==str(i) and 0<=i<len(graphs) and graphs[i] in before
    count,boxes=0,0
    def visit(x,lo):
        nonlocal boxes,count
        assert type(x)==list
        if len(x)==4:
            e,m,left,right=x
            assert type(e)==type(m)==int and 0<=e<63 and lo[e,0]<m<lo[e,1]
            l,h=lo.copy(),lo.copy();l[e,1]=m;h[e,0]=m
            return min(visit(left,l),visit(right,h))
        assert len(x)==4952 and all(type(a)==int and abs(a)<2**31 for a in x)
        w=np.array(x,dtype='<i4')
        v=np.zeros(5)
        ok=tester(graphs[i],w.ctypes.data,v.ctypes.data,lo.ctypes.data)
        assert ok and np.isfinite(v).all() and v[0]>0 and min(v[2],v[3])>0,(i,ok,v)
        count+=1;boxes+=int(v[2]+v[3])
        return v[0]
    gap=visit(tree,np.tile(np.array([319,828],dtype='<i4'),(63,1)))
    return i,count,boxes,gap,time.process_time()-start
if __name__=='__main__':
    files=sorted(Path('certs').glob('*.xz'),key=lambda p:int(p.stem))
    done={}
    if len(sys.argv)>1:
        path=Path(sys.argv[1])
        if path.is_file():
            for row in path.read_text().splitlines():
                if row.startswith('proved '):
                    _,i,sha,*_=row.split()
                    done[int(i)]=sha
    import hashlib
    hs={int(f.stem):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    todo=[f for f in files if done.get(int(f.stem))!=hs[int(f.stem)]]
    print('checking',len(todo),'of',len(files),flush=True)
    total=0;worst=1000;boxes=0;cpu=0;seen=set()
    with Pool(int(os.environ.get('JOBS',6))) as pool:
        for i,k,n,g,t in pool.imap_unordered(runone,todo):
            assert i not in seen;seen.add(i)
            total+=k;worst=min(worst,g);boxes+=n;cpu+=t
            print('proved',i,hs[i],k,n,'%.13g'%g,round(t,5),flush=True)
    assert seen==set(int(f.stem) for f in todo)
    print('PASS records',len(seen),'leaves',total,'pair and face boxes',boxes,'minimum',worst,'CPU',round(cpu,4),flush=True)
