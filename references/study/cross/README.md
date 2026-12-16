# Crossing exclusion for 17 and 18 points

Let $E=\sum_{i<j}(2-2x_i\cdot x_j)^{-1/2}$ for distinct unit vectors in $\mathbb R^3$. Join two vertices by the shorter great-circle arc if their product is at least $a$. Assume stationarity of $E$ on the product of spheres and the pair bound $x_i\cdot x_j\le b$ for all distinct labels.

| $N$ | $a$ | $b$ | Upper target $U$ | Lower bound given a crossing | Exact witness | Replay |
|---|---|---|---|---|---|---|
| 17 | .35 | .734 | 106.05040484 | $>106.065891152$ | [N17.json](N17.json) | [log](N17.log) |
| 17 | .33 | .734 | 106.05040484 | $>106.055278353$ | [N17-330.json](N17-330.json) | [log](N17-330.log) |
| 18 | .37 | .744 | 120.08446745 | $>120.097646880$ | [N18.json](N18.json) | [log](N18.log) |
| 18 | .36 | .744 | 120.08446745 | $>120.086397579$ | [N18-360.json](N18-360.json) | [log](N18-360.log) |

Consequently at $E\le U$ the drawing is planar, every contact triangle bounds a face, and there is no four-clique. These conclusions persist for larger thresholds by deleting edges. The [separation checks](../separation/) supply the independent bounds on the competitor and $b$. Nothing about the prescribed combinatorics, degrees or symmetry of a putative minimizer is assumed here.

## Exact replay

The proof extends [N16, smaller/bounds, §§1–3](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds/README.md) and its [exact crossing checker](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds/check_cross.py). Use Git, Bash, C++20 and Python with python-flint and assertions enabled. Run in this directory with an absolute path to the N16 repository, which must contain commit `094168ed9815742b62607a49b38f8a9c9fc9f3be`.

```bash
bash replay.sh /absolute/path/to/Thomson-16-Points
```

[reference.sh](reference.sh) reads four files from the pinned revision and checks their Git object IDs. For an already staged copy, use `bash replay.sh --staged`. The two text substitutions expose the number of labels and the last order with pair indicators. [verify.py](verify.py) supplies the geometric estimates below, the multiplicities and the two pair charges. The imported [Bernstein checker](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/reduction/degree) checks all five triple polynomials. Arithmetic affecting acceptance uses rationals and directed integer bounds. The reported losses are zero in all thirty boxes.

## Geometry

Suppose two contacts with four distinct endpoints cross. Write $u,v\ge a$ for the diagonal products and $s_1,\ldots,s_4$ for the products between the two diagonal pairs. They need no a priori lower bound. Let $p=(1+a)/2$. At the crossing, a convex combination $y$ of one pair with weights $(1\pm A)/2$ is positively proportional to a convex combination $z$ of the other pair with weights $(1\pm B)/2$.

Put $r=(1+u)/2$, $X=A^2$, $Y=B^2$. Then $\|y\|^2=r+(1-r)X$, and similarly for $z$ using $v,Y$. Both squared norms are at least $p$. As $y\cdot z=\|y\|\|z\|\le b$, both norms are at most $b/\sqrt p$, hence both diagonals are at most $2b^2/p-1$.

| $N$, $a$ | $t$ | $c$ | $\lambda$ | side lower endpoint | diagonal upper endpoint |
|---|---|---|---|---|---|
| 17, .35 | .205 | .1591 | .880 | .444 | .597 |
| 17, .33 | .237 | .1629 | .855 | .383 | .621 |
| 18, .37 | .212 | .1540 | .879 | .452 | .617 |
| 18, .36 | .229 | .1559 | .866 | .421 | .629 |

For the endpoint of greater weight in $y$, its product with the crossing unit vector equals $(r+(1-r)|A|)/\|y\|$ and is at most $b/\sqrt p$ by using $z$. Its square is $1-r(1-r)(1-|A|)^2/(r+(1-r)A^2)$, increasing in both $r\ge p>1/2$ and $|A|$. The checker compares at $r=p$ and $|A|=t$, obtaining $|A|,|B|<t$.

With $h=t^2$ and $L=X+Y+XY$, the N16 square bound gives
$$
\sqrt{(p+(1-p)X)(p+(1-p)Y)}\ge p+cL.
$$
Indeed, the difference of the squares is $[p(1-p)-2cp](X+Y)+[(1-p)^2-2cp]XY-c^2L^2$. Use $XY\le h(X+Y)/2$ and $L^2\le 2h(1+h/2)^2(X+Y)$, with the signs checked in the verifier.

**Sharper diagonal slope.** Move $u,v$ up from $a$ with $A,B$ fixed. The partial derivative of $4\|y\|\|z\|$ in $u$ is $(1-X)\|z\|/\|y\|$. Along the entire rectangle the norms lie in $[\sqrt p,b/\sqrt p]$. Both partials are at least $(1-h)p/b\ge\lambda$. Thus
$$
4y\cdot z\ge 4p+4cL+\lambda(u+v-2a).
$$
The four weights in $4y\cdot z$ are $(1\pm A)(1\pm B)$. Their deviations from one have sum zero and squared sum $4L$. Applying Cauchy–Schwarz and completing a square gives $4y\cdot z\le\sum_i s_i+4cL+\sum_i(s_i-p)^2/(4c)$. Consequently
$$
G=\sum_i\left(s_i-p+\frac{(s_i-p)^2}{4c}\right)-\lambda(u+v-2a)\ge0 .
$$

**Sharper side interval.** Write $S$ for the tabulated lower endpoint and $d=(b-S)/4$. If some side product were below $S$, the weighted average $y\cdot z$ would be strictly below $b-d(1-|A|)(1-|B|)$. For $w=|A|+|B|$ and $0\le d\le2c$, one has
$$
 d(1-|A|)(1-|B|)+c(X+Y)
 \ge d-dw+\frac{2c+d}{4}w^2\ge\frac{2cd}{2c+d}.
$$
The first inequality leaves $(2c-d)(|A|-|B|)^2/4$. The checker uses $S\le b-8c(b-p)/(2c-(b-p))$, so the right side is at least $b-p$. This contradicts $y\cdot z\ge p+c(X+Y)$. Thus each $s_i\ge S$.

## Stationary energy inequality

Use the four marked vertices as class $A$ and the remaining $m=N-4$ as class $B$. The pair types $S,D,X,Y$ are sides, diagonals, interclass pairs and pairs in $B$. They occur $4,2,4m,\binom m2$ times. The five triples $SSD,SXX,DXX,XXY,YYY$ have counts $4,4m,2m,4\binom m2,\binom m3$. Every pair of a type occurs in the same number of triples of each type, by the quadrilateral's dihedral relabelings and permutations of $B$.

For a root $i$, project its other points into a complex tangent coordinate $\zeta_j$. For each order $k$, the squared norm of a linear transformation of $\sum_{j\ne i}\zeta_j^k\phi_k(t_{ij})$ is nonnegative. Here $t_{ij}=x_i\cdot x_j$. The radial features are $T_0(t),\ldots,T_{K-k}(t)$ for Chebyshev polynomials $T_j$. Append two slots for root class $A$ (pair types $S,D$) and one for class $B$ (pair type $X$). At order zero these record the scaled box coordinate on the named pair type. For $1\le k\le M$ they record its indicator. Unmatched slots are zero and orders above $M$ have no extra slots. N17 uses $(K,M)=(7,1)$ at .35 and $(8,5)$ at .33. N18 uses **$(K,M)=(7,4)$** at .37 and $(9,5)$ at .36. The sum-of-squares argument permits this extension because each feature depends only on the rooted pair.

The tangent identity $\sum_{j\ne i}(2-2t_{ij})^{-3/2}\zeta_j=0$ supplies the stationarity multipliers. Subtract the nonnegative root squares, the Legendre squares on the classes and $\mu G$ with $\mu\ge0$. Use the pair shares and exact radial approximation checks in N16 §§2–3. Each verified triple contributes at least its constant $C_T$ minus its loss $\epsilon_T$. The class Legendre diagonal terms give
$$
 E\ge E-\mu G\ge
 \sum_T n_T(C_T-\epsilon_T)
 -\sum_\ell \bigl(4(Z_\ell)_{AA}+m(Z_\ell)_{BB}\bigr)>U .
$$
The contradiction excludes every crossing.

## Passage to the graph

If a point were in the closed small spherical triangle of three contact vertices, it would be the normalization of a convex combination $v$ of those vertices. Its scalar product with $v$ would equal $\|v\|\ge\sqrt{(1+2a)/3}>b$, by summing the products in the convex combination. This contradicts the pair cutoff for a fourth label. The same argument for two vertices excludes a third label on any contact arc. Thus the crossing-free drawing has empty triangular faces. Any four-clique lies in a hemisphere and projects centrally to a planar four-tuple in convex position. Its diagonals would cross, completing the exclusion.

## Optional numerical search

[discover.py](discover.py), [model.py](model.py) and [search.py](search.py) use NumPy, SciPy and Clarabel. The search solves sampled semidefinite programs, finds low-slack triples and adds constraints. It clips negative eigenvalues of numerical Gram matrices, rounds factors to dyadics and reduces the five constants slightly for faster replay. Numerical solver outputs can vary. The commands below produce a separate trial file and check it.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
python3 discover.py 18
python3 verify.py trial18.json ./bern
```

For the .36 run substitute `18-360` for `18` in both commands. This uses [polish.py](polish.py) for a second optimization with the positive semidefinite matrices fixed. It fits the univariate shares, stationarity multipliers, crossing weight and constants while adding constraints at newly found low-slack triples. In this example six rounds reduced the estimated total loss from about .013 to .00011 before the final reduction of the constants.

## Two different diagonal thresholds

The extra checks assume $u,v\ge a$ and $u+v\ge a+a_2$. They subtract $\sigma (u+v-a-a_2)$ with $\sigma\ge0$ in addition to $\mu G$. The geometric proof uses the smaller $a$ for both diagonals. The two diagonal residual shares together account for exactly this additional term. All other arguments are unchanged. The empty triangle test uses the larger threshold $a_2$, while $p>b^2$ excludes a third vertex on an arc at the lower threshold.

| $N$ | $a$ | $a_2$ | $b$ | $t,c,\lambda$ | side lower, diagonal upper | $K,M$ | lower bound given such a crossing |
|---|---|---|---|---|---|---|---|
| 17 | .30 | .37 | .734 | .286, .1681, .813 | .286, .658 | 9, 5 | $>106.052845891$ ([witness](N17-mixed.json), [log](N17-mixed.log)) |
| 18 | .35 | .37 | .744 | .246, .1577, .852 | .390, .641 | 10, 5 | $>120.084736798$ ([witness](N18-mixed.json), [log](N18-mixed.log)) |

For a crossing-free maximal planar contact drawing at threshold $q\ge a$, any nonedge with product at least $\max(a,a+a_2-q)$ could be drawn as a shorter arc without crossing an existing edge. Indeed a crossing would meet the prohibited diagonal-sum condition, and the added arc contains no other vertex. This contradicts maximality. At $q=.37$, all nonedges in a maximal map therefore have products **below .30 for N17** or **below .35 for N18**. At $q=.35$ the N17 conclusion is below .32. These bounds use maximality.

The optional discovery script accepts `17-330`, `17-mixed` and `18-mixed` for the other three witnesses. The mixed N18 run uses a denser grid in the final fixed-matrix refit.
