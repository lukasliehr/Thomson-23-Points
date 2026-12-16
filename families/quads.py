"""Decode the common frame using the candidate as zero mask. Check both orientations on every patch."""
from chart import *
def verify(obj):
 cases=obj['cases'];zero=next(r for r in cases if r['queue_index']==1755)
 fixed=set(map(tuple,obj['always_edges']));optional=set(map(tuple,obj['optional_edges']))
 count=len(optional)//2
 assert 4<=count<=7 and len(fixed)==63-count and len(optional)==2*count
 def sides(a):return {key(a[i],a[(i+1)%4]) for i in range(4)}
 def orientation(data):
    v={}
    for i,j,k,l in data['hinges']:v[i,j]=k;v[j,i]=l
    return v
 def circle(t):
    x,y,z=t
    return min((x,y,z),(y,z,x),(z,x,y))
 def faces(w):return {circle((x,y,z))for (x,y),z in w.items()}
 z=orientation(zero);principal=sorted(p for p in optional if p in z)
 assert len(principal)==count
 quads=[];all_splits=set()
 for r,t in principal:
    k,l=z[r,t],z[t,r]
    rim=[r,l,t,k]
    assert len(set(rim))==4 and sides(rim)<=fixed
    assert key(k,l) in optional and (k,l) not in z
    all_splits.update({(r,t),key(k,l)})
    quads.append(dict(rim=rim,zero=[r,t],one=list(key(k,l))))
 assert all_splits==optional
 qa=next(h for h,q in enumerate(quads)if q['zero']==[2,6])
 assert quads[qa]['one']==[13,17]
 common={f for f in faces(z) if edges(f)<=fixed}
 assert len(common)==42-2*count and {circle(v)for v in obj['disk']}<=common
 secondary=obj['second']
 assert len(set(secondary))==len(secondary) and 1<=len(secondary)<count and all(type(v)==int and 0<=v<count and v!=qa for v in secondary)
 second_pairs=[principal[j]for j in secondary]
 mask_data={}
 for record in cases:
    w=orientation(record);E={key(a,b) for a,b in w};B=set(common);code=0
    assert fixed<=E<=fixed|optional
    for j,q in enumerate(quads):
        a,b,c,d=q['rim']
        if (a,c) in E or (c,a) in E:
            assert key(b,d) not in E
            B.update([circle((a,b,c)),circle((c,d,a))])
        else:
            assert key(b,d) in E
            code|=1<<j
            B.update([circle((b,c,d)),circle((d,a,b))])
    assert len(B)==42 and B==faces(w)
    i=record['queue_index'];assert bool((code>>qa)&1)==(i!=1755)
    assert (code==0)==(i==1755) and code not in mask_data
    if code:
        assert code in (15,19,27) and code&3==3 and qa==1
        assert principal==[(0,17),(2,6),(5,7),(11,19),(14,21)]
        for j,e in enumerate(principal):
            if code>>j&1:assert record["pair_bounds_e9"][pairs.index(e)][1]<=526400000
        assert any(code>>j&1 for j in secondary)
        assert min(record["pair_bounds_e9"][pairs.index(e)][1] for e in second_pairs)<=526400000
    mask_data[code]=i;record['mask']=code
 assert len(mask_data)==len(cases)
 obj.update(permanent_faces=sorted(common),quadrilaterals=quads,distinguished_bit=qa)
 print('PASS',len(common),'triangles plus',count,'quadrilaterals',[(q['zero'],q['one']) for q in quads])
 print('Every alternative omits 2–6, 0–17, and at least one of 5–7 and 14–21')
 print('candidate mask 0, distinguished bit',qa,'masks',sorted(mask_data))
 print('number of diagonal changes',sorted(Counter(bin(c).count("1")for c in mask_data).items()))
def image_pairs(r,pair):
 # Transport the checked chart automorphisms to the common labels.
 tag=old[r["queue_index"]]
 P=r["label_to_queue"]
 y=tag["chart_to_queue"]
 E={(a,b)for a,b,*_ in r["hinges"]}
 assert sorted(y)==sorted(P)==list(range(23))
 group=set()
 for g in tag["chart"]["automorphisms"]:
    assert sorted(g)==list(range(23))
    k=tuple(P.index(y[g[y.index(j)]])for j in P)
    assert {key(k[a],k[b])for a,b in E}==E
    group.add(k)
 assert tuple(range(23)) in group
 assert all(tuple(x[j]for j in z) in group for x in group for z in group)
 i,j=pair
 orbit=sorted({key(k[i],k[j])for k in group})
 assert tuple(pair) in orbit
 if r["mask"]==0:assert len(orbit)==6
 return [list(e) for e in orbit]
def tasks(obj):
 assert all(t['direction']=='<=' for t in obj['lower_tests'])
 rows=[]
 first=sorted([m['mask'] for m in obj['cases']])
 for j,t in enumerate(obj['lower_tests']):
    assert t['orbit']==37+j
    images={str(r['mask']):image_pairs(r,t['pair'])for r in obj['cases'] if not j or not r['mask']}
    rows.append(dict(orbit=t['orbit'],pair=t['pair'],upper_e9=t['boundary_e9'],
        representative_at_most=images,
        allowed_masks=(first if not j else [0]),
        zero_mask_prior_floors=[[a,b,bound['boundary_e9']] for bound in obj['lower_tests'][:j]
           for a,b in C['pair_orbits'][bound['orbit']]['entries']]))
 return rows
if __name__=='__main__':
 path=here/'open/common.json.xz';obj=json.loads(lzma.decompress(path.read_bytes()))
 verify(obj)
