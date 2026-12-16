# Two bounds without enumerating a single map

Work with a collision-free stationary configuration of 23 unit vectors in three dimensions. Count unordered pairs once. Throughout this note $E\le 203.930190663 < U_0=203.93019067$. All terminating decimals in comparisons are rationals. The [pair and crossing checks](../anchored/README.md) give the initial product bounds. Run `bash faces/check.sh` from the project root. The [hull argument](../HULL.md) connects the two parts of this note.

## 1. A direction with no points in its cap

**Claim.** For every unit vector $p$ there is some $i$ with $p\cdot x_i>0.81$.

Only the weaker product cap $t_{ij}\le 0.816$ is needed here. Suppose a direction $p$ violating the claim exists. For a pair $i,j$ write $u=p\cdot x_i$, $v=p\cdot x_j$, $t=x_i\cdot x_j$, $r=\sqrt{2-2t}$, and $c=.81$. Thus $u,v\in[-1,c]$. Put
$$
 X(u)=\frac{2u+1-c}{1+c},\qquad B_i=(T_0(X(u)),\ldots,T_{14}(X(u)))^T,
$$
where $T_k$ is the Chebyshev polynomial of the first kind. Define $B_j$ using $v$. The [witness](w810.json) provides a vector $a$, nonnegative numbers $z_1,\ldots,z_{20}$ and matrices $F_k$ for $0\le k\le14$, all in units of $2^{-44}$. Write $A(u)=a^TB_i$, $b_{ik}=F_k(B_i)_{0:14-k}$ with inclusive endpoints. Put
$$
 Q_0=1,\quad Q_1=t-uv,\quad
 Q_{k+1}=2Q_1Q_k-(1-u^2)(1-v^2)Q_{k-1}.
$$

The [exact expansion](checkcap.py) and [integer subdivision](cap.cpp) prove **strict positivity** of $r^3$ times
$$
\begin{aligned}
 &\frac{1}{r}-\frac{U_0}{253}
 +\frac{(v-tu)A(u)+(u-tv)A(v)}{r^3}
 -\sum_{\ell=1}^{20} z_\ell\left(2P_\ell(t)+\frac1{11}\right)\\
 &\quad-\sum_{k=0}^{14}\left(
 2Q_k b_{ik}^Tb_{jk}+
 \frac{(1-u^2)^k\|b_{ik}\|^2+(1-v^2)^k\|b_{jk}\|^2}{22}\right)
\end{aligned}
$$
on the entire domain, including the boundary of $1+2uvt-u^2-v^2-t^2\ge0$. The $P_\ell$ are Legendre polynomials with $P_\ell(1)=1$.

Sum over all 253 pairs. The force term vanishes by dotting the force at each $x_i$ with $A(u)p$. The Legendre sum removed is nonnegative by the addition formula, since $253/11=23$ supplies the diagonal. In the plane orthogonal to $p$, write $\zeta_i$ for the complex coordinate of the projection of $x_i$. Then $Q_k=\Re\big((\overline{\zeta_i}\zeta_j)^k\big)$ with the real part taken **after** exponentiation. The last subtraction sums to $\sum_k\|\sum_i\zeta_i^k b_{ik}\|^2$, because each point occurs in 22 pairs. Positivity therefore gives $E>U_0$. This proof treats the cap center as a freely chosen direction. There is no charge there and no equilibrium equation is imposed on it.

### Integer details

Take $x=X(u), y=X(v), r=(1303+697z)/1000$ in the unit cube $[-1,1]^3$. This covers $r\in[\sqrt{.368},2]$. Interchanging $x,y$ lets us require $x\le y$. The program forms exact rational coefficients using FLINT and floors them at scale $2^{49}$. It deducts the term count, since each monomial has magnitude at most one. A positive constant minus the sum of absolute nonconstant coefficients suffices. Terms with positive coefficient and all exponents even need no deduction. Otherwise the program substitutes $(x\pm1)/2$ on the splitting axis, paying one unit per rounded contribution and the magnitudes of dropped coefficients. It prunes only on impossible order, chord or Gram determinant, the last by outward integer arithmetic in units $2^{-35}$. The determinant test uses the maximum of the product over interval corners and separate minima of the squares.

There are at most $44^3$ coefficients plus one duplicate constant before the first split. Total initial coefficient norm is checked below $2^{81}$. Each exact substitution is nonexpanding in coefficient 1-norm. Each level adds at most twice $44(44^3+1)$ units, as the dropped terms pay for their deduction. Through depth 71 the norm stays below $2^{82}$. The binomial multiplier is below $2^{43}$, so signed 128-bit arithmetic suffices. Each axis is split at most 24 times. The largest chord numerator is at most $2000\cdot2^{24}$, the determinant terms are of order $2^{105}$ and all comparisons fit. The supplied run has 3,054 monomials, degrees $(28,28,43)$ and 2,223,115 visited boxes. The subdivision program follows the unmarked check of the previous 18-point study, with two linear height coordinates and one chord.

## 2. A whole cyclic link at once

Fix **any** triangulation of the hull, allowing a diagonal in a flat polygon. Its radial projection tiles the sphere because of part 1. Each face has plane distance $d_f>.81$, so every side product exceeds $.3122=2(.81)^2-1$. Use $b=.81$ as a relaxed upper product bound. [The exposed-edge lemma](../HULL.md) ensures every nonedge of this triangulation has product below $.53$. We allow $.541$ below.

Let vertex 0 have degree $d$, with cyclic neighbors $1,\ldots,d$. A face at 0 has products $u,v$ on its two spokes and $t$ across its rim. Put
$$
 D=\sqrt{1+2tuv-t^2-u^2-v^2},\qquad
 \alpha=\arccos\frac{t-uv}{\sqrt{(1-u^2)(1-v^2)}},
 \qquad J_u=\frac{1+u-t-v}{D},\quad J_v=\frac{1+v-t-u}{D}.
$$
At 0 the angles sum to $2\pi$. Across a shared spoke, say of product $u$, the two $J_u$ values sum to a **nonnegative** number. To see the sign, take $p$ in the direction of the sum of the two ends of the spoke, and a unit normal $n$ to their span. Put $s=\sqrt{(1+u)/2}$. Scale the supporting normal of the first incident face to $p+\lambda n$, choosing $n$ so that the third vertex $z$ has $z\cdot n>0$. Then
$$
 \lambda=(s-p\cdot z)/(n\cdot z)=\sqrt{(1-u)/2}\,J_u.
$$
The opposite face with third vertex $z'$ uses $p-\lambda' n$. Substitution of $z'$ in the first supporting inequality gives $\lambda+\lambda'\ge0$. Equality is allowed, so a flat diagonal is covered. In particular **any nonnegative function** $q(u)$ may weight the two terms together.

### Excluding all degrees at least eleven

[checkstar.py](checkstar.py) with argument `angle` proves on every such face
$$
 \alpha-q(u)J_u-q(v)J_v> 2\pi/11,\qquad q(u)=.21(.816-u).
$$
Summing all faces at 0 gives $2\pi>2\pi d/11$. This geometric step needs just 2,290 boxes and no energy factors.

### Excluding degrees nine and ten

For each of [nine](upper9.json) and [ten](upper10.json), the witness specifies a positive definite matrix $Z_\ell$ on all 23 labels for every order used, a scalar $\lambda$, a nonnegative function $q$ specified by Chebyshev coefficients at $(u-.56)/.26$ and lower bounds. The common integer scale is $10^{12}$. The matrices are invariant under the ring shift and permutation of the remaining $22-d$ points. No symmetry of their positions is assumed.

Write
$$
 g_{ij}(t)=(2-2t)^{-1/2}-2\sum_\ell (Z_\ell)_{ij}P_\ell(t).
$$
By the addition formula, $E\ge -\sum_\ell\operatorname{tr}Z_\ell+\sum_{i<j}g_{ij}(t_{ij})$. Half of each spoke term and all of each rim term are charged to the incident face at 0. On one face bound from below
$$
 g_{12}(t)+\tfrac12(g_{01}(u)+g_{01}(v))
 +\lambda(\alpha-2\pi/d)-q(u)J_u-q(v)J_v.
$$
The added terms have nonpositive total by the two identities above. The other univariate minima are on $[-1,.81]$, except that the center to outside pairs use $[-1,.541]$. Their multiplicities in order are $m,dm,\binom m2$ for $m=22-d$, and $d$ per cyclic separation $2,\ldots,\lfloor d/2\rfloor$ on the ring, halved for the antipodal index of an even ring. Add $d$ times the face floor and subtract the traces. All matrix tests use exact Bareiss elimination. The bounds after all deductions are

| Degree | Lower bound, rounded down | Face boxes |
|---:|---:|---:|
| 9 | 203.930797243345 | 32,741 |
| 10 | 203.969362389891 | 5,405 |

Both violate $E\le U_0$. **Every hull triangulation thus has maximum degree eight.** A distinct argument would be needed to lower that number.

## 3. Checking a face without a singular boundary

The Euclidean triangle of three unit vectors lies on a circle of radius $s=\sqrt{1-d_f^2}$. Write $A,B,C$ for its ordinary Euclidean angles opposite the three chords with products $t,u,v$. By the sine rule the minimum chord constraint is equivalent, in the angle simplex, to
$$
 A,B,C\ge l,\qquad \sin l=\frac{\sqrt{(1-b)/2}}s.
$$
Indeed, the lower bounds imply each angle is at most $\pi-2l$, and conversely each sine bound implies the corresponding angle bound. Thus
$$
 \arcsin\sqrt{\frac{1-b}{2(1-.81^2)}}\le l\le\frac\pi3.
$$
A rectangular parameterization is
$$
 R=\pi-3l,\quad A=l+Rx,\quad B=l+R(1-x)y,\quad C=\pi-A-B
$$
with $0\le x\le1,\ 0\le y\le1/2$, using the symmetry interchanging the spokes. Reconstruct $t=1-2s^2\sin^2 A$ and similarly $u,v$. Then
$$
 D=4d_f s^2\sin A\sin B\sin C,\qquad J_u=\cot B/d_f,\qquad J_v=\cot C/d_f .
$$
These follow by expressing the scalar triple product as twice the planar area times the plane distance. In particular, all denominators stay positive. For differentiation one can use
$$
 D\,d\alpha=-dt+\frac{v-ut}{1-u^2}\,du+\frac{u-vt}{1-v^2}\,dv.
$$

The checker encloses partial derivatives in the three box coordinates using 80-bit Arb balls. A strict derivative sign moves a minimum to the appropriate endpoint. For the other axes it deducts the derivative magnitude times the radius from the value at the center. Inconclusive boxes are split with both children required. The same principle proves all univariate minima and positivity of $q$. Floating values only select an expansion center or a splitting axis. Each polynomial translation and every decision about positivity uses exact or enclosing arithmetic. An unresolved box is a failure.

## 4. A single polynomial usable on every hull map

This is the most useful bound from the face calculation for a large enumeration. Put $x(t)=(t-.56)/.26$ and let $F,H$ be the degree-six Chebyshev polynomials with integer coefficient vectors given below, in ascending order, divided by $10^{12}$. The exact inputs are in [shared.json](shared.json).

~~~text
F   12719414246  -60549037362 -20884724992 -10116157364 -3677367387  3311795835 -3474262792
H   40625141846  -65358605608  30590087826  -1776321328 -8658503979  6106961225 -1769498603
~~~

For every hull triangle as in part 3, with opposite products $s_i$ and $J_i$ for each of the three sides, the checked inequality is
$$
 \Omega-\frac{4\pi}{42} - \sum_{i=1}^3 \big[F(x(s_i))+H(x(s_i))J_i\big]>0 .
$$
Here $H$ is a polynomial unrelated to the contact face statistic. It is nonnegative on the whole side interval. The verification with argument `share` uses the same parameterization as part 3. In the derivative it uses
$$
 \partial_t\Omega=-\frac{1+t-u-v}{(1+t)D}.
$$
The complete check uses 349,743 boxes for the triangle and 53 for the sign. Summing over the hull is particularly effective. The 42 areas add to $4\pi$, the two $J$ terms at an edge have nonnegative sum, and each edge occurs twice. Consequently
$$
                    2\sum_{ij\in T} F(x(t_{ij}))<0 .
$$

Write $f(t)=(2-2t)^{-1/2}$. For any $\lambda\ge0$, use $f(t)+2\lambda F(x(t))$ on every hull edge and $f(t)$ on every other pair. The resulting sum is a **lower** bound on $E$. This preserves univariate verification and charges weak hull edges automatically. No edge colors, threshold assumptions on the 63 hull edges, or per-graph triangle inequalities enter this use of the bound.

For degree six the addition of the correction has no degree cost at all in the pair verifier. In chord coordinates $r$, $x=(22-25r^2)/13$, so $rF(x)$ has degree at most 13, exactly the maximum already allowed by $rP_6(1-r^2/2)$. The matching arithmetic and measured effects are in [the strategy](../STRATEGY.md).

