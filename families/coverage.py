"""Attach the compact proofs to the exhaustive graph streams. No counts infer a numerical bound."""
from chart import *
from collections import Counter
import sys
sys.path.insert(0,str(src/'stage3'))
from census import allcases
def port():
 orig=allcases()
 patch=json.loads((src/'stage3/proofs/relabel.json').read_text())
 assert len(patch)==21
 for g,(i,p) in patch.items():
    assert 0<=i<len(queue) and sorted(p)==list(range(23))
    assert {key(p[x],p[y]) for x,y in graph(g)}==graph(queue[i])
    assert g in orig and queue[i] not in orig and queue[i] not in patch
    orig.remove(g);orig.add(queue[i])
 assert len(orig)==5603
 return orig
def remove(cases,root,write=False):
 proof=here.parent/'rapid'
 gs=(proof/'simple.g6').read_text().splitlines()
 assert len(set(gs))==len(gs)==5214 and set(gs)<=cases
 assert len(lzma.decompress((proof/'simple.xz').read_bytes()))==5214*4952*4
 cases.difference_update(gs)
 print('direct certificates',len(gs),'left',len(cases))
 found=json.loads((src/'regular/matched.json').read_text())
 actual={int(f.name.split('.')[0]) for d in ['certs','trees'] for f in (src/'regular'/d).glob('*.xz')}
 assert actual==set(map(int,found))
 r=(src/'maps/min5.g6').read_text().splitlines()
 for k,(i,q) in found.items():
    assert sorted(q)==list(range(23))
    assert {key(q[x],q[y]) for x,y in graph(queue[i])}==graph(r[int(k)])
    cases.discard(queue[i])
 assert len(cases)==378
 assert cases==set((src/'stage3/proofs/open-base.g6').read_text().splitlines())
 print('regular comparisons',len(found),'left',len(cases))
 rows={};cost=0;leaves=boxes=0;worst=1000
 for line in (proof/'replay.log').read_text().splitlines():
    if not line.startswith('proved '):continue
    _,i,h,n,b,v,t,k=line.split();assert i not in rows and float(v)>0 and int(n)>=1
    dest=proof/'simple.xz' if i=='s' else proof/'trees'/f'{i}.xz'
    assert hashlib.sha256(dest.read_bytes()).hexdigest()==h
    rows[i]=h;cost+=float(t);leaves+=int(n);boxes+=int(b);worst=min(worst,float(v))
 assert rows.pop('s') and set(rows)=={p.stem for p in (proof/'trees').glob('*.xz')}
 for name in rows:
    i=int(name);assert i!=1755 and 0<=i<len(queue)
    assert queue[i] in cases;cases.remove(queue[i])
 print('individual masks removed',len(rows),'including',len(rows)-249,'from the previous 129')
 print('all compact records',leaves,'leaves',boxes,'boxes','minimum excess',worst,'CPU',round(cost,3))
 ids=sorted(queue.index(g) for g in cases)
 assert set(ids)<=set(old) and 1755 in ids
 assert all(queue[i]==old[i]['graph6'] for i in ids)
 print('remaining',len(ids),'including candidate')
 profiles=Counter()
 blob='queue_index,n4,n5,n6,n7,n8,min5_index,graph6\n'
 for i in ids:
    E=graph(queue[i]);d=Counter(v for e in E for v in e);n=Counter(d.values())
    assert len(d)==23 and sum(d.values())==126 and set(n)=={5,6} and n[5]==12 and n[6]==11
    profiles[n[4],n[7]]+=1
    blob+=','.join(map(str,[i,*[n[j] for j in range(4,9)],old[i]['min5_index'] or '',queue[i]]))+'\n'
 g6=''.join(queue[i]+'\n' for i in ids)
 if write:
    root.mkdir(exist_ok=True)
    (root/'graphs.csv').write_text(blob);(root/'graphs.g6').write_text(g6)
 assert (root/'graphs.csv').read_text()==blob and (root/'graphs.g6').read_text()==g6
 print('profiles n4,n7',sorted(profiles.items()))
 print('PASS graph union',hashlib.sha256(g6.encode()).hexdigest())
 return ids
if __name__=='__main__':remove(port(),here/'open','--write' in sys.argv)
