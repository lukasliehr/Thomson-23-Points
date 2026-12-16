"""Recheck complete children inside partially solved trees. Retain every unproved child, including ties."""
from check import *
from fractions import Fraction as Q
import itertools,csv
def adj(g):
 v=''.join(format(t-63,'06b') for t in g[1:])
 return [(i,j)for i,j in itertools.combinations(range(23),2) if v[j*(j-1)//2+i]=='1']
def parse(p):
 raw=lzma.decompress(p.read_bytes())
 a,b=raw.split(b'\n',1);i,t=json.loads(a)
 assert str(i)==p.stem and type(i)==int and 0<=i<len(graphs)
 leaves=[];tail=[]
 def rec(t,g,lo,hi):
    if t is False:tail.append((lo,hi));return
    if t is None:leaves.append(g);return
    assert type(t)==list and len(t)==4
    e,m,L,R=t
    assert type(e)==type(m)==int and 0<=e<63 and g[e,0]<m<g[e,1] and m==576
    a=g.copy();a[e,1]=m
    d=g.copy();d[e,0]=m
    rec(L,a,lo|1<<e,hi);rec(R,d,lo,hi|1<<e)
 rec(t,intervals(),0,0)
 w=unpack(b,len(leaves))
 assert tail and leaves and all(not (a&b) for a,b in tail)
 return i,tail,[(i,k,graphs[i],g,x)for k,(g,x) in enumerate(zip(leaves,w))]
def all_images(i,tail):
 # Encode weak/strong conjunctions on the 63 ordered pairs of this particular key.
 # Each automorphism image of the whole remaining disjunction is also necessary.
 E=adj(graphs[i])
 data={c['queue_index']:c for c in map(json.loads,lzma.open(base/'stage3/remaining/charts.jsonl.xz','rt'))}
 assert data[i]['chart_to_queue']==list(range(23))
 group=data[i]['chart']['automorphisms']
 assert list(range(23)) in group
 def bits(m,order):return sum(1<<j for k,j in enumerate(order) if m>>k&1)
 pos=[(0,0)]
 for perm in group:
    assert sorted(perm)==list(range(23))
    order=[E.index(tuple(sorted((perm[a],perm[b]))))for a,b in E]
    assert sorted(order)==list(range(63))
    alt=[(bits(a,order),bits(b,order))for a,b in tail]
    pos=[(a|c,b|d) for a,b in pos for c,d in alt if not ((a&d)|(b&c))]
 assert all(not a&b for a,b in pos)
 # The source tree partitions Boolean assignments. Its permutations and their intersections do too.
 weight=sum(1<<(63-(a|b).bit_count()) for a,b in pos)
 assert weight<=1<<63
 return dict(edges=E,assignments=weight,total=1<<63,open=[[f'{a:016x}',f'{b:016x}'] for a,b in pos],automorphisms=len(group))
def pieces(paths):
 for p in paths:
    i,tail,tasks=parse(p);profile=all_images(i,tail)
    yield p,i,tail,tasks,profile
def write(sub):
 paths=sorted(Path('partial').glob('*.xz'))
 if sub:paths=[p for p in paths if int(p.stem)in sub]
 n=0
 with mp.Pool(int(os.environ.get('JOBS',3)),initializer=init) as p:
    for f,i,tail,tasks,profile in pieces(paths):
        assert profile['open']
        z=list(p.imap_unordered(one,tasks,chunksize=2))
        assert len(z)==len(tasks)
        print("proved",i,hashlib.sha256(f.read_bytes()).hexdigest(),len(z),min(t[2] for t in z),round(sum(t[5] for t in z),4),'raw',len(tail),'open',len(profile['open']),'mass',profile['assignments']/(1<<63),flush=True)
        n+=len(z)
 print("PASS partial",len(paths),"graphs",n,"closed leaves",flush=True)
if __name__=='__main__':write(set(map(int,sys.argv[1:])))
