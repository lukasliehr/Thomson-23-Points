"""Standalone exact check of a labelled two-point obstruction, ALL Legendre degrees.
Usage: python -B obstruction.py tight.json
No floating point calculations are used in acceptance.
"""
from fractions import Fraction as Q
import sys,json,math
from pathlib import Path
assert __debug__
if not __debug__:raise RuntimeError('Assertions required')
N=23
W=10**11
D=2*10**6
S=1<<55
def graph(line):
    b=[(ord(c)-63)>>j&1 for c in line[1:] for j in range(5,-1,-1)]
    assert len(line)==44 and ord(line[0])==N+63 and min(map(ord,line))>=63 and max(map(ord,line))<=126
    assert not any(b[253:])
    A=[set() for _ in range(N)]
    for j in range(N):
        for i in range(j):
            if b[j*(j-1)//2+i]: A[i].add(j);A[j].add(i)
    assert sorted(map(len,A))==[5]*12+[6]*11
    def connected(T):
        reached={next(iter(T))}
        while True:
            new=reached|(set.union(*(A[i] for i in reached))&T)
            if new==reached:return reached==T
            reached=new
    # Links are cycles, all triangles are included, Euler characteristic 2.
    assert connected(set(range(N)))
    for v in A:
        assert connected(v) and all(len(A[j]&v)==2 for j in v)
    return A
def signature(A):
    return sorted((len(v),sum(len(A[i])==5 for i in v)) for v in A)
def pd(M):
    # Bareiss elimination, symmetric upper triangle, no pivoting.
    previous=1
    for k in range(N):
        pivot=M[k][k]
        assert pivot>0
        for i in range(k+1,N):
            for j in range(i,N):
                num=M[i][j]*pivot-M[k][i]*M[k][j]
                M[i][j],r=divmod(num,previous)
                assert r==0
        previous=pivot
def check(path):
    data=json.loads(Path(path).read_text())
    lines=Path('min5.g6').read_text().splitlines()
    assert data['index']==744 and data['graph']==lines[744]
    A=graph(data['graph'])
    assert signature(A)!=signature(graph(lines[600]))
    a,h,b,z,o=map(Q,data['params'])
    assert 0<a<=b<1 and -1<z<=o<=h<=a
    rows=data['rows']
    todo={(i,j) for i in range(N) for j in range(i+1,N)}
    energy=Q(0);chords=set()
    for pairs,atoms in rows:
        assert pairs and atoms
        assert all(type(u)==int and type(w)==int and u>0 and w>0 for u,w in atoms)
        assert sum(w for u,w in atoms)==W
        chords.update(u for u,w in atoms)
        energy+=len(pairs)*sum(Q(1000*w,W*u) for u,w in atoms)
        for i,j in pairs:
            todo.remove((i,j))
            m=len(A[i]&A[j])
            lo,hi=(a,b) if j in A[i] else ((2*m*a*a/(1+(m-1)*b)-1 if m else -1),[z,o,h][m])
            for u,w in atoms:assert lo<1-Q(u*u,D)<hi
    assert not todo and energy<Q('203.930190663')
    c={u:D-u*u for u in chords}
    assert all(100*(D*D-v*v)>=D*D for v in c.values())
    prev={u:S for u in chords}
    now={u:v*S//D for u,v in c.items()}
    for l in range(1,10001):
        # Computed S*P_l differs by at most 10*l in the norm from the note.
        err=10*l
        # The same norm bounds every subsequent Legendre value, with no future rounding.
        amp={u:1+math.isqrt(now[u]**2+(D*prev[u]-v*now[u])**2//(D*D-v*v))+err for u,v in c.items()}
        sums=[0]*N;M=[[0]*N for _ in range(N)]
        for pairs,atoms in rows:
            val=sum(w*now[u] for u,w in atoms)
            top=sum(w*amp[u] for u,w in atoms)
            for i,j in pairs:
                sums[i]+=top;sums[j]+=top
                M[i][j]=val
        if max(sums)<S*W:
            print(path,'graph',data['index'],'bounds',*data['params'],'atoms',len(chords),
                  'energy <',f'{(energy*10**12).__floor__()+1}e-12','exact PD through',l-1,'tail from',l)
            return
        for i in range(N):M[i][i]=(S-(N-1)*err)*W
        pd(M)
        prev,now=now,{u:((2*l+1)*v*now[u]-l*D*prev[u])//((l+1)*D) for u,v in c.items()}
    raise AssertionError('no tail')
if __name__=='__main__':
    for path in sys.argv[1:]:check(path)
