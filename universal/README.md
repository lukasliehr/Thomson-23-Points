# Three affine bounds on the degree counts

Let $U=203930190663/10^9$. Assume the [hull and separation bounds](../HULL.md), [nonedge cap](../distances/OPPOSITE.md) and [degree-three exclusion](../poles/README.md). For any hull triangulation, let $n_d$ be the number of degree-$d$ vertices and put
$$
 b=n_4+n_7+2n_8,\qquad k=n_8.
$$
The following estimates hold simultaneously for a stationary configuration in $E\le U$.
$$
10^6(E-U)\ \ge\ \max\left\{
\begin{aligned}
 &-138933+9604b+10533k,\\
 &-145589+8228b+25253k,\\
 &-162582+6371b+39668k.
\end{aligned}\right.
$$
This means that $k$ is at most three. For $k=0,1,2,3$ the respective upper bounds on $b$ are **14, 13, 11, 6**. For instance at $k=3,b=7$ the last lower estimate is $1019>0$. At $k\ge4$ use $b\ge2k$. These implications are independent of any graph generator. Together with the [existing degree census](../census/degrees.csv), they eliminate 576,468,935 out of 748,415,022 possibilities. There are 171,946,087 maps in the allowed count classes. The [complete replay](replay.log) uses [r1](r1.json), [r2](r2.json) and [r3](r3.json), a combined 1,167 bytes.

## Derivation

All coefficients in a record have scale $10^{-12}$, apart from the color indices, the knots $a$ in ten-thousandths and the nonnegative integer $s$ in the denominator of a hinge. Define
$$
 g(t)=(2-2t)^{-1/2}-\sum_{l=1}^{16}c_l P_l(t).
$$
Here $c_l$ is entry $l$ of the Legendre array starting at one. These coefficients are nonnegative. By the addition formula, $\sum_{i,j}P_l(x_i\cdot x_j)\ge0$, so $E\ge\sum_{i<j}g(t_{ij})-(23/2)\sum c_l$. The nonedge inequality $g(t)\ge m$ holds for $-1\le t\le .5264$, with $m$ the floor in the record. [check.py](check.py) uses the [rational Bernstein test](../poles/dual.py) after multiplication by the positive chord length. This proves all three nonedge inequalities with 73 terminal intervals altogether.

Assign each vertex an arbitrary color $r\in\{0,1,2\}$. Its two coefficients are $\lambda_r$ and $o_r$ from the angle and offset arrays. For a face let $t_i$ be the product opposite corner $i$, $D=\sqrt{1-\sum_i t_i^2+2t_0t_1t_2}$ and $J_i=(1+t_i-t_j-t_k)/D$. Each hinge record $(a,s,h)$ contributes to
$$
 H(t,J)=\sum_{(a,s,h)}h\left(\frac{(a-t)_+}{a-.3122}\right)^2\frac{J}{1+s|J|}.
$$
With $\epsilon=350000\cdot10^{-12}$, the [face test](face.cpp) proves
$$
 \epsilon+\sum_{i=0}^2
  \left[\tfrac12g(t_i)+\lambda_{r_i}\alpha_i-o_{r_i}-H(t_i,J_i)\right]>0.
$$
It suffices to check ten unordered triples of colors. Products opposite corners with equal colors may be sorted as well. The $\alpha_i$ are spherical angles. The two $J$ values at an edge sum to a nonnegative number by the [supporting-plane identity](../faces/README.md). Each function $J/(1+s|J|)$ is odd and increasing. Hence the two $H$ terms sum to a nonnegative number, also at flat hinges.

Summing the 42 face bounds counts each edge twice at half weight. Angles close at each vertex. Since the color was free, define $q_d=\max_r(d o_r-2\pi\lambda_r)$. Then
$$
 E-U\ge190m-\tfrac{23}{2}\sum_l c_l-42\epsilon-U+\sum_{d=4}^8 n_d q_d.
$$
Euler gives $n_5=12-2n_4+n_7+2n_8$ and $n_6=11+n_4-2n_7-3n_8$. After substitution, replace both coefficients of $n_4,n_7$ by their minimum $v$, and write the result as an affine function of $b,k$. The coefficient of $k$ becomes $q_8+2q_5-3q_6-2v$. The verifier uses downward rational enclosures for each $q_d$ and only then makes this substitution. Each displayed affine coefficient is rounded down in millionths.

## Continuous face calculation

The domain has $t_i\in[.3122,.808]$ and
$$
 G=(1-.81^2)D^2-2(.81)^2(1-t_0)(1-t_1)(1-t_2)\ge0.
$$
This follows by subtracting $.81^2\mathbf1\mathbf1^T$ from the face Gram matrix. The result is positive semidefinite since the supporting plane has distance greater than $.81$. Its determinant is $G$. On retained boxes the test uses the value at the center and interval first derivatives throughout the box. It may subtract a positive multiple of $G$ before taking the lower bound. Parent boxes with an inconclusive determinant or inadequate bound are covered by both children. Each hinge term is continuously differentiable, with derivative $(1+s|J|)^{-2}$ for its odd part.

For tighter enclosures of $g'$, a Taylor remainder uses
$$
 |P_l'''(t)|\le (l-2)(l-1)l(l+1)(l+2)(l+3)/48\qquad(l\ge3).
$$
Indeed, differentiate $(1-2tz+z^2)^{-1/2}$ three times in $t$. This gives $15z^3(1-2tz+z^2)^{-7/2}$. For $t=\cos\theta$, factor the quadratic as $(1-e^{i\theta}z)(1-e^{-i\theta}z)$. Taking absolute values term by term in the product bounds the coefficients by those at $t=1$. The Coulomb third derivative is $15(2-2t)^{-7/2}$. The 252,466 visited boxes across all three rules accounted for about 0.20 CPU seconds in the recorded run, excluding startup, compilation and the nonedge tests.

[Directed arithmetic](../regular/iv.hpp) uses binary64 AVX-512 instructions, including outward square roots. The arctangent uses two half-angle reductions and an explicit alternating-series bound. The separate scalar coefficient comparison uses rational Machin bounds on $\pi$. Run `bash universal/replay.sh` from the package root on Worldstream. Discovery in [fit.py](fit.py) uses SciPy only to propose the three witnesses. Extra search files are unnecessary for verification.
