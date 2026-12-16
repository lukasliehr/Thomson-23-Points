"""Refit the free univariate terms while keeping all PSD matrices fixed."""
import time

import clarabel
import numpy as np
import scipy.sparse as sp

from model import ROOTS
from search import optimize


def polish(model, path, output):
    original = np.load(path)["x"]
    # Column zero is the nonnegative crossing multiplier.
    num = 1 if model.a2 is None else 2
    indices = np.r_[np.arange(num), np.arange(model.positive, model.nvar)]
    dimension = len(indices)
    rows, rhs = [], []

    def add(t, points):
        a, b = model.rows(t, points)
        rows.append(a[:, indices].copy())
        rhs.append(b - a @ original)

    for t in ROOTS:
        add(t, model.grid(t, 13))
    rows.append(-np.eye(num, dimension))
    rhs.append(original[:num])
    dense = True
    sizes = {"SSD":76, "SXX":53, "DXX":53, "XXY":43, "YYY":43}
    explore = {t: model.grid(t, sizes[t] if dense else 29) for t in ROOTS}
    for t in ("YYY","XXY"):
        # Contact pairs can have sharp joint minima that a coarse grid misses.
        q=np.linspace(.56,.805,50)
        w=np.linspace(-.37,.816,90)
        a,b,c=np.array(np.meshgrid(q,q,w)).reshape(3,-1)
        ix=(a<=b)&(1+2*a*b*c>=a*a+b*b+c*c)
        P=np.c_[a[ix],b[ix],c[ix]]
        # Include the least slack in each slice of the third coordinate.
        B=[]
        for k in range(1 if t=="YYY" else 3):
            U=np.roll(P,k,axis=1)
            g=model.slacks(t,U,original)
            for u in w:
                ii=np.where(U[:,(2+k)%3]==u)[0]
                if len(ii)>0:B.extend(U[ii[np.argsort(g[ii])[:10]]])
        explore[t]=np.vstack([explore[t],B])
        add(t,np.array(B))
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    settings.max_threads = 1
    settings.tol_gap_rel = settings.tol_gap_abs = settings.tol_feas = 1e-10
    best = -np.inf
    for step in range(16):
        start = time.time()
        a = sp.csc_matrix(np.vstack(rows))
        b = np.concatenate(rhs)
        solver = clarabel.DefaultSolver(
            0.1 * sp.eye(dimension, format="csc"),
            model.q[indices], a, b, [clarabel.NonnegativeConeT(a.shape[0])], settings,
        )
        result = solver.solve()
        x = original.copy()
        x[indices] += result.x
        raw = -model.q @ x - model.target
        losses = []
        for t in ROOTS:
            points = explore[t]
            slacks = model.slacks(t, points, x)
            bins, ix = np.unique(np.round(points / .11), axis=0, return_inverse=True)
            worst = np.full(len(bins), np.inf)
            np.minimum.at(worst, ix, slacks)
            ix = np.where(slacks <= worst[ix] + 1e-12)[0]
            candidates = points[ix[np.argsort(slacks[ix])[:210 if dense else 55]]]
            refined, values = optimize(model, t, x, candidates, 14 if dense else 12)
            losses.append(min(0, values.min() * model.cnt[t]))
            add(t, refined[np.argsort(values)[:120 if dense else 33]])
        total = raw + sum(losses)
        print(step, result.status, raw, total, np.round(losses, 7), time.time()-start, flush=True)
        if total > best:
            best = total
            np.savez(output, x=x)
        if total > -.001 and sum(losses) > -.00012:
            break
if __name__=='__main__':
    from discover import *
    a,b=float(sys.argv[1]),float(sys.argv[2])
    k=int(sys.argv[3])
    source=sys.argv[4]
    m=Model(23,a,b,k if k<100 else k//100,k%100,L=15,H=13,T=9,M=5,pair=True)
    name=f"{round(10000*a)}-{round(10000*b)}-{k}f"
    polish(m,source,name+'.npz')
    witness(m,name+'.npz','../proof/'+name+'.json')
