"""Sufficient candidate-hull cuts by a covering argument and signed comparisons."""
from candidate_check import *
def threshold(p):
    rows=[d for d in slabs if d['orbit']==p and d['direction']=='<=']
    assert len(rows)==1
    d=rows[0];b=Fraction(d['boundary_e9'],10**9)
    return b,idx(d['pair'])
def lowerdom():
    X=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    top={};ids={}
    for k in range(37,48):
        actual=Fraction(meta['pair_orbits'][k]['t'])
        b,e=threshold(k)
        assert b>=actual-Fraction(33,1000)
        X[list(group[k]),0]=(actual-Fraction(33,1000))*1024//1
        top[k]=-((-b*1024)//1);ids[k]=e
    assert (X[:,0]>=542).all()
    return X,top,ids
def schedule(data):
    start,bands=data['start'],data['bands']
    assert type(start)==int and start==39
    assert len(bands)>=2 and bands[0]==0 and all(type(j)==int for j in bands)
    assert all(a<b for a,b in zip(bands,bands[1:]))
    X,top,ids=lowerdom()
    todo=[]
    for k in range(start,48):
        # Orbit 39 or 40 is eligible only when its ordinary deficit is nonnegative.
        # The priority adjustment only applies to eligible edges.
        levels={39:[19,29,44,67,100,150,420],40:[9,20,42,60,100,150,420]}.get(k,bands)
        bonus={39:19,40:9}.get(k,0)
        assert levels[-1]>=top[k]+bonus-319
        trees=data['lower'][str(k)]
        assert len(trees)==len(levels)-1
        for a,b,tree in zip(levels,levels[1:],trees):
            # The winning eligible edge in orbit k has score in [a,b].
            # Move it to the representative. Floors depend only on the edge orbit.
            Y=X.copy()
            for h in range(start,48):Y[list(group[h]),0]=max(319,top[h]-b)
            # An ineligible edge has product above T[orbit] / 1024.
            Y[list(group[39]),0]=max(319,min(top[39]-1,top[39]+19-b))
            Y[list(group[40]),0]=max(319,min(top[40]-1,top[40]+9-b))
            Y[ids[k],1]=top[k]+bonus-a
            assert np.all(Y[:,0]<Y[:,1])
            todo.append((k,a,b,list(leaves(tree,Y))))
    assert len(data['widths'])==len(data['upper'])==6
    for k,w in enumerate(data['widths'],37):
        assert type(w)==int and 33<w<=150
        actual=Fraction(meta['pair_orbits'][k]['t'])
        m=(actual+Fraction(w,1000))*1024//1
        Y=X.copy();Y[ids[k],0]=m
        assert np.all(Y[:,0]<Y[:,1])
        todo.append((k,'high',m,list(leaves(data['upper'][k-37],Y))))
    return todo
def replay(path,outpath):
    source=Path(path).read_bytes()
    data=json.loads(lzma.decompress(source))
    steps=schedule(data)
    print('sha256',hashlib.sha256(source).hexdigest())
    print('orbit start end leaves excess boxes CPU',flush=True)
    total=0;elapsed=0.;smallest=1000.
    with Pool(int(os.environ.get("JOBS",3))) as pool:
        done=pool.map(prove,[entry for *_,batch in steps for entry in batch],chunksize=1)
        for j,k,h,batch in steps:
            a=done[total:total+len(batch)]
            assert len(a)==len(batch)>0
            elapsed+=sum(x[2] for x in a);total+=len(a);smallest=min(smallest,min(x[0] for x in a))
            print(j,k,h,len(a),'%.14g'%min(x[0] for x in a),sum(x[1] for x in a),round(sum(x[2] for x in a),5),flush=True)
    print('PASS signed leaves',total,'minimum',smallest,'CPU',round(elapsed,5),flush=True)
    # The upper widths here must be the same ones verified by the chamber replay.
    proof=json.load(lzma.open(Path(path).with_name("upper.xz")))
    assert data['widths']==proof['widths'] and proof['enabled']==list(range(37,48))
    remaining=[d for d in slabs if d['direction']=='<=' and d['orbit']<data['start']]
    assert len(remaining)==data['start']-37
    Path(outpath).write_text(json.dumps(remaining,indent=1)+'\n')
    print('Remaining sufficient comparisons',len(remaining))
    for d in remaining:print(d['orbit'],*d['pair'],d['direction'],d['boundary_e9'],'/ 1000000000')
if __name__=='__main__':replay(sys.argv[1],sys.argv[2])
