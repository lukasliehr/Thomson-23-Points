"""Recompute the aggregate audit counts. All timings are process CPU seconds.
This is bookkeeping, not a substitute for the arithmetic replay."""
from pathlib import Path
import math,csv,collections,re,sys
D=Path(__file__).resolve().parent
def read(p):return (D/p).read_text().splitlines()
def count(p):return len(read(p))
def ints(p):
 s=read(p)[-1]
 z=s.split()
 return (int(z[1]),int(z[3] if z[0]=='total' else z[5]),float(z[-1]))
def row(stem,ext):return ints(stem+'.'+ext)
def stages(stem,codes):
 a=[];cost=0
 for c in codes.split():
  n,k,t=row(stem,c)
  if not a:a=[n]
  assert n==a[-1],(stem,a,n,k)
  a.append(k);cost+=t
 return a,cost
def add(lines):
 return [sum(r) for r in zip(*[x[0] for x in lines])],sum(x[1] for x in lines)

# Counts and timing projections are in summary.py.
