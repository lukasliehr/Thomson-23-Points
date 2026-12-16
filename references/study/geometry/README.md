# A three-connected census for the Thomson problem

For $N=18$ use the contact threshold $a=0.37$ and upper pair bound $b=0.744$. Write $m$ for the number of contacts, $T$ for the number of graph triangles, $d=3N-6-m$ and $H=T-2m+4N-8$. A contact means $x_i\cdot x_j\ge a$.

**Reduction.** The short-arc drawing of every global minimizer is a simple 3-connected sphere map, with all triangles facial, all other faces quadrilateral, degrees 4 through 6, $0\le d\le5$ and $n_4\le\min(4+d,6)$. Under exactly those graph restrictions the enumeration below gives **11,227,605** maps, including **1,124,209** of connectivity exactly three.

This conclusion uses the separate checks of [separation](../separation/), [crossings](../cross/), [degrees](../degrees/) and [counts](../counts/). In particular the $d\le5$ restriction requires the $m\ge43$ witness. The rows for $d\le6$ in [totals18.csv](totals18.csv) also record the result without the last improvement. The argument for connectivity is elementary and needs no gap certificate for pairs without common neighbors. For $N=17$, $a=0.35$, $b=0.734$, the same inputs yield $H\le1$, $d\le6$, $n_4\le9$ and degrees 4 through 6. The proof below applies to both sizes.

## The azimuth bound

Assume a crossing-free short-arc drawing, every triangle facial and all distinct products at most $b$. Put $\beta=\arccos(a/(1+a))$. In the link of a point $u$, the cosine of the smaller angle between neighbors with radial products $p,q$ is at most
$$
C(p,q)=\frac{b-pq}{\sqrt{(1-p^2)(1-q^2)}}.
$$
For fixed $q$ its derivative in $p$ has the sign of $bp-q$. The maximum on $[a,b]^2$ occurs at a corner. The four exact checks in [gram.py](gram.py) give $C^2<(1+2a)/(2+2a)$ there, hence every such angle exceeds $\beta/2$. For nonadjacent neighbors replace $b$ in the numerator by $a$. The derivative is then negative in each variable, giving a strict angle bound $>\beta$ since nonedges have product $<a$.

Consider a nonedge $uv$ with product $t<a$ and with a common neighbor $x$. Then $t>-1$ because $a>0$. Put $p=u\cdot x$, $q=v\cdot x$. Let $A_x$ be the unsigned angle from $uv$ to $ux$ at $u$ and $B_x$ the analogous angle at $v$. Both are less than $\pi/2$ since $q-tp,p-tq>0$. In fact
$$
A_x+B_x\le2\beta.
$$
To prove it, put $D=1+2tpq-t^2-p^2-q^2$. For $D>0$, differentiating the cosine formula gives
$$
\partial_p(A_x+B_x)=
\frac{t-pq-1+p^2}{(1-p^2)\sqrt D}<0,
$$
because the numerator is at most $-(1-p)(1+p-a)$. The same holds for $q$. The segment from $(p,q)$ to $(a,a)$ is feasible. Indeed $2a\le (u+v)\cdot x\le\sqrt{2+2t}$ gives feasibility of $(a,a)$ and $D\ge0$ describes an ellipse. Its strict convexity and continuity cover the boundary cases. At $(a,a)$ both cosines are $a\sqrt{(1-t)/((1+t)(1-a^2))}\ge a/(1+a)$, proving the bound.

For **any subset** of the common neighbors let $L_u,L_v$ be their angular spans at the two anchors in the open half-planes facing the other anchor. Then
$$
L_u+L_v\le4\beta.
$$
If the points are all on one closed side of the great circle $uv$, the sum is at most $\pi<4\beta$. Otherwise the same neighbor is outermost at both ends on each side. Indeed project centrally to a plane with normal $u+v$, which has positive product with all these points. For two common neighbors on the same open side the two paths of length two from $u$ to $v$ do not cross, so the two triangles on that base are nested. The outer triangle has the larger angle at both ends, since central projection preserves the order of the rays. The two outermost neighbors therefore contribute at most $2\beta$ each. A neighbor on the base has zero angles and does not change this upper bound.

Consequently three common neighbors cannot be independent. Each endpoint would see two gaps exceeding $\beta$. Four common neighbors must induce a connected graph. Otherwise each linear order has a consecutive pair from different components, so one gap exceeds $\beta$ and two exceed $\beta/2$. Either violation gives $L_u+L_v>4\beta$. Five common neighbors are impossible by the same sum, using four gaps each above $\beta/2$.

## Connectivity

**Lemma.** Under the drawing, angle and triangle hypotheses just used, $H\le0$ and minimum degree at least three imply 3-connectivity. The same conclusion holds for $H\le1$ and minimum degree at least four.

Take the embedding of each connected component separately. Every 3-cycle is facial on its empty short side, and cannot be facial on both sides by the degree bound. Every boundary walk has length at least three. Euler's identity in the $c$ components gives
$$
H=8(c-1)+\sum_{F:\,|F|\ge4}(|F|-4).
$$
Thus the graph is connected, with only triangles and quadrilaterals and possibly one pentagon if $H=1$. No face walk can repeat a vertex. The two resulting closed subwalks would each have length at least three since the graph is simple and a facial walk cannot backtrack at degree at least two. This rules out a cut vertex, where a transition between different components would cause such a repetition.

Suppose deleting $u,v$ leaves at least two components. Each touches both anchors. The edges to any one component form a contiguous block in the cyclic order at $u$, and likewise at $v$. Indeed two such edges and a path in that component make a Jordan curve. All edges from $u$ to other components must be on the side containing $v$, since these components reach $v$ without crossing the curve. Regard a direct edge $uv$, if present, as a separate block. At a transition between distinct component blocks the intervening face is the union of two $u$–$v$ paths, one through each component. It must visit $v$ to pass from one to the other, and it visits each anchor exactly once. Each path has at least two edges. All such paths have length two except for at most one path of length three in the pentagon.

If $uv$ is an edge, there is a transition between two component blocks away from the single direct-edge block. A path $u,x,v$ there also bounds a facial triangle $uxv$ using the direct edge. The triangle and the intervening face occupy both sectors at $x$, forcing degree two.

If $uv$ is a nonedge, each component contributes two boundary paths. If both have length two then their middle vertices are distinct, since otherwise the only attachments to both anchors are through a single vertex $x$. Either $x$ is a cut vertex or its degree is two. With no pentagon there are thus four common neighbors across different components, contradicting the angular bound. The same contradiction works with more than two components even if there is a pentagon. In the remaining case two vertices $y,z$ bound one component, and one $x$ bounds the other, each adjacent to both anchors. Since three independent common neighbors are impossible, $yz$ is an edge. Then $uyz$ and $vyz$ are facial triangles. Together with the intervening face using $u,y,v$, they occupy all sectors between $yu,yz,yv$. Hence $y$ has degree three, impossible under the minimum degree four hypothesis when $H=1$. This proves the lemma.

## Counting the maps

The [plantri 5.8](https://users.cecs.anu.edu.au/~bdm/plantri/) filter [poly.c](poly.c) receives simple 3-connected sphere maps with degrees at least four and maximum face size four. It discards degrees above six. Summing common neighbors over edges counts three times the number of graph triangles. Comparing that sum with three times the number of triangular faces excludes separating triangles. This counts maps up to relabeling and reversal.

The remaining test stratifies the survivors by connectivity. For a separating triple, each pair belongs to a common face. To see it, delete the third vertex. The resulting plane graph is 2-connected and the pair separates it, giving at least two faces at transitions between blocks. Only one face can have been created by deleting the third vertex. A separating triple cannot itself be a facial triangle. Two connected components each attached to all three corners on the same side of a triangle are impossible, as seen by contracting the first component to a star inside the disk. These facts allow the filter to test triples consisting of adjacent or cofacial pairs, allowing extra candidates, then check for disconnection by a direct traversal. The connectivity test never removes maps from the total.

| $d$ | $n_4$ ceiling | Connectivity at least 4 | Connectivity exactly 3 | Total |
|---:|---:|---:|---:|---:|
| 0 | 4 | 345 | 0 | 345 |
| 1 | 5 | 15,808 | 140 | 15,948 |
| 2 | 6 | 324,890 | 15,669 | 340,559 |
| 3 | 6 | 2,313,586 | 216,991 | 2,530,577 |
| 4 | 6 | 5,017,938 | 608,638 | 5,626,576 |
| 5 | 6 | 2,430,829 | 282,771 | 2,713,600 |
| **Total** | | **10,103,396** | **1,124,209** | **11,227,605** |

The enumeration relies on the standard generator. [totals.py](totals.py) compares every 4-connected stratum by degree-four count with the separate [census](../census/) run. For deficits zero through two, the separate unsplit 18-point run lists 17,412 graphs with connectivity three before the $n_4$ test. Fifty-four representatives differ by a relabeling from the six-way split. The script checks bijections on all adjacency entries for these exceptions. With `VERIFY3=1` it also finds an actual separating triple for every such graph by brute force.

The [18-point baseline](baseline18.csv) also gives the count after requiring at least 1, 2 and 4 incident triangles at a vertex of degree 4, 5 and 6 respectively. These additional tests in [valence](../valence/) leave **10,435,163** maps, including 785,795 of connectivity three. The files `18-cut0.g6` through `18-cut5.g6` retain the full 1,124,209 before those tests so that the later histogram experiment can choose its own restrictions.

The supplementary [46-edge bound](../counts/certs/widev.json) excludes the [row](degree18.csv) with $d=2,n_4=6$, removing 81,632 maps (75,348 of connectivity at least four and 6,284 of connectivity three). The refined total is **11,145,973**, or **10,353,531** with the incident triangle minima. At $d=2$ only two faces are quadrilaterals, so every map in the removed row already meets those incidence minima. The baseline counts and generated graph6 files retain that row to reproduce the experiment.

The [17-point baseline](baseline17.csv) is **29,713,089** maps under the 17-point restrictions in the introduction. Of these, 16,298,739 have $H=0$ and 13,414,350 have $H=1$. The [17-point filter](n17.c) permits a single pentagon and counts all maps satisfying the restrictions. The two independent filters agree on every $H=0$ row before the cap $n_4\le9$.

## Reproduction

Use an unpacked plantri 5.8 in `../census/plantri58`, as in [the census replay](../census/replay.sh), and its supplied CSV counts. For the 18-point graph6 files used by the census histogram it suffices to run `bash links.sh`. All commands run from this directory. The scripts need GCC, Bash and Python 3 and use at most eight parallel generation processes.

```bash
echo '3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8  ../census/plantri58/plantri.c' | sha256sum -c
python -B gram.py | diff -u gram.txt -
bash links.sh
sha256sum -c links.sha256
bash full.sh
bash n17.sh
python -B audit.py 17 18
```

[links.sh](links.sh) enumerates the 18-point baseline by six residue classes and writes the connectivity-three graphs as graph6. [full.sh](full.sh) independently reruns the wider triangular and quadrangular counts for both sizes and the unsplit 18-point check through deficit two. [n17.sh](n17.sh) runs the full 17-point face conditions. [audit.py](audit.py) aggregates and cross-checks the results. The minimum incidence in [links18.csv](links18.csv) is recorded as one more than the degree when no vertex has that degree. The [run log](generation.log) gives raw counts and reported CPU times. The enumeration trusts the coverage of plantri 5.8 and the filter code. The comparison checks and the angular proof do not on their own certify an energy lower bound in any surviving map.

## Additional geometric cuts, independent of the census

Here are stronger bounds on individual four-cliques for future crossing certificates. They also give a short alternate route to the drawing hypotheses used by the [15-point map construction](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/twelve/PROOF.md). For each row of [gram.txt](gram.txt), [gram.py](gram.py) checks exactly
$$
3b^2<1+2a,\qquad (b-a)^2<(1-a)(1-b).
$$
A convex combination of three mutually adjacent vertices has norm at least $\sqrt{(1+2a)/3}>b$, so its normalization cannot be another point. This proves emptiness, including the edges. If two contact arcs cross and one side has product at most $a$, the Gram matrix of the four alternating signed endpoints annihilates a positive vector. On nonnegative vectors its quadratic form dominates that of
$$
\begin{pmatrix}
1&-a&a&-b\\
-a&1&-b&a\\
a&-b&1&-b\\
-b&a&-b&1
\end{pmatrix}.
$$
The symmetric and antisymmetric blocks under simultaneous interchange $1\leftrightarrow2$, $3\leftrightarrow4$ are positive definite. The first uses the second inequality above and the other uses $(1+a)(1+b)>(a+b)^2$. Thus each crossing is a four-clique. Every four-clique projects to a convex quadrilateral since it lies in an open hemisphere and no contact triangle contains a fourth point. These arguments build on the [15-point Gram comparison](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/angles/README.md).

Let $s,r$ be opposite side products and $u,v$ the diagonal products. Then
$$
(1-s)(1-r)\le(b-a)^2,\qquad (1+u)(1+v)\le4b^2.
$$
In particular $s\ge1-(b-a)^2/(1-b)$, at least one of $s,r$ is at least $1+a-b$, and $u\le4b^2/(1+a)-1$. At $a=.37$, $b=.744$ this gives $s\ge.4536093$, $\max(s,r)\ge.626$ and $u\le.6161636$. The diagonal inequality follows by taking the dot product of the two positively proportional convex combinations at the crossing, as in the [16-point crossing argument](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds/README.md).

For the side inequality, take $M=\left(\begin{smallmatrix}1&s\\s&1\end{smallmatrix}\right)$. Let $x,y\in[a,b]^2$ be the products of the two opposite vertices with the two vertices of the chosen side. They lie on the same side of its great circle. Thus
$$
r=x^TM^{-1}y+\sqrt{1-x^TM^{-1}x}\sqrt{1-y^TM^{-1}y}.
$$
For each of the 16 choices of corners $x,y$, the checker tests the four-vertex Gram matrix with this block $M$, columns $x,y$ and opposite product assigned $b$. It is positive definite at $s=a$. At $s=b$ the same test passes except when $x=(a,b),y=(b,a)$ or vice versa. This proves by convexity that all corners of each single column are feasible throughout, so both radical domains contain the full square. The actual same-side product is separately concave in the two columns, attaining its minimum at corners. At all 14 ordinary corners the whole matrix with opposite product $b$ is positive definite by convexity in $s$, so the larger root in the displayed formula is strictly greater than $b$. At the two exceptional corners it equals $1-(b-a)^2/(1-s)$. Since $r\le b$, the claimed side inequality follows.

There is also no five-clique. Take its pair with least product $s$ and two of the other points on the same side of that pair. The two columns now belong to $[s,b]^2$. The Gram matrix with the opposite product assigned $b$ is a convex combination of a matrix at $s=a$ with columns in $[a,b]^2$ and the positive definite equicorrelation matrix at $b$. Hence the actual same-side product exceeds $b$, a contradiction. Nor can two four-cliques share a triangle. Project at a common vertex. Relative to the common triangle each extra vertex has exactly one negative barycentric coordinate, since two negatives would enclose a triangle vertex. The extra vertices lie on the same side of some common edge. Their triangles on that base must cross or nest, and nesting violates emptiness. Crossing forces adjacency, giving the impossible five-clique.
