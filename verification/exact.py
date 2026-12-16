"""Small exact checks for the numerical and symmetry statements in the proof overview."""
from pathlib import Path
from fractions import Fraction as Q
import json
if not __debug__:raise RuntimeError('Assertions required')
import os
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
graph=json.loads((base/'candidate/graph.json').read_text())
ref=[list(map(int,l.split())) for l in (base/'candidate/reference.txt').read_text().splitlines()]
G=[tuple(g) for g in graph['symmetry']]
identity=tuple(range(23))
def compose(g,h):return tuple(g[j] for j in h)
def order(g):
    h=identity
    for i in range(1,7):
        h=compose(h,g)
        if h==identity:return i
    raise AssertionError
def norm2(a):return sum(x*x for x in a)
def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
assert len(ref)==23 and all(len(r)==3 and norm2(r)>0 for r in ref)
assert G==list(map(tuple,graph['automorphisms'])) and len(set(G))==len(G)==6
assert all(tuple(sorted(g))==identity and all(compose(g,h) in G for h in G) for g in G)
assert sorted(map(order,G))==[1,2,2,2,3,3]
for g in G:
    a,b,c=(ref[g[i]] for i in range(3))
    v=det(a,b,c)
    assert v>0 and 4*v*v>norm2(a)*norm2(b)*norm2(c)
# For the stationary solution, each change of a unit vector has norm < 2*10^-43.
assert 6*Q(1,10**43)<Q(1,2)
print('Six proper symmetries with orders 1,2,2,2,3,3. Group D3.')
upper=Q('203.930190663')
assert upper-Q('203.92985167234725') < Q('.0053')*Q('.253')**2
assert Q('.253')+16*Q(1,10**10)<Q('.37') and 253<16**2
assert Q(595,1024)>Q('.580598595') and Q(607,1024)>Q('.591942365')
assert 576468935+172608360-662273==748415022
assert 5603-5214-(20-9)-249-111-14==4
assert 720+5298+1121+1233+1686+1203+3209==14470
print('Exact chamber margin, boundary rounding and count identities passed.')
# Identify each regular proof by its internal label as well as by its external name.
import lzma,struct
from collections import Counter
found=set()
for folder in ('certs','trees'):
    for path in (base/'regular'/folder).glob('*.xz'):
        data=lzma.decompress(path.read_bytes())
        i=json.loads(data)['id'] if folder=='trees' else struct.unpack_from('<q',data)[0]
        assert type(i)==int and i==int(path.name.split('.')[0]) and i not in found
        found.add(i)
assert len(found)==20 and found=={int(i) for i in json.loads((base/'regular/matched.json').read_text())}
print('Regular certificates match all 20 recorded indices.')
# An elementary alternative to graph isomorphism for checking nonflatness.
rows=(base/'next/queues/order23-through-six.g6').read_bytes().splitlines()
def graph6(i):
    row=rows[i]
    assert len(row)==44 and row[0]==86
    bits=''.join(format(t-63,'06b') for t in row[1:])
    E={(a,b) for b in range(23) for a in range(b) if bits[b*(b-1)//2+a]=='1'}
    assert len(E)==63
    return E
def links(E):
    V=[set() for _ in range(23)]
    for i,j in E:V[i].add(j);V[j].add(i)
    return V
def invariant(E):
    V=links(E)
    if sorted(map(len,V))!=[5]*12+[6]*11:return -1
    low={i for i in range(23) if len(V[i])==5}
    return sum(len(low&V[i])==1 for i in low)
for i,n,hist in [(1755,6,{-1:51,4:6,5:6}),(530,2,{-1:55,3:2,4:4,5:2})]:
    E=graph6(i);V=links(E);D=Counter()
    assert invariant(E)==n
    for a,b in E:
        x,y=sorted(V[a]&V[b])
        assert (x,y) not in E
        D[invariant(E-{(a,b)}|{(x,y)})]+=1
    assert D==hist
    print('Diagonal changes',i,'original',n,'outcomes',sorted(D.items()))
