# Affine count certificates for eighteen points

The [separation](../separation/) and [crossing](../cross/) checks, together with the count bounds here, give **43 to 48 edges** at the contact threshold 0.37. The map is connected. Every face is a triangle or quadrilateral, with at most five quadrilaterals. The proof does not assume that all degrees are 4, 5 or 6.

Take a stationary configuration of 18 distinct unit vectors with Coulomb energy, counting unordered pairs once, at most 120.084467448. Assume all products of distinct vectors are at most 0.744, as in the separate [separation checks](../separation/). Define edges by product at least 0.37. The same calculation allows either designation at equality. Let \(m,T,d_i\) count edges, graph triangles and degrees respectively. Write

\[
W=\sum_i\binom{d_i}{2},\qquad H=T-2m+64,\qquad
V=W-10m+270=\sum_i\frac{(d_i-5)(d_i-6)}2.
\]

The first four checks in [replay.py](replay.py) give \(H\le0\), \(m\ge42\) and \(V\le6\). At \(m=47\) the stronger limit is \(V\le5\). At \(m=48\) it is \(V\le4\). These conclusions use neither planarity nor any degree bounds. [dH.json](certs/dH.json) even allows products up to 0.75. The other witnesses use 0.744.

## Using the noncrossing drawing

Draw edges by short great-circle arcs. Use the separate result that these do not cross. No third vertex lies inside an edge because \(2(0.744)^2-1<0.37\). No fourth vertex lies inside the short side of a triangle of contacts either. Indeed a point there is the normalization of a convex combination \(p\) of the three vertices. Its products with them average to \(\|p\|\), with the convex coefficients as weights. Yet \(\|p\|^2\ge(1+2\cdot0.37)/3>0.744^2\). Every triangle is therefore a face, and each edge has at most two common neighbors.

The bound \(V\le6\) implies minimum degree at least two by inspection. Boundary walks of a simple plane graph of minimum degree two have length at least three. A face of total length three is bounded by a triangle, and cannot be the long side of that triangle since the other vertices lie on that side. For \(c\) components and \(f=m-17+c\) faces Euler's formula gives
\[
H=4(c-1)+\sum_{F,\,|F|\ge4}(|F|-4).
\]
Thus \(H\le0\) forces connectivity and \(H=0\). There are \(48-m\) quadrilaterals. If every degree is 4, 5 or 6, then \(V=n_4\), the number of degree-four vertices. The following table records the integer bounds before the last check.

| Edges | 42 | 43 | 44 | 45 | 46 | 47 | 48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Quadrilaterals under the map hypothesis | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| Minimum V | 6 | 4 | 2 | 0 | 0 | 0 | 0 |
| Maximum V | 6 | 6 | 6 | 6 | 6 | 5 | 4 |

For the lower row of minima, \(V+2m-90=\sum_i(d_i-4)(d_i-5)/2\ge0\) by integrality. In particular at \(m=42\) each degree is 4 or 5, with six degree-four vertices. At \(m=43\) every degree is between 3 and 6 since any degree outside that range contributes at least 3 to the last sum.

In the remaining \(m=42\) case apply [widemd.json](certs/widemd.json) with \(H=0,V=6\). It uses the now established bounds \(4\le d_i\le5\) and at most two common neighbors for edges. It forces the energy to exceed the stated ceiling by more than 0.000099. This excludes the first column.

## Supplementary filters after enumeration

The last three witnesses add restrictions to the preceding bounds. The table above deliberately retains the original ceiling of 6 at 46 edges so the enumeration can be replayed as run.

* [widev.json](certs/widev.json) gives **V at most 5 at 46 edges**, using \(H=0\).
* [H39_2.json](certs/H39_2.json) independently gives \(H\le0\) at threshold 0.39 without any geometric or degree hypotheses.
* [H40_2.json](certs/H40_2.json) gives \(H\le0\) at threshold 0.40. The graph at 0.40 is a subgraph of that at 0.37. Hence \(m\le48\) and \(W\le216\), since \(V\le6\) at 0.37. This gives \(0\le V\le486-10m\) at 0.40. A positive integer \(H\) would satisfy \(H\ge\max(1,64-2m)\) since \(T\ge0\). Substitution into the verified inequality for each possible \(m\) gives a contradiction.

Deleting one edge changes \(H\) by two minus its current number of common neighbors. At 0.37 each edge has at most two, and this remains true under deletions. Thus \(H\) starts at zero and cannot decrease. Since the final value at 0.40 is at most zero, **all thresholds from 0.37 through 0.40 have H equal to zero**. At the endpoint we may also delete the edges with product exactly 0.40. Consequently every edge of the original map with product at most 0.40 borders two triangles, and no two such edges lie in a common triangle. In particular every edge bordering a quadrilateral has product strictly above 0.40.

## Replaying the proof

In this directory run the following with a C++20 compiler and Python with python-flint and assertions enabled.

```sh
g++ -std=c++20 -O3 ref/bern.cpp -o bern
python replay.py ./bern
python compare17.py ./bern
```

The check first normalizes the rational decimal coordinates of [the competitor](../N18/points.txt) and proves its energy is below the stated ceiling by integer square-root bounds. It then verifies the five original certificates and the three supplementary certificates with exact arithmetic. For speed the script permits a small initial rational per-triple loss and deducts it in full when computing the bound. Any further subdivision loss is also deducted. For a single witness without the initial allowance run `python verify.py ./bern certs/hv.json`. Values printed as decimals are for inspection. The tests in the replay script use rational comparisons. The calculation does not establish a global minimizer or prove a drawing lemma.

The companion [N17 replay](compare17.py) works at threshold 0.35 with product cap 0.734 and ceiling 106.050404829. For stationary configurations in this sublevel it gives \(m\ge39\), \(T-2m+60\le1\), and \(W-10m+255\le9\). The [N18 replay log](replay.txt) and [N17 replay log](compare17.txt) include the parameters and results.

Four previous trial bounds are retained for comparison. These can be checked separately. The first uses threshold 0.38, the second additionally assumes degrees 4 through 6 and at most two common neighbors per edge, and the third gives the earlier N17 bound \(V\le10\).

```sh
python verify.py ./bern certs/cm.json certs/cvm.json
python verify.py ./bern certs/bH.json
python verify.py ./bern certs/n17v.json
```

## Identity and provenance

The checker implements [the N16 one-class bounds, sections 2, 4 and 5](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds/README.md) with 16 triples per edge and 816 triples in all. In [ref](ref/) the files `check.py`, `initial.py`, `bern.cpp` are copies of [N16's degree verifier files](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/reduction/degree) and the other three files are copied from [N16's smaller bounds](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds). [verify.py](verify.py) supplies the variable product intervals, counts and ceilings.

For a triple with \(j\) edges, the additional scalar terms in its tested residual are
\[
a\,j/16+b\,1_{j=3}+c\,\binom j2+d/816-C.
\]
Summing counts each edge 16 times and each unordered adjacent edge pair once. The other terms consist of the potential, stationary tangent-force identities, negatives of root kernel squares and zonal sums, as in the N16 proof. With per-triple loss \(\epsilon\) and zonal weights \(z_l\), this yields
\[
E+a m+b T+c W+d\ge816(C-\epsilon)-18\sum_l z_l.
\]
The first four certificates have an empty list of local degree and common-neighbor multipliers. In the fifth certificate the extra terms are subtracted nonnegative polynomial weights on each pair \(uv\) times \(d_u+d_v-8\), \(10-d_u-d_v\), or on edges only, \(2-|N(u)\cap N(v)|\), split across the triples containing this pair as in the N16 argument. Substituting \(H,V\) and the energy ceiling gives each rational half-plane checked by the script. The product intervals include endpoints, and each determinant-constrained box is verified by dyadic Bernstein subdivision.

For the supplementary checks `widev` and `H40_2` we retain four losses \(L_j\), one for each number \(j\) of contact edges in a triple. The numbers of such triples in order \(0,1,2,3\) are
\[
(816-16m+W-T,\quad16m-2W+3T,\quad W-3T,\quad T).
\]
This follows by counting triples, edge incidences, adjacent edge pairs, and triangles. In place of \(816\epsilon\) the checker deducts the dot product of these multiplicities with the four losses. The result is still affine in \(m,T,W\).

## Discovery

The exploratory code is independent of the checker. [search.py](search.py) uses the split radial features of [the N15 count search](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/structural12/generate_counts.py) and a dense conic solver adapted from [the three-point experiment](../threepoint/dense.py). [mine.py](mine.py) seeds a numerical minimization over triples in angular coordinates, where the three triangle inequalities and the perimeter limit are linear. The solver optimizes a statistic with the energy ceiling as a variable nonnegative multiplier. [export.py](export.py) rescales and rounds the factors to dyadics.

For a fresh, potentially different witness, install NumPy and SciPy in the search environment, then run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -std=c++20 -O3 -march=native -ffast-math -shared -fPIC mine.cpp -o minelib.so
python search.py 18 .37 .744 12 v 0 28 trial
python export.py trial.npz
python verify.py ./bern trial.json
```

Only the independent replay of the saved exact factors is evidence for the stated inequalities. Solver settings and the choice of cutting planes can affect newly generated witnesses.

The optional [adaptive search](adaptive.py) varies coefficients of \(H,V,m\) in the sampled problem. For example, the following commands reproduce the search settings for the final 42-edge branch and the supplementary bound at 46 edges. They use a larger radial basis. The 42-edge branch sets the local degree upper bound to five.

```sh
COUNT_WIDE=1 COUNT_MAX_DEGREE=5 python adaptive.py 18 .37 .744 12 4 7 28 trial42 flex
COUNT_WIDE=1 python adaptive.py 18 .37 .744 12 0 7 28 trial46 v
```
