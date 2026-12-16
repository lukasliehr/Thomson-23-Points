"""Translate and intersect the surviving weak/strong paths of incomplete trees with all their graph images."""
from chart import *
sys.path.insert(0,str(here.parent/'rapid'))
from unfinished import pieces
def main():
 archive=here.parent/'rapid'
 target=here/'open'
 d=json.loads(lzma.decompress((target/'common.json.xz').read_bytes()))
 C={r['queue_index']:r for r in d['cases']}
 records={}
 for line in (archive/'partial.log').read_text().splitlines():
    p=line.split()
    if not p or p[0]!='proved':continue
    i=int(p[1]);assert float(p[4])>0 and i not in records
    records[i]=(p[2],int(p[3]))
 profiles={};total=0
 for file,i,tail,tasks,profile in pieces(sorted((archive/'partial').glob('*.xz'))):
    assert i in C and i not in profiles and i!=1755 and len(profile['open'])>0
    assert (hashlib.sha256(file.read_bytes()).hexdigest(),len(tasks))==records[i]
    p=C[i]['label_to_queue']
    assert [key(p[a],p[b]) for a,b,*_ in C[i]['hinges']] and sorted(key(p[a],p[b]) for a,b,*_ in C[i]['hinges'])==profile['edges']
    order=[p.index(j)for j in range(23)]
    profile['edges']=[key(order[a],order[b])for a,b in profile['edges']]
    assert sorted(profile['edges'])==[(a,b)for a,b,*_ in C[i]['hinges']]
    profile['mask']=C[i]['mask'];profile['queue_index']=i
    profiles[i]=profile;total+=len(tasks)
    print('mask',profile['mask'],'queue',i,'closed',len(tasks),'open after relabeling',len(profile['open']),'fraction',str(Q(profile['assignments'],profile['total'])))
 assert set(profiles)==set(records)
 data=dict(split_numerator=576,denominator=1024,partial=list(profiles.values()))
 out=target/'subregions.json.xz'
 raw=(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode()
 if '--write' in sys.argv:out.write_bytes(lzma.compress(raw,preset=5))
 assert lzma.decompress(out.read_bytes())==raw
 print('PASS additional subregions',total,'closed leaves on',len(profiles),'unfinished graphs')
if __name__=='__main__':main()
