# A local comparison for every size in the study

The argument uses the aligned Cartesian coordinates in [the N15 local theorem](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/LOCAL.md). The new step retains a cubic form and bounds its contraction in a metric derived from the Hessian. [local.py](local.py) verifies the finite inputs with Arb ball arithmetic at 420 bits. For the larger 18-point box see the [separate comparison](../inner/README.md).

## Claim and input

For each case, normalize the rows in `reference.txt` to obtain $P$. Write $g(X)=(x_i\cdot x_j)_{i<j}$. Throughout this note $\|g(X)-g(Y)\|$ counts each pair once. The set
$$
\mathcal D=\{Y\in(S^2)^n:\ \|g(Y)-g(P)\|\le\tau\}
$$
has a unique energy minimizer $X_*$ modulo simultaneous orthogonal maps. It is an interior, stationary, strict local minimum modulo those maps. The file `local.txt` gives $\tau$ as Gram_radius and the lower endpoint of a width $10^{-100}$ enclosure of **this local energy**. In particular its energy is a valid upper bound on the global minimum. Equality with the global minimum requires further work.

Use `python -B study/local.py 17 18` from the study root or omit the two numbers to verify all cases including controls. Only the integer triples are read. The optional switch `--refine` rewrites the triples by numerical Newton iteration and is unnecessary for verification. The program checks the statements below on every unit tuple $X$ within $10^{-43}$ coordinatewise of $P$. Matrix positivity uses symmetric elimination on interval entries, requiring every pivot to be strictly positive.

## Alignment

For $X$ as above, align $Y$ to maximize the sum of corresponding dot products over $O(3)$. Treat $X,Y$ as matrices with unit rows and write $d_i=y_i-x_i$, $D_i=|d_i|^2$, $D=\sum D_i$. The vector $d$ stacks all rows. Put
$$
R=X^TX,\qquad S=X^TY\succeq0,\qquad T=S-R,\qquad M=(Y-X)^T(Y-X).
$$
The positive semidefinite symmetry of $S$ follows from the singular value decomposition. In particular $\sum x_i\times d_i=0$. Put $\delta=\|g(Y)-g(X)\|$. Direct expansion gives
$$
2\delta^2=2\operatorname{tr}(MR)+2\operatorname{tr}T^2+4\operatorname{tr}(MT)+\operatorname{tr}M^2.
$$
Equivalently this is the trace of
$(M+4T/3)^2+2T^2/9+4MS/3+2MR/3$.
With $R\succ\rho I$, $\rho=n/3-1/2$, this proves $D\le3\delta^2/\rho$.

The linear part of the full Gram change has squared Frobenius norm $2\operatorname{tr}(MR)+2\operatorname{tr}T^2$. The remaining matrix has norm at most $D$. Hence $\delta\ge \sqrt{\rho D}-D/\sqrt2$. For $\delta\le\tau$ the first bound places $\sqrt D$ in the increasing range of this last quadratic, and $\tau<r(\sqrt\rho-r/\sqrt2)$ verifies $\sqrt D<r$. The numbers $r$ in `PARAM` are displacement radii.

## A univariate supporting inequality

For a fixed pair put $s=x_i\cdot x_j$, $u=\sqrt{2-2s}$, $v=|y_i-y_j|$,
$$
L=x_i\cdot d_j+x_j\cdot d_i,\qquad q=d_i\cdot d_j,\qquad z=L/u^2,\qquad w=q/u^2.
$$
Then $v^2/u^2=1-2(z+w)$. The checks $u^2>0.38$ and $\sqrt2 r<0.19$ give $|z|<1/2$. For $h=(1+z)/u$, the inequality $1/v\ge (3h-v^2 h^3)/2$ follows by factoring $(vh-1)^2(vh+2)$. Expanding gives
$$
\frac{u}{v}\ge 1+z+w+\frac32z^2+3zw+\frac52z^3+z^4+(3+z)z^2w.
$$
The last two terms are at least $-49w^2/16$ by completing a square. Since $\sum_{i<j}q^2\le D^2/2$, their total energy cost is at most $49 b D^2/32$, where $b\ge\max u^{-5}$.

## A quadratic form and its cubic correction

Let $U$ act by $(Ud)_i=x_i\cdot d_i$, $J=I-U^TU$ and $Wd=\sum_i x_i\times d_i$. Define the symmetric matrix $A$ by
$$
 d^T A d=\sum_{i<j}\left[ u^{-3}\left(q-\tfrac{s}{2}(D_i+D_j)\right)+\tfrac32 u^{-5} L^2\right].
$$
The spherical gradient is $G_i=\sum_{j\ne i}u_{ij}^{-3}(x_j-s_{ij}x_i)$. Using $Ud=-D_\bullet/2$, where $D_\bullet=(D_i)_i$, gives exactly
$$
\sum_{i<j} u^{-3}(L+q)+\tfrac32\sum_{i<j}u^{-5}L^2=G\cdot d+d^T A d.
$$
Split $d=Jd-U^TD_\bullet/2$. The cross term in $d^TAd$ is cubic and its radial term is $D_\bullet^TUAU^TD_\bullet/4$. The checker uses $UAU^T\succ\ell I$ and
$$
 B=JAJ+kU^TU+10W^TW-\mu I\succ0,\qquad k>\ell .
$$
Define the symmetric tensor $C$ by its cubic polynomial
$$
 C[d,d,d]=\sum_{i<j}\big(3u^{-5}Lq+\tfrac52u^{-7}L^3\big)-D_\bullet^T UAJd.
$$
As $Wd=0$ we obtain
$$
 E(Y)-E(X)\ge G\cdot d + d^TBd + C[d,d,d] + (\mu-KD)D,
 \qquad K=(k-\ell)/4+49b/32 .
$$

Write $C_i$ for the matrix slices of $C$, indexed by scalar coordinates. The checker verifies
$$
 S_{ij}'=\operatorname{tr}(B^{-1} C_i B^{-1} C_j),\qquad S'\prec\sigma^2 I.
$$
The squared Frobenius norm of $B^{-1/2}(\sum d_i C_i) B^{-1/2}$ is $d^TS'd$ with $i$ here ranging over scalar coordinates. The operator norm is at most the Frobenius norm, whence $|C[d,d,d]|\le\sigma\sqrt D\,d^TBd$. The final tests are $\sigma r<1$ and $\mu-Kr^2>10^{-6}$. In particular
$$
 E(Y)-E(X)\ge -\|G\|\sqrt D+10^{-6}D \qquad(\sqrt D\le r).
$$

## Existence and uniqueness in the ball

Take a minimizer on the compact set $\mathcal D$, assigning infinite energy to collisions. The normalized reference is admissible and its gradient has norm below $10^{-105}$. The comparison with $X=P$ forces every such minimizer to lie within $10^{-99}$ of $P$ after alignment. Its energy is at least $E(P)-10^{-210}/(4\cdot10^{-6})$. The checker encloses even $[E(P)-10^{-200},E(P)]$ strictly within the printed decimal interval. The Gram change is at most $2\sqrt{\binom n2}\,10^{-99}$, so the minimum is interior and the spherical gradient there vanishes. Aligning another minimizing tuple to this one gives displacement at most $2\cdot10^{-99}$ by the triangle inequality. Applying the same comparison at the first minimizer gives congruence. This reasoning uses only differences from a verified base, without assuming that Newton iteration converged.

## Permutations and the two small cases

[graph.py](graph.py) enumerates all permutations preserving the binary threshold matrix of $P$. Its backtracking repeatedly partitions vertices by their color and the multiset of neighbor and nonneighbor colors. Any compatible bijection preserves these partitions. Trying each image in one color class therefore covers every bijection. Each leaf checks the full matrix. Every product clears the threshold by more than $10^{-12}$, so the graph is unchanged at $X_*$. For each graph permutation the checker verifies either a product change above $10^{-20}$ at $P$ or that every change is below $10^{-80}$. The first alternative rules out the symmetry at $X_*$. In the second, the permuted $X_*$ belongs to $\mathcal D$ and has the same energy, so uniqueness yields the symmetry. The spanning condition $R\succ\rho I$ makes the realizing map unique.

The file `graph.json` contains the permutations and unordered pair orbits. For 17 and 18 points the three stored generators rotate a ring by one place, reverse the azimuth, and exchange the poles. The last map acts with an azimuthal half-step for 18 and without a step for 17. These are exact permutation statements. To see the geometric form, the one-place rotation fixes two distinct near-opposite points, has order $q=5$ or $4$, and therefore acts by an ordinary rotation about their common axis. The generator exhausts the ring with that spacing. Their cyclic order is fixed by the products, so choose the orientation with increment $2\pi/q$. The reversing map fixes the poles and the first upper-ring point. It is reflection in their plane. On each ring its fixed or exchanged indices force the phase to be the indicated multiple of $\pi/q$ modulo $\pi$. The sign ambiguity is removed by the approximate Gram matrix, checked within $10^{-13}$ against the displayed ring model. The pole exchange then forces opposite heights. Thus the local solutions really have the stated $D_{5h}$ and $D_{4d}$ forms. No such symmetry is imposed on the search for a global minimizer.
