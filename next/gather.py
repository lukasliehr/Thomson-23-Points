"""Audit per-degree populations against the original census, then assemble outstanding keys."""
from pathlib import Path
import csv,sys,collections,hashlib
n=int(sys.argv[1])
folder=Path(sys.argv[2])
mod={19:6,20:12,21:24,22:96,23:384}[n]
import os
base=Path(os.environ.get('N23_BASE','../release/N23-research' if Path('../release').exists() else '..'))
full=collections.Counter()
with open(base/'census/degrees.csv') as f:
 for row in list(csv.reader(f))[1:]:
  j,a,b,c,k=map(int,row)
  if j==n:full[a+b+2*c]+=k
tot=collections.Counter();left=collections.Counter();buf=[]
for i in range(mod):
 pre=folder/f'{n}-{i}-{mod}'
 for line in pre.with_suffix('.done').read_text().splitlines():
  sha,name=line.split()
  assert sha==hashlib.sha256((folder/Path(name).name).read_bytes()).hexdigest()
 line=pre.with_suffix('.log').read_text().splitlines()
 a=int(line[-1].split()[1]);b=int(line[-1].split()[3]);x=y=0
 for s in line[:-1]:
  _,m,d,u,v=s.split()
  assert int(m)==n
  tot[int(d)]+=int(u);left[int(d)]+=int(v)
  x+=int(u);y+=int(v)
 data=pre.with_suffix('.left').read_bytes()
 assert a==x==int(pre.with_suffix('.gen').read_text().splitlines()[-1].split()[0])
 assert b==y==len(data.splitlines())
 buf.append(data)
assert tot==full
print(n,sum(tot.values()),sum(left.values()),sorted(left.items()))
Path(f'results/all{n}.left').write_bytes(b''.join(buf))
