"""Report selection and verify that the integer records match the saved success list."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
src=Path(__file__).resolve().parent
def read(name):return [r.split() for r in (src/name).read_text().splitlines()]
e=read('eligible.log')
assert all(int(row[1])==0 and float(row[2])>=-.007 for row in e)
indices=[int(i) for (i,) in read('indices.txt')]
unresolved=[int(i) for (i,) in read('unresolved.txt')]
target=[int(r[0]) for r in e]
actual=read('search.log')
assert target==sorted(set(target))==[int(r[0]) for r in actual]
assert indices==[int(r[0]) for r in actual if int(r[1])==1]
assert unresolved==[int(r[0]) for r in actual if int(r[1])==0]
assert len(indices)+len(unresolved)==len(target)
print('Selected',len(target),'successful',len(indices),'unresolved',len(unresolved))
for kind in (True,False):
    ids=set(int(row[0]) for row in e if (float(row[2])>=0)==kind)
    print('Nonnegative previous raw margin',kind,'selected',len(ids),'successful',len(set(indices)&ids))
