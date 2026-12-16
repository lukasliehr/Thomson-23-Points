"""Further elimination of unreachable candidate boxes. All kept domains and witnesses are unchanged."""
import sys,os,importlib.util,json,lzma
from pathlib import Path
from multiprocessing import Pool
from collections import Counter
import numpy as np
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ['N23_BASE'])
sys.path.insert(0,str(base/'descent'))
import descend,first,bridge,inner
from validate import prove,T,group,rep,slabs
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,base/path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
floors=module('floors_check','floors/check.py')
outer=module('outer','outer/verify.py')
def tasks():
    basic,_,lo=floors.unpack(base/'floors/floors.xz')
    assert lo==bridge.established==[400,400,410,438,432,456,494,552,570,622,611]
    out=list(basic)
    for mode in ('prefix','tails','case37'):
        q,_=outer.decode(mode);out.extend(q)
    assert len(out)==720+1686+1203+3209
    # From here u>508 and v>485 are established before any score test.
    lower=outer.narrow()[:,0].copy()
    lower[list(group[37])]=508
    lower[list(group[38])]=485
    bonus={39:19,40:9}
    def limit(H):
        # If M<H with H>19, even ineligible products exceed T+bonus-H.
        assert H>19
        a=lower.copy()
        for k in range(39,48):
            a[list(group[k])]=max(lo[k-37],T[k]+bonus.get(k,0)-H)
        return a
    counts=Counter()
    def keep(tag,rows,low,prior=False):
        for row in rows:
            w,X,q=row
            if (X[:,1]<=low).any():counts[tag,'strict']+=1
            elif prior and all(X[e,0]>=510 for e in group[38]):counts[tag,'prior']+=1
            else:
                counts[tag,'kept']+=1;out.append(row)
    # First prove M<125 on the 508/510 rectangle.
    allrows,records=descend.collect(True)
    H={125:420,105:125,90:105,74:90,60:74,49:60,38:49}
    assert max(T[k]+bonus.get(k,0)-lo[k-37] for k in range(39,48))<420
    for (L,k,a,b),i,j in records:
        if L==125 and k>=39:keep('descent',allrows[i:j],limit(420))
    # M>=150 and v>=510 is now contradictory. The other cases use the bridge.
    br,_=bridge.decode('march')
    keep('bridge',br,lower,True)
    y=first.trigger(base/'beyond/blocks/trigger38-125-150.xz',125,150,38)
    keep('extra38',y,limit(150))
    # Thus v>510, then M<125. Descend using the strict incoming bound on M.
    for l in H:
        for index in (0,37,38):
            for (L,k,a,b),i,j in records:
                if L!=l or (0 if k>=39 else k)!=index or L==125 and k>=39:continue
                keep('descent',allrows[i:j],limit(H[L] if k>=39 else L))
    assert len(allrows)==5298 and len(br)==1121 and len(y)==1233
    ext=len(out)
    # M<38 at the end of descent. This upper bound also applies to the terminal tests.
    data=json.load(lzma.open(base/'terminal/inner.xz'))
    sec=json.load(lzma.open(base/'terminal/upper.xz'))
    assert data['widths']==sec['widths'] and sec['enabled']==list(range(37,48))
    assert [r for r in slabs if r['direction']=='<=' and r['orbit']<data['start']]==json.loads((base/'terminal/remaining.json').read_text())
    for k,a,b,rows in inner.schedule(data):
        keep('terminal',[(w,X,None) for w,X in rows],limit(38))
    assert sum(counts.values())==5298+1121+1233+1400
    for k in ('bridge','extra38','descent','terminal'):
        print(k,'kept',counts[k,'kept'],'strict cut',counts[k,'strict'],'previous result',counts[k,'prior'],flush=True)
    assert ext==14185 and len(out)-ext==1319
    print('exterior',ext,'terminal',len(out)-ext,'total',len(out),'original',14470+1400,'omitted',14470+1400-len(out),flush=True)
    return out
if __name__=='__main__':
    rows=tasks()
    if '--only-terminal' in sys.argv:rows=rows[-1319:]
    if '--lists' not in sys.argv:
        with Pool(int(os.environ.get('JOBS',6))) as pool:
            result=pool.map(prove,rows,chunksize=1)
        assert len(result)==len(rows)
        print('PASS shortened candidate replay',len(rows),'minimum excess',min(z[0]for z in result),'CPU',sum(z[2]for z in result),'scalar fallback',sum(z[3]for z in result))
