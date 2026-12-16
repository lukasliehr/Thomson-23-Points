# Nonedges of the triangulated hull

For the strongest bounds, see [cycle exclusions](STRONG.md), [graph distances](PATHS.md) and [opposite vertices](OPPOSITE.md). The full check is `bash distances/replay.sh`. This page proves the basic geometric comparisons used by those refinements.

Use [HULL.md](../HULL.md) for a triangulation $T$ of the actual convex hull, with arbitrary diagonals on flat facets. Every face plane has distance greater than $.81$ from the origin. Every pair of distinct vertices has product less than $b=.808$. Every hull edge has product greater than $.3122$ and every pair outside $T$ has product less than $d=.53$. Two labels are called **opposite** if they occur as the two opposite vertices of a pair of triangles incident to one edge of $T$.

Run `bash distances/check.sh` from the project root. [The replay](check.log) needs Python 3 and a C++20 compiler. The following claims use only the preceding inputs and the two-blocker geometry from HULL.md.

* With **no common neighbor in $T$**, a nonedge has product $<.193$.
* A **non-opposite** nonedge has product $<.498$. This includes every nonedge with only one common hull neighbor.
* A nonedge of product $\ge .498$ is opposite across an edge of product $>.44565$. That edge must also be weak at nonedge product $\ge .502$, by the mixed crossing bound.
* Vertices inserted into the edge-disjoint faces of the core have at most one common neighbor. Use $.193$ if their insertion faces are vertex-disjoint, and $.498$ otherwise.

## Which edges the short arc crosses

Write $x,y$ for the pair, $t=x\cdot y$. At $t\ge .193$, a third label on the short arc would have products greater than $.53$ with both endpoints. Indeed the arc is shorter than $\arccos b+\arccos d$. At $t\ge .498$ it is shorter than $2\arccos b$. Thus in either case to be excluded the arc contains no third vertex. It starts and ends inside face sectors, crosses at least one edge transversally, and cannot overlap an edge. A single crossing makes the endpoints opposite. Two distinct edges cannot meet the arc at the same interior point. Each edge can be crossed only once.

Every crossed edge meets the plane spanned by $x,y$ in a convex combination of its endpoints of height at least $a=\sqrt{(1+t)/2}$ along $p=(x+y)/(2a)$. Indeed this combination is on the hull boundary and the intersection of its radial ray with the chord $xy$ is in the convex hull, at height $a$. Thus some vertex of that edge has products with $x,y$ summing to at least $1+t$. For $t\ge .338$ this gives a common contact, so the first claim needs only $t\in[.193,.338]$. The second needs only $[.498,.515]$ by [HULL.md §1](../HULL.md).

## First and last face with no common neighbor

Put $s=\sqrt{1-t^2}$, $e=(y-tx)/s$, $e'=(x-ty)/s$. Choose one normal $n$ to their plane. The first face has corners $x,A,B$ with $A$ above the plane and $B$ below. The last has $y,C,D$ with $C$ above and $D$ below. Both crossed edges have distinct endpoints because any shared one would be a common neighbor. Define
$$
 u=x\cdot A,\quad w=y\cdot A,\quad v=y\cdot C,\quad l=x\cdot C,\quad
 a_1=w-tu,\quad a_2=l-tv,
$$
$$
 K^2=(1-u^2)s^2-a_1^2,\qquad J^2=(1-v^2)s^2-a_2^2.
$$
In the respective frames $A=ux+(a_1e+Kn)/s$ and $C=vy+(a_2e'+Jn)/s$, with $K,J>0$. Hence
$$
 s^2 A\cdot C=s^2ul+a_1(v-tl)+KJ=s^2vw+a_2(u-tw)+KJ.
$$

Scale the first supporting normal to $x+P e+Q n$. Its distance condition gives $P^2+Q^2<R^2=3439/6561$. Each unit tangent direction along an incident edge has product with $P e+Q n$ at least $\sqrt{(1-b)/(1+b)}>.325$. The direction $e$ lies inside their sector and is the normalization of a convex combination of them, so $P>.325$. Put $H=s/P<4$ and $F=Q/P$. The last face similarly defines $H',F'$ in the $y,e',n$ frame. Select the sign of $n$ such that $F+F'\le0$, exchanging the two sides if necessary. Exchange $x$ and $y$ if needed so $u\ge v$.

The supporting inequalities at $y,A,C$ imply respectively
$$
 H\ge 1+t,\quad F=\frac{(1-u)H-a_1}{K},\quad
 [(1-l)K-(1-u)J]H\ge(v-tl)K-a_1J.
$$
We also have $H\ge s/R$. Intersecting the line $P a_1+Q K=s(1-u)$ with the disk of radius $R$ gives
$$
 U=\sqrt{R^2(1+u)/(1-u)-1},\quad W=a_1+KU>0,\qquad
 P\le\frac{W}{(1+u)s}.
$$
Thus $H\ge(1+u)s^2/W$ and $F\ge(K-Ua_1)/W$. Use the corresponding inequalities with $u,v$ and $w,l$ exchanged for the other end.

[branch.cpp](branch.cpp) in mode 0 checks the full five-dimensional box. Both $u,v$ lie in $[.3122,b]$, both $w,l$ in $[-1,d]$. A box is discarded if impossible by ordering, a negative radicand for $K,J$, $A\cdot C>b$, the bounds on $H,H'$, or $F+F'>0$. This treats flat face planes as well.

## A pair that is not opposite

Assume $.498\le t\le .515$. A high endpoint $z$ of any crossed edge has $p\cdot z\ge a$, so $xz,yz$ are contacts. The small triangle $xzy$ is empty because every convex combination of its vertices has height at least $a>b$. Normalizing such a combination to a fourth vertex would contradict separation by taking its average product with the corners. Every edge crossing $xy$ must therefore end at $z$ on this side. Otherwise it would enter the empty triangle and cross $xz$ or $yz$.

Let $A,C$ be the other ends of the first and last crossed edges. They are distinct in the non-opposite case, and on the same side of the plane. Write $r=(1+t)/2$ and set $n$ positive toward $A,C$. As in [HULL.md §1](../HULL.md),
$$
 h=\frac{p\cdot z-\sqrt r}{|n\cdot z|}\le\frac{b-r}{\sqrt{r-b^2}} .
$$
For each $A$ the height inequality on the crossed chord $zA$ implies $p\cdot A+h(n\cdot A)\ge\sqrt r$. Consequently $u+w\ge 1+t-2\sqrt r h>1.168$. For the last strict inequality the upper bound on $\sqrt r h$ decreases with $r$. Also $|u-w|<2b-1.168$. A convex combination of $x,y,A$ with weight $g$ on $A$ has squared norm at least
$$
 r(1-g)^2+1.168g(1-g)+\left(1-\frac{(2b-1.168)^2}{2(1-d)}\right)g^2 > b^2 .
$$
Indeed, the imbalance $j$ of the two weights on $x,y$ contributes $(1-t)j^2/2+(u-w)jg$, bounded below by completing the square. [scalars.py](scalars.py) verifies the quadratic bound with rational arithmetic. Thus $xAy$ is empty as well. If $yA$ belonged to $T$, the empty triangles $xAy,xzy$ would form a disk triangulated only by $Az$, contrary to the non-opposite assumption. It follows that $w<d$ and similarly $l<d$.

With the previous coordinates on the $A,C$ side, the two chord height inequalities imply
$$
 (1+t-u-w)^2(1-t)(1+t-2b^2)\le(2b-1-t)^2 K^2
$$
and the version with $v,l,J$. Mode 1 checks just these two inequalities, ordering, real radicands and $A\cdot C\le b$ on the five-dimensional box. This excludes every non-opposite pair in the band.

For the additional bound on the crossed edge in the opposite case, the direction $(p+hn)/\sqrt{1+h^2}$ has product at least $\sqrt{r/(1+h^2)}$ with both $z$ and the other endpoint. The lower bound $2r/(1+h^2)-1$ from the worst permitted $h$ exceeds $.44565$ at $t=.498$ and increases thereafter.

## Arithmetic

The signed integer intervals have denominator $2^{26}$. Products round down and up by arithmetic shifts, and positive quotients by integer division. A floating square root supplies only a seed, corrected by exact square comparisons. The asserted factor and radicand bounds keep products strictly inside signed 64-bit range. The lower bound $H$ uses the upper denominator for each positive quotient. A child pair always covers the current box and depth exhaustion fails the proof.
