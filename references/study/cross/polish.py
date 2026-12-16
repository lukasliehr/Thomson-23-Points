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
    dense = model.n == 18 and model.a2 is not None
    sizes = {"SSD":76, "SXX":53, "DXX":53, "XXY":43, "YYY":43}
    explore = {t: model.grid(t, sizes[t] if dense else 35) for t in ROOTS}
    settings = clarabel.DefaultSettings()
    settings.verbose = False
    settings.max_threads = 1
    settings.tol_gap_rel = settings.tol_gap_abs = settings.tol_feas = 1e-10
    best = -np.inf
    for step in range(25):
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
            candidates = points[ix[np.argsort(slacks[ix])[:145 if dense else 55]]]
            refined, values = optimize(model, t, x, candidates, 14 if dense else 12)
            losses.append(min(0, values.min() * model.cnt[t]))
            add(t, refined[np.argsort(values)[:75 if dense else 33]])
        total = raw + sum(losses)
        print(step, result.status, raw, total, np.round(losses, 7), time.time()-start, flush=True)
        if total > best:
            best = total
            np.savez(output, x=x)
        if total > (-.005 if dense else .001) and sum(losses) > (-.00003 if dense else -.0006):
            break
