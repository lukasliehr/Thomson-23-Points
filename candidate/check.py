"""Directed-rounding certificate for the N=23 Gram ball and box. Run from any path.
Uses local.py from the previous study. No optimizer is imported.
"""
from pathlib import Path
import json,lzma
from symmetry import locations
import sys
from itertools import combinations
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'references/study/study'))
from local import A, M, eye, pd, normed, derivatives, ctx

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
ctx.prec = 250
n, m = 23, 69
edges = list(combinations(range(n), 2))


def read_witness(kind):
    with lzma.open(HERE / (kind+".xz"), "rt") as f:
        uv,scale,values=json.load(f)
    assert type(scale)==int and scale>0
    assert all(type(v)==int for v in uv+values)
    a,b,c,d=uv
    den=a*a+b*b+c*c+d*d
    assert den>0
    R=[[den-2*(b*b+c*c),2*(a*b-c*d),2*(a*c+b*d)],
       [2*(a*b+c*d),den-2*(a*a+c*c),2*(b*c-a*d)],
       [2*(a*c-b*d),2*(b*c+a*d),den-2*(a*a+b*b)]]
    assert all(sum(R[k][i]*R[k][j] for k in range(3))==den**2*(i==j)
               for i in range(3) for j in range(3))
    reps,rec=locations()
    assert len(values)==len(reps)
    coeff=iter(A(values[q]*s)/scale for q,s in rec)
    def read():
        result=M(m,m)
        for i in range(m):
            for j in range(i+1):
                result[i,j]=result[j,i]=next(coeff)
        return result
    T=read()
    F=[read() for _ in range(m)]
    assert next(coeff,None) is None
    return T,F,M(R)*(A(1)/den)


def verify(kind):
    T,F,O=read_witness(kind)
    box=(kind=="box")
    w=A(".028")
    k=A(12)
    ct=A("2.1" if box else "3.0625")
    c = A('.001')
    rows = [[A(int(v)) for v in line.split()] for line in (HERE / 'reference.txt').read_text().splitlines()]
    assert len(rows) == n and all(len(row) == 3 for row in rows)
    # For any stationary unit vectors inside these enclosures. See local proof.
    P = [[x + A(0, '1e-43') for x in row] for row in normed(rows)]
    Z = M(P)*O
    P = Z.tolist()
    rho = A('7.58')
    pd(Z.transpose()*Z - rho*eye(3))
    gram2 = len(edges)*w*w if box else A(".37")**2
    r2 = gram2/A('7.55')
    # Gram comparison twice after the coarse alignment.
    coarse2 = 3*gram2/rho
    assert rho - coarse2/2 > 0
    assert rho - gram2/(rho-coarse2/2)/2 > A('7.55')
    assert rho - r2/2 > A('7.55')
    # Uniform supporting inequality as in the local proof.
    if box:
        row=(A(22)/rho).sqrt()*w/r2.sqrt()+r2.sqrt()/rho+A('7.55').sqrt()/(2*rho)
        assert 3*row**2 < 1
        pmax=w/A('.50')
        qmax=r2/(2*A('.50'))
        assert A('4.375') - A('7.875')*pmax > 0
        for p in (pmax,-pmax):
            assert (A('4.375')+A('7.875')*p)*(ct+A('1.5')-A('7.5')*p-A('2.5')*qmax)>A('3.75')**2
    else:
        assert 2*r2 < A('.25')**2

    tan, rot, rad, HH, C, _ = derivatives(P, True)
    U = M(n, m)
    for i in range(n):
        for j in range(3):
            U[i, 3*i+j] = P[i][j]
    J = eye(m)-rad
    # Subtract c*sum Delta^2. The resulting cubic here is symmetric in
    # its last two indices. It is symmetrized when repairing the witness.
    penalty = M(m, m)
    paircost = M(n, n)
    orbits=json.loads((HERE/'graph.json').read_text())['pair_orbits']
    support={tuple(e) for j in (18,19,20,21,23,33,36) for e in orbits[j]['entries']}
    assert support<=set(edges)
    weighted=M(m,m)
    W=M(n,n)
    for i, j in edges:
        weight=int((i,j) in support)
        W[i,j]=W[j,i]=weight
        r02 = 2 - 2*sum(P[i][t]*P[j][t] for t in range(3))
        assert r02 > A('.5')
        paircost[i, j] = paircost[j, i] = ct/(2*r02*r02*r02.sqrt()) + c/2
        idx = list(range(3*i, 3*i+3)) + list(range(3*j, 3*j+3))
        coords = P[j]+P[i]
        for a, s in zip(idx, coords):
            for b, t in zip(idx, coords):
                penalty[a, b] += c*s*t
                weighted[a,b] += weight*s*t
            for b in range(3):
                C[a][3*i+b, 3*j+b] -= c*s
                C[a][3*j+b, 3*i+b] -= c*s
    tan -= J*penalty*J
    HH -= U*penalty*U.transpose()
    cross = U*penalty*J
    for i in range(m):
        for j in range(m):
            C[i][j, j] += cross[j//3, i]
    K = (eye(n)*k-HH)*(A(1)/4) + paircost
    for i in range(n):
        test = T*1
        for j in range(m):
            test[j, j] -= K[i, j//3]
        pd(test)
    pd(T)
    B = tan + rad*k + rot*10 - r2*T
    lower = A('.05')
    pd(B - eye(m)*lower)

    # Replace the symmetric part of the rounded witness by the true cubic.
    D = [C[i]-F[i] for i in range(m)]
    F = [M(m, m, [F[i][j, l]+(D[i][j, l]+D[j][l, i]+D[l][i, j])/3
                   for j in range(m) for l in range(m)]) for i in range(m)]
    inv = B.inv()
    V = [inv*F0 for F0 in F]
    left = M(m, m*m, [a for v in V for a in v.entries()])
    right = M(m, m*m, [a for v in V for a in v.transpose().entries()])
    G = left*right.transpose()
    if box:
        z=A('4.38')
        pd(eye(n)*z-W)
        tau2=len(support)*w*w + z*w*r2 + r2*r2/2
        h=eye(m)*(A('.15')/r2)+weighted*(A('.85')/tau2)
        H = (h + rot*10 + rad*(20/r2)) * (1/(1+20*r2/12))
    else:
        H = (eye(m)*(1/r2) + rot*10 + rad*(20/r2)) * (1/(1+20*r2/4))
    sigma = A('.98')
    pd(H*(sigma*sigma)-G)
    print('PASS N=23', 'Gram halfwidth 0.028' if box else 'Gram radius 0.37', 'penalty 0.001, sigma < 0.98.')
    print('For the enclosed stationary root P and aligned Y,')
    print('E(Y) - E(P) >= 0.001 sum_{i<j} Delta_ij^2 + 0.001 ||Y-P||_F^2.')

if __name__ == '__main__':
    for kind in ("ball","box"):
        verify(kind)
