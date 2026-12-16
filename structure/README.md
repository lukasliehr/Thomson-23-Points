# Exact structural restrictions for N = 23

Assume a collision-free stationary configuration of 23 unit vectors in three dimensions. Write $t_{ij}=x_i\cdot x_j$, $f(t)=(2-2t)^{-1/2}$ and $E=\sum_{i<j}f(t_{ij})$. Assume $t_{ij}\le 0.816$ for distinct labels. The product cap needs its own proof. Let $U=203.930190663$.

**The six certificates give $E>203.860291683$.** If also $E\le U$, join a pair when $t_{ij}\ge 0.53$. The resulting simple graph satisfies

$$
3\le d_i\le7,\qquad m\ge50,\qquad H=T-2m+84\le3,\qquad
V=\sum_i\frac{(d_i-5)(d_i-6)}2\le20.
$$

Here $m,T$ count edges and graph triangles. No planarity, connectivity or degree hypothesis enters these six checks. The independent separation and crossing results are needed to apply the conclusions to a minimizing spherical map. The gap between this lower bound and the candidate is still about 0.070.

## Replay

Run `bash structure/replay.sh` from the project root with Python including python-flint and assertions enabled, and a C++20 compiler supporting signed 128-bit integers. [The driver](check_all.py) checks the fixed hypotheses and rational target inequalities. [The replay](replay.log) ran on Worldstream in roughly 42 seconds on one core. The formulas use the N16 [integer Bernstein routines](../references/study/counts/ref) retained by the N17–32 study. In the search directory on Worldstream these same files were under `counts/ref`. The two trees matched by SHA-256.

| File | Result rounded outwards |
|---|---|
| [d253](certs/d253.json) | A vertex of degree at most 2 forces $E>203.932615719$ |
| [d853](certs/d853.json) | A vertex of degree at least 8 forces $E>203.945707356$ |
| [H53](certs/H53.json) | $H<3.798$ |
| [m53](certs/m53.json) | $m>49.233$ |
| [v53](certs/v53.json) | $V<20.636$ |
| [global14](certs/global14.json) | $E\ge8965870445976405872757/43980465111040000000$ |

## Consequences for a crossing-free short-arc drawing

No vertex lies inside a short contact triangle or on one of its edges. A normalized convex combination of three mutually adjacent vertices has a weighted average product with them of at least $\sqrt{(1+2\cdot0.53)/3}>0.816$. Thus every 3-cycle is facial on its short side. No other side of a 3-cycle can be a face, since a whole component consisting of a triangle would violate the degree bound.

Take the embedding of each connected component separately. Every face walk has length at least three. Summing Euler's identity in all $c$ components gives

$$
H=8(c-1)+\sum_{F:\,|F|\ge4}(|F|-4).
$$

It follows that the graph is connected and every face has length at most seven. A repeated vertex in a face walk would split it into two closed walks each of length at least three, since an immediate reversal would require degree one. One of the two walks must then be a triangle. At either intermediate vertex of this triangular subwalk the face in question takes one sector and the empty triangle takes the opposite sector, forcing degree two. Thus no facial walk repeats a vertex. In a connected plane graph a cut vertex would be repeated on the face between consecutive blocks. This proves **2-connectivity**.

In particular $50\le m\le63$, $0\le H\le3$, and $V=3n_3+n_4+n_7\le20$. If $f_k$ counts faces of length $k$, then

$$
f_5+2f_6+3f_7=H,\qquad f_4+2f_5+3f_6+4f_7=63-m.
$$

Every degree-three point is incident to at most two triangles. Three would give a planar $K_4$ with four facial triangles, impossible in this connected graph. These restrictions alone allow missing edges, separating pairs, and degree-three points.

## Certificate identities

For a root $i$ let $\xi_{ij}$ be the complex coordinate of the tangent projection of $x_j$ in an orthonormal frame. For $u=t_{ij}, v=t_{ik}, w=t_{jk}$ write $Q_k$ for the angular polynomials given by $Q_0=1$, $Q_1=w-uv$ and
$$
Q_{k+1}=2(w-uv)Q_k-(1-u^2)(1-v^2)Q_{k-1}.
$$
With $k$ now denoting the angular order, these are real parts of powers of the complex inner product of the projections. Gram factors implement nonnegative sums of squares $\sum_i\|\sum_{j\ne i}\xi_{ij}^k F_k^T B_k(t_{ij})\|^2$. The Legendre addition formula gives the other nonnegative terms. Stationarity gives $\sum_{j\ne i}f'(t_{ij})(x_j-t_{ij}x_i)=0$. Dotting with a weighted sum of tangent projections at the same root permits the force correction. Each pair occurs in 21 triples.

[The one-pole check](verify_degree.py) adapts the [study's four-class identity](../references/study/valence/README.md). Mark a pole and split the remaining labels into sets $A,B$ of sizes $d,22-d$. At $d=2$ pad the neighborhood to size two and require only $t_{Pi}\le0.53$ on $B$. At $d=8$ choose any eight neighbors and require only $t_{Pi}\ge0.53$ on $A$. All off-diagonal products obey the cap. The triple multiplicities are $\binom d2,d(22-d),\binom{22-d}2,1540$. The exact checker subtracts the certified loss times the multiplicity in each class.

[The count check](verify_count.py) adapts the [study's affine count certificates](../references/study/counts/README.md). With $W=\sum_i\binom{d_i}2=10m-345+V$ and $C=1771$, add $a j/21+b 1_{j=3}+c\binom j2+d/C$ to the triple with $j$ edges. Summing adds $am+bT+cW+d$. The Legendre diagonal charge is $23\sum_\ell z_\ell$. The driver checks the rational implications with the crude bounds $0\le m\le253$, $-422\le H\le1855$ and $0\le V\le3128$ to absorb tiny coefficient roundoff. No local degree multipliers are used.

[The global check](verify_global.py) uses the [unmarked three-point identity](../references/study/threepoint/README.md) at order 14 with 24 Legendre coefficients. It has no count correction. Put $B_k(t)=(T_0,\ldots,T_{14-k})$ at $y=(2t+1-0.816)/(1+0.816)$ and $G_k=F_kF_k^T$. Put $K(u,v,w)=\sum_k Q_k B_k(u)^TG_k B_k(v)$. The force multiplier $L$ is the Chebyshev polynomial listed in the witness at $y$. For each triple the checker bounds below
$$
-c-\frac{23}{C}\sum_\ell z_\ell+
\sum_{\rm cyc}\left[
\frac{f(u)(1-(1+u)L(u))-2K(u,u,1)-2\sum_\ell z_\ell P_\ell(u)}{21}
-2K(u,v,w)-(w-uv)(L(u)f'(v)+L(v)f'(u))
\right].
$$
The sum is at most $E-Cc$. The split at 0.4 only improves polynomial approximation. Both closed sides use the same global $B_k,L$ and the same Legendre coefficients. All four triple types pass with loss $2\cdot10^{-7}$ per triple. The code computes $C(c-2\cdot10^{-7})$ exactly.

Every approximation of a radial function is certified on its complete chord interval after multiplying through by the positive chord or its cube. Errors in the approximation of $f'$ are paid with the absolute coefficient sum of the force multiplier, using $|w-uv|\le1$ on realizable triples. The checker converts the resulting rational polynomials to Bernstein form, rounds the residual down and the Gram determinant up, and bisects with directed integer arithmetic. For the global test the script raises the tensor degree from 24 to 28 in both Python and C++. This covers the degree-28 diagonal terms. Any residual losses from subdivision are deducted explicitly. The sampled optimizers have no role in the replay.

## Additional Delaunay restriction

[The degree-three lemma](DELAUNAY.md) uses stronger independent product and covering bounds of 0.81. Its separate replay is `bash structure/replay_delaunay.sh`.
