"""In the short labeling the only changed diagonals are from the two open orbits."""
from chart import *
def compare():
 d=here/'open'
 raw=json.loads(lzma.decompress((d/'common.json.xz').read_bytes()))
 sites=json.loads(lzma.decompress((d/'near.json.xz').read_bytes()))
 keys={m['queue_index'] for m in raw['cases']}
 assert keys=={r['queue_index'] for r in sites}=={530,1755,2458,3822}
 z=next(r for r in sites if not r['omitted'])
 assert z['queue_index']==1755
 def orient(h):
    return {(a,b):c for i,j,k,l in h for a,b,c in [(i,j,k),(j,i,l)]}
 w=orient(z['hinges'])
 switches=[(2,6),(0,2),(5,7)]
 assert switches[:2]==[tuple(r['pair']) for r in raw['comparisons']]
 assert list(switches[2]) in C['pair_orbits'][38]['entries']
 common={key(i,j) for i,j in w}-set(switches)
 assert len(common)==60 and set(map(tuple,raw['inputs']))<=common
 blocks=[]
 for a,c in switches:
    d0=w[a,c];b=w[c,a]
    assert {key(i,j)for i in [a,c] for j in [b,d0]}<=common
    blocks.append(dict(rim=[a,b,c,d0],zero=[a,c],one=list(key(b,d0))))
 def canon(a,b,c):return min((a,b,c),(b,c,a),(c,a,b))
 def faces(M):return {canon(i,j,k)for (i,j),k in M.items()}
 F={t for t in faces(w) if edges(t)<=common}
 assert len(F)==36 and {canon(*t) for t in raw['disk']}<=F
 codes={};out={}
 for r in sites:
    i=r['queue_index']
    changes=set(map(tuple,r['omitted']));V=orient(r['hinges'])
    assert changes<=set(switches)
    code=sum(1<<j for j,t in enumerate(switches)if t in changes)
    predicted=F.copy()
    for j,u in enumerate(blocks):
        a,b,c,l=u['rim']
        if code>>j&1:predicted.update((canon(b,c,l),canon(l,a,b)))
        else:predicted.update((canon(a,b,c),canon(c,l,a)))
    assert len(predicted)==42 and predicted==faces(V)
    assert r['mask']==next(m['mask'] for m in raw['cases'] if m['queue_index']==i)
    codes[i]=code
    out[i]=dict(mask=r['mask'],code=code)
 assert codes=={1755:0,2458:1,3822:2,530:6}
 assert next(r for r in sites if r['queue_index']==530)['minimal_images']==[[0,2],[5,7]]
 # The floor from the first test is conditional, only for the zero code.
 tasks=[]
 for q in raw['comparisons']:
    j=q['orbit']-37
    cases=[]
    for r in sites:
        i=r['queue_index']
        if codes[i] and not (codes[i]>>j&1):continue
        one=dict(queue_index=i,**out[i])
        if not codes[i]:
            one.update(upper_e9=q['upper_e9'],minimum_among=q['representative_at_most']['0'],floors=q['zero_mask_prior_floors'])
        else:
            assert r['omitted'][0]==q['pair']
            one.update(upper_e9=526400000,minimum_among=r['minimal_images'],floors=[])
        cases.append(one)
    tasks.append(dict(orbit=q['orbit'],pair=q['pair'],cases=cases))
 data=dict(quadrilaterals=blocks,fixed_edges=sorted(common),common_faces=sorted(F),comparisons=tasks)
 p=d/'three.json'
 text=json.dumps(data,sort_keys=True,indent=1)+'\n'
 if '--write' in sys.argv:p.write_text(text)
 assert p.read_text()==text
 print('PASS 60 common edges, 36 common faces, three quadrilaterals',blocks)
 print('codes',codes)
 for q in tasks:print(q['orbit'],'tested on',[(v['queue_index'],v['upper_e9'],len(v['floors']))for v in q['cases']])
if __name__=='__main__':compare()
