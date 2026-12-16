"""Directed-rounding certificate for the N=18 Gram box. Run from any path.
Uses the shared Arb routines in ../study/local.py. No optimizer is imported.
"""
from pathlib import Path
import gzip
import sys
from itertools import combinations
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'study'))
from local import A, M, eye, pd, normed, derivatives, ctx

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
ctx.prec = 250
n, m = 18, 54
edges = list(combinations(range(n), 2))


def read_witness():
    with gzip.open(HERE / "certificate.gz", "rt") as f:
        weights = list(map(int, f.readline().split()))
        assert len(weights) == len(edges) and min(weights) >= 0 and max(weights) == 2

        def read():
            entries = list(map(int, f.readline().split()))
            assert len(entries) == m*(m+1)//2
            result = M(m, m)
            for i in range(m):
                for j in range(i+1):
                    result[i, j] = result[j, i] = A(entries[i*(i+1)//2+j])/10**8
            return result

        T = read()
        F = [read() for _ in range(m)]
        assert not f.read().strip()
    return weights, T, F


def verify():
    weights, T, F = read_witness()
    w, k, ct, frac = map(A, (".032", "9", "1.95", ".975"))
    c = A('.003')
    rows = [[A(int(v)) for v in line.split()] for line in (HERE.parent / 'N18' / 'reference.txt').read_text().splitlines()]
    assert len(rows) == n and all(len(row) == 3 for row in rows)
    # For any stationary unit vectors inside these enclosures. See local proof.
    P = [[x + A(0, '1e-43') for x in row] for row in normed(rows)]
    Z = M(P)
    rho = A('5.975')
    pd(Z.transpose()*Z - rho*eye(3))
    gram2 = A(len(edges))*w*w
    r2 = gram2/A('5.95')
    # Gram comparison twice after the coarse alignment.
    coarse2 = 3*gram2/rho
    assert rho - coarse2/2 > 0
    assert rho - gram2/(rho-coarse2/2)/2 > A('5.95')
    assert rho - r2/2 > A('5.95')
    # Bound sum_i |d_i|^4 <= r^4/3 by controlling the largest row.
    row = (A(17)/rho).sqrt()*w/r2.sqrt() + r2.sqrt()/rho + A('5.95').sqrt()/(2*rho)
    assert 3*row**2 < 1
    # Degree-five Taylor minorant, completed square in normalized displacement.
    pmax = w/A('.649')
    qmax = r2/(2*A('.649'))
    assert ct > 0 and A('4.375') - A('7.875')*pmax > 0
    for p in (pmax, -pmax):
        assert (A('4.375')+A('7.875')*p)*(ct+A('1.5')-A('7.5')*p-A('2.5')*qmax) > A('3.75')**2

    tan, rot, rad, HH, C, _ = derivatives(P, True)
    U = M(n, m)
    for i in range(n):
        for j in range(3):
            U[i, 3*i+j] = P[i][j]
    J = eye(m)-rad
    # Subtract c*sum Delta^2. The resulting cubic here is symmetric in
    # its last two indices. It is symmetrized when repairing the witness.
    penalty = M(m, m)
    weighted = M(m, m)
    graph = M(n, n)
    paircost = M(n, n)
    side = {0, 1, 4, 6, 7, 8, 11, 12, 17}
    for (i, j), weight in zip(edges, weights):
        assert weight == 0 or ((i in side) != (j in side))
        graph[i, j] = graph[j, i] = weight
        r02 = 2 - 2*sum(P[i][t]*P[j][t] for t in range(3))
        assert r02 > A('.649')
        paircost[i, j] = paircost[j, i] = ct/(2*r02*r02*r02.sqrt()) + c/2
        idx = list(range(3*i, 3*i+3)) + list(range(3*j, 3*j+3))
        coords = P[j]+P[i]
        for a, s in zip(idx, coords):
            for b, t in zip(idx, coords):
                weighted[a, b] += weight*s*t
                penalty[a, b] += c*s*t
            for b in range(3):
                C[a][3*i+b, 3*j+b] -= c*s
                C[a][3*j+b, 3*i+b] -= c*s
    pd(eye(n)*A('6.75') - graph)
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
    tau2 = w*w*sum(weights) + A('6.75')*w*r2 + r2*r2/2
    H = eye(m)*((1-frac)/r2) + weighted*(frac/tau2)
    H = (H + rot*10 + rad*(20/r2)) * (1/(1+20*r2/12))
    sigma = A('.99')
    pd(H*(sigma*sigma)-G)
    print('PASS N=18. Gram halfwidth 0.032, penalty 0.003, sigma < 0.99.')
    print('For the enclosed stationary root P and aligned Y,')
    print('E(Y) - E(P) >= 0.003 sum_{i<j} Delta_ij^2 + 0.0005 ||Y-P||_F^2.')


if __name__ == '__main__':
    verify()
