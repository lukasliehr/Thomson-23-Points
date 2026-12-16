"""Additional checks using .105/.460, restricted to old unresolved rows."""
from exact import *
import exact
RULES=['peak.json','low.json','high.json']
newtypes=tuple(table_types(.3122,.53,.808,.105,.460))
def main(family,workers=None):
    gs=cases(family)
    assert len(gs)==dict(small=2418,min5=1893)[family]
    old=lzma.decompress(Path(family+'-final.xz').read_bytes())
    chunk=size+1
    assert len(old)==chunk*len(gs)
    todo=[(i,A) for j,(i,A) in enumerate(gs) if old[j*chunk]==255]
    target=Path(family+'-extra.xz')
    exact.types=newtypes
    tab=[Rule(name) for name in RULES]
    if workers:
        import solve,multiprocessing as mp
        solve.types=newtypes
        solve.tab=tab
        start=time.monotonic();rec=[]
        with mp.get_context('fork').Pool(int(workers)) as pool:
            for i,row in enumerate(pool.imap(solve.solve,todo,chunksize=4),1):
                rec.append(row)
                if i%50==0:print(family,i,sum(r[0]!=255 for r in rec),round(time.monotonic()-start,1),flush=True)
        target.write_bytes(lzma.compress(b''.join(rec)))
        print('Proposal wall seconds',round(time.monotonic()-start,2),flush=True)
    raw=lzma.decompress(target.read_bytes())
    assert len(raw)==len(todo)*chunk
    checked=set();hist=collections.Counter();mins=[]
    for j,(i,A) in enumerate(todo):
        row=raw[j*chunk:(j+1)*chunk]
        w=row[0]
        if w==255:continue
        assert w<len(tab)
        rule=tab[w]
        z=rule.margin(rule.slots(A),row[1:],A)
        assert z>0,(family,i,z)
        hist[w]+=1;mins.append(z);checked.add(i)
    print(family,'PASS additional',len(checked),'of',len(todo),'minimum',min(mins,default=None),'rules',sorted(hist.items()))
    todo_indices={i for i,A in todo}
    counts=collections.Counter();passed=collections.Counter();open5=[]
    for i,A in gs:
        key=(int((A.sum(1)==4).sum()),int(max(A.sum(1))))
        counts[key]+=1
        if i not in todo_indices or i in checked:passed[key]+=1
        elif key==(0,6):open5.append(i)
    for k in sorted(counts):print(k,passed[k],counts[k])
    print('Combined',sum(passed.values()),'of',len(gs),'open fullerene indices',open5)
if __name__=='__main__':main(*sys.argv[1:])
