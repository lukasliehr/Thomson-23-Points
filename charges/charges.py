"""Generate high-order edge prices compatible with the 13th-degree hull verifier."""
import os,sys,json,math
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from flint import arb as R,ctx
import numpy as np
if not __debug__:raise RuntimeError('Assertions required')
src=Path(os.environ.get('N23_BASE',os.environ.get('src',Path(__file__).resolve().parents[1])))
sys.path.insert(0,str(src/'references/study/zonal'))
from table import chord
ctx.prec=128
S=10**12
M=math.lcm(*(math.comb(13,j) for j in range(14)))
rows=[[M*math.comb(i,j)//math.comb(13,j) for j in range(i+1)] for i in range(14)]
def multiply(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,d in enumerate(b):v[i+j]+=c*d
    return v
def panel(a,w,d,K):
    # r=(a+w*x)/d, x in [0,1]. Return numerator polynomials for
    # r T_j((22-25r^2)/13) at a common integer scale.
    R=13*d*d
    T=[22*d*d-25*a*a,-50*a*w,-25*w*w]
    U=[[1],T]
    for i in range(2,K+1):
        p=[2*x for x in multiply(T,U[-1])]
        for j,v in enumerate(U[-2]):p[j]-=R*R*v
        U.append(p)
    powers=[[c*R**(K-i) for c in multiply(u,[a,w])] for i,u in enumerate(U)]
    common=d*R**K
    return powers,common
def table(K):
    lo,hi=Q('.3122'),Q('.808')
    a=chord(hi);b=chord(lo)+1
    assert a*a<=10**18*(2-2*hi) and b*b>=10**18*(2-2*lo)
    D=10**9*32
    W=b-a
    return [(32*a+i*W,W,D,*panel(32*a+i*W,W,D,K)) for i in range(32)]
def prices(data,co):
    assert all(type(v)==int for v in co)
    result=[]
    for a,w,d,p,c in data:
        z=[0]*max(14,len(p[-1]))
        C=c*3*S
        z[0]=C
        for line,k in zip(p,co,strict=True):
            for i,v in enumerate(line):z[i]+=v*k
        # A lower power-basis truncation. For i>13 and x in [0,1],
        # a negative term z[i]*x**i dominates z[i]*x**13.
        z[13]+=sum(min(v,0) for v in z[14:])
        for i,row in enumerate(rows):
            num=sum(u*v for u,v in zip(z,row))
            den=13*a+i*w
            val=(num*13*d*(1<<26))//(M*C*den)
            assert abs(val)<=1<<28
            result.append(val)
    return np.array(result,dtype='<i4')
def generate(path,dest):
    record=json.loads(Path(path).read_text())
    labels=record['degrees'];K=record.get('K',6)
    assert labels in ([4,5,6],[5,6,7])
    pairs=list(combinations_with_replacement(labels,2))
    ts=list(combinations_with_replacement(labels,3))
    data=table(K)
    offsets=[]
    for h in range(3,9):
        j=min(max(h,labels[0]),labels[-1])
        a=record['lam'][j-labels[0]]
        v=2*R.pi()*a*(h-j)/(j*S)
        offsets.append(int((v*(1<<56)).lower().floor().unique_fmpz()))
    with open(dest,'wb') as f:
        f.write(np.array([labels[0]]+offsets,dtype='<i8').tobytes())
        for p,(u,v) in enumerate(pairs):
            def term(k):
                idx=ts.index(tuple(sorted((u,v,k))))
                b=record['B'][3*p+k-labels[0]]
                assert len(b)==K
                return [record['floors'][idx]]+[3*h for h in b]
            for i,j in pairs:
                co=[x+y for x,y in zip(term(i),term(j),strict=True)]
                f.write(prices(data,co).tobytes())
                for nb in (24,40,64,96):
                    t=np.linspace(.3122,.808,nb)
                    h=(2-2*t)**(-.5)+np.polynomial.chebyshev.chebval((t-.56)/.26,np.array(co)/(3*S))
                    f.write((-h).astype('<f4').tobytes())
if __name__=='__main__':generate(*sys.argv[1:])
