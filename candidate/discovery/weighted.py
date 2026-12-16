"""Optional NumPy search for the cubic witness. The proof uses check.py only."""
import gzip
from itertools import combinations
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
n, m = 23, 69
p = np.loadtxt(HERE / 'points.txt')
E = np.eye(m).reshape(n, 3, m)
import os
from config import pairs,orbit
w=float(os.environ.get("W", .028)); c=.001; k=12; ct=2.1; rad=np.sqrt(253)*w
indices=list(map(int,os.environ.get("INDICES","18 19 20 21 23 33 36").split()))

r2 = rad**2/7.55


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
    for _ in range(int(os.environ.get('STEPS',140))):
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
        accum += .10*gram/score
        lam, U = np.linalg.eigh(accum)
        Y = (U*np.exp(lam - lam[-1])) @ U.T
    print(f'Predicted cubic factor {np.sqrt(best):.7f}')
    return slices


def generate():
    A = np.zeros((m, m))
    C = np.zeros((m, m, m))

    K = np.zeros((n, n))
    U = np.einsum('ij,ijk->ik', p, E)
    P = np.eye(m) - U.T @ U
    R = sum(np.cross(x, t.T).T for x, t in zip(p, E))
    for i, j in combinations(range(n), 2):
        s = p[i] @ p[j]
        b = (2-2*s)**(-.5)
        L = p[j] @ E[i] + p[i] @ E[j]
        l2 = np.outer(L, L)
        q = (E[i].T @ E[j] + E[j].T @ E[i])/2
        A += b**3*(q - .5*s*(E[i].T @ E[i] + E[j].T @ E[j])) + (1.5*b**5-c)*l2
        C += L[:, None, None]*((3*b**5-2*c)*q + 2.5*b**7*l2)
        K[i, j] = K[j, i] = .5*(ct*b**5+c)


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
    print('min(B)',np.linalg.eigvalsh(B)[0])
    L=np.stack([p[j]@E[i]+p[i]@E[j] for i,j in pairs])
    W=np.array([indices.count(orbit[t]) for t in pairs])
    G=np.zeros((n,n)); G[np.triu_indices(23,1)]=W; G+=G.T
    z=np.ceil(np.linalg.eigvalsh(G)[-1]*100+1.e-10)/100
    tau2=w*w*sum(W)+z*w*r2+.5*r2*r2*W.max()
    f=float(os.environ.get("F",.85))
    H = ((1-f)*np.eye(m)/r2 + f*L.T@(W[:,None]*L)/tau2 + 20*(U.T @ U)/r2 + 10*(R.T @ R))/(1+20*r2/12)
    print("w f z weights",w,f,z,indices)
    F = fit_cubic(C, B, H)
    lines = []
    for mat in [T, *F]:
        vals = np.rint(10**8*((mat+mat.T)/2)[np.tril_indices(m)]).astype(np.int64)
        lines.append(' '.join(map(str, vals)))
    data = ('\n'.join(lines)+'\n').encode('ascii')
    (HERE / 'weighted.gz').write_bytes(gzip.compress(data, compresslevel=7, mtime=0))


if __name__ == '__main__':
    generate()
