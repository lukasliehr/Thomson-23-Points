# Two restrictions on the contact graph for 18 charges

Let $X$ be a stationary configuration of 18 distinct unit vectors in $\mathbb R^3$
with single-count Coulomb energy $E\le120.08446745$. Join two vertices when
their inner product is at least $0.37$. For a pair of vertices write $t$ for
their inner product and $m$ for their number of common neighbors.

| Common neighbors | Forbidden closed interval for $t$ | Nonedge | Edge |
|---|---|---|---|
| $m=0$ | $[-0.18,0.60]$ | $t<-0.18$ | $t>0.60$ |
| $m=1$ | $[0.25,0.45]$ | $t<0.25$ | $t>0.45$ |

Every minimizer satisfies the hypotheses by compactness, blowup at collisions,
and the explicit competitor in [separation](../separation/README.md).
The first row combines that folder's bound $[-0.08,0.56]$ with the two
additional bands checked here. Both rows use the upper bound $t_{ij}<0.744$
from the same folder. In particular **every pair in $[0.25,0.45]$ has at
least two common neighbors**. When one endpoint already has its entire row
of contacts fixed, its common-neighbor counts with the other labeled vertices
can be used immediately. Global classification and uniqueness remain open.

## Verification

Run the following commands from this directory. They require Python 3 with
python-flint and a C++20 compiler supporting signed 128-bit integers. The
first command checks the [prerequisite bounds](prerequisite.log).
The second command uses six workers. Set CXX for a compiler other than g++.
The script compiles both checkers in a temporary directory, tests all 19
witnesses and interpolates across 16 closed bands. The marked checker is
shared with the sibling separation folder. The [six-worker replay](replay.log)
took 53.46 seconds for this second command on the study server.

~~~sh
(cd ../separation && python3 -c 'import check; check.replay(18,"cert18.json","gap18_370.json")')
python3 -B replay.py 6
~~~

The new restrictions combine [Cohn–Woo three-point positivity](https://arxiv.org/abs/1103.0485)
with the [N16 stationary pair argument](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/stationary).
The extra step is to use the other endpoint of the marked pair as a
reference direction at each endpoint. This keeps the cosine and sine
components of the rooted three-point inequalities available when bounding
the marked triangles.

## Summation argument

Set $N=18$, $M=N-2$, $C=\binom N3=816$, $K=12$,
$f(u)=(2-2u)^{-1/2}$, so $f'=f^3$. For the JSON fields
`bound`, `tau`, `leg`, `force`, `opening`, `normal`, `charge` and
`blocks`, divide all integers by $2^{52}$. Write $b_0,\tau$ for the
first two. The checker verifies $Cb_0>120.08446745$,
nonnegative Legendre multipliers $\ell_j$ and positive definite blocks by
rational elimination.

At each root $x$, take an orthonormal tangent frame and let $\zeta_x(y)$ be
the complex coordinate of the projection of $y$ in this frame. For $u=x\cdot y$
let $B_k(u)$ be the column of Chebyshev polynomials $T_0,\dots,T_{K-k}$ at
$(250u+32)/218$. Define
$$
p_{xk}(y)=B_k(u)\zeta_x(y)^k,\qquad S_{xk}=\sum_{y\ne x}p_{xk}(y).
$$
Power zero is one. Let $G_k$ be the leading block of size $K+1-k$ in
witness block $k$. The rooted quantity
$R_{xk}=S_{xk}^*G_k S_{xk}$ is nonnegative. It is independent of the frame.

For a triangle write $(u,v,w)$ for its three inner products and use cyclic
sums in these variables. Let $F(u)$ be the `force` linear combination
of the first twelve Chebyshev polynomials at the argument above,
and $P_j$ the Legendre polynomial with $P_j(1)=1$.
Define $Q_0=1$, $Q_1=w-uv$ and
$Q_{k+1}=2(w-uv)Q_k-(1-u^2)(1-v^2)Q_{k-1}$. These are the real parts of
the angular products $(\overline{\zeta_x(y)}\zeta_x(z))^k$ at a root
with $u=x\cdot y$, $v=x\cdot z$, $w=y\cdot z$.
The unmarked slack is
$$
\begin{aligned}
L(u,v,w)={}&-b_0-\tau+\sum_{\rm cyc}\Big[
 \frac{f(u)}M-\sum_{j=1}^{12}\ell_j\left(\frac{2P_j(u)}M+\frac N{3C}\right)\\
&-\frac2M(1-u^2)f'(u)F(u)
 -(w-uv)(f'(u)F(v)+f'(v)F(u))\\
&-2\sum_{k=0}^K\left(Q_k B_k(u)^TG_k B_k(v)
 +\frac{(1-u^2)^k}{M}B_k(u)^TG_k B_k(u)\right)\Big].
\end{aligned}
$$
Each pair occurs in $M$ triangles. The $F$ terms sum to zero by dotting
the tangent force at every root with $\sum_{y\ne x}F(x\cdot y)y$. Thus
$$
E-Cb_0=C\tau+\sum_{\rm triangles}L
 +\sum_{x,k}R_{xk}
 +\sum_{j=1}^{12}\ell_j\sum_{x,y}P_j(x\cdot y).
$$
The last sum is nonnegative by the spherical harmonic addition formula.

### Two marked roots

Choose a marked pair $A,B$ of product $t$. At $A$ take the projected
direction of $B$ as first axis and conversely at $B$. Use the same unit
normal $n$ as second axis. When $m=1$ orient $n$ so the common neighbor
has nonnegative normal coordinate. For any third point $z$ put
$a=A\cdot z$, $b=B\cdot z$, $s=n\cdot z$. Then
$$
\zeta_A(z)=(b-ta)/\sqrt{1-t^2}+is,\quad
\zeta_B(z)=(a-tb)/\sqrt{1-t^2}+is,\quad
s^2=(1+2abt-a^2-b^2-t^2)/(1-t^2).
$$

For a witness with reference product $t_0$ let $d$ be the rational obtained
by rounding $(1-t_0^2)^{-1/2}$ down to 15 decimals. Multiply the extra
rows and columns of block $k$ by $(d\sqrt{1-t^2})^k$ by congruence.
Write $c_k,e_k$ for the columns adjoining $G_k$ and $h_k$ for the trace
of the trailing block after this operation. At $k=0$ only the cosine
column exists and we put $e_0=0$. Define
$J_k(p)=c_k^T\Re p+e_k^T\Im p$.
Testing the enlarged positive matrix on the real part of $S_{xk}$ with
extra entries $(-1,0)$ and on the imaginary part with $(0,-1)$ gives
$$
R_{xk}\ge2J_k(S_{xk})-h_k.
$$
At $k=0$ only the first test is needed.

For $M$ triangles containing $A,B$ use the marked slack
$$
\begin{aligned}
L_*={}&L(a,b,t)+C\tau/M\\
&+\sum_k\left[2J_k(p_{Ak}(z)+p_{Bk}(z))
  +\frac{4(1-t^2)^{k/2}c_k^TB_k(t)-2h_k}{M}\right]\\
&+o\left((b-ta)f'(a)+(a-tb)f'(b)+(1+t)f(t)/M\right)\\
&+v\,d\sqrt{1-t^2}\,s(f'(a)+f'(b))
  +q(\mathbf 1_{a,b\ge0.37}-m/M),
\end{aligned}
$$
where $o,v,q$ are `opening`, `normal` and `charge`. The last three
terms sum to zero over the third points by the opening and normal force
equations and the definition of $m$. The $4$ term counts the two marked
endpoints' mutual contributions. Therefore
$E-Cb_0\ge\sum_{\rm unmarked} L+\sum_{\rm marked} L_*$.
On each closed band the two endpoint bounds can be combined with weights
linear in $t$, each one at its own endpoint and zero at the other.
Those weights are fixed throughout the sum for the marked pair.
The marked checker proves nonnegativity of the resulting weighted slack
on both signs for noncommon points and on the positive sign for a common
point. [The polynomial details](../separation/README.md) include the
square-root test. Unmarked slack is tested for each endpoint separately.
This contradicts $E\le120.08446745$.

## Exact unmarked polynomial check

`polynomial.py` forms $2^{52}(r_1r_2r_3)^3L$ exactly in centered variables
$x_i\in[-1,1]$ for chords $r_i=(543+257x_i)/400$ and inner products
$1-r_i^2/2$. This range covers $[\sqrt{0.512},2]$.
The polynomial is symmetric and has total degree 57. The checker floors
every coefficient and deducts the term count from the constant. This
gives a lower bound since all monomials have absolute value at most one.

`verify.cpp` checks the ordered region. A box can be pruned for invalid
ordering, a chord too short, or a negative upper bound on the Gram
determinant from outward rounded intervals at scale $2^{35}$. The
constant minus the sum of absolute nonconstant coefficients bounds the
value below. Terms with positive coefficient and all exponents even can
be omitted from this sum. Otherwise substitute $x_i\mapsto(x_i\pm1)/2$
by the binomial theorem and recurse. Each shifted integer contribution
loses less than a unit, so deduct a unit per contribution, plus absolute
values of any dropped small coefficients. A depth limit causes failure.

The initial coefficient norm is checked below $2^{75}$. Each exact
substitution is nonexpanding in coefficient 1-norm. Per level, fewer
than $2^{24}$ summands per child are rounded. The norm increases by
at most twice this count, including the deduction, since dropping a
term pays for its deduction. Through 71 levels the norm remains below
$2^{76}$. The largest binomial factor is below $2^{51}$, so signed
128-bit products fit. The sides split cyclically at most 24 times each,
which also bounds the integer arithmetic in the box tests.

## Numerical search

The logs in `search` illustrate why the additional marked conditions
matter. On $t_{ij}\le.75$ for $N=18$, sampled gaps at $K=12$ were about
.00810 without the force identity and .00778 with it. With the force
identity at $K=14,16$ they were .0061 and .0052. For $N=24$ at cutoff
.87 the $K=14$ gap was about .0082. These floating-point values guide
the search. They play no role in the proof.

`tp.py` comes from the [N15 search code](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/camp/src-b/tp.py).
The supplied numerical points are from the earlier Extrapolation study.
`dense.py` implements a dense primal-dual SDP solver, `sweep.py` adds
force equations, `anchor.py` and `odd.py` add completed squares and
`cut.py` searches for violated rows with `slack.cpp`. To search for
a fresh witness in a scratch copy, use NumPy and SciPy and run

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LEG=12
g++ -O3 -march=native -ffast-math -shared -fPIC -o slack.so slack.cpp
python3 generate.py 18 12 .744 .37 .37 1 11 sample
python3 rounding.py sample.json trial.json
~~~

The angular minimization can miss negative values. In particular, the
.29 witness needed extra samples at the separation boundary. The exact
checks decide which witnesses are valid.
