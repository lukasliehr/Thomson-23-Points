# Using two short cycles to sharpen the hull bounds

The [basic argument](README.md) and [HULL.md](../HULL.md) give the input assumptions and notation. The additional replay `bash distances/strong.sh` includes the basic check. See [the complete log](strong.log).

| Graph condition on a nonedge | Strict upper bound |
|---|---:|
| No common hull neighbor | .105 |
| Not opposite across the edge shared by two faces | .460 |
| Otherwise | .530 |

A nonedge with only one common hull neighbor automatically satisfies the second condition. For two degree-three insertions in edge-disjoint faces, the first row applies when the faces are vertex-disjoint, and the second applies when they share one corner. These are simultaneous inequalities, independent of edge-strength assignments.

## Any five or six labels, in any cyclic order

If $i_1,\ldots,i_d$ are distinct then
$$
 \sum_j x_{i_j}\cdot x_{i_{j+1}} < d q_d,
 \qquad q_5=.775,\qquad q_6=.783
$$
with cyclic indices. No adjacency assumption is made. Mark these $d$ labels as class A and all other $m=23-d$ labels as class B. Use S for the cycle sides, D for the chords of cyclic distance two and E for distance three when $d=6$. Write X for AB pairs and Y for BB pairs.

Supposing this inequality fails, each S product is at least $s=d q_d-(d-1)b$. Each D product is at least $2s^2-1$ by the triangle inequality for angular distance. Round that lower bound down as in [checkring.py](checkring.py). For each pair all other endpoints are bounded by $b=.808$.

Use exactly the [two-class three-point bound](../anchored/README.md) with $K=9$ at all roots. The feature slots through order 5 mark S and D at A roots and X at B roots. E has no indicator. Replace the crossing correction by
$-\mu\sum_{\mathrm S}(t-q_d)$ with $\mu\ge0$, charged in the SXX residual shares. The residual shares on D and E are DXX and EXX. There are $d$ triples SSD and, for $d=5$, another five SDD. At $d=6$ there are twelve SDE and two DDD. For each marked pair there are $m$ triples with a third vertex in B. There are $d\binom m2$ triples XXY and $\binom m3$ triples YYY. The dihedral permutations and permutations of B act transitively on pairs of each type, so the pair-to-triple share multiplicities are exact. The Legendre diagonal weights are $d,m$. These substitutions are the entire change to the proof kernel.

The exact witnesses [pent.json](pent.json) and [hex.json](hex.json) prove lower bounds $>203.9328547880$ and $>203.9303136879$, respectively. Both exceed $203.930190663$. The saved constants already include allowances for rounding, giving zero further loss at every triple type.

## Six labels if there is no common neighbor

Check the band $[.105,.193]$ with the first and last triangles of the basic proof. The arc still cannot pass through a label because
$(b d-.105)^2<(1-b^2)(1-d^2)$ with $d=.53$. The six labels $x,A,C,y,D,B$ are distinct. Thus the sum of $u+v+A\cdot C-3q_6$ and the analogous expression on the other side is negative. The normal slopes $F+F'$ change sign upon choosing the other side. Choose the side on which
$$
 F+F'+2.780\,(u+v+A\cdot C-3q_6)\le0.
$$
Both slope tests in the basic argument remain valid after adding this term to the left-hand side. [strong.cpp](strong.cpp) works with the sum multiplied by $s^2=1-t^2$ and the respective positive denominators. In the program `ratio` encloses $s^2 A\cdot C$, and `gap` encloses $s^2(u+v+A\cdot C-3q_6)$. This excludes the band.

## Five labels if the pair is not opposite

Check the band $[.460,.498]$. Since $1+t>b+.53$ and $r=(1+t)/2>b^2$, the high endpoint $z$ is a common contact, the small triangle $xzy$ is empty, and every crossed edge ends at $z$ on that side. The two other endpoints $A,C$ of the first and last crossing are distinct. If $yA$ were a hull edge, $yzA$ would be a triangle with the contact $yz$. [The separating-triangle lemma](../HULL.md) says every nonfacial triangle has three weak sides. Hence $yzA$ would be facial, and together with $xzA$ would make $x,y$ opposite. The same applies to $xC$. This proves $w,l<.53$ throughout the enlarged band.

Use the five labels $x,z,y,C,A$. Then
$$
 1+t\le p=x\cdot z+y\cdot z\le\min(2b,5q_5-u-v-A\cdot C).
$$
At a fixed sum $p$, the Gram determinant $\Delta_z$ of $x,y,z$ is minimized at the most unequal possible products, $b,p-b$. Thus
$$
 \Delta_z\ge1-t^2-b^2-(p-b)^2+2tb(p-b).
$$
The minimum also exceeds or equals $(1-t)(1+t-2b^2)$ since $p-b\ge1+t-b>tb$ and $p\le2b$. The same chord-height argument as before gives
$$
 (1+t-u-w)^2\Delta_z\le(p-1-t)^2 K^2,
$$
and similarly with $v,l,J$. Mode 1 combines both lower bounds on the determinant and both upper bounds on the numerator. The code only uses the new upper bound on $p$ when $A\cdot C$ is certified positive. This excludes the remaining band.

Arithmetic follows [the basic check](README.md). The maximum permitted absolute multiplier input is now $44\cdot2^{26}$, whose square plus $2^{26}$ is below $2^{63}$. The finite tree has no undecided leaves.
