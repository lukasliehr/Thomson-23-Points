"""Audit per-stage case flow and plantri counts. Regenerate the streams for a proof."""
from pathlib import Path
from collections import Counter
import os,json,lzma,sys,hashlib,csv
if not __debug__:raise SystemExit('enable assertions')
base=Path(os.environ.get('N23_BASE',Path(__file__).resolve().parents[1]))
ledger=Path(os.environ.get('N23_LEDGER',Path(__file__).resolve().parent/'ledger'))
caps=[14,13,11,6]
bands=[(0,6,64),(7,10,144),(11,14,192)]
orig=Counter()
for n,i,j,k,c in (map(int,r) for r in list(csv.reader((base/'census/degrees.csv').open()))[1:]):
 if n==23:orig[i,j,k]=c
assert sum(orig.values())==748415022
def defect(a):i,j,k=a;return i+j+2*k
def eligible(a):return a[2]<4 and defect(a)<=caps[a[2]]
def degree(g):
 assert len(g)==44 and g[0]=='V' and all(63<=ord(z)<=126 for z in g)
 d=[0]*23
 for j in range(23):
  for i in range(j):
   k=j*(j-1)//2+i
   if ((ord(g[1+k//6])-63)>>(5-k%6))&1:d[i]+=1;d[j]+=1
 assert min(d)>=4 and max(d)<=8 and sum(d)==126
 return tuple(d.count(t) for t in (4,7,8))
def make(path,a,b,n):
 records=[]
 for j in range(n):
    p=path/f'span{a}-{b}'/f'z{j}'
    d={}
    prev=None
    for stage,file in zip(['log','rlog','slog','low.log','hi.log','tail.log','tree.log'],['left','r','s','low','hi','tail','last']):
        q=Path(str(p)+'.'+file).read_bytes()
        assert len(q)%45==0
        vals=q.splitlines()
        assert all(len(g)==44 for g in vals) and len(vals)*45==len(q)
        if prev is not None:
            it=iter(prev)
            assert all(g in it for g in vals)
        if stage=='tree.log' and not prev:d[stage]=''
        else:d[stage]=Path(str(p)+'.'+stage).read_text()
        d[file+'_key']=[len(vals),hashlib.sha256(q).hexdigest()]
        prev=vals
    d['final']=[q.decode('ascii') for q in prev]
    d['generation']=Path(str(p)+'.generate').read_text()
    records.append(d)
 assert [v for j in sorted(range(n),key=lambda j:f'z{j}.last') for v in records[j]['final']]==(path/f'span{a}-{b}'/'queue.g6').read_text().splitlines()
 ledger.mkdir(exist_ok=True)
 with lzma.open(ledger/f'band{a}.xz','wt',preset=3) as f:json.dump(records,f,separators=(',',':'))
def recount(a,b,n,verbose=True):
 with lzma.open(ledger/f'band{a}.xz','rt') as f:rows=json.load(f)
 assert len(rows)==n
 full=set();totals=Counter();fresh=Counter();out=Counter();cpu=[0.]*8
 for j,d in enumerate(rows):
    g=d['generation'].splitlines()
    assert len(g)==2 and g[0].split()[1:]==['-m4c4g','23',f'{j}/{n}']
    num=int(g[1].split()[0]);cpu[0]+=float(g[1].split('cpu=')[1].split()[0])
    counts=[num];flow=Counter()
    for k,(stage,file) in enumerate(zip(['log','rlog','slog','low.log','hi.log','tail.log','tree.log'],['left','r','s','low','hi','tail','last'])):
        if stage=='tree.log' and not d[stage]:
            assert counts[-1]==0 and d[file+'_key'][0]==0
            counts.append(0);continue
        text=d[stage].splitlines()
        summary=text[-1].split()
        assert int(summary[1])==counts[-1]
        left=int(summary[3 if k==0 else 5])
        assert 0<=left<=counts[-1] and d[file+'_key'][0]==left
        if k>0:assert summary[0]=='tested' and int(summary[3])+left==counts[-1]
        else:
            assert summary[0]=='total' and sum(map(int,summary[5:8]))+left==counts[-1]
            for u in text[:-1]:
                pref,pop,band,size,fail=u.split()
                assert pref=='D' and pop=='23' and a<=int(band)<=b
                fresh[int(band)]+=int(size)
                flow[int(band)]+=int(size)
            assert sum(flow.values())==counts[-1]
        if stage=='tree.log':
            assert len(text)==1+counts[-1]
            assert [int(r.split()[0]) for r in text[:-1]]==list(range(1,counts[-1]+1))
            assert sum(int(r.split()[1]) for r in text[:-1])==counts[-1]-left
        cpu[k+1]+=float(summary[-1])
        counts.append(left)
    assert len(d['final'])==len(set(d['final']))==counts[-1]
    assert hashlib.sha256(''.join(v+'\n' for v in d['final']).encode()).hexdigest()==d['last_key'][1]
    assert not full.intersection(d['final']);full.update(d['final'])
    totals.update(dict(enumerate(counts)))
 expected=Counter()
 for z,v in orig.items():
    c=defect(z)
    if a<=c<=b and (a<11 or eligible(z)):expected[c]+=v
 assert fresh==expected,(a,fresh,expected)
 for g in full:
    d=degree(g)
    assert a<=defect(d)<=b and (a<11 or eligible(d))
    out[defect(d)]+=1
 if verbose:
    print('band',a,b,'parts',n,'input by b',sorted(fresh.items()),flush=True)
    print('counts',*[totals[i] for i in range(8)],'tail by b',sorted(out.items()))
    print('cpu',*[round(t,2) for t in cpu],'sum',round(sum(cpu),3))
 return full,sum(cpu)
def allcases(verbose=True):
 q=[recount(*u,verbose) for u in bands]
 s=set.union(*(u[0] for u in q))
 assert len(s)==sum(len(u[0]) for u in q)
 rem=sum(v for z,v in orig.items() if not eligible(z))
 double=sum(v for z,v in orig.items() if not eligible(z) and defect(z)<=10)
 if verbose:print('total distinct scanned',sum(orig.values())-rem+double,'already excluded',double,'tail',len(s),'CPU',round(sum(u[1] for u in q),2))
 return s
if __name__=='__main__':
 if len(sys.argv)>1:
    path=Path(sys.argv[1])
    for u in bands:
        if len(sys.argv)==2 or str(u[0]) in sys.argv[2:]:
            make(path,*u);recount(*u)
 else:allcases()
