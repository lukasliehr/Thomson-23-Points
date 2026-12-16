"""Aggregate plantri reports and independently compare every n4 stratum."""
import csv, sys, re, hashlib
from collections import Counter
from pathlib import Path
from itertools import combinations
def graph(g,n,k,r):
    assert ord(g[0])==n+63 and len(g)==1+(n*(n-1)//2+5)//6
    bits=''.join(format(ord(x)-63,'06b') for x in g[1:])
    G=[0]*n
    for bit,(i,j) in zip(bits,((i,j) for j in range(1,n) for i in range(j))):
        if bit=='1':
            G[i]|=1<<j
            G[j]|=1<<i
    ds=[s.bit_count() for s in G]
    assert min(ds)>=4 and max(ds)<=6 and ds.count(4)==r
    assert sum(ds)==2*(3*n-6-k)
    return G

def parse6(g,n,k,r):
    G=graph(g,n,k,r)
    # Verify a 3-cut directly, without using cofacial candidates.
    full=(1<<n)-1
    for i,j,h in combinations(range(n),3):
        left=full^(1<<i)^(1<<j)^(1<<h)
        todo=left&-left
        while todo:
            u=(todo&-todo).bit_length()-1
            left^=1<<u
            todo=(todo|G[u])&left
        if left:return
    raise AssertionError('missing cut')

def load(paths,n):
    total=Counter();sub=Counter();extra=Counter()
    for path in paths:
        for line in Path(path).read_text().splitlines():
            if line.startswith("g6 "):
                _,k,r,g=line.split()
                extra[int(k),int(r),g]+=1
            elif line.startswith("degree "):
                k,r,x,y=map(int,line.split()[1:])
                sub[k,r,0]+=x;sub[k,r,1]+=y
            else:
                N,k,x,y=map(int,line.split())
                assert N==n
                total[k,0]+=x;total[k,1]+=y
    assert all(x==1 for x in extra.values())
    for k,j in total:
        assert sum(sub[k,r,j] for r in range(n+1))==total[k,j]
    for k in range(3):
        for r in range(n+1):
            assert sum(1 for kk,rr,g in extra if kk==k and rr==r)==sub[k,r,1]
    return total,sub,extra

def matched(G,H):
    n=len(G)
    colors=lambda T:[(x.bit_count(),tuple(sorted(y.bit_count() for j,y in enumerate(T) if x>>j&1))) for x in T]
    cg,ch=colors(G),colors(H)
    if sorted(cg)!=sorted(ch):return False
    cand=[[j for j in range(n) if cg[i]==ch[j]] for i in range(n)]
    used={}
    def go():
        if len(used)==n:return True
        i=min((i for i in range(n) if i not in used),key=lambda i:(len(cand[i]),-sum(G[i]>>u&1 for u in used)))
        for j in cand[i]:
            if j in used.values():continue
            if all((G[i]>>u&1)==(H[j]>>v&1) for u,v in used.items()):
                used[i]=j
                if go():return True
                del used[i]
        return False
    return go()

def summarize(n,recheck):
    paths=['full17.txt'] if n==17 else ['full-%d.txt'%j for j in range(6)]
    total,sub,extra=load(paths,n)
    if n==18:
        small=load(['extra.txt'],18)
        missing=list(small[2]-extra)
        for k,r,g in extra-small[2]:
            G=graph(g,n,k,r)
            j=next(i for i,(l,s,h) in enumerate(missing) if (k,r)==(l,s) and matched(G,graph(h,n,k,r)))
            missing.pop(j)
        assert not missing
        extra=small[2]
        assert all(total[k,j]==small[0][k,j] for j in range(2) for k in range(3))
    if recheck:
        for (k,r,g) in extra:parse6(g,n,k,r)
    ref=Counter()
    paths=['../census/17.csv'] if n==17 else ['../census/18-%d.csv'%j for j in range(4)]
    for p in paths:
        for row in csv.DictReader(Path(p).open()):
            k=int(row['deficit'])
            if int(row['H'])==0 and k<=6:ref[k,int(row['n4'])]+=int(row['count'])
    assert all(sub[k,r,0]==ref[k,r] for k in range(7) for r in range(n+1))
    with Path('degree%d.csv'%n).open('w') as f:
        print('n,deficit,n4,connectivity_ge4,connectivity_eq3,total',file=f)
        for k,r in sorted({(k,r) for k,r,j in sub if sub[k,r,j]}):
            x,y=sub[k,r,0],sub[k,r,1]
            print(n,k,r,x,y,x+y,sep=',',file=f)
    for k in range(7):
        x,y=total[k,0],total[k,1]
        a,b=[sum(sub[k,r,j] for r in range(7)) for j in (0,1)]
        print(n,k,x,y,x+y,a,b,a+b,sep=',',flush=True)
        if k<3:
            raw=''.join(g+'\n' for kk,r,g in sorted(extra,key=lambda item:item[2]) if kk==k).encode()
            if n==18:
                assert Path(f'18-extra{k}.g6').read_bytes()==raw
            else:
                Path(f'17-extra{k}.g6').write_bytes(raw)
            print(hashlib.sha256(raw).hexdigest(),f'{n}-extra{k}.g6',file=sys.stderr,flush=True)
if __name__=="__main__":
    if not __debug__:raise ValueError('Run without -O')
    print('n,deficit,connectivity_ge4,connectivity_eq3,total,ge4_n4le6,eq3_n4le6,total_n4le6')
    for n in sys.argv[1:]:summarize(int(n),'VERIFY3' in __import__('os').environ)
