# More restrictions on opposite vertices

These conclusions use [HULL.md](../HULL.md), [the strengthened bounds](STRONG.md) and [the scalar replay](opposite.py). Run `python3 -B distances/opposite.py`.

Every nonedge product is **strictly below .52881**. Indeed at $t=.52881$ the lower bound (1) in HULL.md already exceeds $.501$ and adds to $t$ to more than $1.032$, and both comparisons improve thereafter. Hence the original mixed exclusion suffices.

Suppose $xy$ is a nonedge with product $t\ge .460$. The proof in STRONG.md shows that the arc crosses exactly one edge $zw$ of $T$, and that $x,y$ are opposite across that edge. Indeed, if the first and last crossing edges differ, $yA$ cannot be a hull edge. The two faces $xzA,yzA$ would force the arc to leave its first face immediately into its last face. The analogous argument excludes $xC$, so the non-opposite calculation applies whenever two or more edges are crossed. Then every common neighbor beyond $z,w$ must be a degree-four vertex's remaining neighbor, in the following precise sense.

* On the $z$ side of the great circle through $xy$ there is at most one extra common neighbor $h$. If it exists, the link of $z$ is the four-cycle $x,w,y,h$.
* The same statement holds on the $w$ side. In particular three common neighbors force at least one endpoint of the crossed edge to have degree four. Four common neighbors force both endpoints to have degree four. More than four are impossible here.

For any pair of common-neighbor paths on the same side, the two short triangles with base $xy$ are nested. To see this, project centrally with pole $x+y$ to the plane since all of their vertices have positive product with that pole. The two paths cannot cross or overlap, and therefore the apex of one triangle is inside the other. No common neighbor lies on the base or its great circle. For its products $u,v$ with $x,y$, the Gram determinant is bounded below by
$$
 1-t^2-u^2-v^2+2tuv>.083 .
$$
This follows by separate concavity and checking all eight corners with $t\in[.460,.53]$, $u,v\in[.3122,.808]$.

The innermost triangle on the $z$ side has apex $z$ because the two faces at $zw$ leave no interior label in $xzy$. Its area exceeds $.18$ by the determinant bound, the solid-angle formula and $\arctan x\ge x-x^3/3$ for $x\ge0$. Every other such triangle has area less than $.851$ by the upper area argument of HULL.md, which uses only the three product lower bounds. The region between two consecutive triangles is a quadrilateral bounded by edges of $T$, tiled by an even positive number of faces. Each of these faces has area greater than $.1788$. As $.851-.18<4(.1788)$ there is room for at most one such region, and it has exactly two faces. Its only possible diagonal is $zh$ since $xy$ is a nonedge. The two faces at $zw$ and the two at $zh$ exhaust the star of $z$, proving the statement.

In an interval table this permits the $.460$ cap whenever no edge with opposite pair $xy$ meets the stated conditions. This includes any pair with at least three common neighbors on a minimum-degree-five map.

## Optional sharper uniform cap

Run `bash distances/mix.sh`. With this extra [witness](mixed10_5260.json)
the strict upper bound for **every** nonedge is **.5264**. Moreover, a pair
of arcs with products $u,v\ge.498$ that cross with four distinct endpoints
satisfies $u+v<1.02552$.

Use [the two-threshold crossing argument](../anchored/README.md) with
$b=.808$, $a=.498$, $a_2=.526$. Assume $u,v\ge.498$ and
$u+v\ge1.02552$. The geometric bound $G\ge0$ only needs the weaker
sum $a+a_2=1.024$. Use the actual assumed sum in the additional linear
term $-\sigma(u+v-1.02552)$ with $\sigma\ge0$.
[checkmix.py](checkmix.py) applies the existing verifier to the supplied
order-ten factors with just this change. Each diagonal receives a correction
$+.00152\sigma/2$, divided among the 19 DXX triples containing it.
The [exact replay](mix.log) yields $E>203.9303350075$, with zero residual
loss in every box. At $t=.5264$ the lower bound (1) in HULL.md exceeds
$.498$ and adds to $t$ to more than $1.02552$. This gives the stated cap
by monotonicity.

For a nonedge opposite across an edge of product $v$, this also permits
$t\le\max(.498,1.02552-v)$ whenever $v\ge.498$ and the short arcs
are known to cross. In particular a pair at product $t\ge.498$ whose
two adjacent faces are exactly the disk from the first and last crossing
cannot be opposite across a contact. The bound is used on the actual
crossed edge. An abstract opposite pair can occur at several edges.
