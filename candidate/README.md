# Candidate comparison for 23 points

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

Run `bash candidate/check.sh` from the project root using Python, python-flint 0.8.0 and NumPy. [The replay](replay.log) ran on worldstream. The [survey's local argument](../references/study/study/LOCAL.md) and its two checks supply an exact stationary local minimizer $P$ within $10^{-43}$ coordinatewise of the row-normalized [integer table](reference.txt), $E(P)<203.930190663$, and six graph symmetries.

Write $D=Y-P$ after orthogonal alignment minimizing $\|D\|_F$. Let $d$ stack its rows, $s_i=\|d_i\|^2$, $S=\sum s_i$, $\Delta=YY^T-PP^T$, and $\delta^2=\sum_{i<j}\Delta_{ij}^2$. The new checks prove

$$ E(Y)-E(P)\ \ge\ 0.001\delta^2+0.001 S $$

under **any one** of these hypotheses.

* $\delta\le0.37$ or $S\le0.37^2/7.55$.
* Every $|\Delta_{ij}|\le0.028$.
* The **63 contacts alone** satisfy $|\Delta_{ij}|\le0.0065$, and opposite vertices of each pair of triangles sharing an edge have product at most $0.53$.

The last criterion gives [22 remaining closed slabs](open-slabs.json) for the candidate at any threshold in $[0.46,0.53]$. [slabs.py](slabs.py) proves coverage. All **22 exclusions remain open**. For each of 11 contact orbits its representative product is constrained to be at most or at least the indicated integer times $10^{-9}$. Exclude these from the original labelled graph domain, optionally intersected with proved bounds. A violated inequality anywhere in the orbit can be moved to that representative. No symmetry of $Y$ is required. The complement is inside the third criterion since the center error is below $10^{-9}$ and the stopping halfwidth is $0.006499999$.

A different sufficient route is a single lower bound for $E(Y)-c\|g(Y)-\tau\|^2$, with $g$ the unordered Gram entries. If $\|\tau-g(P)\|<10^{-6}$ and $c>0$, any lower bound above $203.930190663-c(0.36999)^2$ suffices. For $c=1/5000$ the required bound is $B>203.93016328447998$. Obtaining such a comparison on the whole candidate domain remains open.

## Why the contacts suffice

[edges.py](edges.py) uses the 42 triangles of the [contact graph](graph.json). For an oriented edge $(i,j)$, use the right-handed frame with first vector $x_i$ and second the normalized projection of $x_j$ onto its tangent plane. In that frame a third vertex with products $u=t_{ij},v=t_{ik},z=t_{jk}$ has coordinates

$$ (v,q,\pm h),\qquad q=(z-uv)/\sqrt{1-u^2},\qquad h=\sqrt{1-v^2-q^2}. $$

For both incident triangles the checker verifies $h>0$ throughout the edge intervals. Equal signs would force the opposite product $vv'+qq'+hh'>0.53$. Thus the signs are opposite for both $Y$ and $P$. The checker traverses the connected triangle adjacency graph, so one overall reflection makes all corresponding face orientations agree.

Reversing an edge frame uses the angle $\arccos u$ and changes the normal sign. Turning $(i,j)$ into $(i,k)$ in a face uses the signed angle with magnitude $\phi=\arccos((z-uv)/\sqrt{(1-u^2)(1-v^2)})$. The checker bounds each angular change between $P$ and $Y$ by interval evaluation. For a turn it also uses the mean value bound $0.0065\|\nabla\phi\|_1$ with

$$ \nabla\phi=\frac{((v-uz)/(1-u^2),(u-vz)/(1-v^2),-1)}
 {\sqrt{1+2uvz-u^2-v^2-z^2}}. $$

The radicand is separately concave, hence bounded below by the least corner value. Composing orthogonal frame changes adds at most the sum of their angular errors by the spherical triangle inequality. Start in any frame with first vertex $i$ and finish at any with first vertex $j$. Dijkstra gives a path cost $e$ rounded upward. Then $|\arccos t_{ij}(Y)-\arccos t_{ij}(P)|\le e$. Taylor's inequality for cosine gives a product error at most $\min(e,\sqrt{1-a^2}e+e^2/2)$ at $a=t_{ij}(P)$. Summing squares, using the given width directly on contacts, gives $\delta<1.305$.

Alignment makes $P^TY$ symmetric positive semidefinite. With $\rho=7.58$, the checker verifies $P^TP\succ\rho I$. The [alignment identities](../references/study/inner/README.md) give $S\le3\delta^2/\rho$ and $S(\rho-S/2)\le\delta^2$, so $\sqrt S<0.49$.

Write $(Ud)_i=p_i\cdot d_i=-s_i/2$, $J=I-U^TU$, $Rd=\sum p_i\times d_i=0$. Let $(Ld)_{ij}=p_i\cdot d_j+p_j\cdot d_i$ on contacts. Define
$$ K=JL^TLJ+U^TU+10R^TR. $$
The checker proves $K\succ0.58^2I$. The vector $(LJd,Ud,\sqrt{10}Rd)$ differs from $(\Delta_{\rm edges},0,0)$ by a vector of squared norm at most
$$s^THs=\sum_i s_i^2/4+\sum_{ij\ {\rm edge}}\big[2s_i s_j+a_{ij}^2(s_i+s_j)^2/2\big],$$
since the pair error is $d_i\cdot d_j-a_{ij}(s_i+s_j)/2$ up to sign. For each row $i$, $1.6^2K$ dominates the diagonal matrix repeating $H_{ij}$ three times per $j$. Multiply by $s_i$ and sum to get $s^THs\le1.6^2 S d^TKd$. Hence, for $t=\sqrt S$,
$$ \sqrt{63}(0.0065)\ \ge\ \|\Delta_{\rm edges}\|\ \ge\ 0.58t(1-1.6t). $$
Concavity rules out $[0.11,0.49]$ by its endpoints. This proves the claimed displacement criterion.

## Local comparison

[check.py](check.py) adapts the [18-point weighted proof](../references/study/inner/README.md). Here are all changes needed to apply its derivation. Set $c=0.001$, $k=12$, and $r^2=0.37^2/7.55$ for the ball or $253w^2/7.55$ for the box, $w=0.028$. The alignment estimates give $S\le r^2$. In the box the cited row estimate with 22 other vertices, $\rho=7.58$ and lower bound $7.55$ gives $\sum s_i^2\le r^4/3$. In the ball use simply $r^4$.

For a pair write $a=p_i\cdot p_j$, $b=(2-2a)^{-1/2}$, $l=p_i\cdot d_j+p_j\cdot d_i$ and $q=d_i\cdot d_j$. The lower bound on its energy difference is
$$ b^3(l+q)+1.5b^5(l^2+2lq)+2.5b^7l^3-\gamma b^5q^2. $$
For the ball use the [supporting inequality](../references/study/study/LOCAL.md) with $\gamma=49/16$, valid since $2-2a>0.5$ and $\sqrt2r<0.25$. For the box use the degree-five Taylor argument of the weighted proof with $\gamma=2.1$, $|b^2\Delta_{ij}|\le w/0.5$ and $|b^2q|\le r^2$. The two endpoint checks certify the completed square.

Use $Q,C_3,B_0,K_0,K$ of the weighted proof with $9$ replaced by $12$ and $1.95$ by $\gamma$. In particular the off-diagonal entries of $K_0$ are $(\gamma b^5+c)/2$. The same stationarity and radial decomposition give
$$E(Y)-E(P)-c\delta^2\ge d^TB_0d+C_3(d)-s^TKs.$$
The witness matrix $T$ dominates the repeated diagonal of each row of $K$, so $B=B_0-r^2 T$ suffices and is verified above $0.05I$.

For the ball take $H=(I/r^2+20U^TU/r^2+10R^TR)/(1+20r^2/4)$. For the box, $W$ is the zero-one adjacency of pair orbits 18, 19, 20, 21, 23, 33 and 36, numbered from zero. The test verifies $W\prec4.38I$. With $d^TVd=\sum_{i<j} W_{ij}l^2$, expand $l=\Delta_{ij}-q$ to bound this by
$$\tau^2=w^2\sum_{i<j}W_{ij}+4.38wr^2+r^4/2.$$
Use $0.15I/r^2+0.85V/\tau^2$ in place of $I/r^2$ and denominator $1+20r^2/12$. Both choices give $d^THd\le1$.

[symmetry.py](symmetry.py) expands a signed-permutation tensor per witness in an explicitly verified rational orthogonal basis. Compression is only a way of specifying integers. The checker repairs the symmetric part of the tensor to the exact cubic by the cyclic average from the weighted proof. Its interval matrix test $\big[\operatorname{tr}(B^{-1}F_i B^{-1}F_j)\big]\prec0.98^2H$ gives $|C_3(d)|\le0.98d^TBd$ by Frobenius norm. This leaves $0.02(0.05)S$ as required.

## Proved exterior cuts

[verifycuts.py](verifycuts.py) checks independently for each slab the [labelled Legendre inequality](../references/study/zonal/README.md) through degree eight, with factor entries in units of $2^{-15}$. The tighter table uses threshold 0.518. The wider table permits contacts $\ge0.46$ and other products $\le0.53$. Both assume the separate cap $0.816$. The base intervals include the common-neighbor Cauchy bound. Each slab restricts one representative only. An automorphism carries the exclusion to every member of its orbit.

| Domain | Cuts | Individual endpoints | Pairs narrowed | Lower bound in every excluded slab |
|---|---:|---:|---:|---:|
| 0.518 | 41 | 211 | 163 | 203.931961242 |
| Wider | 26 | 127 | 115 | 203.9326795887 |

The checker uses 64 chord segments, degree 17 after clearing the positive chord, and exact rational Bernstein ratios rounded down at scale $2^{26}$. Negative multipliers are charged an additional unit per unit magnitude. Matrix products use signed 64-bit integers, with a tested multiplier row sum below $2^{34}$ and absolute table entries at most $2^{28}$. The final sum uses Python integers. The resulting cuts narrow noncontacts only. They are independent of the still open contact slabs. The verification log rounds product boundaries for display. Exact endpoints come from [configcuts.py](configcuts.py) and the compressed witnesses.


The [optional proposal scripts](discovery/README.md) regenerate the four compressed inputs. Their floating-point output is outside the proof.
