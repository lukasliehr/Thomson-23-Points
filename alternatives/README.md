# Two necessary edge cuts for the N23 hull

**Verified.** Assume the [hull hypotheses](../HULL.md), including stationarity and \(E\le U=203.930190663\). A realization of graph 744 must have a hull edge with product below .520. A realization of graph 486 must have one below .545. Indices start at zero in [min5.g6](../maps/min5.g6).

| Hull | Extra hypothesis in the exclusion | Lower bound, rounded down | Pair boxes | Face boxes |
|---|---|---:|---:|---:|
| [744](t520.json) | Every hull edge has \(t\ge.520\) | [203.93041703409](proof520.log) | 56,546 | 292,907 |
| [486](f545.json) | Every hull edge has \(t\ge.545\) | [203.93021560334](fine545.log) | 138,362 | 458,195 |

Both inequalities contradict the ceiling. The 744 cut permits an arbitrary set of weak edges between .520 and .530. The 486 cut leaves open even part of the all-contact cell. **The two full hull cells remain open.**

## Proof

Let \(a\) be the lower edge threshold in the table and \(b=.808\). The extra assumption implies a better nonedge cap
\[
 c=\min(.530,\max(.501,1.032-a)).
\]
Indeed a nonedge arc with product above \(c\) must cross a triangulation edge. Its interior contains no label, since a normalized convex combination of the endpoints would have average product with them at least \(\sqrt{(1+c)/2}>b\). Nor can it overlap an edge, whose interior likewise contains no label. It cannot be wholly inside a triangular face since its endpoints are nonadjacent. The [mixed crossing exclusion](../anchored/README.md) now gives a contradiction.

With no common neighbors, the cap improves further to \(b+c-1\). Otherwise, for a pair \(x,y\) with \(t>b+c-1\), every other \(z\) satisfies \((x+y)\cdot z < b+c<1+t\). Here at least one of the pairs with \(z\) is a nonedge. The midpoint direction would expose \(xy\) as a hull edge. With exactly one common neighbor take the lesser of \(c\) and .515, using the [two-blocker test](../HULL.md). With \(m>0\) common neighbors the lower endpoint \(2ma^2/(1+(m-1)b)-1\) follows by Cauchy–Schwarz. This gives nonedge upper endpoints .320, .512, .512 for graph 744 and .309, .501, .501 for graph 486, ordered by 0, 1, 2 common neighbors. All intervals are checked closed.

Apply the [angular comparison](../maps/README.md) with six Legendre matrices and a polynomial at each face-edge incidence. Every triangle is facial in these two triangulations. Hence the angles close at each vertex. Averaging over the verified group of graph permutations gives identical marginal laws for each pair orbit without requiring a symmetric realization. A transfer \(B_{Fe}\) enters the corresponding face positively and the corresponding pair negatively. The two averages cancel exactly.

The [checker](verify.py) reconstructs the orbits and checks the matrices by integer Bareiss elimination. Matrix, angle and incidence coefficients are in units of \(10^{-12}\). The five incidence coefficients multiply powers one through five of \((t-.64)/.17\). The checker translates to the centered edge coordinate by ball arithmetic. Each integer floor is in units of \(10^{-9}\). The command-line deductions are in millionths and are converted exactly to integer nanounits. The checker verifies the resulting floors separately by the one- and three-variable derivative tests in [angle_check.py](../maps/angle_check.py). No sampled grid, positive-definiteness tolerance or solver output enters acceptance. The search field `Q` is unused in these witnesses.

## What the full hull tests show

Here all edge products may be as low as .3122. The tests use the original nonedge upper bounds .338, .515 and .530. They predate the [additional distance bounds](../distances/README.md). [solver.py](solver.py) uses the labelled Legendre matrices through degree six, the full face angle sums, equality of incident one-dimensional marginals, and the convex hinge condition conditioned on each sampled edge value. A triangular sample with Gram matrix \(G\) must have positive determinant and \(\det(G-.81^2\mathbf1\mathbf1^\top)\ge0\), up to a numerical tolerance.

The strongest tested small lift links two kinds of local Gram matrices. For an oriented hinge \(ij,k,l\) put \(s=t_{ij}\), \(R=\sqrt{(1+s)/2}\) and \(Q=\sqrt{(1-s)/2}\). In the frame along \(x_i+x_j,x_i-x_j,x_i\times x_j\), write the two opposite vertices as \(X,Y\). Their first two coordinates are \((t_{ik}+t_{jk})/(2R),(t_{ik}-t_{jk})/(2Q)\) and similarly for \(l\). Their third coordinates have opposite signs. The frame is left-handed.

1. [second.py](second.py) imposes a \(7\times7\) PSD matrix for the conditional second moments of \((1,X,Y)\) at each \(s\), weighted by its marginal mass. Each diagonal block is a face expectation. The trace of the cross block is the conditional integral of \(t_{kl}\), which has the same marginal as the corresponding labelled nonedge. This enforces the opposite-product identity in the mean at each \(s\).
2. In [joint.py](joint.py), at a vertex \(i\) of degree \(d\) make a scalar vector of a constant, the \(d\) consecutive angles minus \(2\pi/d\), and the \(d\) spoke products. Its second moment is PSD and the sum of its angle rows vanishes. The complex tangent Gram on the neighbors is PSD as well, with entries \(t_{jk}-t_{ij}t_{ik}+\mathrm i\det(x_i,x_j,x_k)\). Terms from consecutive neighbors are face expectations. For neighbors two steps apart, the common intermediate spoke defines a hinge. Its cross block gives both the spoke product moment and the oriented determinant by bilinearity. The minus sign from the left-handed frame matters. [test_frames.py](test_frames.py) checks this indexing on [test embeddings](test_frames.log).
3. This approach has an advantage over a five-dimensional hinge grid. All nontrivial face costs in a dual comparison still have only three variables, apart from the two-dimensional coupling of the edge and opposite product. A continuum proof would have to interpolate the conditional PSD multipliers in the common edge variable, maintain their signs and enforce cancellation of all free moments. That step is open.

The following numbers are sampled objectives minus \(U\). Clarabel reported `AlmostSolved`. A positive entry is not an exclusion. The grid sizes count samples per edge and per nonedge.

| Graph | Coarse | Refined | Finer |
|---|---:|---:|---:|
| 744 | [13/55, +.009028](link13.log) | [17/70, +.000723](link17.log) | [20/85, −.007693](link20.log) |
| 486 | [13/55, +.001988](link486.log) | [15/65, −.005831](link486b.log) | — |

The [explicit five-edge model](hinge.py) at 10/55 on 744 gave [+.04613](hinge42.log) in 264 seconds. It uses exact opposite products at grid points, matching four opposite moments and seven moments on each side per \(s\). The grid is too coarse to use this result as a forecast. An [86-vector lift](lift.py) with all positions and oriented edge cross products gave [−.01454](lift1.log) versus [−.01678](nolift.log) before the lift at 13/55. These experiments provide no reliable extrapolation to a complete one-day run.

## Reproduction

From the project root run `bash alternatives/check.sh`. It needs Python with assertions and python-flint, plus the original maps files. The [verified log](verified.log) covers both cuts. Additional earlier certificates without the improved nonedge cap are [r521](r521.json) and [r550](r550.json). The respective arguments for `verify.py` are `r521.json 45 2` and `r550.json 30 2`.

The following optional numerical commands run from `alternatives` with NumPy, SciPy and Clarabel. They do not form part of either proof. Mode 3091 selects both conditional and star moment matrices. Mode 42 selects the explicit sampled hinge. In early logs the mode printed by the program was the residual mode after attaching modules. The current program prints the mode supplied on the command line.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B test_frames.py
python -B solver.py 744 20 85 0 0 3091
python -B solver.py 486 15 65 0 0 3091
python -B solver.py 744 10 55 0 0 42
python -B refine.py 744 .520 15 new744
python -B refine.py 486 .545 10 temp486
python -B tighten.py temp486 .545 new486
```

The angular searches use adaptive point exchange. New floating-point searches may give different witness proposals. The raw [486 proposal](t545.json) missed a face minimum and does not pass verification. The accepted [486 witness](f545.json) uses the same matrices with floors recomputed on a denser set of candidate minima and checked over the entire domains.

