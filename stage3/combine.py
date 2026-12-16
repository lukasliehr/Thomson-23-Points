"""Combine certified deletions by graph keys, never by degree signatures or scores."""
from match import *
from collections import Counter
import hashlib,json,lzma
def readint(f):return [int(s) for s in Path(f).read_text().split()]
def combine():
    full=allcases()
    keys=(base/'next/queues/order23-through-six.g6').read_text().splitlines()
    extra=(base/'next/queues/order23-sampled-above-six.g6').read_text().splitlines()
    taken,addition,perms=remap()
    assert json.loads(Path('proofs/relabel.json').read_text())==perms
    assert set(Path('proofs/extra.g6').read_text().splitlines())==addition
    high={g for g in full if defect(degree(g))>=7}
    added=Path('proofs/broad.g6').read_text().splitlines()
    assert sorted(added)==sorted(high|addition)
    assert readint('proofs/broad.ids')==list(range(len(added))) and not Path('proofs/open-broad.g6').read_bytes()
    assert taken|set(added)==(full-set(perms))|{keys[v] for v,p in perms.values()}
    assert len(taken)+len(added)==len(full)
    live={i for i,g in enumerate(keys) if g in taken}
    print('full tail',len(full),'covered by direct new witnesses',len(added),'mapped',len(live))
    regular=json.loads(Path('../regular/matched.json').read_text())
    index=json.loads(Path('../regular/index.json').read_text())
    raw=(base/'maps/min5.g6').read_text().splitlines()
    for i,(j,p) in index.items():
        assert sorted(p)==list(range(23))
        assert np.array_equal(adj(keys[j].encode()),adj(raw[int(i)].encode())[p][:,p])
    assert len(index)==38 and len({j for j,p in index.values()})==38
    assert all(v==index[k] for k,v in regular.items())
    rev={v:int(k) for k,(v,p) in index.items()}
    for tag,done in [('direct',readint('proofs/plain.ids')),('opposite',readint('proofs/opp.ids')),('bounded hinge',readint('../charges/extended/indices.txt')),('fullerene',[i for i,p in regular.values()])]:
        assert len(done)==len(set(done)) and all(0<=i<len(keys)+len(extra) for i in done)
        print(tag,'distinct additional exclusions',len(live.intersection(done)))
        live.difference_update(done)
    assert [keys[i] for i in sorted(live)]==Path('proofs/open-base.g6').read_text().splitlines()
    certs=Path('../link/certs')
    latest={}
    for f in certs.glob('*.xz'):
        idx=int(f.stem)
        assert idx not in latest and idx in live
        latest[idx]=hashlib.sha256(f.read_bytes()).hexdigest()
    seen={}
    stats={}
    for line in Path('../link/replay.log').read_text().splitlines():
        if line.startswith('proved '):
            _,k,sha,leaves,nodes,gap,time=line.split()
            assert int(k) not in seen and float(gap)>0 and int(leaves)>=1
            seen[int(k)]=sha
            stats[int(k)]=[int(leaves),int(nodes),float(gap),float(time)]
    assert latest==seen and len(seen)>0
    print('last comparisons',len(seen),'single',sum(t[0]==1 for t in stats.values()),'leaves',sum(t[0] for t in stats.values()),'boxes',sum(t[1] for t in stats.values()),'least margin',min(t[2] for t in stats.values()),'CPU',round(sum(t[3] for t in stats.values()),2))
    live.difference_update(seen)
    assert index['600'][0] in live
    profiles=Counter(degree(keys[i]) for i in live)
    bydefect=Counter(defect(degree(keys[i])) for i in live)
    print('open',len(live),'including the candidate')
    print('n4 n7 n8 count',sorted(profiles.items()))
    print('by defect',sorted(bydefect.items()))
    print('indices in min5',sorted(rev[i] for i in live if i in rev))
    assert all((i in rev)==(defect(degree(keys[i]))==0) for i in live)
    out=Path('remaining')
    out.mkdir(exist_ok=True)
    records=['queue_index,n4,n5,n6,n7,n8,b,min5_index,graph6']
    order=sorted(live)
    for i in order:
        d=adj(keys[i].encode()).sum(0)
        q=[int(np.count_nonzero(d==j)) for j in range(4,9)]
        assert q[0]+q[3]+2*q[4]==defect(degree(keys[i]))
        records.append(','.join(map(str,[i,*q,defect(degree(keys[i])),rev.get(i,''),keys[i]])))
    (out/'open.csv').write_text('\n'.join(records)+'\n')
    (out/'open.g6').write_text(''.join(keys[i]+'\n' for i in order))
    (out/'alternatives.g6').write_text(''.join(keys[i]+'\n' for i in order if i!=index['600'][0]))
    assert len(set(keys[i] for i in order))==len(live)
    print('Open graph list (SHA256)',hashlib.sha256((out/'open.g6').read_bytes()).hexdigest())
if __name__=='__main__':combine()
