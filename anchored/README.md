# N23 separation and planarity

Consider a stationary configuration of 23 distinct unit vectors with
$E=\sum_{i<j}f(t_{ij})\le203.930190663$, where $t_{ij}=x_i\cdot x_j$ and
$f(t)=(2-2t)^{-1/2}$. These assumptions hold for a minimizer. Compactness
and blowup at collisions give existence and stationarity, and the normalized
integer rows in [p23.json](separation/p23.json) have energy below the ceiling
by the integer square-root test in [check.py](separation/check.py).

The checker proves two claims.

* Every distinct product is strictly below **0.808**.
* At every threshold $a\ge0.516$, the short arcs joining pairs with $t_{ij}\ge a$
  give a planar drawing. Every triangle bounds an empty face. In particular
  each edge has at most two common neighbors and there is no four-clique.

More precisely, two short arcs with endpoint products $u,v$ cannot
cross at four distinct endpoints if $u,v\ge0.501$ and $u+v\ge1.032$.
In particular a product at least $0.502$ cannot cross a $0.530$ contact.
The proof of this stronger statement is below.

Run `bash check.sh` here with Python 3, python-flint and a C++20 compiler with
signed 128-bit integers. Run without Python optimization. The proof uses
integer and rational arithmetic. Decimal summaries use floating point for
display only. Numerical optimization is outside the proof. The
[full replay](check.log) also includes the two optional comparisons
from `bash check.sh --extra`, an independent $0.810$ pair bound and an
ordinary $0.518$ crossing bound at that cutoff.

| Stage | Assumed maximum product | Lower bound in the excluded case |
|---|---:|---:|
| Product in $[0.808,0.816]$ | 0.816 | $>203.9320683083$ |
| Crossing with the stated product sum | 0.810 | $>203.9314379158$ |
| Optional product in $[0.810,0.816]$ | 0.816 | $>203.9313205230$ |
| Optional crossing at $0.518$ | 0.810 | $>203.9664199882$ |

The first two rows suffice. Both have zero loss in every triple box.
The three-point checks compare with the slightly larger value $203.93019067$.

## First pair bound

The [N18 marked-pair method](../references/study/separation/README.md)
applies with $N=23$ and $M=21$ other points. The bound from the first
Legendre minorant at product $\ge0.883$ is
$253h_0-23\sum_{j>0}h_j/2+g$.
The checker then excludes closed bands by the opening force identity at the
marked pair $A,B$ of product $t$. For $u=A\cdot z$, $v=B\cdot z$ it reads
$$
 (1+t)f(t)+\sum_z [(v-tu)f'(u)+(u-tv)f'(v)]=0.
$$
The sum runs over the 21 other points. Complete the squares of their harmonic
sums in the frame along $A+B$, $A-B$ and the normal. The marked contribution
per third point and the completion cost are exactly those in
[the pair derivation](../references/study/separation/README.md).
The program clears the two cubed chords and proves positivity by Bernstein
subdivision, using the cubic Taylor lower bound on $f(t)$ from the left
endpoint. The successive upper cutoffs are $0.845,0.82,0.818,0.817,0.816$.
Only the preceding cutoff is used for any third point.

## Two-class three-point refinement

Partition the labels into two marked vertices of class A and 21 other vertices
of class B. Denote the sole AA pair by D, the 42 AB pairs by X, and the 210
BB pairs by Y. Assume the D product lies in $[0.808,0.816]$ as checked by
[pair.py](proof/pair.py), and all other products are at most $0.816$.
The triples DXX, XXY, YYY have multiplicities $21,420,1330$.
Every pair of a type $p$ occurs in the same number
$m_{pT}=n_T\#_T(p)/n_p$ of triples of type $T$.

The [N18 crossing kernel](../references/study/cross/README.md) works with
these two marked labels. Set the crossing multiplier to zero and delete the
side feature. At each root $i$ let $\zeta_j$ be the complex tangent projection
of $x_j$. Subtract the squared norms of linear transformations of
$\sum_{j\ne i}\zeta_j^k\phi_{ik}(t_{ij})$, and the Legendre squares
$\sum_{i,j}(Z_\ell)_{c_i c_j}P_\ell(t_{ij})$ where $c_i$ is the class.
All matrices are Gram matrices of the supplied dyadic factors. The radial
features are Chebyshev polynomials through degree $K_i-k$ with $K_i=12$. At orders through
5 append one feature supported on D at an A root or X at a B root. It is
the scaled interval coordinate for $k=0$ and the indicator for $k\ge1$.
For rooted cross terms use the real parts of
$(\overline{\zeta_j}\zeta_h)^k$, calculated by the two-step recurrence
in [general.py](proof/general.py).

Add each root's tangent force dotted with
$\sum_{j\ne i} s_{ij}(t_{ij})\operatorname{proj}_{x_i^\perp}x_j$.
This vanishes by stationarity. Its diagonal contribution at endpoint $i$
is $s_{ij}(t)(1+t)f(t)/2$. The remaining pair terms are distributed among
incident triples by polynomial shares. For each type $p$ all but one share
are free, and the last share is the remainder divided by its multiplicity
$m_{pT}$. The diagonal terms of the Legendre squares enter separately.
If $C_T$ is the certified triple constant before loss, the result is
$$
 E\ge\sum_T n_T(C_T-\epsilon_T)
 -\sum_\ell(2(Z_\ell)_{AA}+21(Z_\ell)_{BB}).
$$

[split.py](proof/split.py) uses two half intervals for the radial
approximations on X and Y. Each approximation is checked on its half by
multiplying by the appropriate chord power and using univariate Bernstein
subdivision. All force multipliers and square features keep their **original
full-interval coordinates**. The derivative error is charged with the sum of
absolute force coefficients since the Chebyshev functions and tangent products
have magnitude at most one. The local approximations replace only the
potential with diagonal force terms and the radial derivative. For a triple
type, use the worst loss over its subboxes. Identical pair types may be
sorted by their half-interval indices because exchanging them is a relabeling
of the triangle preserving the classes. The 3, 6 and 4 subboxes cover DXX,
XXY and YYY respectively. The checker uses the Gram determinant as a
nonnegative constraint and includes its boundary. The dyadic tensor
arithmetic in [bern.cpp](proof/bern.cpp) is unchanged from N18.

## Excluding crossings at two thresholds

This is a sharper version of the
[N18 crossing argument](../references/study/cross/README.md).
Assume short arcs at four distinct labels cross and have endpoint products
$u,v\ge a=0.501$ with $u+v\ge a+a_2$ where $a_2=0.531$. Use the weakened
uniform upper bound $b=0.810$. Let $s_i$ be the four products between the
two pairs of endpoints. No a priori lower bound on $s_i$ is needed.

At the crossing, two convex combinations $y,z$ of the diagonal pairs are
positively collinear. Write their weights as $(1\pm A)/2,(1\pm B)/2$,
and put $X=A^2,Y=B^2,L=X+Y+XY$, $r=(1+u)/2,s=(1+v)/2$ and
$p_0=(1+a)/2,p_2=(1+a_2)/2$. Then
$$
 F=y\cdot z=\sqrt{(r+(1-r)X)(s+(1-s)Y)}\le b.
$$
Both norms lie in $[\sqrt{p_0},b/\sqrt{p_0}]$. In particular the diagonals
have product at most $2b^2/p_0-1\le0.749$. The more heavily weighted endpoint
of the first diagonal has product with the crossing direction at most
$b/\sqrt{p_0}$ by averaging over the other diagonal. Its square is
$$
 1-\frac{r(1-r)(1-|A|)^2}{r+(1-r)A^2}.
$$
This increases in $r\ge p_0>1/2$ and $|A|$. The checker compares at
$r=p_0$ and $|A|=0.281$, so $X,Y\le h=0.281^2$ by symmetry.

The extra geometric step uses the diagonal sum **before** estimating the
four side terms. Decrease $u,v$ to values with the minimum allowed sum,
keeping each at least $a$ and $X,Y$ fixed. The partial derivatives of
$4F$ are bounded below by $(1-h)p_0/b\ge\lambda=0.853$ on this path,
since the first is $(1-X)\|z\|/\|y\|$ and the other is analogous.
On the minimum-sum segment $r+s=p_0+p_2$, the squared product $F^2$ is
concave in $r$, hence is bounded below by the smaller endpoint value.
With $p=0.7579\le\sqrt{p_0p_2}$ this gives
$$
 F^2\ge p^2+p_0(1-p_2)(X+Y)+(1-p_0)(1-p_2)XY\ge(p+cL)^2,
 \qquad c=0.1118.
$$
For the second inequality use $XY\le h(X+Y)/2$ and
$L^2\le 2h(1+h/2)^2(X+Y)$. All numerical inequalities, including
the signs of the coefficients used here, are checked by
[verify.py](proof/verify.py). Restoring the original products gives
$4F\ge 4p+4cL+\lambda(u+v-a-a_2)$.

The weights in $4F$ deviate from one by four numbers summing to zero
whose squared sum is $4L$. Cauchy–Schwarz and the square inequality
$2\sqrt{LQ}\le4cL+Q/(4c)$ give
$$
 G=\sum_i\left(s_i-p+\frac{(s_i-p)^2}{4c}\right)
       -\lambda(u+v-a-a_2)\ge0.
$$
If some side product were below $S=0.538$, put $d=(b-S)/4$.
Its weight implies $F<b-d(1-|A|)(1-|B|)$. But $0\le d\le2c$ and
$$
 d(1-|A|)(1-|B|)+c(X+Y)
 \ge d-dw+\tfrac{2c+d}{4}w^2\ge\frac{2cd}{2c+d}\ge b-p,
 \qquad w=|A|+|B|,
$$
contradicting $F\ge p+cL$. This proves the claimed side interval.

Use the same two-class calculation with four marked labels, 19 others,
four S pairs, two D pairs, 76 X pairs and 171 Y pairs. The five triple counts
for SSD, SXX, DXX, XXY, YYY are $4,76,38,684,969$. Here $K_i=9$. Append
the additional S feature at A roots and subtract both $\mu G$ and
$\sigma(u+v-a-a_2)$ for the two nonnegative dyadic multipliers. The
Legendre diagonal weights become 4 and 19. The verified lower bound
exceeds the ceiling. The ordinary optional crossing bound sets $a=a_2$,
$p=p_0$ and $\sigma=0$.

## Consequences

At threshold $q=0.516$, any two contacts obey the excluded diagonal-sum
condition. A fourth vertex in a closed small contact triangle would be
the normalization of a convex combination $v$ of its three vertices.
Its average product with those vertices using the same weights would be
$\|v\|\ge\sqrt{(1+2q)/3}>0.810$. The analogous argument on any short
arc of product at least $0.501$ uses $\sqrt{(1+0.501)/2}>0.810$.
Thus arcs cannot overlap or contain other vertices, and the small side of
every contact triangle is empty. Degenerate triangles are excluded by the
same arc argument. Four pairwise contacts project from a common hemisphere
to a planar four-tuple. In convex position the diagonals would cross, and
in nonconvex position the empty-triangle or empty-edge condition would fail.
Deleting edges preserves these conclusions at every larger threshold.

These calculations establish necessary conditions for a minimizer.
Global classification and uniqueness are separate problems.
