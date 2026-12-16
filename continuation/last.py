"""Close graph 486 by relabeling the remaining binary assignments and checking dyadic boxes."""
from refinement import *
from unfinished import adj
import itertools
def roots():
 i=530
 result=json.load(lzma.open(here/'coverage.json.xz'))
 assert result['remaining']==[530,1755]
 assert result['assignments']['2458']['open']==result['assignments']['3822']['open']==[]
 # Obtain the actual remaining binary cells, independently of any recorded count.
 zhash,z=first(i)
 for d in sorted((here/'streams').iterdir()):
    p=d/f'{i}.xz'
    if p.exists():
        z,_=read(p,i,zhash,z)
        zhash=sha(p)
 e=adj(graphs[i])
 data={r['queue_index']:r for r in map(json.loads,lzma.open(base/'stage3/remaining/charts.jsonl.xz','rt'))}
 assert data[i]['chart_to_queue']==list(range(23))
 group=data[i]['chart']['automorphisms']
 assert len(group)==2 and group.count(list(range(23)))==1
 v=next(g for g in group if g!=list(range(23)))
 assert sorted(v)==list(range(23))and all(v[v[j]]==j for j in range(23))
 perm=[e.index(tuple(sorted((v[a],v[b]))))for a,b in e]
 assert sorted(perm)==list(range(63))and all(perm[perm[j]]==j for j in range(63))
 def flip(r):return tuple(sum(1<<j for k,j in enumerate(perm) if n>>k&1)for n in r)
 def compatible(a,b):return not (a[0]&b[1] or a[1]&b[0])
 assert all(not compatible(a,b) for a,b in itertools.combinations(z,2))
 both=[(a[0]|b[0],a[1]|b[1]) for a in z for b in map(flip,z) if compatible(a,b)]
 assert len(both)==len(set(both))
 assert set(both)=={tuple(int(x,16) for x in t)for t in result['assignments']['530']['open']}
 assert all(not compatible(a,b) for a,b in itertools.combinations(both,2))
 assert set(both)==set(map(flip,both))
 reps=sorted(t for t in both if t<=flip(t))
 assert set(reps)|set(map(flip,reps))==set(both)
 print('queue',i,'raw',len(z),'intersection',len(both),'orbits',len(reps),'invariant',sum(x==flip(x) for x in reps),flush=True)
 return reps
def verify_final(mode):
 R=roots()
 src=here/'last.xz'
 records=json.load(lzma.open(src))
 assert [tuple(q)for i,q,t in records]==R
 print('stream',sha(src),flush=True)
 total=0;least=1.;elapsed=0.;fallback=0
 if mode:
    os.chdir(base/'rapid')
    pool=mp.Pool(int(os.environ.get("JOBS",5)),initializer=init)
 for (i,p,t),g in zip(records,boxes(R)):
    assert type(i)==int and i==530 and len(p)==2 and all(type(n)==int for n in p)
    # This subtree has no unproved child. Traverse both closed halves of every split.
    def items(q,b):
        assert type(q)==list
        if len(q)==4:
            e,m,L,H=q
            assert type(e)==type(m)==int and 0<=e<63 and b[e,0]<m<b[e,1]
            l,h=b.copy(),b.copy();l[e,1]=m;h[e,0]=m
            yield from items(L,l);yield from items(H,h)
        else:
            assert len(q)==4952 and all(type(v)==int and abs(v)<2**31 for v in q)
            yield b,np.array(q,dtype='<i4')
    tasks=[(i,k,graphs[i],b,w)for k,(b,w)in enumerate(items(t,g))]
    assert tasks
    if mode:
        ans=list(pool.imap_unordered(one,tasks,chunksize=1))
        assert len(ans)==len(tasks)
        gap=min(r[2]for r in ans);least=min(least,gap)
        elapsed+=sum(r[5]for r in ans);fallback+=sum(r[6]for r in ans)
        print('proved',*p,len(tasks),gap,flush=True)
    total+=len(tasks)
 if mode:
    pool.close();pool.join()
    print('PASS graph 486, leaves',total,'least',least,'fallback',fallback,'CPU',elapsed)
 else:print('PASS coverage only',total,'leaves on graph 486')
if __name__=='__main__':verify_final('--lists' not in sys.argv)
