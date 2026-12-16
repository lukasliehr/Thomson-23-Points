from pathlib import Path
from fractions import Fraction as Q
import json,math,sys
from itertools import combinations

if not __debug__:raise RuntimeError('Assertions required')
HERE=Path(__file__).resolve().parent
meta=json.loads((HERE/'graph.json').read_text())
A=meta['adjacency']
pairs=list(combinations(range(23),2))
rep=[pairs.index(tuple(o['pair'])) for o in meta['pair_orbits']]
case = "tight" if "--tight" in sys.argv else "wide"
a,h,b=Q(".46"),Q(".53"),Q(".816")
if case=="tight": a=h=Q(".518")
def base(i,j):
    if A[i][j]:return a,b
    m=sum(x*y for x,y in zip(A[i],A[j]))
    return (2*m*a*a/(1+(m-1)*b)-1 if m else Q(-1)),h
domain=[base(*e) for e in pairs]
steps=64
def chord(t):
    return math.isqrt(int((2-2*t)*10**18))
def range_chord(lo,hi):
    return Q(chord(hi),10**9),Q(chord(lo)+1,10**9)
def grid(lo,hi):
    r,s=range_chord(lo,hi)
    return [1-(r+(s-r)*k/steps)**2/2 for k in range(steps+1)]
variants={e:grid(*e) for e in set(domain)}
