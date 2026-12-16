"""Replay a partial 37 trigger and require complete coverage on 38 and the higher tiers."""
from check import *
def verify():
    here=Path(__file__).resolve().parent
    levels=json.loads((here/'levels.json').read_text())
    assert levels[-1]['level']==74
    path=here/'partial90.xz'
    holes=[]
    level,tasks,sums=unpack(path,74,holes)
    assert level==90 and sums[0][0]==(37,74,90) and sums[1][0]==(38,74,90)
    print('sha256',hashlib.sha256(path.read_bytes()).hexdigest(),'level',level,'leaves',len(tasks),'open',len(holes),flush=True)
    if '--lists' not in sys.argv:
        with Pool(int(os.environ.get("JOBS",5)))as pool:rows=pool.map(prove,tasks,chunksize=1)
        assert len(rows)==len(tasks)
        for key,a,b in sums:
            r=rows[a:b];assert r
            print('case',*key,len(r),'%.12g'%min(t[0]for t in r),sum(t[1]for t in r),round(sum(t[2]for t in r),5),flush=True)
        print('PASS intervals',len(rows),'minimum',min(t[0]for t in rows),'CPU',sum(t[2]for t in rows),'fallback',sum(t[3]for t in rows),flush=True)
    from candidate_check import edges,perm
    pairs=[sorted([perm.index(i),perm.index(j)])for i,j in edges]
    assert pairs[rep[37]]==[2,6] and pairs[rep[38]]==[0,2]
    rawbox=floors(37,74,90,74,90)
    def orbit_group(k):return sorted(group[k])
    assert holes
    z=np.asarray(holes)
    assert np.all(z[:,:,0]>=rawbox[None,:,0])and np.all(z[:,:,1]<=rawbox[None,:,1])
    lower=z[:,:,0].min(axis=0).tolist()
    upper=z[:,:,1].max(axis=0).tolist()
    # The remaining boxes are stated in the original candidate labels.
    output=dict(denominator=1024,edge_order=pairs,representative=rep[37],
             orbit37=orbit_group(37),orbit38=orbit_group(38),lower=lower,upper=upper,boxes=holes)
    raw=(json.dumps(output,separators=(',',':'),sort_keys=True)+'\n').encode()
    file=here/'frontier.json'
    if '--write' in sys.argv:
        assert '--lists' not in sys.argv
        file.write_bytes(raw)
    assert file.read_bytes()==raw
    print('stronger floors',[(j,pairs[j],lower[j])for j in range(63)if lower[j]>rawbox[j,0]])
    print('PASS partial level 90. Unresolved regions on 37',len(holes))
if __name__=='__main__':verify()
