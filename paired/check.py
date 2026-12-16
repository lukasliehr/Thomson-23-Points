"""Verify joint dyadic floors on the two weakest candidate orbits."""
from pathlib import Path
import numpy as np,sys,json,lzma,os,hashlib
from multiprocessing import Pool
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'crown'))
from validate import prove,T,rep,group,original
def floors(k,a,b,prev,level):
    # The first trigger at a new level uses both new floors. For the second
    # trigger, orbit 37 can be restricted to the preceding floor.
    X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    X[list(group[37]),0]=max(319,633-(prev if k==38 else level))
    X[list(group[38]),0]=max(319,635-level)
    bonus={39:19,40:9}
    for h in range(39,48):
        assert T[h]+bonus.get(h,0)-319<=420
        X[list(group[h]),0]=max(319,min(T[h]-1,T[h]+bonus.get(h,0)-b))
    X[rep[k],1]=(633-prev if k==37 else 635-prev if k==38 else T[k]+bonus.get(k,0)-a)
    assert np.all(X[:,0]<X[:,1])
    return X
def unpack(p,expected,unresolved=None):
    a,d=lzma.decompress(p.read_bytes()).split(b'\n',1);header=json.loads(a)
    n,m=header['n'],header['m'];j=4*4952*n
    assert type(n)==type(m)==int and n>0 and 0<=m<=n and len(d)==j+4*945*m
    def ints(raw,count,width):
        return np.frombuffer(raw,'u1').reshape(4,-1).T.copy().view('<i4').reshape(count,width)
    W=ints(d[:j],n,4952);Q=ints(d[j:],m,945)
    prev,level=header['prev'],header['level']
    assert type(prev)==type(level)==int and prev==expected and prev<level<=316
    assert p.stem==('level' if unresolved is None else 'partial')+str(level)
    breaks=[level]+[t for t in (60,76,100,150,420)if t>level]
    order=[(37,prev,level)]
    if prev!=38:order.append((38,prev,level))
    for k in range(39,48):order.extend((k,a,b)for a,b in zip(breaks,breaks[1:]))
    assert len(order)==len(header['cases'])
    tasks=[];sums=[];q=0
    def visit(t,X):
        nonlocal q
        if type(t)==int:
            if t==-1 and unresolved is not None:
                assert k==37
                unresolved.append(X.tolist());return
            assert t in (0,1)
            tasks.append((W[len(tasks)],X,Q[q] if t else None));q+=t;return
        assert type(t)==list and len(t)==4
        e,m0,L,R=t
        assert type(e)==type(m0)==int and 0<=e<63 and X[e,0]<m0<X[e,1]
        x=X.copy();y=X.copy();x[e,1]=m0;y[e,0]=m0
        visit(L,x);visit(R,y)
    for (k,a,b,t),key in zip(header['cases'],order):
        assert all(type(u)==int for u in (k,a,b)) and (k,a,b)==key
        j=len(tasks);visit(t,floors(k,a,b,prev,level));sums.append((key,j,len(tasks)))
    assert n==len(tasks) and m==q
    return level,tasks,sums
def main():
    here=Path(__file__).resolve().parent
    crown=json.loads((base/'crown/open.json').read_text())
    assert T[37]==595 and T[38]==607 and original[0]==crown[0]
    assert crown[0]['boundary_e9']*1024<595*10**9
    assert crown[1]['boundary_e9']*1024<586*10**9
    assert crown[1]['direction']=='<=' and crown[1]['orbit']==38
    assert all(319<=T[p]<=828 for p in range(37,48))
    prev=38
    levels=[];total=0
    files=sorted(here.glob('level*.xz'),key=lambda f:int(f.stem[5:]))
    assert files and files[0].stem=='level49'
    for f in files:
        level,tasks,sums=unpack(f,prev)
        levels.append(dict(level=level,minimum37=633-level,minimum38=635-level,
                           denominator=1024,leaves=len(tasks),sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        print('level',level,'leaves',len(tasks),'sha256',levels[-1]['sha256'],flush=True)
        if '--lists' not in sys.argv:
            with Pool(int(os.environ.get("JOBS",5)))as pool:
                rows=pool.map(prove,tasks,chunksize=1)
            assert len(rows)==len(tasks)
            for key,a,b in sums:
                r=rows[a:b];assert r
                print('case',*key,len(r),'%.12g'%min(t[0]for t in r),sum(t[1]for t in r),round(sum(t[2]for t in r),5),flush=True)
            print('PASS intervals',len(rows),'minimum',min(t[0]for t in rows),'CPU',sum(t[2]for t in rows),'fallback',sum(t[3]for t in rows),flush=True)
        prev=level;total+=len(tasks)
    output=here/'levels.json';raw=json.dumps(levels,indent=1)+'\n'
    if '--write' in sys.argv:
        assert '--lists' not in sys.argv
        output.write_text(raw)
    assert output.read_text()==raw
    print('PASS coverage',total,'leaves, resulting sufficient floors',633-prev,635-prev,'/1024')
if __name__=='__main__':main()
