"""Conditional graph tests. All claims refer to closed boxes and exact arithmetic after integer rounding."""
import os
import ctypes as ct,sys,time,numpy as np,functools,collections
from fractions import Fraction as Q
from pathlib import Path
sys.path.append('../references/study/zonal')
N=23
I,J=np.triu_indices(N,1)
U=Q('203.930190663')
RANKS=bytes([11,6,5,4,4,4])
def adj(line):
    assert line[0]==N+63 and len(line.rstrip())==44
    bits=np.unpackbits(np.frombuffer(line[1:44],dtype=np.uint8)-63).reshape(-1,8)[:,2:].flatten()[:253]
    B=np.zeros((N,N),np.int64)
    B[np.tril_indices(N,-1)]=bits
    return B+B.T
def graphs(name='min5',maxdeg=6):
    for idx,line in enumerate(open(name+'.g6','rb')):
        A=adj(line)
        if A.sum(axis=1).max()<=maxdeg: yield idx,A
def table_types(lo,hi,cap,zero,one):
    # Edge product in [lo,cap], nonedge in [-1,hi]; extra bounds on
    # nonedges with at most zero/one common neighbors.
    a,b,c,z,o=map(lambda x:Q(str(x)), (lo,hi,cap,zero,one))
    assert 0<a<=c<1 and -1<z<=o<=b<1
    return [(-Q(1),z),(2*a*a-1,o)]+[(2*m*a*a/(1+(m-1)*c)-1,b) for m in (2,3,4)]+[(a,c)]
def domains(A,types):
    idx=np.minimum((A@A)[I,J],4)
    idx[A[I,J]==1]=5
    return idx.astype('u1')
@functools.lru_cache(None)
def kernel():
    lib=ct.CDLL(os.environ.get('N23_INTEGER_CHECKER','./zonal23.so'))
    fast=getattr(lib,'minimize',None)
    if fast is not None:
        fast.restype=ct.c_double
        fast.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_int,ct.c_int,ct.c_double,ct.c_int]
    check=lib.check_bound
    check.argtypes=[ct.c_int,ct.c_int,ct.c_int,ct.POINTER(ct.c_int64),ct.c_char_p,ct.c_char_p,ct.c_char_p,ct.c_char_p]
    check.restype=ct.c_int64
    return fast,check
@functools.lru_cache(None)
def coeff(types,depth):
    import table
    return table.table(6,depth,types)
def verify(types,idx,buf,depth=5,cuts=None):
    if buf is None:return -1
    assert len(buf)==2*sum(RANKS)*N
    mat,rows=coeff(tuple(types),depth)
    val=kernel()[1](6,rows,len(types),mat,idx.tobytes(),RANKS,buf,cuts)
    return Q(val,1<<42)
def run(bounds,it=(105,175,190),seed=3):
    V=np.empty((sum(RANKS),N))
    grid=np.ascontiguousarray(bounds,dtype='d')
    score=kernel()[0](grid.ctypes.data,V.ctypes.data,*it,.025,seed)
    return score,V
def pack(V):
    q=np.rint(V*32768)
    if np.all(q<32768) and np.all(q>=-32768):return q.astype('<i2').tobytes()
def test(A,types,it=(105,175,190)):
    idx=domains(A,types)
    score,V=run(np.array(types,float)[idx],it)
    buf=pack(V)
    return score, verify(types,idx,buf)-U if score>0 and buf is not None else -1,buf
def sweep(params,name='min5',maxdeg=6,save=None):
    for key in params:
        types=table_types(*key)
        scores=[]; good=[]
        tic=time.perf_counter()
        out=open(save+'.w','wb') if save else None
        for num,A in graphs(name,maxdeg):
            s,v,buf=test(A,types)
            scores.append((s,num))
            if v>0:
                good.append(v)
                if out:out.write(num.to_bytes(4,'little')+buf)
            if save:print(num,round(s,8),float(v),flush=True)
        if out:out.close()
        print('bounds',key,'seen',len(scores),'positive sampled',sum(x>0 for x,n in scores),'verified',len(good),'min margin',float(min(good,default=0)),'min scores',[(round(x,5),n) for x,n in sorted(scores)[:6]],'runtime',round(time.perf_counter()-tic,2),flush=True)
if __name__=='__main__':
    if len(sys.argv)>1:
        sweep([tuple(map(float,sys.argv[4:]))],sys.argv[1],int(sys.argv[2]),sys.argv[3])
    else:
        sweep([(.49,.49,.82,z,o) for z,o in [(.49,.49),(.2,.49),(.1,.49),(.1,.35),(.0,.3)]]+
              [(.35,.49,.82,z,o) for z,o in [(.49,.49),(.2,.49),(.1,.49),(.1,.35),(.0,.3)]])
