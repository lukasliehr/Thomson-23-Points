"""Recheck whole hull graph records after a shared angle bound.
Run anglecheck.py on every rule first. Uses the reference integer verifier in experiments/verify23.cpp.
"""
import os,json,lzma,sys,time
from pathlib import Path
src=Path(os.environ.get("src",Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(src/'maps'))
sys.path.insert(0,str(src/'references/study/zonal'))
from probe import *
import table
from itertools import combinations_with_replacement
types=tuple(table_types(.3122,.53,.808,.338,.515))
scale=10**12
@functools.lru_cache(None)
def kernel23():
    lib=ct.CDLL(os.environ.get("CHECKER","./zonal23.so"))
    f=lib.check_bound
    f.argtypes=[ct.c_int,ct.c_int,ct.c_int,ct.POINTER(ct.c_int64),ct.c_char_p,ct.c_char_p,ct.c_char_p,ct.c_char_p]
    f.restype=ct.c_int64
    return f
def pi_bounds():
    from flint import arb,ctx
    ctx.prec=84
    lo=3141592653589793
    assert arb(lo)<arb.pi()*10**15<arb(lo+1)
    return Q(lo,10**15),Q(lo+1,10**15)
PL,PH=pi_bounds()
def read(name):return json.loads(Path(name).read_text())
def cases(s):
    out=[]
    for i,line in enumerate((src/'maps'/(s+'.g6')).read_bytes().splitlines()):
        A=adj(line)
        if max(A.sum(axis=1))<=8 and np.all((A@A)[A>0]==2):
            assert int(A.sum())==126 and np.all(A.diagonal()==0)
            out.append((i,A))
    return out
def chord_extra(w):
    # r * sum w_l T_l((22-25r^2)/13).
    p=[Q(0)]*14
    x,y=[Q(1)],[Q(22,13),Q(-25,13)]
    for h in w:
        for i,k in enumerate(x):p[2*i+1]+=k*h
        z=[Q(0)]*(len(y)+1)
        for i,k in enumerate(y):
            z[i]+=Q(44,13)*k
            z[i+1]-=Q(50,13)*k
        for i,k in enumerate(x):z[i]-=k
        x,y=y,z
    return p
def level_values(p,a,b,dep):
    return [v for segment in table.parts(table.bernstein(p,a,b,13),dep) for v in segment]
def edge_terms(words,dep):
    lo,hi=types[-1]
    a,b=Q(table.chord(hi),10**9),Q(table.chord(lo)+1,10**9)
    assert a*a<=2-2*hi and b*b>=2-2*lo
    den=level_values([Q(0),Q(1)],a,b,dep)
    for w in words:
        top=level_values(chord_extra(w),a,b,dep)
        assert len(top)==len(den)
        yield [(v*(1<<26))//r for v,r in zip(top,den)]
class Rule:
 def __init__(self,path,depth=5):
    path,*scale_arg=str(path).split('@')
    self.scale=Q(scale_arg[0]) if scale_arg else Q(1)
    assert 0<self.scale<=3
    data=read(path);deg=tuple(data['degrees'])
    assert deg==(0,) or all(deg[i+1]==deg[i]+1 for i in range(len(deg)-1))
    self.la=data['lam']
    assert all(type(z)==int for z in self.la)
    self.lo,self.hi=deg[0],deg[-1]
    n=len(deg)
    tri=list(combinations_with_replacement(deg,3))
    pairs=list(combinations_with_replacement(deg,2))
    self.deg=deg;self.words=[]
    self.lookup={}
    # The face floor is split into thirds. The coefficient list is in
    # increasing Chebyshev order. Add one contribution per incident face.
    for p,(i,j) in enumerate(pairs):
        def row(k):
            loc=tri.index(tuple(sorted((i,j,k))))
            a=data['B'][n*p+deg.index(k)]
            assert len(a)==6 and all(type(v)==int for v in a)
            return [Q(data['floors'][loc],3*scale)]+[Q(v,scale) for v in a]
        for k,l in pairs:
            self.lookup[(i,j,k,l)]=5+len(self.words)
            self.words.append([self.scale*(u+v) for u,v in zip(row(k),row(l))])
    size=len(self.words)+5
    assert size<=256
    self.C=np.vstack([np.zeros((5,7)),np.array(self.words,dtype=float)])
    clean,self.rows=coeff(types,depth)
    a=np.ctypeslib.as_array(clean).reshape(len(types),self.rows,7)
    values=np.empty((size,self.rows,7),dtype=np.int64)
    values[:5]=a[:5]
    for i,extra in enumerate(edge_terms(self.words,depth),start=5):
        values[i]=a[5]
        assert max(map(abs,extra))<1<<29
        values[i,:,0]+=np.array(extra,dtype=np.int64)
    assert np.abs(values).max()<=1<<28
    self.tab=values.ctypes.data_as(ct.POINTER(ct.c_int64))
    self.values=values
 def slots(self,A):
    d=A.sum(1)
    idx=domains(A,types)
    if self.deg==(0,):return idx
    d=np.clip(d,self.lo,self.hi)
    for p in np.flatnonzero(A[I,J]):
        i,j=I[p],J[p];k,l=np.flatnonzero(A[i]*A[j])
        key=tuple(sorted([d[i],d[j]])+sorted([d[k],d[l]]))
        idx[p]=self.lookup[key]
    return idx
 def offset(self,A):
    if self.deg==(0,):return Q(0)
    d=A.sum(1)
    if d.max()<=self.hi and d.min()>=self.lo:return Q(0)
    # The reference angle is 2*pi/color, while actual angle sums are 2*pi.
    k=Q(0)
    for v in d:
        c=min(self.hi,max(self.lo,int(v)))
        k+=Q(int(v)-c,c)*self.la[c-self.lo]
    return k*2*self.scale*(PL if k>=0 else PH)/scale
 def margin(self,idx,buf,A):
    assert idx is not None and len(buf)==2*sum(RANKS)*23 and len(idx)==253
    value=kernel23()(6,self.rows,len(self.values),self.tab,idx.tobytes(),RANKS,buf,None)
    assert value>-(1<<63)
    return Q(value,1<<42)-U+self.offset(A)
size=2*sum(RANKS)*23
def replay(family,file,paths):
    gs=cases(family)
    tab=[Rule(name) for name in paths]
    raw=lzma.decompress(Path(file).read_bytes())
    assert len(raw)==(size+1)*len(gs)
    hist=collections.Counter();ok=collections.Counter();group=collections.Counter();mins=[]
    for j,(i,A) in enumerate(gs):
        w=raw[(size+1)*j]
        key=(int((A.sum(1)==4).sum()),int(max(A.sum(1))))
        group[key]+=1
        if w==255:continue
        assert w<len(tab)
        z=tab[w].margin(tab[w].slots(A),raw[(size+1)*j+1:(size+1)*(j+1)],A)
        assert z>0,(i,z)
        hist[w]+=1;ok[key]+=1;mins.append(z)
    print(family,'PASS',len(mins),'of',len(gs),'minimum',min(mins),'rule counts',sorted(hist.items()))
    for k in sorted(group):print(k,ok[k],group[k])
if __name__=='__main__':replay(*sys.argv[1:3],sys.argv[3:])
