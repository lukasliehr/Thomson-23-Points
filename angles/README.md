# Angular corrections for the broad hull search

The final exclusions are **1,984 of 2,418 degree-4–6 triangulations** and **1,563 of 1,893 admissible minimum-degree-five triangulations**. See [the verified residual list](remaining.csv).

The [hull bounds](../HULL.md) give product cap .808 and covering height .81. Under these assumptions the three new corrections below work on **every triangulation of the hull**, including flat facets and insertions at degree-three vertices. They use degree-six edge polynomials and a graph constant. The expensive three-variable checks are shared across all graphs.

## Fastest application

For an edge product $t$ put $x=(t-.56)/.26$. In the usual Legendre pair bound add $C(t)$ to $f(t)$ on the 63 hull edges. The constant term and coefficients of $T_1(x),\ldots,T_6(x)$ in [the main rule](peak.json) are
$$
10^{-12}\left(\frac{35858348318}{3},-71297501024,-25660208662,-13558110818,-5165439614,-605689856,-1595398710\right).
$$
Rounding the first numerator after division down to 11952782772 is safe. Use multiplier 1. Every fixed nonnegative multiplier is valid since $\sum_{e\in T} C(t_e)<0$. On a reduced core this correction must count the actual 63 edges after insertions. For an ambiguous pair take the minimum over the two edge designations, with the correction on the edge alternative.

[The other two rules](corrections.hpp) use vertex colors chosen by clipping each degree to $4,5,6$ for `low` or to $5,6,7$ for `high`. For edge $ij$ with opposite vertices $k,l$, call `n23_angles::low.edge(di,dj,dk,dl,out)`. The seven signed 64-bit integers in `out` give the edge correction scaled by $3\cdot10^{12}$. Add $2\pi/(420\cdot10^{12})$ times the sum of `n23_angles::low.offset(di)` over all vertices to the lower bound. The same interface works for `high`. The two opposite labels must come from the **two incident faces**. An edge of a separating triangle can have other common neighbors.

## Why this works

Use the [signed hinge argument](../faces/README.md) with $J_e=(1+t_e-t_f-t_g)/D$ in one face, where $D>0$ is its scalar triple product and $f,g$ are the other sides. For fixed colors $c_i$ define the reference angle $a_c=2\pi/c$. For every face of colors $(c_0,c_1,c_2)$ let $t_i$ denote the side product opposite $i$ and $\alpha_i$ its angle. The [Arb check](anglecheck.py) proves
$$
\sum_{i=0}^2 \left[\lambda_{c_i}(\alpha_i-a_{c_i})
-H_{c_jc_k}(t_i)J_i-B_{c_jc_k\mid c_i}(x(t_i))\right]>L_{c_0c_1c_2}
$$
where $i,j,k$ vary cyclically. In [low](low.json) and [high](high.json), all entries except color labels and the shape name have scale $10^{-12}$. The tuples of two or three colors are sorted with repeats and numbered in lexicographic order from zero. The six entries of a row of `B` are Chebyshev coefficients for orders 1 through 6. The row index is the endpoint pair index times the number of colors plus the index of the opposite color within the palette. The entries of `floors` are the $L$ values.

For $y=(.808-t)/.4958$ the six entries of `H` multiply $y^2,y^4$ and
$$
 \left(\frac{\max(0,k-t)}{k-.3122}\right)^2,\qquad k=.47,.51,.56,.63.
$$
This makes the hinge weights nonnegative, with a continuous first derivative even at a cut. Giving both sides of each hinge the same weight allows their sum to be dropped. All angles at a vertex sum to $2\pi$. Consequently
$$
\sum_{ij\in T} C_{ij}(t_{ij})+
2\pi\sum_i\lambda_{c_i}(d_i/c_i-1)<0,
\qquad
C_{ij}=\sum_{ijk\text{ facial}}(B_{c_ic_j\mid c_k}+L_{c_ic_jc_k}/3).
$$
The identity holds for any assigned colors from the palette, including clipped degrees. In [peak](peak.json) the single dummy color 0 means $a_0=23\pi/63$. There are 126 corners, so its graph constant vanishes. The earlier [anonymous](anon.json) and [degree-dependent](deg.json) variants use $1,y,y^2,y^4,y^7,y^{10}$ instead of the truncated powers.

For a core with optional insertions one can keep the core colors fixed. Assign a fixed color to each inserted label. Selecting a face changes only the three incidences on its boundary, the six incidences on its spokes and the constant terms for its three corners and the new point. The disjoint rim theorem makes those changes additive. This observation is independent of the two graph experiments here.

## Verification

Run `bash angles/replay.sh` from the project root using Python 3, NumPy, python-flint and a C++20 compiler supporting signed 128-bit integers. The default is four workers for the angle bounds. Use `JOBS=1` for one process. `N23_BASE` can point at an extracted copy of the original research package. [The replay](replay.log) also checks the header byte-for-byte and compares every degree lookup for $d=3,\ldots,8$ against the exact Python coefficients.

The angular checker uses the circumference parameterization of [the original face test](../faces/README.md). At equal colors it places the two identical colors in the last two positions and uses half the symmetric interval. Otherwise it checks the full interval. In the derivative of the angular sum with respect to the side product $t_i$, write $a=t_i,u=t_j,v=t_k$. Multiplication by $D$ gives
$$
-\lambda_i\frac{1+a-u-v}{1+a}
 +(\lambda_j-\lambda_i)\frac{v-au}{1-a^2}
 +(\lambda_k-\lambda_i)\frac{u-av}{1-a^2}.
$$
The remaining derivatives use $J_i=\cot A_i/d_f$ and the chain rule, where $A_i$ is the Euclidean face angle and $d_f$ is plane distance. A sign-definite partial derivative moves the minimum to one endpoint. Otherwise its magnitude times the coordinate radius bounds the error around the selected center. A nonfinite enclosure requires subdivision. Both children are checked using independent copies of the radii.

[The graph checker](exact.py) reads the same two graph files as [the earlier family test](../experiments/families.py), using its maximum-degree-eight and two-common-neighbors-per-edge filter. It checks each nonblank row against the entire closed product intervals by the [fixed-point verifier](../experiments/verify23.cpp) with 32 chord panels. The constant part of each Bernstein ratio is rounded down separately for the original kernel and the angular correction. Their sum is bounded by the same $2^{28}$ magnitude test. Every nonblank witness exceeds $203.930190663$. Each file has one record of 1565 bytes per graph after filtering. Byte zero selects peak, low or high in this order, with 255 for an unresolved graph. The rest holds the signed 16-bit factors. Generation uses the same three iteration budgets 148, 280 and 370 as the earlier comparison.

| Family | Earlier | Peak alone | With low and high |
|---|---:|---:|---:|
| [4–6](small-final.log) | 537 | 1,793 | 1,962 of 2,418 |
| [Minimum 5](min5-final.log) | 612 | 1,493 | 1,557 of 1,893 |

Before the supplemental passes, the two families already overlap in 45 graphs. Relabeling changes numerical proposal quality. The first list excludes five of these and the second excludes six. These are exclusions of whole triangulation cells without separating the weak edges. They do not prove that the remaining cells contain a minimizer.

## Numerical discovery

[The fit](cutfit.py) optimizes one family of angular functions simultaneously with different low-rank Legendre factors for several training maps. The objective uses smooth minima on sampled faces and a quadratic simplex approximation on sampled pairs. The active face set grows during the solve. This avoids treating a setup fitted only to the trial points as optimal for inconsistent pair marginals. [The rounding step](roundcut.py) uses a new face grid and local minimization to propose floors. No sampled comparison enters the proof.

In a scratch directory with the Python files from this folder, export `src` equal to the original project root and set BLAS and OMP thread counts to one. For new proposals install SciPy as well. The following settings produced the final three rules. Compiler and optimizer differences can change the proposed files.

~~~bash
python3 build.py
SHARED=1 SEED=12 BSCALE=.008 python3 cutfit.py min5 ac.json 6 5 9
SEED=12 BSCALE=.008 python3 cutfit.py small lo.json 2 6 9
SEED=12 BSCALE=.008 python3 cutfit.py min5 hi.json 7 6 9
python3 roundcut.py ac.json peak.json .000025
python3 roundcut.py lo.json low.json .000035
python3 roundcut.py hi.json high.json .000035
python3 replay_angles.py 4 peak.json low.json high.json
python3 solve.py small small-final.xz 4 peak.json low.json high.json
python3 solve.py min5 min5-final.xz 4 peak.json low.json high.json
~~~

Additional tests learned colors from a smoothed graph Laplacian and tried lower bounds on opposite-pair chord lengths by adding the two normal projections at a hinge. Neither improved the first-pass results enough to justify an additional rule. The limits of the approach are most visible on the 45 five-six triangulations.

## Supplemental pass on the remaining graphs

The [stronger nonedge bounds](../distances/STRONG.md) provide a second test with the same three certified angular rules. For a pair outside the triangulation having zero or one common hull neighbor, respectively, use the upper endpoint .105 or .460. A pair with one common neighbor cannot be opposite across a hull edge, since that would give two common neighbors. All other domains are unchanged.

Use `bash distances/strong.sh` and `bash distances/paths.sh` for the extra hypotheses. Then run `bash angles/replay.sh` and `bash angles/replay-extra.sh`. The latter checks [additional witnesses](supplement.py) in exactly the order of the baseline records marked 255. This gives another 16 exclusions on the [first list](small-extra.log) and six on the [second list](min5-extra.log), reaching 1,978 and 1,563 respectively.

The [last pass](path_extra.py) applies the [graph-distance estimates](../distances/PATHS.md) to unresolved rows. For a nonedge with no common neighbors, $(A^3)_{ij}=1$ implies a unique length-three path, so use upper endpoint zero. If $(A^3)_{ij}=0$, the distance is at least four and the upper endpoint is $-.259$. When also $(A^4)_{ij}=0$, use $-.690$. If in addition $(A^5)_{ij}=0$, use $-.950$. The two corrections in this last pass are peak and low, in this order. The file `paths.xz` concatenates residual rows for small and then min5. The complete supplemental replay rebuilds the [remaining list](remaining.csv). Each listed row contains a zero-based index in the original graph6 file and the graph6 encoding itself. The score for a group of rows still depends on whether the corresponding triangulations cover all required cases.

For a fresh conditional search after building the numerical oracle, run `python3 supplement.py small 2` and `python3 supplement.py min5 2` in a scratch directory with the final witness archives and the three JSON certificates. Then run `python3 path_extra.py 4` for the final search. A new search can yield different proposals.

[The complete supplemental log](replay-extra.log) adds six first-list exclusions and zero second-list exclusions in the path test. The final figures are **1,984 of 2,418** and **1,563 of 1,893**. The [overlap audit](overlap.py) verifies the 45 relabelings explicitly. The same 39 of these remain unresolved on both lists. Thus the 764 remaining records represent **725 distinct cases**, assuming the original map lists contain no internal duplicates. Among the unresolved cases are the candidate at index 600 and the comparison graphs 486 and 744 on the second list. These results concern two restricted families. They do not settle the other degree patterns or give a bound for the full solution time.
