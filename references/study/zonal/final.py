"""Reconcile the final N18 ledger and translate explicit relabelings to project point labels."""
from census_test import *
import csv, hashlib, itertools

def readcsv(path):
    with open(path,newline='') as f:
        rows=list(csv.DictReader(f))
    assert len({r['graph6'] for r in rows})==len(rows)
    assert len({r['id'] for r in rows})==len(rows)
    for r in rows:assert hashlib.sha256(r['graph6'].encode()).hexdigest()[:16]==r['id']
    return {r['id']:r for r in rows}

def exact(path):
    raw=Path(path).read_bytes()
    x=[list(map(Q,l.split())) for l in raw.decode().splitlines()]
    assert len(x)==18 and all(len(row)==3 for row in x)
    dot=lambda a,b:sum(c*d for c,d in zip(a,b))
    a=np.zeros((18,18),'u1')
    soft=set()
    for i,j in itertools.combinations(range(18),2):
        v=dot(x[i],x[j])
        w=dot(x[i],x[i])*dot(x[j],x[j])
        assert w>0
        if v>0 and 10000*v*v>=1369*w:a[i,j]=a[j,i]=1
        if v>0 and 455**2*w<10**6*v*v<456**2*w:soft.add((i,j))
    assert len(soft)==8 and a.sum()==96
    y=np.array(x,float)
    y/=np.linalg.norm(y,axis=1)[:,None]
    return a,soft,y@y.T,hashlib.sha256(raw).hexdigest()

def point_map():
    root=os.environ.get('PROJECT_POINTS','../N18/points.txt')
    a,sa,g,ha=exact(root)
    b,sb,h,hb=exact('min18/0.txt')
    base=max(itertools.combinations(range(18),3),key=lambda q:np.linalg.det(g[np.ix_(q,q)]))
    choices=[]
    for trial in itertools.permutations(range(18),3):
        if abs(g[np.ix_(base,base)]-h[np.ix_(trial,trial)]).max()>1e-6:continue
        p=np.argmin(abs(g[:,None,base]-h[None,:,trial]).max(axis=2),axis=1)
        if len(set(p))<18 or abs(g-h[np.ix_(p,p)]).max()>1e-6:continue
        choices.append(tuple(map(int,p)))
    p=np.asarray(min(choices))
    rev=np.argsort(p)
    assert np.array_equal(a,b[np.ix_(p,p)])
    assert {tuple(sorted((p[i],p[j]))) for i,j in sa}==sb
    weak=sorted(sb)
    opp=[tuple(map(int,np.flatnonzero(b[i]&b[j]))) for i,j in weak]
    assert all(len(e)==2 for e in opp)
    def back(e):return sorted(int(rev[i]) for i in e)
    info=dict(project_sha256=ha,pilot_sha256=hb,project_to_pilot=p.tolist(),pilot_to_project=rev.tolist(),
          max_normalized_gram_difference=float(abs(g-h[np.ix_(p,p)]).max()),weak_edges_pilot=weak,
          weak_edges_project=list(map(back,weak)),opposites_project=list(map(back,opp)))
    Path('labels.json').write_text(json.dumps(info,indent=2)+'\n')
    print('project_to_pilot',*p)
    print('max_gram_difference',info['max_normalized_gram_difference'])
    return a,p,info['weak_edges_project'],info['opposites_project']

def graph6(a):
    x=a[np.tril_indices(18,-1)]
    x=np.pad(x,(0,3)).reshape(-1,6)
    return bytes([81])+bytes(map(int,63+x@np.array([32,16,8,4,2,1])))

def reconcile():
    opening=readcsv('hist-last.csv')
    keys=set()
    for d in range(6):
        for k in Path(f'hist/18-37-d{d}.last').read_bytes().splitlines():
            assert k not in keys
            keys.add(k)
    assert set(r['graph6'].encode() for r in opening.values())==keys
    base=readcsv('n18-open.csv')
    reused={line.split()[0] for line in Path('reuse.log').read_text().splitlines() if ' pass ' in line}
    assert set(opening)==set(base)|reused and set(base).isdisjoint(reused)
    final=readcsv('n18-refined.csv')
    replay=Path('refine-replay.log').read_text().splitlines()
    results={r.split()[0]:int(r.split()[1]) for r in replay if not r.startswith('solved')}
    assert set(results)=={k for k,r in base.items() if not int(r['candidate'])}
    assert len(results)==len(replay)-1
    assert set(final)==set(base)-{k for k,ok in results.items() if ok}
    assert all(row==opening[k] for k,row in final.items())
    print('input',len(opening),'reused',len(reused),'new',sum(results.values()),'final',len(final))
    return final

def report(rows):
    a,p,weak,opp=point_map()
    with open('n18-refined.edits.csv',newline='') as f:
        matches=list(csv.DictReader(f))
    assert len({r['id'] for r in matches})==len(matches)
    names=list(next(iter(rows.values())))+['status','project_to_graph','pilot_to_graph','removed_project_edges','added_project_edges']
    perms=lambda v:' '.join(map(str,v))
    for r in matches:
        item=rows[r['id']]
        status=r['status']
        assert len(status)==8 and set(status)<=set('KDX')
        edited=a.copy()
        minus=[];plus=[]
        for tag,(i,j),(u,v) in zip(status,weak,opp):
            if tag!='K':edited[i,j]=edited[j,i]=0;minus.append(f'{i}-{j}')
            if tag=='X':edited[u,v]=edited[v,u]=1;plus.append(f'{u}-{v}')
        q=np.array(list(map(int,r['permutation'].split())))
        assert sorted(q)==list(range(18))
        s=q[p]
        relabeled=np.empty_like(a)
        relabeled[np.ix_(s,s)]=edited
        assert graph6(relabeled)==item['graph6'].encode()
        assert np.array_equal(relabeled,adj(item['graph6'].encode()))
        item.update(status=status,project_to_graph=perms(s),pilot_to_graph=perms(q),
                    removed_project_edges=perms(minus),added_project_edges=perms(plus))
    assert sum(int(r['candidate']) for r in rows.values())==1
    assert all((r.get('status')=='K'*8)==bool(int(r['candidate'])) for r in rows.values())
    with open('n18-queue.csv','w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=names)
        writer.writeheader();writer.writerows(rows.values())
    print('d open edited deletion_only')
    for d in range(6):
        group=[r for r in rows.values() if int(r['deficit'])==d]
        print(d,len(group),sum('status' in r for r in group),sum('status' in r and 'X' not in r['status'] for r in group))
    print('total',len(rows),'alternatives',len(rows)-1,'edited',len(matches),'including_candidate')
if __name__=='__main__':
    if len(sys.argv)>1:point_map()
    else:report(reconcile())
