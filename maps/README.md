# N23 maps and an angular exclusion

**One graph separates two proof methods.** In [min5.g6](min5.g6), graph 744 is a noncandidate triangulation with twelve degree-five and eleven degree-six vertices. Indices are zero-based. Under the contact threshold \(a=.53\) and pair cap \(b=.816\), its energy is **strictly above \(203.93440326323945\)**. A labelled Legendre bound on the same pair intervals cannot reach the trial ceiling \(U=203.930190663\), even with unlimited degree. The successful bound uses angle sums at the vertices and degree-five polynomials that cancel between edges and faces.

Run `bash replay.sh compact` in this directory with Python and python-flint. [The compact proof](proof.log) checks 43,314 one-dimensional boxes and 121,205 face boxes in about four seconds on the test host. It checks one graph, with no division into separate configuration cells. [The obstruction](tight.json) is independently checked with Python integer arithmetic. Neither result requires the planar generator's completeness.

## Why the angles are available

Write \(t_{ij}=x_i\cdot x_j\) and \(f(t)=(2-2t)^{-1/2}\). Edges have \(a\le t\le b\), nonedges \(t\le a\). If a nonedge has \(m>0\) common neighbors then
\[
 t\ge 2ma^2/(1+(m-1)b)-1
\]
by applying Cauchy–Schwarz to the sum of its endpoints and the sum of their common neighbors. These are all the pair intervals used for the angular proof.

[The graph checker](obstruction.py) verifies connectedness and that every vertex link is a cycle of length five or six. Thus no four-clique occurs. Following the [N18 geometry argument](../references/study/geometry/README.md), no additional point can lie in a small contact triangle or on a contact edge. Indeed the norm of every convex combination of the three vertices is at least \(\sqrt{(1+2a)/3}>b\), whereas its normalization, if an additional point, would have product at most \(b\) with the combination.

Two crossing arcs give a positive dependence between their endpoint pairs, with alternating signs in cyclic order. If a side product is at most \(a\), the signed Gram form on nonnegative weights dominates the form with first row \((1,-a,a,-b)\) and remaining rows \((-a,1,-b,a),(a,-b,1,-b),(-b,a,-b,1)\). This latter matrix is positive definite by the symmetric and antisymmetric two-by-two blocks, since
\[
 (1-a)(1-b)>(b-a)^2,\qquad(1+a)(1+b)>(a+b)^2.
\]
Thus any crossing would need a four-clique. The 63-edge spherical drawing is a triangulation, and each of the 42 graph triangles is empty on its small side. The incident spherical angles at every vertex sum to \(2\pi\).

## The labelled angular certificate

Let \(G\) be the verified four-element permutation group in [angle_check.py](angle_check.py). Use \(p\) for an unordered pair orbit, \(F\) for a face orbit, and \(i_0,i_1,i_2\) for the vertices of a chosen face representative. The edge opposite \(i_k\) belongs to pair orbit \(p(F,k)\). The witness [fa22t.json](fa22t.json) gives six PSD matrices \(Z_\ell\), vertex weights \(\lambda_i\) constant on vertex orbits, and polynomials \(B_{Fk}\) of degree at most five. These coefficients are integers scaled by \(10^{-12}\). Write \(x(t)=(t-.673)/.143\).

For each pair orbit use the univariate function
\[
 H_p(t)=|p| f(t)-2\sum_{\ell=1}^6 P_\ell(t)\!\!\sum_{ij\in p}(Z_\ell)_{ij}
 -\sum_{F,k:\,p(F,k)=p} B_{Fk}(x(t)).
\]
For each face orbit put \(u_k=t_{i_j i_h}\) opposite vertex \(i_k\), with \(j,h\) the other indices. Use
\[
 \alpha_k(u)=\arccos\frac{u_k-u_ju_h}{\sqrt{(1-u_j^2)(1-u_h^2)}},
 \qquad
 J_F(u)=\sum_{k=0}^2\big[B_{Fk}(x(u_k))+|F|\lambda_{i_k}\alpha_k(u)\big].
\]
Then
\[
 E\ \ge\ -\sum_\ell\operatorname{tr} Z_\ell-2\pi\sum_i\lambda_i
 +\sum_p\min_{I_p} H_p+\sum_F\min_{[a,b]^3}J_F.
\]

To prove it, average over the relabelings in \(G\) of an arbitrary configuration. Every representative pair is then uniform on its orbit. Every representative face is uniform on its face orbit, including the case of a nontrivial stabilizer. The polynomial contributions cancel in expectation one incidence at a time. The angles contribute \(2\pi\sum_i\lambda_i\). The addition formula gives \([P_\ell(t_{ij})]\succeq0\), so subtracting the full inner product with each \(Z_\ell\) gives a lower bound. Passing to the independent minima proves the display. This averaging **does not impose symmetry on a competitor**.

The checker verifies positive definiteness by integer Bareiss elimination, validates all orbits and uses 80-bit Arb balls on the closed intervals. For \(D=1+2uvw-u^2-v^2-w^2\), the derivative in \(u\) of \(\sum L_i\alpha_i\), with \(u\) opposite corner 0, is
\[
 \frac{1}{\sqrt D}\left[
 -L_0+\frac{L_1(w-uv)+L_2(v-uw)}{1-u^2}\right].
\]
The implementation collects the common \(L_0\) terms to tighten interval evaluation. Boxes without a positive determinant enclosure are subdivided. A fixed derivative sign moves a minimum to the appropriate endpoint. The remaining coordinates use the center value minus the sum of derivative magnitude bounds times radii. Any unresolved box must have both children verified. The claimed floors in the file are reduced by \(4\cdot10^{-6}\) per pair orbit and \(120\cdot10^{-6}\) per face orbit before checking. Only the verified lower endpoints enter the final bound. A [cross-check](cross-check.log) at 110 bits used the displayed derivative directly, before collecting terms, with the same conclusion.

## Why more Legendre degrees cannot replace the angular step

[obstruction.py](obstruction.py) verifies [tight.json](tight.json), a rational probability distribution of chord lengths for each pair on graph 744. It checks even stronger inputs, edges in \((.55,.79)\), nonedges below .44, nonedges with zero or one common neighbor below −.10 or .30 respectively, and the same Cauchy lower bounds computed at .55 and .79. Each mass has denominator \(10^{11}\) and each chord is \(k/1000\). The sum of expected pair energies is **below 203.910084723764**.

For every \(\ell\ge1\) the matrix with diagonal one and off-diagonal entries \(\mathbb E P_\ell(t_{ij})\) is PSD. Consequently any single-box labelled PSD bound of the form above with the angles and transfers removed is at most the sum of these expectations. No joint distribution or actual points need exist. The obstruction leaves subdivision, higher-point inequalities, stationarity and more restrictive pair boxes available.

Here is the all-degrees check. At fixed \(t\) define
\[
 \|(y,z)\|_t^2=y^2+(z-ty)^2/(1-t^2).
\]
The Legendre update sends \((y,z)\) to \((ty-\ell(z-ty)/(\ell+1),y)\) and cannot increase this norm. All atoms have \(1-t^2\ge .01\). Iterating the recurrence in units of \(2^{-55}\), each floor incurs norm error at most ten units. The cumulative error is at most \(10\ell\) units. Through degree 430, the checker subtracts the worst row-sum error from the diagonal and proves positivity by exact Bareiss elimination. At degree 431 it bounds the norm for each atom including this accumulated error. The corresponding weighted absolute row sums are below one, giving diagonal dominance for **all** subsequent degrees. Degree zero is immediate.

## Map counts and conditional exclusions

The [count script](count.sh) uses the [study copy of plantri 5.8](../references/study/census/plantri58.tar.gz), counting up to relabeling and reflection. In [degrees.c](degrees.c), \(s=\sum_v(d_v-6)_+\). During plantri's minimum-degree-four generation, a four- or S-extension never decreases \(s\) and a five-extension can decrease it by at most one. A degree can fall by at most one per added vertex. These justify the only effective early pruning here. The optional degree-four-count filter is inactive. [census.py](census.py) independently tallies the output and checks the graph of [the study's normalized trial](points.txt) at index 600 by exact adjacency bijections.

| Family | Total | With a separating triangle |
|---|---:|---:|
| Minimum degree 4, \(s=0\) | 2,418 | 0 |
| Minimum degree 4, \(s=1\) | 50,252 | 59 |
| Minimum degree 4, \(s=2\) | 546,758 | 4,740 |

See [degree breakdown](counts23.csv) and [audit](audit.log). A separating triangle occurs exactly when an edge has more than two common neighbors. Minimum degree five alone allows 2,070 triangulations or 36,291 simple 3-connected polyhedra. Among the triangulations 45 have maximum degree six, the duals of 42-vertex fullerenes. The generator's guide reports 12,941,995,397 triangulations of minimum degree four before the \(s\) filter. These counts rely on generator coverage.

The [degree-six zonal replay](full-replay.log) applies the [N18 fixed-point check](../references/study/zonal/README.md) with \(N=23\) to whole boxes. At .53/.816 it excludes 2,014 of 2,418 degree-4–6 triangulations and 1,859 of 2,070 minimum-degree-five triangulations. **These populations overlap.** Seven of the 45 fullerenes pass the simple exclusion. The angular check adds graph 744. With the much stronger unproved restrictions of edges in [.60,.78], nonedges at most .33 and zero/one common-neighbor caps −.30/.20, the pair test alone excludes 44 of 45, leaving the candidate.

Neither the degree restrictions nor the condition that all 63 edges are contacts has been proved for arbitrary minimizers. In particular a Delaunay triangulation can contain weak edges. Substituting it for the threshold graph would invalidate these exclusions without new bounds. If the empty-cap altitude is at least \(c\), a hull triangle has edge products at least \(2c^2-1\) and \(\det(M-c^2\mathbf 1\mathbf 1^\top)\ge0\) for its Gram matrix \(M\), since orthogonal projection away from its unit normal leaves a PSD matrix. [delaunay.py](delaunay.py) samples this broader relaxation separately. Its [finite-grid margins](delaunay.log) on graph 744 at nonedge cap .547 are −.12489, −.06471 and −.03319 for altitudes .81, .84 and .85 respectively. These are exploratory parameter choices.

## Numerical diagnostics and replay

[The candidate sample](candidate18.log) includes the trial atom in each pair orbit. At 18 edge and 80 nonedge atoms, the numerical deficit relative to \(U\) is .11201 for pair degree six, .01833 with face distributions matching each edge marginal and satisfying angular sums, and .01823 at angular degree eight. With a penalty \(-.001\sum_{i<j}(t_{ij}-t^*_{ij})^2\) at degree eight the deficit is .01955. The solver returned `AlmostSolved`. These are finite-grid diagnostics only. The coarser [12/55 sample](candidate.log) gives different numbers. At especially tight intervals [one sampled objective](candtight.log) even slightly exceeds the included trial, illustrating the solver tolerance. None gives a bound for the candidate.

Graph 486 is a useful stress test. Its sampled angular margin drops from [+.002010 at 12/55](more486.log) to [−.002649 at 17/80](more486fine.log). Graph 1049 retains +.005732 at 17/80 and [graph 130](more130fine.log) retains +.004551 at 16/70. The latter two still need continuous verification. [diagnostics.sh](diagnostics.sh) repeats the main numerical tests.

On Worldstream this directory was `/home/lukas/N23-route/maps`, with `export PATH=$HOME/N16/env/py/bin:$PATH`. Searches ran with one BLAS thread. The compact replay uses Python 3.12 and python-flint 0.8. The extended replay adds NumPy, GCC/G++ and the three study files `fast16.cpp`, `minimum16.cpp` and `table.py`, found in `../references/study/zonal` or via `ZONAL_SOURCE`. The original host has exact copies in the working directory, so use `ZONAL_SOURCE=. bash replay.sh` there. Recounting creates intermediate files, use a scratch copy if desired.

```bash
bash replay.sh compact
bash replay.sh
tmp=$(mktemp -d)
tar -xzf ../references/study/census/plantri58.tar.gz -C "$tmp"
PLANTRI="$tmp/plantri58/plantri.c" bash count.sh
```

The numerical generators use SciPy and Clarabel. [angle_search.py](angle_search.py) replaces full face-to-edge marginal equality by moment equality through degree five. [angle_targets.py](angle_targets.py) proposes floors from approximate minima. These programs are unnecessary for verification. A fresh search can give different factors or require new target tolerances.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -B angle_search.py 22 140 5 new
python -B angle_targets.py new
python -B angle_check.py newt.json
python -B candidate.py 18 80
python -B delaunay.py
```

