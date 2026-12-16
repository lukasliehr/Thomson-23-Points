"""Refine exactly the unfinished boxes of the certified four-hull reduction."""
from pathlib import Path
import csv, hashlib, json, lzma, multiprocessing as mp, os, sys
from fractions import Fraction
import numpy as np
if not __debug__ or sys.byteorder!='little':raise RuntimeError('Assertions and little endian required')
here=Path(__file__).resolve().parent
base=Path(os.environ.get("N23_BASE",here.parent)).resolve()
os.environ["N23_BASE"]=str(base)
sys.path.insert(0,str(base/"rapid"))
from unfinished import parse,all_images
from check import init,one,graphs,unpack,boxes as dyadic
nfixed=576
indices=[530,2458,3822]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def first(i):
 assert i in indices
 p=base/'rapid/partial'/f'{i}.xz'
 logs=[t.split() for t in (base/'rapid/partial.log').read_text().splitlines() if t.startswith('proved ')]
 row,=[t for t in logs if int(t[1])==i]
 assert row[2]==sha(p) and float(row[4])>0
 k,z,tasks=parse(p);assert k==i and len(tasks)==int(row[3])
 return sha(p),z
def boxes(z):
 for item in z:
    if isinstance(item,np.ndarray):
        assert item.shape==(63,2) and item.dtype==np.dtype('<i4')
        yield item
        continue
    x,y=item
    assert not x&y and x|y<1<<63
    b=np.tile(np.array([319,828],dtype='<i4'),(63,1))
    for j in range(63):
        if x>>j&1:b[j,1]=nfixed
        if y>>j&1:b[j,0]=nfixed
    yield b
def descend(forest,z):
 closed=[];tail=[];finished=[]
 def rec(t,x,y):
    if t is False:tail.append((x,y));return
    if t is None:closed.append((x,y));finished.append((x,y));return
    if type(t)==list and len(t)==4:
        # A nonbinary split must start a fully certified subtree. The original
        # dyadic decoder checks both closed children and rejects every false.
        g,=boxes([(x,y)])
        closed.extend(dyadic(t,g))
        finished.append((x,y))
        return
    assert type(t)==list and len(t)==3
    e,L,R=t
    assert type(e)==int and 0<=e<63 and not ((x|y)>>e&1)
    rec(L,x|1<<e,y)
    rec(R,x,y|1<<e)
 assert type(forest)==list and len(forest)==len(z)
 for root,(x,y) in zip(forest,z):rec(root,x,y)
 def mass(q):return sum(1<<(63-(x|y).bit_count())for x,y in q)
 assert mass(z)==mass(finished)+mass(tail)
 return closed,tail
def read(p,i,expected,z):
 a,b=lzma.decompress(p.read_bytes()).split(b'\n',1)
 num,parent,forest=json.loads(a)
 assert num==i and type(num)==int and parent==expected
 closed,tail=descend(forest,z)
 data=unpack(b,len(closed))
 return tail,[(i,k,graphs[i],g,w)for k,(g,w)in enumerate(zip(boxes(closed),data))]
def run(verify,write,after=0):
 rows=list(csv.DictReader((base/'families/open/graphs.csv').open()))
 assert {int(r['queue_index']):r['graph6'].encode() for r in rows}=={i:graphs[i]for i in indices+[1755]}
 assert sorted(set(p.stem for p in (here/'streams').glob('*/*.xz'))-set(map(str,indices)))==[]
 level=sorted(p for p in (here/'streams').iterdir()if p.is_dir())
 assert level and [d.name for d in level]==[f'{k:02d}'for k in range(1,len(level)+1)]
 assert 0<=after<len(level)
 if after:
    assert verify
    before=json.load(lzma.open(here/'coverage.json.xz'))['streams']
    assert max(int(t['stage'])for t in before)==after
    print('Reusing the previously verified stages through',after,flush=True)
 states={i:first(i) for i in indices}
 total=0;summary=[];decision={}
 if verify:
    os.chdir(base/'rapid')
    pool=mp.Pool(int(os.environ.get("JOBS",6)),initializer=init)
 for d in level:
    assert list(d.glob('*.xz'))
    for i in indices:
        p=d/f'{i}.xz'
        if not p.exists():continue
        parent,z=states[i]
        assert z
        tail,items=read(p,i,parent,z);assert items
        if verify and int(d.name)>after:
            scores=list(pool.imap_unordered(one,items,chunksize=1))
            assert len(scores)==len(items)
            print('proved',d.name,i,sha(p),len(items),min(t[2]for t in scores),sum(t[3]+t[4] for t in scores),round(sum(t[5]for t in scores),5),sum(t[6]for t in scores),flush=True)
        total+=len(items)
        states[i]=(sha(p),tail)
        summary.append(dict(stage=d.name,queue_index=i,sha256=sha(p),parent=parent,incoming=len(z),proved=len(items),outgoing=len(tail)))
    if after and int(d.name)==after:assert before==summary
 if verify:pool.close();pool.join()
 for i,(_,z) in states.items():
    record=all_images(i,z)
    record['queue_index']=i
    decision[str(i)]=record
    print(i,'open',len(z),'intersection',len(record['open']),'mass',Fraction(record['assignments'],1<<63),flush=True)
 remaining=sorted([1755]+[int(i)for i,u in decision.items()if u['open']])
 data={'streams':summary,'remaining':remaining,'assignments':decision}
 f=here/'coverage.json.xz';contents=(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode()
 if write:
    assert verify
    f.write_bytes(lzma.compress(contents,preset=5))
 assert lzma.decompress(f.read_bytes())==contents
 print('PASS',('cumulative with reused prefix' if after else 'intervals and coverage' if verify else 'coverage only'),total,'additional leaves, remaining queue keys',remaining,flush=True)
if __name__=="__main__":
 run('--lists' not in sys.argv,'--write' in sys.argv,int(sys.argv[sys.argv.index('--after')+1]) if '--after' in sys.argv else 0)
