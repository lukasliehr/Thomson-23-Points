"""Generate a more compact signed-int witness set. Feasibility in this file is never a proof."""
from pathlib import Path
import numpy as np,sys,json,lzma,os,time,multiprocessing as mp
import ctypes as ct
from itertools import chain
from collections import Counter
import hashlib
base=Path(os.environ['N23_BASE'])
graphs=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
broad=(base/'stage3/proofs/broad.g6').read_bytes().splitlines()
def promote(row):
 if len(row)==4952:return row.copy()
 if len(row)==4763:
    return np.r_[row[:4721],np.zeros(189),row[-42:]].astype('<i4')
 assert len(row) in (4322,4133)
 h=np.c_[row[3335:3713].reshape(63,6),np.zeros((63,6))].ravel()
 b=np.c_[row[3713:4091].reshape(63,6),np.zeros((63,4))].ravel()
 p=row[4091:-42] if len(row)==4322 else np.zeros(189)
 return np.r_[row[:3335],h,b,p,row[-42:]].astype('<i4')
def trysmall(w,j):
 x=w.copy()
 F=x[:3312].reshape(6,24,23)
 _,v,A=np.linalg.svd(F/2**25,full_matrices=False)
 for k in range(6):
    cutoff=(.00235,.00016,.000025)[j]
    f=v[k,:,None]*A[k]
    f[v[k]<cutoff]=0
    f[f[:,0]<0]*=-1
    # Retain more bits in the nearly constant first row than in the other modes.
    bits=np.r_[19,np.full(22,16)]+j*3
    r=2.**bits[:,None]
    F[k,:23]=np.rint(f*r)*(2**25/r);F[k,23]=0
 for a,b,n in [(3312,3335,16),(3335,4091,16),(4091,4721,19),(4721,4910,19),(4910,4952,17)]:
    q=2**max(0,28-n-3*j)
    x[a:b]=np.rint(x[a:b]/q)*q
 return x
def orig():
 r=base/'stage3/proofs'
 seen=set()
 for stem,k in [('plain',4133),('opp',4322),('broad',4133)]:
    ids=list(map(int,(r/(stem+'.ids')).read_text().split()))
    raw=lzma.decompress((r/(stem+'.xz')).read_bytes())
    X=np.frombuffer(raw,'u1').reshape(4,len(ids),k).transpose(1,2,0).copy().view('<i4').reshape(len(ids),k)
    for i,x in zip(ids,X):
        if stem=='broad':g=broad[i]
        elif i<len(graphs):g=graphs[i]
        else:continue
        assert g not in seen;seen.add(g)
        yield g,promote(x)
 p=base/'charges/extended'
 X=np.frombuffer(lzma.decompress((p/'certs.xz').read_bytes()),'<i4').reshape(-1,4763)
 for i,x in zip(map(int,(p/'indices.txt').read_text().split()),X):
    g=graphs[i]
    if g in seen:continue
    seen.add(g);yield g,promote(x)
def init():
 global lib,ev,lo
 lib=ct.CDLL('./cuts.so');ev=lib.onbox
 ev.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];ev.restype=ct.c_int
 lo=np.tile(np.array([319,828],dtype='<i4'),(63,1))
def tryone(item):
 idx,g,w=item
 name=Path(f'results/{idx}.bin')
 tic=time.process_time()
 if name.exists() and name.stat().st_size==4952*4:return (idx,-2,0,0,0)
 H=np.zeros(5)
 for j in [0,1,3]:
    X=trysmall(w,j) if j<3 else w
    assert len(X)==4952 and X.flags.c_contiguous
    ok=ev(g,X.ctypes.data,H.ctypes.data,lo.ctypes.data)
    if ok:
       X.tofile(name);return (idx,j,round(H[0],9),int(H[2]),round(time.process_time()-tic,4))
 return idx,-1,H[0],0,round(time.process_time()-tic,4)
def pack(data):
    a=[];s=[]
    for i,(g,w) in enumerate(data):
        name=Path(f'results/{i}.bin')
        if not name.exists():continue
        a.append(np.fromfile(name,dtype='<i4'))
        s.append(g+b'\n')
    print("packing",len(s),flush=True)
    Path('simple.g6').write_bytes(b''.join(s))
    A=np.stack(a)
    for j in range(4):
        # fixed binary layout by byte planes
        b=((A.astype(np.uint32)>>(8*j))&255).astype('u1')
        Path(f'db{j}').write_bytes(b.tobytes())
if __name__=='__main__':
 data=list(orig())
 print('size',len(data),flush=True)
 if sys.argv[1]=='pack':pack(data)
 else:
    t=int(sys.argv[1]);count=Counter();total=0.
    with mp.Pool(int(sys.argv[2]),initializer=init) as p:
        for i,j,v,n,dt in p.imap_unordered(tryone,[(i,g,w)for i,(g,w) in enumerate(data[:t])]):
            count[j]+=1;total+=dt
            print(i,j,v,n,dt,flush=True)
    print('done',count,'CPU',round(total,4),flush=True)
