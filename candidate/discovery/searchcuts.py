"""Optional, untrusted search for single-pair cuts. Run after building origin.so."""
from pathlib import Path
import numpy as np
from itertools import combinations
from fractions import Fraction as Q
import ctypes as ct
import json,sys,time,gzip
from configcuts import *
lib=ct.CDLL('./origin.so')
fast=lib.minimize
fast.restype=ct.c_double
fast.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_int,ct.c_int,ct.c_double,ct.c_int]
def test(bounds,N=(340,420,360),V=None):
    if V is None:
        V=np.empty((44,23)); seed=3
    else:
        V=V.copy(); seed=0
    g=np.array(bounds,float)
    score=fast(g.ctypes.data,V.ctypes.data,*N,.025,seed)
    return score,V
def runjob(k,high):
    i=rep[k]
    lo,hi=domain[i]
    fix = float(meta['pair_orbits'][k]['t'])
    if (float(hi)-fix if high else fix-float(lo))<.35:return
    qslot=variants[domain[i]]
    orig=0 if high else steps
    low,top=0,steps
    champion=None
    last=0
    while low+1<top:
        j=min(low+(top-low)//2,10) if not low else (low+top)//2
        # Order from narrow to broad in chord space.
        slot=j if high else steps-j
        t=qslot[slot]
        b=domain.copy()
        b[i]=(t,hi) if high else (lo,t)
        if champion is None:
            v,V=test(b)
        else:
            v,V=test(b,(32,120,190),champion[1])
        last=v
        if v>0.0025:
            low=j; champion=(slot,V,v,t)
        else:
            top=j
    if champion is not None:
        slot,V,v,t=champion
        assert np.max(abs(V))<.99
        q=np.rint(V*32768).astype(int).tolist()
        print('cut',k,high,slot,round(float(t),7),round(v,5),flush=True)
        return [k,high,slot,q]
    print('open',k,high,round(last,5),flush=True)
if __name__=='__main__':
    r,m=map(int,sys.argv[1:3])
    cases=[]
    for k in range(r,len(rep),m):
        for high in (0,1):
            o=runjob(k,high)
            if o:cases.append(o)
            with gzip.open('part%d.gz'%r,'wt') as f:json.dump(cases,f,separators=(',',':'))
