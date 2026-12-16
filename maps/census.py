"""Audit degree counts, extract max-degree-six triangulations, locate the candidate exactly."""
from probe import adj,N
from collections import Counter
import csv,math,numpy as np
from decimal import Decimal
def matching(A,B):
    # Enumerate graph isomorphisms from A to B.
    def links(Q):
        return [sum(1<<int(u) for u in row.nonzero()[0]) for row in Q]
    a,b=links(A),links(B)
    domains=[sum(1<<j for j in range(N) if q.bit_count()==b[j].bit_count()) for q in a]
    perm=[-1]*N
    def dfs(todo,choices):
        if not todo:
            yield tuple(perm)
            return
        i=min(todo,key=lambda t:choices[t].bit_count())
        rest=todo-{i}
        mask=choices[i]
        while mask:
            bit=mask&(-mask);mask-=bit
            j=perm[i]=bit.bit_length()-1
            q=choices.copy()
            for k in rest:
                q[k]&=~bit & (b[j] if a[k]&(1<<i) else ~b[j])
            yield from dfs(rest,q)
    return list(dfs(set(range(N)),domains))
def trial():
    # Normalized decimal trial. Signs and dot products compared by integer arithmetic.
    X=[[int(Decimal(t)*10**24) for t in line.split()] for line in open('points.txt')]
    assert len(X)==23 and all(len(row)==3 for row in X)
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    A=np.zeros((N,N),np.int64)
    for i,x in enumerate(X):
        for j,y in enumerate(X[:i]):
            p=dot(x,y);q=dot(x,x)*dot(y,y)
            if p>0 and p*p*10000>53**2*q:
                assert p*p*1000000>613**2*q and p*p*1000000<750**2*q
                A[i,j]=A[j,i]=1
            elif p>0:assert p*p*1000000<302**2*q
    return A
def audit():
    G=trial()
    for name in ['min5','poly5']:
        data=Counter();candidates=[]
        for idx,line in enumerate(open(name+'.g6','rb')):
            A=adj(line);d=A.sum(axis=1)
            assert d.min()>=5
            m=int(d.sum()//2)
            data[m,int(d.max())]+=1
            if m==63 and d.max()==6:
                iso=matching(G,A)
                if iso:
                    candidates.append(idx)
                    print(name,'candidate',idx,'isomorphisms',len(iso),'one',iso[0])
        assert len(candidates)==1
        print(name,'total',sum(data.values()),'entries',sorted(data.items()))
    if not __import__('os').path.exists('subset.g6'):return
    counts=Counter()
    with open('small.g6','wb') as out:
        for i,line in enumerate(open('subset.g6','rb')):
            A=adj(line);d=A.sum(axis=1)
            assert d.min()>=4 and d.sum()==126
            s=np.maximum(0,d-6).sum()
            assert s<=2
            sep=bool(np.any(((A@A)>2)&(A==1)))
            counts[int(np.count_nonzero(d==4)),int(s),int(d.max()),int(sep)]+=1
            if d.max()<=6:out.write(line)
    target=Counter()
    for row in list(csv.reader(open('counts23.csv')))[1:]:
        f,s,m,c,t=map(int,row);target[f,s,m,0]=c;target[f,s,m,1]=t
    assert target==counts
    for s in range(3):
        print('excess',s,'total',sum(v for k,v in counts.items() if k[1]==s),
              'separating triangle',sum(v for k,v in counts.items() if k[1]==s and k[3]))
if __name__=='__main__':audit()
