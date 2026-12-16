# Optional numerical search

These scripts adapt the [study crossing model](../../references/study/cross/)
with a dense Newton solver based on [the counts search](../../references/study/counts/dense.py).
They generate candidates. All acceptance tests are separate, under `../proof`.

In a scratch copy of `anchored`, with NumPy, SciPy and Clarabel, run here
with single-threaded BLAS. The following lines describe the main search
settings. Solver versions and hardware can affect the witnesses.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 RAYON_NUM_THREADS=1
python3 run23.py .81 .816 12 22
python3 fine.py .808 .816 12 8100-8160-12.npz
python3 split.py ../proof/8080-8160-12f.json ../proof/trial-pair.json
python3 mixed.py 9 13
```

The pair search starts at 0.81. Its positive semidefinite factors seed a
refit of the other terms down to 0.808. The `fine.py` search includes a dense
sample of triples with two high products. The final radial approximations
have separate Chebyshev expansions on each half interval. For the crossing
file the two constants XXY and YYY were reduced by a further
$0.00465/684$ and $0.00175/969$ respectively, rounded to the dyadic grid.
These small reductions shorten the exact subdivision runs.

The less sharp initial pair cutoff $0.816$ uses the [study harmonic completion](../../references/study/separation/).
The initial cap is $0.883$ with degree 16, followed by cutoffs
$0.845,0.82,0.818,0.817,0.816$ with degrees $10,11,13,13,13$,
each generated at its left endpoint using five refinement rounds.
