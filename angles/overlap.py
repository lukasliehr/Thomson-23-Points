"""Audit the 45 common fullerene duals by explicit adjacency bijections."""
from exact import cases
from census import matching
from pathlib import Path
import numpy as np
from collections import Counter
import csv
def signature(A):
    W=A.copy()
    rows=[]
    for _ in range(7):
        W=W@A
        rows.append(np.diag(W))
    return tuple(sorted(zip(*rows)))
def family(name):
    return [(i,A,signature(A)) for i,A in cases(name) if A.sum(1).min()==5 and A.sum(1).max()==6]
def main():
    unresolved={(r['family'],int(r['index'])) for r in csv.DictReader(Path('remaining.csv').open())}
    A=family('small');B=family('min5')
    assert len(A)==len(B)==45
    seen=set();counts=Counter()
    for i,x,s in A:
        targets=[]
        for j,y,t in B:
            if s!=t:continue
            perms=matching(x,y)
            if perms:
                p=perms[0]
                assert sorted(p)==list(range(23)) and np.array_equal(x,y[np.ix_(p,p)])
                targets.append(j)
        assert len(targets)==1 and targets[0] not in seen
        j=targets[0];seen.add(j)
        counts[('small',i) in unresolved,('min5',j) in unresolved]+=1
    print('PASS 45 bijections, status (unresolved small, unresolved min5)',sorted(counts.items()))
    print('Distinct unresolved assuming generator lists',len(unresolved)-sum(n*(int(i)+int(j)-int(i and j)) for (i,j),n in counts.items()))
if __name__=='__main__':main()
