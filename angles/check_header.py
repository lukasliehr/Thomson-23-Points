"""Cross-check every C++ degree lookup and angle coefficient against the Python check."""
from exact import Rule,Q
import sys
def getrow():
    return list(map(int,sys.stdin.readline().split()))
for name in ('low','high','deg'):
    p=Rule(name+'.json')
    def c(i):return min(max(i,p.lo),p.hi)
    for i in range(3,9):
        assert getrow()==[(i-c(i))*p.la[c(i)-p.lo]*(420//c(i))]
        for j in range(3,9):
            for k in range(3,9):
                for l in range(3,9):
                    key=tuple(sorted([c(i),c(j)])+sorted([c(k),c(l)]))
                    coefficients=p.words[p.lookup[key]-5]
                    assert [Q(y,3*10**12) for y in getrow()]==coefficients
assert not sys.stdin.read()
print('PASS all C++ palette lookups')
