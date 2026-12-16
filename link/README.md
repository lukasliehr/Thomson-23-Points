# The 378 hardest cases from the graph pass

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

[Signed witnesses](../rapid/trees/) · [Complete graph replay](../rapid/replay.log) · [Conditional thresholds](caps.csv) · [Conditional tree thresholds](conditional.csv)

Of 378 graphs, **249 are excluded in full**, 125 by one comparison and 124 by trees. In total 719 leaves passed. The smallest certified excess over $U$ was greater than $7.85\cdot10^{-6}$. The 129 outstanding graphs include the reference solution.

## Joint comparison

Use the [six positive-semidefinite factors and continuous face inequality](../stage3/README.md). Extend it in three ways.

1. Increase the signed Chebyshev transfer from six to ten terms. At each edge its two contributions cancel identically.
2. Use $-H_e(t)J-G_e(t)J/(1+10|J|)$ on both sides. Both nonnegative weights use the same six-function basis. The [bounded hinge proof](../charges/extended/README.md) includes the derivative identities at zero.
3. Apply the [opposite-vertex transfer](../regular/README.md) in addition. Use at most one nonzero triple $(A,B,C)$ per opposite pair. For midpoint projection $p$, absolute normal projection $h$ and shared product $s$ use the corner term
$$
 w(s)[A(p-.75)-C/2]+(1-w(s))B(h-.6).
$$
Here $A,B\ge0$, $w=y^2(3-2y)$, $y=\operatorname{clip}((.69-s)/.24,0,1)$. For opposite product $r$ the nonedge receives
$$
 \min\{A(1.5-\sqrt{2+2r})+C,\ B(1.2-\sqrt{2-2r})\}.
$$
It is bounded above by the convex combination using $w,1-w$. The inequalities $p+p'\le\sqrt{2+2r}$ and $h+h'\le\sqrt{2-2r}$ follow from the projections of the sum and the difference of the two opposite vectors. The latter uses their opposite signs in the radial triangulation. Thus the sum of the three additions is nonpositive. Both nonedge alternatives are checked across the full interval. In the program the half-potential takes half the correction before the factor two is restored.

## Domain reduction in a child

Let $a_{ik}$ be the larger of $.3122$ and the inherited lower endpoint of edge $ik$. For a nonedge $ij$ with $m>0$ common neighbors $C$ use
$$
 t_{ij}\ge \frac{\big(\sum_{k\in C}(a_{ik}+a_{jk})\big)^2}{2m(1+(m-1).808)}-1.
$$
This is Cauchy–Schwarz applied to $x_i+x_j$ and $\sum_{k\in C}x_k$. In the code the fixed decimal endpoint is rounded down before taking the maximum. If **every** edge joining two members of $C$ has product at least $.528$, the nonedge upper bound can be reduced from $.5264$ to $.498$. Otherwise a nonedge of product at least $.498$ would cross an edge of which it is the opposite pair, by the [single crossing result](../distances/OPPOSITE.md). The sum of products would be at least $1.026>1.02552$, impossible. If there are multiple edges with this opposite pair the premise tests all of them. This is separate from the choice of one edge for a nonzero transfer.

## File format and continuous verification

The original logical record is a pair consisting of the zero-based graph index in [the original queue](../next/queues/order23-through-six.g6) and a tree. The compact archive separates the JSON tree from the coefficient stream. A split is the four-element array $[e,m,L,R]$. The left child appends $t_e\le m/1024$ and the right one $t_e\ge m/1024$. All edges are indexed lexicographically from zero. [The current reader](../rapid/check.py) reconstructs the intervals and requires both closed children. At an uncut root they are $[319/1024,828/1024]$, supersets of the actual edge intervals.

A leaf gives 4,952 signed integers. The first 3,312 are six $24\times23$ factors in units $2^{-25}$. Next are 23 angle multipliers, 63 rows of 12 hinge coefficients, 63 rows of 10 transfer coefficients, 63 opposite triples and 42 trial floors, all in units $2^{-28}$. Signs, magnitudes, opposite-pair reuse, face counts and final lower endpoints are checked by [verify.cpp](verify.cpp). The interval arithmetic and adaptive criteria are as in [the preceding comparison](../stage3/README.md). The depth guard keeps every dyadic endpoint exactly representable. The signed transfer and opposite triple are independent of any generator's labeling conventions once the graph key and its ordered pairs are fixed.

## The remaining alternatives

A separate family of 128 files in [ceilings](ceilings/) each has form $[i,a,W]$. For every edge impose $t_e\ge a/1024$. [caps.py](caps.py) rechecks the full continuous proof with the leaf $W$. Therefore a stationary realization with $E\le U$ must have **some** edge with product strictly below $a/1024$. An additional [tree](conditional/) uses the same convention with $W$ replaced by a complete covering tree, checked by [cap_trees.py](cap_trees.py). This gives two additional strict upper bounds of $542/1024$. These statements cover only part of each alternative graph. The original domain below its threshold remains open.

The [final charts](../stage3/remaining/charts.jsonl.xz) take the best certified threshold per graph, including the independent [two earlier conditional bounds](../alternatives/README.md). The result requires a weak edge on 124 of 128 alternatives. All 128 require an edge product strictly below $.545$.

Run `JOBS=8 bash link/replay.sh conditional` on Worldstream for these conditional results. The complete records are now stored in the [compact archive](../rapid/README.md) and verified by `JOBS=8 bash rapid/replay.sh`. The [main entry point](../check.sh) invokes both. The earlier [249 original certificates](certs/) and [their log](replay.log) can also be exercised with `JOBS=8 bash link/replay.sh`.
