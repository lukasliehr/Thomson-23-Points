"""Optional NumPy search for the cubic witness. The proof uses check.py only."""
import gzip
from itertools import combinations
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
n, m = 18, 54
p = np.loadtxt(HERE.parent / 'N18' / 'points.txt')
E = np.eye(m).reshape(n, 3, m)
w, c, k, ct, f = .032, .003, 9, 1.95, .975
r2 = 153*w*w/5.95


def rotate(t, u):
    return np.einsum('abc,ai,bj,ck->ijk', t, u, u, u, optimize=True)


def fit_cubic(C, B, H):
    # Minimize the largest eigenvalue of the weighted Gram of the slices.
    # An exponential update searches over weights for this eigenvalue.
    b = np.linalg.cholesky(B)
    transform = np.linalg.solve(np.linalg.cholesky(H), b)
    target = rotate(C, np.linalg.inv(b).T)
    Y = np.eye(m)
    accum = np.zeros_like(Y)
    best = np.inf
    for _ in range(145):
        eig, V = np.linalg.eigh(transform.T @ Y @ transform)
        Z = rotate(target, V)
        # Least squares allocation of each coefficient among three slots.
        a = 1/np.maximum(eig, eig[-1]*1e-14)
        slots = a[:, None, None] + a[None, :, None] + a[None, None, :]
        F = 3*Z*a[:, None, None]/slots
        G = transform @ V @ F.reshape(m, -1)
        gram = G @ G.T
        score = np.linalg.eigvalsh(gram)[-1]
        if score < best:
            best = score
            slices = rotate(F, V.T @ b.T)
        accum += .06*gram/score
        lam, U = np.linalg.eigh(accum)
        Y = (U*np.exp(lam - lam[-1])) @ U.T
    print(f'Predicted cubic factor {np.sqrt(best):.7f}')
    return slices


def generate():
    A = np.zeros((m, m))
    C = np.zeros((m, m, m))
    weighted = np.zeros_like(A)
    K = np.zeros((n, n))
    U = np.einsum('ij,ijk->ik', p, E)
    P = np.eye(m) - U.T @ U
    R = sum(np.cross(x, t.T).T for x, t in zip(p, E))
    weights = []
    for i, j in combinations(range(n), 2):
        s = p[i] @ p[j]
        b = (2-2*s)**(-.5)
        L = p[j] @ E[i] + p[i] @ E[j]
        l2 = np.outer(L, L)
        q = (E[i].T @ E[j] + E[j].T @ E[i])/2
        A += b**3*(q - .5*s*(E[i].T @ E[i] + E[j].T @ E[j])) + (1.5*b**5-c)*l2
        C += L[:, None, None]*((3*b**5-2*c)*q + 2.5*b**7*l2)
        K[i, j] = K[j, i] = .5*(ct*b**5+c)
        a = 1 if abs(s+.3734) < .001 else 2 if min(abs(s+.6751), abs(s-.2034)) < .001 else 0
        weights.append(a)
        weighted += a*l2

    cross = U @ A @ P
    for j in range(m):
        C[:, j, j] -= cross[j//3, :]
    C = (C + C.transpose(1, 2, 0) + C.transpose(2, 0, 1))/3
    K += .25*(k*np.eye(n) - U @ A @ U.T)
    A0 = P @ A @ P + k*(U.T @ U) + 10*(R.T @ R)
    e, V = np.linalg.eigh(A0)
    # Choose T proportional to a fractional power of A0, then scale it
    # to dominate all the diagonal row matrices associated with K.
    inv = (V*e**(-.55/2)) @ V.T
    coeff = max(np.linalg.eigvalsh((inv*np.repeat(row, 3)) @ inv)[-1] for row in K)
    T = (V*(coeff*e**.55)) @ V.T + .002*np.eye(m)
    B = A0 - r2*T
    tau2 = w*w*sum(weights) + 6.75*w*r2 + .5*r2*r2
    H = ((1-f)*np.eye(m)/r2 + f*weighted/tau2 + 20*(U.T @ U)/r2 + 10*(R.T @ R))/(1+20*r2/12)
    F = fit_cubic(C, B, H)
    lines = [' '.join(map(str, weights))]
    for mat in [T, *F]:
        vals = np.rint(10**8*((mat+mat.T)/2)[np.tril_indices(m)]).astype(np.int64)
        lines.append(' '.join(map(str, vals)))
    data = ('\n'.join(lines)+'\n').encode('ascii')
    (HERE / 'certificate.gz').write_bytes(gzip.compress(data, compresslevel=7, mtime=0))


if __name__ == '__main__':
    generate()
