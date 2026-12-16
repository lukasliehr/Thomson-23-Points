"""One downward pass. Read the original proof data and keep only the score bands still reachable."""
import sys,os,hashlib,lzma,json
from pathlib import Path
from multiprocessing import Pool
import numpy as np
if __debug__ is False or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
for f in ['paired','beyond','toward','crown']:sys.path.insert(0,str(base/f))
import check,validate,high,first,trigger
from validate import T,rep,group,original,prove
D=base/'beyond/blocks'
def collect(use125):
    """All source readers check exact graph labeling, data arities and both children of every split."""
    work=[];records=[];unused=0;total=0
    def add(where,items):
        assert len(items)>0
        records.append([where,len(work),len(work)+len(items)])
        work.extend(items)
    def accept(here,k,a,b,L,stop,X):
        nonlocal unused,total
        total+=len(X)
        assert k>=39 and L<=a<b<=420
        if a<stop:add([here,k,a,b],X)
        else:unused+=len(X)
    # Descend the rectangle. At entry M is strictly less than 'stop', except at the initial 420.
    stop=420
    for level,prev in [(125,105),(105,90)]:
        Q,cases=high.read(D/f'high{level}.xz')
        for k,a,b,i,j in cases:accept(level,k,a,b,level,stop,Q[i:j])
        if level==105 or use125:
            Z=first.trigger(D/f'trigger37-{prev}-{level}.xz',prev,level)
            add([level,37,prev,level],Z);total+=len(Z)
        Q,parts=trigger.loadtrees(base/'toward'/('trigger125.xz' if level==125 else 'triggers.xz'))
        assert parts==[(prev,level,633-prev,0,len(Q))]
        add([level,38,prev,level],Q);total+=len(Q)
        stop=level
    for level,prev in [(90,74),(74,60),(60,49),(49,38)]:
        result,Q,sums=check.unpack(base/'paired'/f'level{level}.xz',prev)
        assert result==level
        for (k,a,b),i,j in sums:
            if k>=39:accept(level,k,a,b,level,stop,Q[i:j])
            else:add([level,k,a,b],Q[i:j]);total+=j-i
        stop=level
    Q,sums,_=validate.unpack(base/'crown/crown.xz')
    # The 49->38 second trigger needs u >= 594.  The 38->28 step also retains that floor.
    assert T[37]==595 and T[38]==607 and original[0]['boundary_e9']*1024//10**9==594
    assert (586,38,38,49)in sums and (597,38,28,38)in sums
    for (v,k,a,b),(i,j) in sums.items():
        L=635-v
        if k==38 and L in (38,49):add([L,k,a,b],Q[i:j]);total+=j-i
        elif k>=39 and L==38:accept(38,k,a,b,38,49,Q[i:j])
        else:unused+=j-i;total+=j-i
    # For every descent step and every possible maximizing orbit check the exact interval cover.
    stop=420
    for L,P in [(125,105),(105,90),(90,74),(74,60),(60,49),(49,38),(38,28)]:
        take=[key[1:]for key,_,_ in records if key[0]==L]
        for k in range(39,48):
            cur=L
            for _,a,b in sorted(x for x in take if x[0]==k):
                assert a==cur and a<stop
                cur=b
            assert cur>=stop
        required=[[38,P,L]]
        if L not in (125,38) or L==125 and use125:required.insert(0,[37,P,L])
        assert sorted(x for x in take if x[0]<39)==required
        stop=L
    assert total==len(work)+unused
    print('sufficient floors',508 if use125 else 528,510,'source leaves',total,'omitted',unused,'selected',len(work),flush=True)
    return work,records
def main():
    q,stages=collect('--125'in sys.argv)
    if '--lists'in sys.argv:return
    with Pool(int(os.environ.get('JOBS',6))) as pool:
        out=pool.map(prove,q,chunksize=1)
    assert len(out)==len(q)
    for L in [125,105,90,74,60,49,38]:
        z=[r for key,i,j in stages if key[0]==L for r in out[i:j]]
        print('level',L,'leaves',len(z),'minimum',min(v[0]for v in z),'CPU',round(sum(v[2]for v in z),3),flush=True)
    print('PASS descent',len(out),'minimum',min(v[0]for v in out),'CPU',round(sum(v[2]for v in out),4),'fallback',sum(v[3]for v in out),flush=True)
if __name__=='__main__':main()
