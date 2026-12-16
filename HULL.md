# Reducing the global search to triangulations

The [subsequent census theorem](next/PROOF.md) improves the bound of four insertions below to one. The argument here is its input.

## Statement

Let $X$ be a stationary configuration of 23 distinct unit vectors with unordered Coulomb energy at most $U=203.930190663$. Define $G$ by $x_i\cdot x_j\ge a=.53$, and let $T$ be **any** triangulation of the boundary of the convex hull, drawn radially on the unit sphere. Diagonals of flat polygonal facets are permitted. Write $W=E(T)\setminus E(G)$ for the weak edges, where $E$ with a graph argument means the edge set.

The following conclusions hold simultaneously.

1. The origin is interior. Every edge of $G$ is an exposed edge of the hull and hence belongs to $T$. Every edge of $T$ has product in $(.3122,.808)$. Every pair outside $T$ has product below $.53$.
2. There are 63 edges and 42 triangular faces in $T$. Its degrees are 3 through 8. Every separating triangle has precisely one vertex on its short side. That vertex has degree three.
3. Deleting all $k$ degree-three vertices leaves a 4-connected triangulation on $23-k$ vertices with maximum degree at most eight, where $0\le k\le4$. To reverse the deletion, insert one vertex into each of $k$ **edge-disjoint faces** and join it to the corners. The three boundary edges of each selected face are weak. All three new spokes are contacts.
4. In the dual of $T$, $W$ is a forest of at most 13 edges. For the nonempty components with edge counts $s_1,\ldots,s_j$, one has $\sum_i(s_i-1)\le3$. Each component has at most four edges. This limits the ways in which adjacent weak edges can occur.
5. For a nonedge of $T$ at product at least $.338$ there is a common contact. At product at least $.515$ there are two common contacts. The second case must be the opposite pair of two faces incident to a weak edge of product greater than $.478$, with all four sides contacts.

The [scalar checker](geometry.py) verifies the constants linking the separate comparisons below. None of these conclusions requires a planar generator.

## 1. Why the hull contains every contact

The [global inputs](anchored/README.md) give the strict product cap $b=.808$ and exclude crossings of shorter arcs with products $u,v\ge.501$ and $u+v\ge1.032$. The [covering argument](faces/README.md) proves $\max_i p\cdot x_i>.81$ for every unit $p$. In particular, the ball of radius $.81$ lies in the interior of the convex hull by separation. A face plane has distance $d_f>.81$ from the origin. Two points of such a face have product at least $2d_f^2-1>.3122$. All points are vertices by strict convexity of the unit ball.

Consider a pair $x,y$ with product $t\ge.515$. Put $r=(1+t)/2$ and use the orthonormal frame $p,q,n$ in the directions of $x+y,x-y$ and their normal. Thus $x,y=\sqrt r\,p\pm\sqrt{1-r}\,q$. For any other vertex $z$ with coordinates $(u,v,w)$, separation gives
$$
 \sqrt r\,u+\sqrt{1-r}\,|v|< b.
$$
If the pair is not an exposed edge, no vector $p+\lambda n$ supports exactly these two points. Equivalently, the finite system $u+\lambda w<\sqrt r$ for all other points has no simultaneous solution. For the implication we need, any such solution would expose the edge.

At $\lambda=0$ some point has $u\ge\sqrt r$. Consequently $r<b$. Any such point satisfies
$$
 u^2+v^2 \le u^2+\frac{(b-\sqrt r\,u)^2}{1-r}\le\frac{b^2}{r}<1 .
$$
The middle expression increases on $[\sqrt r,b/\sqrt r]$ because its derivative has the sign of $u-b\sqrt r$. Hence no blocking inequality with $w=0$ occurs. Failure of the one-dimensional strict system requires two points $z,z'$ on opposite sides, with
$$
 h=\frac{u_z-\sqrt r}{|w_z|}\ge0,\qquad
 \frac{u_{z'}-\sqrt r}{|w_{z'}|}\ge-h,\qquad
 0\le h\le\frac{b-r}{\sqrt{r-b^2}} .
$$
Indeed, take the largest ratio on each side. Their sum must be nonnegative. Orient $n$ so that $w_z>0$.

The unit direction $(p-hn)/\sqrt{1+h^2}$ has product at least $\sqrt{r/(1+h^2)}$ with both blockers. Thus
$$
 z\cdot z'\ \ge\ \frac{2r}{1+(b-r)^2/(r-b^2)}-1. \tag{1}
$$
This bound increases with $r$. The segment $zz'$ meets the plane spanned by $x,y$ at a convex combination whose $p$ coordinate is at least $\sqrt r$. On normalization the coordinate increases strictly since the combination is proper and the endpoints are distinct. Its direction is strictly inside the short arc $xy$. The short arcs therefore cross in their interiors. The nonzero normal components also prevent an overlap.

For $t\ge.53$, (1) is at least $9409/18625>.505$. This violates the mixed crossing inequality. In particular every contact is an exposed edge, even if some other face is flat. Planarity of the contacts by itself would not imply this conclusion.

### Bounds for pairs outside the triangulation

For a pair outside $T$, the midpoint direction cannot strictly expose the pair. A blocking point has products with the pair summing to at least $1+t$. At $t\ge.338$ both exceed $.53$, since each is strictly below $.808$.

At $t\ge.515$ the two-blocker construction applies. The second blocker satisfies
$$
 u_{z'}+h\sqrt{1-u_{z'}^2}\ge\sqrt r .
$$
This forces $\sqrt r\,u_{z'}>s=(b+.53)/2$. In fact, for $u_{z'}\le s/\sqrt r$ the left side increases up to that endpoint, and the endpoint fails the inequality. The required comparisons $s^2(1+h^2)<r$ and $h^2(r-s^2)<(r-s)^2$ hold already at the smallest $r$ with its largest allowed $h$, because $(r-s)^2/(r-s^2)$ is increasing for $r>s$. Both side products at $z'$ now exceed $.53$ and the same is true at $z$.

These four contacts enclose the union of the two short triangles on base $xy$. Neither triangle contains another label. The squared norm of any convex combination of the vertices is at least $(1+2\cdot.515)/3>b^2$, contradicting separation if its normalization were another label. The union is a disk because the third vertices lie on opposite sides. As its boundary lies in $T$ but $xy$ does not, its interior diagonal is $zz'$. Formula (1) gives product at least $16943/35375>.478$. It cannot be a contact, by the mixed crossing exclusion. This proves part 5. In particular the tests $0$ and $1$ common neighbors can also be used in $T$ itself.

## 2. Cutting down the separating triangles

The following area estimate uses only covering and separation, relaxed to the same constant $c=.81$. A triangle with positive side products $u,v,t$ has short spherical area
$$
 \Omega(u,v,t)=2\arctan\frac{\sqrt{1+2uvt-u^2-v^2-t^2}}{1+u+v+t}.
$$
This is the solid-angle formula, obtained for example by applying the spherical cosine rule and the tangent half-angle identity to the spherical excess.

**Upper bound.** For any 3-cycle in $T$, all products exceed $l_0=2c^2-1$. At fixed average product the numerator is maximized at equality. Average the Gram matrix over the six permutations and use concavity of log determinant, or continuity in a singular case. The denominator is fixed. The equilateral area $3\arccos(t/(1+t))-\pi$ decreases in $t$, whence $\Omega\le\Omega(l_0,l_0,l_0)<.851$.

**Lower bound for each actual face.** Use the Euclidean face angles $A,B,C$, circumradius $s$ and plane distance $d_f$ as in the [link comparison](faces/README.md). Write $l=\arcsin(\sqrt{(1-c)/2}/s)$. On $A+B+C=\pi$ with each angle at least $l$, the numerator $4d_f s^2\sin A\sin B\sin C$ is minimized at a permutation of $(l,l,\pi-2l)$ by concavity of $\log\sin$. The denominator $4-2s^2\sum\sin^2 A$ is maximized there as well. To see the second claim use
$$
 \sum\sin^2 A=2+2\cos A\cos B\cos C.
$$
For $l>\pi/4$ use concavity of $\log\cos$ in the acute region. For $l\le\pi/4$ an acute triple cannot improve on the nonpositive product at the stated extremum. With one obtuse angle fixed, the cosine product is smallest when the remaining two angles are equal. Increasing the obtuse angle to $\pi-2l$ then decreases the product. Right angles follow by continuity.

The minimum at fixed $s$ therefore has products $c,c,w$ with
$$
 w=1-4(1-c)+2(1-c)^2/s^2.
$$
Here $2(1-c)/3\le s^2\le 1-c^2$. The derivative of $\Omega(c,c,w)$ has sign $2c-1-w$, so the minimum over this range is at an endpoint. Both endpoint areas exceed $.1788$.

The small disk of any 3-cycle has an odd number $2j+1$ of faces if there are $j$ vertices strictly inside. It cannot have five because $5(.1788)>.851$. A separating triangle thus has $j=1$ and the unique interior point has degree three. A 3-cycle lying in a great circle cannot create an exception. All its pair products are positive, so degenerate short arcs would overlap in the radial triangulation.

## 3. Deleting degree-three vertices

The [link check](faces/README.md) excludes degrees above eight. A triangulation of a full-dimensional hull has minimum degree three. The [degree-three argument](structure/DELAUNAY.md) implies that each degree-three vertex $P$ has three strong spokes to $A_1,A_2,A_3$ and a weak rim. More is true. Every angle at $P$ in the **Euclidean** face triangles is obtuse.

Indeed write $M=\sum_i(P\cdot A_i)/3$. If $M\in(L,H]$ and $A_i\cdot A_j<R$ then
$$
 1+A_i\cdot A_j-P\cdot A_i-P\cdot A_j<1+R-3L+.81 .
$$
The six successive $(L,H,R)$ rows, in thousandths, are
$$
 (766,770,458),\ (770,775,470),\ (775,780,482),\
 (780,785,495),\ (785,790,508),\ (790,793,516).
$$
The right side is strictly negative in each. The displayed left side is the numerator of the signed $J$ term opposite $P$ across a rim edge. Two such stars cannot share a rim edge, since the incident $J$ terms must add to a nonnegative number. Degree-three vertices cannot be adjacent either. Adjacent degree-three vertices in a simple spherical triangulation would complete the tetrahedron. Thus their open stars have disjoint interiors, and replacing each by its rim face removes precisely the degree-three vertices.

There are at most 13 weak edges by the [edge count](structure/README.md). Each star uses three distinct weak edges, so at most four vertices are deleted. Every old separating triangle becomes facial, since it enclosed exactly one degree-three vertex on its short side. No new edge is introduced. Every triangle in the resulting core is therefore facial. It has at least 19 vertices. A simple spherical triangulation of order at least five with no separating triangle is 4-connected. One direct proof first bypasses a deleted vertex along its cyclic link. A second deletion breaks such a link in at most one place, proving 3-connectivity. If deleting three vertices disconnects the graph, at each of the three deleted vertices its link must be disconnected after losing the other two, because every component attaches to each deleted vertex by 3-connectivity. Thus all three are adjacent and form a nonfacial triangle.

For a core vertex of degree $d$ incident with $r$ selected faces, its degree in $T$ is $d+r$. It loses at least $2r$ incident edges in $G$. Consequently
$$
 r\le\min\{\lfloor d/2\rfloor,8-d,d-3\}.
$$
In particular a degree-eight core vertex cannot be used for an insertion, and a degree-four or degree-seven one can be used at most once.

## 4. Weak edges in the dual

The [contact argument](structure/README.md) gives a connected plane map without repeated face vertices. If a face of $G$ has $p$ sides, its disk is triangulated by $T$ using $p-3$ weak edges, with no interior vertices. The dual inside the disk is a tree on $p-2$ triangles. For all faces of size at least four the total of $p-4$ is $H\le3$. This proves part 4. The number of faces of $T$ with at least two weak sides is at most three, by counting non-leaf nodes in the trees. The number with all three sides weak is at most one, since a degree-three node costs at least two units of $H$.

A useful additional compression is to remove at most three weak edges from $W$ so that the remainder is a matching in the dual. Keep a single edge in each nonempty tree and use the inequality on $\sum(s_i-1)$. This is a covering rule. It does not assert that every matching is geometrically realizable.

## 5. Which implications can be used together

The first pair bound and the mixed crossing proof use no hull hypotheses. The covering proof uses only the first pair bound and stationarity. These give the exposed-edge lemma and all required product intervals. They justify the link check. The contact counts and the degree-three tests are independent of any graph enumeration. The area and deletion arguments can then be applied simultaneously. In particular, no degree condition on $T$ was used to prove an input for that same condition.
