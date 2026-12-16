"""Numerical search on candidate paired and oriented-face distributions."""
import os,itertools,time,json,sys
from itertools import combinations as choose
from collections import defaultdict
import scipy.sparse as sp, numpy as np
from numpy.polynomial.legendre import legvander
from numpy.polynomial.chebyshev import chebvander
import clarabel as cl

n=23
U=203.930190663
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
meta=json.loads((ROOT/"candidate/graph.json").read_text())
hub=json.loads((ROOT/"targets/hull-600.json").read_text())
adj=np.asarray(meta['adjacency'])
perms=meta["automorphisms"]
porg=[[tuple(t) for t in o['entries']] for o in meta['pair_orbits']]
pid={e:p for p,orb in enumerate(porg) for e in orb}
def pair(a,b):return tuple(sorted((a,b)))
def edge(a,b):return pid[pair(a,b)]
center=np.array([float(o["t"]) for o in meta["pair_orbits"]])
rootv=[min(v) for v in meta['vertex_orbits']]
vid={i:p for p,v in enumerate(meta['vertex_orbits']) for i in v}
dof=[(i,j,k) for a,b,c in hub['chart']['faces'] for i,j,k in ((a,b,c),(b,c,a),(c,a,b))]
nxt={(i,j):k for i,j,k in dof}
def order(i):
    j=min(b for a,b in nxt if a==i)
    ans=[j]
    while nxt[i,j]!=ans[0]:
        j=nxt[i,j];ans.append(j)
    return ans
def opposite(tri):
    a,b,c=tri
    return [edge(b,c),edge(c,a),edge(a,b)]
def orbit(x):
    return sorted({tuple(sorted(p[i] for i in x)) for p in perms})
faces=sorted({orbit(t)[0] for t in hub['chart']['faces']})
nface=np.array([len(orbit(e)) for e in faces])
assert all(z==6 for z in nface)
def facepos(i,j,k):
    for p in perms:
        tri=(p[i],p[j],p[k])
        a=tuple(sorted(tri))
        if a in faces:return faces.index(a),tuple(a.index(b) for b in tri)
    raise AssertionError
def zonal():
    M=np.eye(23);h=M[perms[1]];r=M[perms[2]]
    g=2*(M+r+r.T)/3-M
    out=[]
    for a,b in [(1,1),(1,-1),(-1,1)]:
        e,V=np.linalg.eigh((M+a*g)@(M+b*h)/4)
        V=V[:,e>.5]
        V[abs(V)<1e-10]=0
        out.append(V)
    return out
