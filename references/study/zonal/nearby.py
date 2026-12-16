"""Find combinatorial relabelings from the N18 candidate's eight weakest contacts.
No claim of geometric feasibility or of completeness for other kinds of graph edits.
"""
from tri_transfer import *
import itertools
from collections import Counter
def table(path):
    source=np.loadtxt('min18/0.txt')
    g=source@source.T
    z=(g>.37).astype('u1')-np.eye(18,dtype='u1')
    soft=list(zip(*np.where(np.triu(abs(g-.45582)<.00001,1))))
    assert len(soft)==8 and z.sum()==96
    def opposite(i,j):
        a,b=np.where(z[i]&z[j])[0]
        assert not z[a,b]
        return a,b
    alt=[opposite(*e) for e in soft]
    print('candidate weak edges and opposite pairs in status-string order (zero-based)')
    for p,q in zip(soft,alt):print(*p,*q)
    with path.open(newline='') as f:raw=list(csv.DictReader(f))
    need={}
    count=Counter()
    for r in raw:
        a=adj(r['graph6'].encode())
        assert digest(r['graph6'].encode())==r['id']
        need.setdefault(str(signature(a)),[]).append((r['id'],a,int(r['deficit'])))
        count[int(r['deficit'])]+=1
    matches=[]
    for status in sorted(itertools.product('KDX',repeat=8),key=lambda p:(p.count('X'),p)):
        a=z.copy()
        for c,(i,j),(u,v) in zip(status,soft,alt):
            if c!='K':a[i,j]=a[j,i]=0
            if c=='X':a[u,v]=a[v,u]=1
        deg=a.sum(axis=0)
        if deg.min()<4 or deg.max()>6:continue
        sig=str(signature(a))
        if not need.get(sig):continue
        for ident,b,d in list(need[sig]):
            p=iso(a,b)
            if p is None:continue
            assert np.array_equal(a,b[np.ix_(p,p)])
            matches.append((ident,d,''.join(status),' '.join(map(str,p))))
            need[sig]=[row for row in need[sig] if row[0]!=ident]
    with path.with_suffix('.edits.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['id','deficit','status','permutation'])
        writer.writerows(sorted(matches,key=lambda r:(r[1],r[0])))
    print('deficit total matched no_replacements')
    for d in range(6):
        group=[q[2] for q in matches if q[1]==d]
        print(d,count[d],len(group),sum('X' not in s for s in group))
    print('all',len(raw),len(matches),sum('X' not in q[2] for q in matches))
if __name__=='__main__':table(Path(sys.argv[1]))
