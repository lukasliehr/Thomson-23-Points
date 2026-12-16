"""A smaller disjunction of alternative cases, selecting one conjunction per orbit."""
from chart import *
def calculate():
 root=here/'open'
 d=json.load(lzma.open(root/'common.json.xz'))
 parts=json.load(lzma.open(root/'subregions.json.xz'))['partial']
 cases={c['queue_index']:c for c in d['cases']}
 records=[]
 for part in parts:
    i=part['queue_index'];T=cases[i];P=T['label_to_queue']
    assert old[i]['chart_to_queue']==list(range(23))
    E=list(map(tuple,part['edges']))
    assert len(set(E))==63 and set(E)=={(a,b)for a,b,*_ in T['hinges']}
    perms=set()
    for g in old[i]['chart']['automorphisms']:
        h=[P.index(g[k])for k in P]
        assert sorted(h)==list(range(23))
        perms.add(tuple(E.index(key(h[x],h[y]))for x,y in E))
    assert tuple(range(63)) in perms
    assert all(tuple(x[j] for j in z) in perms for x in perms for z in perms)
    rows=[tuple(int(s,16) for s in r)for r in part['open']]
    pool=set(rows);assert len(pool)==len(rows)
    def act(n,g):return sum(1<<j for k,j in enumerate(g)if n>>k&1)
    def orbit(r):return {(act(r[0],g),act(r[1],g))for g in perms}
    groups=[orbit(r) for r in rows]
    assert all(r<=pool for r in groups)
    keep=[j for j,r in enumerate(rows) if min(groups[j])==r]
    assert set.union(*(groups[j]for j in keep))==pool
    assert sum(len(groups[j])for j in keep)==len(rows)
    count=sum(1<<(63-(x|y).bit_count()) for x,y in rows)
    assert count==part['assignments'] and count<1<<63
    forced=min(y.bit_count()for x,y in rows)
    rec=dict(queue_index=i,mask=T['mask'],kept_indices=keep,
             assignment_count=count,total=1<<63,minimum_strong=forced)
    records.append(rec)
    print(i,'conjunctions',len(rows),'orbits',len(keep),'forced strong count',forced,'mass',Q(count,1<<63))
 assert set(cases)-{1755}=={p['queue_index'] for p in records}
 f=root/'quotient.json'
 data=json.dumps(records,separators=(',',':'),sort_keys=True)+'\n'
 if '--write' in sys.argv:f.write_text(data)
 assert f.read_text()==data
 print('PASS alternative disjunction, representatives',sum(len(p['kept_indices'])for p in records))
if __name__=="__main__":calculate()
