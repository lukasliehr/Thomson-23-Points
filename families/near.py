"""Second labeling of each alternative by at most two diagonal replacements of the reference."""
from flip import *
from quads import image_pairs
moves={
  1755:[],
  2458:[(2,6)], 4060:[(2,6),(0,17)], 2493:[(2,6),(14,21)],
  3822:[(0,2)], 4059:[(0,2),(14,22)], 3821:[(0,2),(14,21)], 530:[(0,2),(5,7)]}
def build():
 target=here/'open'
 d=json.loads(lzma.decompress((target/'common.json.xz').read_bytes()))
 base={(a,b)for a,b in pairs if C['adjacency'][a][b]}
 A=adj(base);fixed={tuple(e)for e in d['inputs']}
 assert len(base)==63 and len(fixed)==43 and fixed<=base
 sites=[]
 for m in d['cases']:
    i=m['queue_index']
    changes=moves[i]
    unused=base-set(changes)
    new=set()
    assert len(changes)<=2 and unused>=fixed
    for a,b in changes:
        x,y=sorted(A[a]&A[b])
        rim={key(j,k) for j in (a,b) for k in (x,y)}
        assert rim<=unused and (x,y) not in base|new
        new.add((x,y))
    E=unused|new;G=graph(queue[i])
    P=match(adj(E),adj(G)) if changes else m['label_to_queue']
    assert P and sorted(P)==list(range(23))
    assert {key(P[x],P[y])for x,y in E}==G
    h,w=oriented(E,tuple(d['seed']))
    assert all(w[x,y]==z for x,y,z in d['disk'])
    caps=product_caps(i,P)
    assert all(caps[pairs.index(e)][1]<=526400000 for e in changes)
    p=m["label_to_queue"]
    transform=[p.index(v) for v in P]
    assert sorted(key(transform[a],transform[b]) for a,b in E)==[(a,b)for a,b,*_ in m["hinges"]]
    result=dict(queue_index=i,mask=m['mask'],omitted=changes,added=sorted(new),label_to_queue=P,
         to_main=transform,hinges=h,closure_edges=sorted(E-fixed),pair_bounds_e9=caps)
    if changes:
        assert changes[0] in ((2,6),(0,2))
        result['minimum_cap']=m['minimum_cap']
        result['minimal_images']=image_pairs(result,changes[0])
    sites.append(result)
    print(i,old[i]['min5_index'],changes,sorted(new),'edges retained',len(unused))
 assert len(sites)==len({r['queue_index'] for r in sites})
 out=target/'near.json.xz'
 raw=(json.dumps(sites,sort_keys=True,separators=(',',':'))+'\n').encode()
 if '--write' in sys.argv:out.write_bytes(lzma.compress(raw,preset=5))
 assert lzma.decompress(out.read_bytes())==raw
 print('PASS at most two changes in an alternative labeling of every graph, with the same 43 input pairs')
if __name__=="__main__":build()
