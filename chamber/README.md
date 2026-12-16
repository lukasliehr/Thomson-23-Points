# A larger region for the candidate triangulation

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

**Seventeen exterior comparisons suffice in place of 22.** The five upper tests on pair orbits 43–47 may all be dropped from the cover. This removes upper restrictions on 27 individual edges simultaneously. The upper widths on another 12 edges double from 0.033 to 0.066. The [17 remaining comparisons](open-slabs.json) include both sides of the weakest orbit, including $t_{2,6}\le0.53$ in its lower test. None of these 17 exclusions is claimed here.

Run `bash chamber/check.sh` from the project root using Python with python-flint 0.8.0. [The replay](replay.log) reuses the [previous endgame](../endgame/README.md) but recomputes its numerical bounds. It uses no numerical optimizer.

## Exact statement

Assume the [hull hypotheses](../HULL.md), the [candidate labelling](../targets/hull-600.json), and $E\le U=203.930190663$. As in the previous endgame, let $\tau$ be the decimal Gram centers, $d_e=t_e-\tau_e$, and $w=0.033$. Require these conditions on the 63 hull edges.

* For every orbit, $d_e\ge-w$.
* For orbits 37–40, $d_e\le w$.
* For orbits 41 and 42, $d_e\le 2w$.
* For orbits 43–47, retain the original $t_e\le0.808$.

With $D^2=\sum_{i<j}(t_{ij}-\tau_{ij})^2$, the new [certificate](extension.xz) proves

$$ E-0.0053D^2>203.92985167234725. $$

It follows that $D<0.253$, inside the [local uniqueness comparison](../candidate/README.md) even with center errors. Any global minimizer in this region is thus congruent to the isolated local solution.

The conclusion is a joint implication. If another retained cut is violated, the tuple is covered by its remaining exterior test. There is no assertion that a tuple violating one of the removed upper cuts alone, without checking the retained conditions, already has energy above the ceiling.

## The extension argument

Use the notation of the [two-face proof](../endgame/README.md). For each representative edge of orbit $p$, its hinge has the ordered five edges $(ij,ik,jk,il,jl)$ and center-relative variables $x_a=d_a/w$. Let $F_p$ be that proof's local expression, including its initial cubic transfers, the quadratic term and the squared angular remainder. Write $L_p$ for its first-order part in $x$ and $m_p$ for the previously verified lower bound on $F_p-L_p$ over the original cube.

All of the geometric and algebraic identities still hold on the larger region. In particular every edge remains above $0.56$. The angle closure argument and the shared positive matrix concern the actual product deviations, so they do not depend on the old upper widths. The global linear term now costs at most $2/w$ times the sum of absolute assembled coefficients because $|d_e|\le2$. The [checker](check.py) makes this increased deduction before comparing the bound to $U-0.0053(0.36999)^2$.

Call an edge **high** if $d_e>w$. On orbits 41 and 42 put $u_e=2w$, and on orbits 43–47 put $u_e=0.808-\tau_e$. For any high edge set $z_e=(d_e-w)/(u_e-w)$, which lies in $[0,1]$. Every other edge is in its original interval. Apply the following two transfers by subtracting them from each hinge. All integer coefficients in these two transfers have scale $10^{-12}$.

1. For a high slot $a$ of a representative hinge $p$, subtract $A_{pa}+B_{pa}z_e$. For each edge orbit $q$ and each coefficient separately, the sum over occurrences of $q$ is zero when each occurrence in a $p$-hinge is weighted by the orbit size $|p|$. To see why this suffices, average each representative over every group permutation. A fixed slot in orbit $q$ then visits each physical edge in $q$ equally often. The high indicator and $z_e$ refer to that physical edge. Both coefficients cancel separately there. This includes the edge orbit of size three.
2. On each labelled face, use the same corner ordering transported from its sorted orbit representative as in the two-face proof. A face record chooses a high triggering edge opposite corner $j$, an edge opposite corner $v$, and a corner $k=0$ or $1$. Write $C$ for its coefficient. On the hinge whose central edge is opposite corner $i$ of this face, subtract
$$
 (\mathbf 1_{i=k}-\mathbf 1_{i=2})\,C\, z_j^r x_v .
$$
Here $r$ is zero or one and the term is used only if edge $j$ is high. Both variables are products of the same physical face in all three incidences. The three signs sum to zero. Trivial face stabilizers make the ordering unique.

Consequently, a lower bound of $m_p$ on each transferred $F_p-L_p$ suffices to retain the endgame calculation. For the all-original pattern the transfers vanish and the old proof applies. Otherwise we verify each possible high/ordinary pattern **locally at a single hinge**. There are only 89 additional five-variable boxes. Independent enumeration at each hinge overcovers all global assignments of high edges. The closed boxes overlap at the cut, which also covers equality.

## Continuous verification

For each new box the checker writes each deviation as a midpoint plus a radius times a new coordinate in $[-1,1]$. The [Taylor arithmetic](../endgame/proofjet.py) expands the exact opposite product, potentials and angles at the new midpoint. The angular remainder in the squared correction is still defined relative to the old center. The algorithm therefore uses the new angle constant and subtracts the old value and old differential explicitly, including the small centering error at each vertex. It likewise subtracts the original linear polynomial $L_p$ evaluated at the new deviations.

After both new transfers and $m_p$ are subtracted, the entire remaining expression must be nonnegative. Every affine term in the **new** coordinates is retained. The checker uses the original eighth-order coefficient bounds, replaces seventh- and eighth-order terms by their even-power minorants and subtracts the supplied sums of squares, including the five $1-x_i^2$ localizers in the new coordinates. Every factor entry is an integer times $10^{-12}$. The final test deducts all remaining nonconstant coefficient magnitudes and the analytic tail from the constant. Printed surpluses are in millionths. Only interval comparisons determine acceptance.

## Discovery

The numerical search retains the original endgame matrices. A linear program fits the new transfers to both center and endpoint samples. A projected Newton search on faces of the cubes adds points where the current inequality is weakest. Separate semidefinite programs then propose the sums of squares. Their termination flags play no role in the certificate. [Discovery scripts](discovery/) are optional.


## Ordering three lower tests

Run **python -B chamber/hinge_floor.py** for an optional rational improvement. First handle lower slabs 38 and 41–47. Thereafter an uncovered tuple obeys their lower endpoints on all images of those edges. For the other three lower tests impose the following additional floors. The upper tests are independent of this ordering.

| Lower test | Pair | Required earlier lower tests | Strict geometric floor |
|---|---|---|---:|
| 37 | $(2,6)$ | 41, 43, 45 | 0.38355 |
| 39 | $(0,17)$ | 38, 44, 45, 47 | 0.36235 |
| 40 | $(2,8)$ | 41, 42, 44, 46 | 0.36815 |

For a central product $s$ and face sides $u,v$ write $D=1-s^2-u^2-v^2+2suv$, $J=(1+s-u-v)/\sqrt D$. The [convex hinge inequality](../faces/README.md) says the two incident $J$ values sum to at least zero. On the box from $s=0.3122$ to the claimed floor, with the four sides between their previous lower stops and $0.808$, the checker verifies $D>0$ at the corners, hence everywhere by separate concavity. Since
$$
 D^{3/2}\partial_u J=(1+s)(1-v)(u+s-1-v)
$$
and similarly for $v$, both side derivatives are negative. Put both sides of each face at their lower stops. Then $D^{3/2}\partial_sJ=D+(1+s-u-v)(s-uv)>0$ throughout the band by direct rational bounding. The maximum sum occurs at the stated floor. Its strict negativity follows by squaring only after checking signs. Thus, with the ordering above, the weak part of test 37 reduces to $0.38355<t_{2,6}\le0.53$.

