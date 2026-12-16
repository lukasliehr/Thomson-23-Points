"""One-process replay driver while tree search is finishing.

Each partial leaf is first checked by the original scalar verifier. The final pass
compares the entire raw record and the entire domain, byte-for-byte, in memory.
No prior-run decisions are loaded. The public check.sh driver just reads the
finished archive and calls the exact same scalar procedure for every row.
"""
from inner import *
from pathlib import Path
src=Path(sys.argv[1]).resolve()
work=src/'reach39'
def probe(row):
    try:return prove(row)
    except AssertionError:return None
def units(row):return row[0].tobytes()+row[1].tobytes()
def digest(row):return hashlib.sha256(units(row)).hexdigest()
def origins():
    old=json.load(lzma.open(src/'fit/inner40.xz'));old['start']=39
    slots={}
    for k in range(39,48):
        levels={39:[19,29,44,67,100,150,420],40:[9,20,42,60,100,150,420]}.get(k,old['bands'])
        n=[]
        for j,(a,b) in enumerate(zip(levels,levels[1:])):
            if (k==40 and j==0) or (k>40 and j<2):n.append(old['lower'][str(k)][j])
            else:n.append([0]*4952)
        old['lower'][str(k)]=n
    for k,a,b,rows in schedule(old):
        if len(rows)==1 and not rows[0][0].any():
            slots[f'shift{k}_{a}_{b}']=rows[0][1]
        else:
            for row in rows:yield ('inherited',row)
    trail={}
    seen=set()
    while not (src/'release39/contact4/inner.xz').exists():
        for tag,X in slots.items():
            parent=work/tag
            for file in sorted(parent.glob('n*.xz')):
                if file in seen:continue
                try:data=json.load(lzma.open(file))
                except (lzma.LZMAError,EOFError,json.JSONDecodeError):continue
                seen.add(file)
                if len(data)!=4952:continue
                seq=file.stem[1:];Y=X.copy()
                for j,u in enumerate(seq):
                    if tag=='shift39_19_29' and j<2:e,m=[(1,629),(61,629)][j]
                    else:
                        p=parent/('n'+seq[:j]+'.json')
                        if p not in trail:
                            _,e,m=json.loads(p.read_bytes());trail[p]=(e,m)
                        e,m=trail[p]
                    Y[e,int(u)]=m
                yield str(file), (np.array(data,dtype='<i4'),Y)
        yield None,None
def process(out,answer):
    jobs=int(os.getenv("JOBS",5))
    archive=src/'release39/contact4/inner.xz'
    passed={};failed=set();pending={};pcpu=0.
    with Pool(jobs) as pool:
        while True:
            if len(pending)<jobs*4:
                label,row=next(out,(None,None))
                if row is not None:
                    key=units(row)
                    if key not in passed and key not in pending and key not in failed:pending[key]=(label,pool.apply_async(probe,(row,)))
                elif archive.exists():break
                else:time.sleep(.4)
            else:time.sleep(.03)
            for key in tuple(pending):
                label,fut=pending[key]
                if not fut.ready():continue
                r=fut.get();del pending[key]
                if r:
                    passed[key]=r;pcpu+=r[2]
                    if len(passed)%100==0:print('checked',len(passed),'CPU',round(pcpu,2),flush=True)
                else:
                    failed.add(key);print('rejected',label,hashlib.sha256(key).hexdigest(),flush=True)
        for key,(label,fut) in pending.items():
            r=fut.get()
            if r:passed[key]=r
            else:print('rejected',label,hashlib.sha256(key).hexdigest(),flush=True)
        source=archive.read_bytes()
        data=json.loads(lzma.decompress(source));steps=schedule(data)
        complete=[z for *_,batch in steps for z in batch]
        missing=[z for z in complete if units(z) not in passed]
        print('final rows',len(complete),'verified earlier in this run',len(complete)-len(missing),'to check now',len(missing),flush=True)
        direct=pool.map(probe,missing,chunksize=1)
        for z,r in zip(missing,direct):
            if r:passed[units(z)]=r
            else:print('missing or failed',digest(z),flush=True)
    total=0;elapsed=0.;smallest=1000.
    print('sha256',hashlib.sha256(source).hexdigest())
    print('orbit start end leaves excess boxes CPU',flush=True)
    for k,a,b,batch in steps:
        rows=[passed[units(z)] for z in batch]
        assert len(rows)==len(batch)>0
        elapsed+=sum(x[2] for x in rows);total+=len(rows);smallest=min(smallest,min(x[0] for x in rows))
        print(k,a,b,len(rows),'%.14g'%min(x[0] for x in rows),sum(x[1] for x in rows),round(sum(x[2] for x in rows),5),flush=True)
    print('PASS signed leaves',total,'minimum',smallest,'CPU',round(elapsed,5),flush=True)
    proof=json.load(lzma.open(archive.with_name('upper.xz')))
    assert data['widths']==proof['widths'] and proof['enabled']==list(range(37,48))
    remaining=[d for d in slabs if d['direction']=='<=' and d['orbit']<data['start']]
    assert len(remaining)==data['start']-37
    Path(answer).write_text(json.dumps(remaining,indent=1)+'\n')
    print('Remaining sufficient comparisons',len(remaining))
    for d in remaining:print(d['orbit'],*d['pair'],d['direction'],d['boundary_e9'],'/ 1000000000')
if __name__=='__main__':process(origins(),sys.argv[2])
