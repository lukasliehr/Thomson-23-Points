# Optional exclusion of seven contacts at a degree-eight hull vertex

Run `python3 -B poles/seven/verify.py` from the project root.
The [recorded check](check.log) uses [this witness](seven.json), the
[peak coefficients](../../angles/peak.json) and the two parent checkers.
It assumes the [degree-three exclusion](../README.md), the
[area lemma](../../HULL.md), the product cap $.808$, covering $.81$,
the peak inequality, and the [nonedge cap $.5264](../../distances/OPPOSITE.md).
A contact means product at least $.53$.

All triangles are now facial. Indeed, the only possible separating triangle
would contain an interior vertex of degree three. Suppose a vertex $P$
has eight hull neighbors, with exactly seven contacts. The link is an
induced eight-cycle, since any chord would make a nonfacial triangle
with $P$. Use four classes in this order.

* The pole $P$.
* The seven contact neighbors $H$.
* The single weak neighbor $L$.
* The other 14 vertices $B$.

All witness integers have scale $10^{11}$. For each of twelve Legendre
orders, the four rows of the block in `F` provide vectors $v_i$ attached
to classes. Write
$$
 g_{ij}(t)=-2\sum_{k=1}^{12}\langle v_{ki},v_{kj}\rangle P_k(t),
 \qquad f(t)=(2-2t)^{-1/2}.
$$
The three entries in `a` are the ordinary edge price $p$, nonnegative
angular multiplier $s$, and pole angle multiplier $k$. Use $C(t)=2B(t)+2L_0/3$
from the parent proof, where $L_0$ is the peak floor. The symbols $B(t)$
and $H(t)$ in the formulas denote the peak functions.

In the eight faces incident to $P$, replace each spoke's signed hinge
weight by $q$, the Bernstein polynomial of degree 8 with the nine
nonnegative coefficients in `h`, in the variable $(t-.3122)/.4958$.
Retain the peak hinge on the rim. Use the same nonnegative replacement
on both sides of each spoke. Set
$$
 h_{ij}(t)=f(t)+g_{ij}(t).
$$
For each pole face let $u,v$ be the two spoke products, with classes
$i,j$, and $w$ the rim product. The checker verifies a lower bound for
$$
\begin{aligned}
 &\tfrac12 h_{Pi}(u)+\tfrac12 h_{Pj}(v)+h_{ij}(w) + k(\alpha_P-\pi/4)\\
 &+s\big[\lambda(\Omega-4\pi/42)+B(w)+L_0/3-H(w)J_w\big]
 -q(u)J_u-q(v)J_v.
\end{aligned}
$$
This equals the contributions with $sC$ on all three edges, using
half shares for spokes, plus $s$ times the modified peak residual,
and the angle term. In that interpretation the spoke hinge weight
is $q/s$ before scaling. The face angle contributions cancel on
summing. The unmodified peak residuals on the 34 other faces are
nonnegative. Thus dropping them and dropping the sum of the signed
hinge products yields the same lower-bound direction as in the
parent proof.

The first two entries of `c` are face floors for HH and HL, used
six and two times respectively. Both spoke intervals include $.53$
as a closed endpoint. Rim products use $[.3122,.808]$.
Arb subdivision follows the parent checker, with the covering
constraint and the derivative of the Bernstein hinge polynomial.
For the other pairs verify $f+g$ on nonedges and $f+g+sC+p$ on
edges. The remaining pair counts in order are HH 15, HL 5, LL 0,
PB 14, HB 98, LB 14 and BB 91. Only the last three types need both
edge and nonedge tests. Exactly 47 of these pairs are edges.
The zero LL slots are unused.

Subtract $47p$ and the Legendre diagonal terms as in the parent
proof. The resulting exact lower bound is
$254917775520256077856281/1250000000000000000000>203.930190663$.
This contradicts the sublevel condition. With the earlier
[contact count](../../structure/README.md), every degree-eight
vertex therefore has **at least two weak incident edges**. The case
of six or fewer contacts is open here.
