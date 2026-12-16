# Degree bounds with one marked point

For distinct stationary configurations on the unit sphere, let a contact have dot product at least $\theta$, and assume every off-diagonal product is at most $b$. For the stated energy cutoffs, every degree is 4, 5 or 6. The four lower bounds below are rounded down from the exact checks in [valence](../valence/). Each bound exceeds its cutoff, ruling out that entire range of degrees.

| $N$ | $\theta$ | $b$ | Energy cutoff | If some degree is at most 3 | If some degree is at least 7 |
|---|---|---|---|---|---|
| 17 | 0.35 | 0.734 | 106.050404829 | [106.0510650499](../valence/N17d3.log) | [106.0602932472](../valence/N17d7.log) |
| 18 | 0.37 | 0.744 | 120.084467448 | [120.0883353864](../valence/final3.log) | [120.0858296907](../valence/final7.log) |

The result uses stationarity, the energy cutoff and the pair cap. It needs no assumption on planarity, on common neighbors, or on the edges among the neighbors. The pair cap and energy upper bound require their own proofs for an application to global minimizers.

## The reduction

Fix a pole $P$. Split the other $N-1$ vertices into sets $A,B$ of sizes $d,N-1-d$. With the search flag `eq=0`, use one of the following two tests.

* For $d=3$, place every neighbor in $A$, filling unused places arbitrarily. Require only $t_{Pi}\le\theta$ for $i\in B$ in addition to the pair cap.
* For $d=7$, place any seven neighbors in $A$. Require only $t_{Pi}\ge\theta$ for $i\in A$ in addition to the pair cap.

Use three classes of triples containing the pole, $PAA,PAB,PBB$, and a single class for all triples away from the pole. Their multiplicities are $\binom d2,d(N-1-d),\binom{N-1-d}2,\binom{N-1}3$. A constant lower bound for each class is weighted by its multiplicity. The search uses the following three ingredients.

1. For each root $i$, project the other points to its tangent plane and use complex coordinates $\xi_{ij}$ there. For angular order $k$, sum the nonnegative squares $\|\sum_{j\ne i}\xi_{ij}^k\phi_{ij,k}\|^2$. The vectors are linear combinations of Chebyshev polynomials on $[-1,b]$. At orders 0 through 3 append an indicator for membership in $A$ when the root is the pole, or for the endpoint being the pole when the root is ordinary. There are two banks of Gram matrices, with degree 9 at the pole and 10 elsewhere.
2. For every ordered pair $i,j$, the stationary identity
   $$
   \sum_{k\ne i}(t_{jk}-t_{ij}t_{ik})(2-2t_{ik})^{-3/2}=0
   $$
   follows by projecting the tangent force at $i$ onto $x_j$. Multiply it by a polynomial of $t_{ij}$ according to the ordered pair type. The term $k=j$ is included in the univariate pair budget.
3. For each Legendre order $\ell$, choose a positive semidefinite matrix on the classes $A,B,P$. The addition formula gives a nonnegative sum over all ordered pairs. Include both diagonal charges by assigning each label's diagonal evenly to its $N-1$ pairs. For pairs away from the pole, allocate the $BB$ baseline to the ordinary triples and allocate the difference for the actual pair type to the unique triple containing the pole. This is what permits one common inequality for ordinary triples. The polynomial $h$ shifts a share between those two allocations. For a pole pair the two share corrections are weighted by the opposite class counts with opposite signs, so the corrections sum to zero.

After subtracting the nonnegative sums from the energy and using the stationary identities, each residual depends on three products $u,v,t$. The exact checker verifies the polynomial lower bounds on the box intersected with $1+2uvt-u^2-v^2-t^2\ge0$. This extends the [N16 distinguished-vertex certificate](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/reduction/PROOF.md#5-a-certificate-with-one-distinguished-vertex) and uses the stationary correction from [N16's analytic argument](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/AnalyticArguments/analytic_arguments.tex). The [N15 degree argument](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/structure/README.md) used a link induction and angular information for degree seven.

## Exact replay

Run from this directory with Python, python-flint and a C++20 compiler supporting signed 128-bit integers. The saved JSON files suffice.

```sh
g++ -std=c++20 -O3 ../counts/ref/bern.cpp -o bern
python ../valence/check_degree.py ./bern ../valence/N17d3.json ../valence/N17d7.json ../valence/final3.json ../valence/final7.json
```

## Reproducing the search

The four `best-search-*.npz` files contain numerical proposals. Recreate dyadic JSON with NumPy and SciPy and check each file as above. The solver, the floating-point losses and the local optimizer are outside the exact checks.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for source in best-search-*.npz; do
    python ../valence/export.py "$source" "$source.json"
    python ../valence/check_degree.py ./bern "$source.json"
done
```

To repeat the two-stage numerical search in a separate directory, run the following from here. The first stage adds violated grid constraints. The second uses a constrained BFGS search in angular distances to propose additional constraints. The numerical results may vary with BLAS, compiler and platform.

```sh
mkdir -p rerun
g++ -std=c++20 -O3 -march=native -shared -fPIC min.cpp -o rerun/min.so
cd rerun
for d in 3 7; do
    python ../search.py 18 "$d" .37 .744 9 10 7 12 16 0 1 1 650 26
    python ../refine.py "search-18-$d-.37-.744-9-10-7-12-16-0-1-1.npz" 13
    python ../search.py 17 "$d" .35 .734 9 10 7 12 16 0 1 1 650 24
    python ../refine.py "search-17-$d-.35-.734-9-10-7-12-16-0-1-1.npz" 10
done
```

The arguments after $N,d,\theta,b$ specify the two kernel degrees, number of coefficients in the stationary multipliers, share degree, maximum Legendre order, exact-degree flag, two indicator extensions, initial sample count and iteration count. The code uses the [dense solver](../threepoint/dense.py) and [constrained search routines](../threepoint/slack.cpp).
