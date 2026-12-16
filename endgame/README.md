# A two-face comparison for candidate hull 600

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

Run **bash endgame/check.sh** from the project root using python-flint 0.8.0. [Replay](replay.log) takes a few seconds on Worldstream. The [witness](candidate.xz) is checked with 130-bit Arb enclosures and exact integer arithmetic. The previous [candidate calculation](../candidate/README.md) supplies the stationary local solution and its comparison on Gram radius $0.37$. The [hull reduction](../HULL.md) and [label check](../targets/README.md) supply the initial domains.

## Result and what remains

Let $Y$ be a competitor in the [labelled hull cell](../targets/hull-600.json). Write $t_{ij}=y_i\cdot y_j$ and let $\tau$ be the decimal products in [graph.json](../candidate/graph.json), assigned by orbit. Put $D^2=\sum_{i<j}(t_{ij}-\tau_{ij})^2$.

**If all 63 hull-edge products satisfy $|t_e-\tau_e|\le0.033$,** the certificate proves

$$ E(Y)-0.0053 D^2 > 203.92985167525147. $$

No comparable width is imposed on the 190 nonedges. At $E(Y)\le U=203.930190663$ this gives $D<0.253$. The stationary solution has Gram entries within $10^{-10}$ of each center, as checked from its coordinate enclosure. The triangle inequality puts $Y$ inside the previous local comparison. In particular any global minimizer meeting the hypothesis is congruent to that solution.

[slabs.py](slabs.py) computes the [22 remaining exterior comparisons](open-slabs.json). It rounds centers in units $10^{-9}$ and shrinks the radius by one such unit. A violation on any edge can be moved by a graph automorphism to the listed representative. For example, on $(2,6)$ the new tasks are $t\le0.580598595$ and $t\ge0.646598593$. Each comparison must use the broad hull domain wherever no stronger bound has been proved. **The 22 exterior comparisons are open.** The previous 0.0065 contact-width test remains valid.

## Pair terms and two adjacent faces

Average over the six relabelings in the verified group. This never imposes equal products on different edges. For the six supplied matrices $Z_\ell\succ0$, put $z_{\ell p}$ equal to the average off-diagonal entry on pair orbit $p$. Set

$$
 g_p(t)= (2-2t)^{-1/2}-c(t-\tau_p)^2
    -2\sum_{\ell=1}^6 z_{\ell p} P_\ell(t),\qquad c=0.0053.
$$

The addition formula and orbit averaging give $E-cD^2\ge-\sum_\ell\operatorname{tr}Z_\ell+\sum_{i<j}g_{p(i,j)}(t_{ij})$. In this graph the 63 hull edges have **63 distinct opposite pairs**, all nonedges. The checker verifies the bijection by orbit sizes and distinct images. Charge each opposite pair and its edge together. The 127 remaining pairs are bounded in one variable. For $m$ common neighbors the lower product endpoint is $2m(0.56)^2/(1+(m-1)0.808)-1$, or $-1$ for $m=0$. This follows by Cauchy–Schwarz since the prescribed edge widths imply all products on hull edges exceed $0.56$. Upper endpoints are $0.338,0.515,0.53$ for $m=0,1,\ge2$ by the hull hypotheses.

For an edge $ij$ with oriented faces $ijk$ and $jil$ use five products $s=t_{ij},u=t_{ik},v=t_{jk},a=t_{il},b=t_{jl}$. Let
$$
 h(s,u,v)=\sqrt{1-s^2-u^2-v^2+2suv}.
$$
The opposite vertices lie on opposite sides of $\operatorname{span}(y_i,y_j)$. Projection onto this plane and its normal gives the exact identity
$$
 r=t_{kl}=\frac{ua+vb-s(ub+va)-h(s,u,v)h(s,a,b)}{1-s^2}.
$$
The base expression for the hinge is $g_{ij}(s)+g_{kl}(r)$. The rest of the comparison adds terms that sum to zero or to a nonpositive quantity, plus a constant adjustment.

## Using angle closure twice

Index the 63 edge deviations by $d_e=t_e-\tau_e$. At vertex $i$ of degree $n_i$ let $\alpha_{if}$ be the spherical angle in incident face $f$. Add the angle term $\lambda_i\alpha_{if}$ to the hinge whose central edge is opposite $i$ in $f$. Subtract $2\pi\sum_i\lambda_i$ globally. This contributes zero because the faces tile the sphere.

Define
$$
 a_i=\sum_{f\ni i}\nabla \alpha_{if}(\tau),\qquad
 b_i=\frac{\sum_{f\ni i}\alpha_{if}(\tau)-2\pi}{n_i},
 \qquad
 R_{if}=\alpha_{if}(t)-\alpha_{if}(\tau)-\nabla\alpha_{if}(\tau)d+b_i .
$$
Each gradient acts on its three edge slots. Center rounding need not preserve exact angle sums. The $b_i$ term gives the exact equality $\sum_{f\ni i} R_{if}=-a_i d$. Consequently
$$ \sum_i n_i\sum_{f\ni i} R_{if}^2\ge \|A d\|^2,\qquad A=(a_i)_{i=1}^{23}. $$

Subtract $\theta n_i R_{if}^2$ in the same hinge, with $\theta\ge0$. If $B_p$ is the signed symmetric five-by-five matrix of its central edge orbit, also subtract $d_h^TB_p d_h/2$ on the ordered five edges. The local matrices may be indefinite. For each orbit $p$ use the representative hinge under all permutations $\sigma$ in the group $G$. Let $S_{p\sigma}$ extract the five ordered deviations there. The checker proves

$$
 Q=2\theta A^TA+
  \sum_p\frac{|p|}{|G|}\sum_{\sigma\in G}S_{p\sigma}^TB_p S_{p\sigma}\succ0.
$$

The total of the two subtractions is at most $-d^T Qd/2\le0$. This permits redistributing curvature across the entire graph, including between different hinge types. The scalar angle multipliers alone would not give the second correction.

## Cubic transfers

Each of the seven triangle orbits has trivial stabilizer. Order the corners by the sorted representative and transport this ordering by the group. In the corresponding three edge deviations opposite the corners, the certificate specifies two homogeneous cubic polynomials $V_0,V_1$. Put $V_2=-V_0-V_1$. For each of the two faces at a hinge, add $V_j$ for the corner $j$ opposite the central edge. Every face contributes zero over its three incidences. This identity remains true on the edge orbit of size three because the checker averages all six permutations with the stated multiplicity.

## Verification on the continuous domains

[replay.py](replay.py) checks positivity of $Q$ and of the $Z_\ell$ by elimination with positive interval pivots. Pair functions are checked by bisection. A strict derivative sign moves the minimum to one endpoint. Otherwise the value at the center minus derivative magnitude times radius is a lower bound. Every accepted interval is above a decreasing threshold, and the final threshold is charged. The check fails at its depth limit.

For each hinge write $d_h=w x$ on $[-1,1]^5$ with $w=0.033$. [proofjet.py](proofjet.py) retains degrees through eight and an upper bound on the absolute sum of omitted coefficients. Products include all discarded high-degree products and both input tails. For an invertible positive constant term, write the function as $a(1+z)$. The checker requires the full coefficient norm of $z$ below one. For exponent $-1,-1/2,1/2$, the binomial coefficients are nonincreasing in magnitude past degree eight. The additional tail after truncation is bounded by the magnitude of the eighth binomial coefficient times $\|z\|_1^9/(1-\|z\|_1)$ before rescaling by $a$ to its power. This proves positive radicands on the entire cube. The angle opposite $s$ uses
$$
 h\,d\alpha=-ds+\frac{v-us}{1-u^2}du+\frac{u-vs}{1-v^2}dv .
$$
Substitute the displacement into the differential and divide each homogeneous part by its degree, integrating radially from the center. The discarded part costs at most one ninth of its coefficient bound.

Accumulate the linear coefficients on the 63 shared variables before charging the absolute sum. For each term $a x^\nu$ of degree seven or eight use $-|a|x^\mu$ as a minorant, choosing even componentwise exponents $\mu\le\nu$ of total degree at most six. For the resulting polynomial subtract the supplied squares and squares weighted by $1-x_i^2$. The factors are integer coefficients in units $10^{-12}$. Finally take the residual constant minus the absolute sum of all nonconstant coefficients and the analytic tail. These are pointwise lower bounds on the five-dimensional cubes. Summing with orbit multiplicities gives the stated result.

The optional [numerical discovery](discovery/README.md) is separate from the checker.
