# Delaunay vertices of degree three

Assume the stationary sublevel $E\le203.930190663$, the product bound $t_{ij}\le 0.81$ and the covering property $\max_i u\cdot x_i\ge0.81$ for every unit vector $u$. The last two hypotheses have independent proofs elsewhere in the project.

Suppose a vertex $P$ of a triangulation of the convex hull has degree three. Write $A_1,A_2,A_3$ for its neighbors, $B$ for any other point distinct from $P$ and these neighbors, $t_i=P\cdot A_i$, and $M=(t_1+t_2+t_3)/3$. Then
$$
t_i>0.680,\quad 0.766<M<0.793,\quad P\cdot B<0.517,\quad
0.358<A_i\cdot A_j<0.516\quad(i\ne j).
$$

Thus at threshold 0.53 the same three points form the entire neighborhood, with no contacts between them. In particular this degree-three vertex belongs to no contact triangle. This does **not** exclude degree three in the triangulation.

Run `bash structure/replay_delaunay.sh` from the project root using the dependencies in [README.md](README.md). [The driver](check_delaunay.py) first checks the geometric estimates below and then two one-pole witnesses. The [replay log](replay_delaunay.log) contains the bounds and subdivision counts.

## Voronoi triangle

The covering property places the origin in the interior of the hull. The actual hull edges from $P$ give the sides of its spherical Voronoi cell. There are at least three, and consequently exactly three even if extra diagonals were used elsewhere to triangulate nonsimplicial faces.

Use tangent coordinates $y\perp P$ for the direction $(P+y)/\|P+y\|$. Its membership in the Voronoi cell of $P$ implies $|y|\le R$ where $R^2=3439/6561$. Define
$$
p(t)=\sqrt{(1-t)/(1+t)},\quad p_i=p(t_i),\quad
n_i=\frac{A_i-t_iP}{\sqrt{1-t_i^2}},\quad w_i=\arccos(p_i/R).
$$
The three sides of the cell lie on $n_i\cdot y=p_i$. They bound a triangle containing 0 in its interior. Each side subtends at most $2w_i$ at 0, so $\sum_i w_i\ge\pi$. At a corner between two sides the direction of the corner differs from each side normal by at most its $w_i$. Thus the cyclic gaps $\Delta_{ij}$ of the normals satisfy
$$
2\pi-w_i-w_j-2w_k\le\Delta_{ij}\le w_i+w_j<\pi.
$$

Put $r=p(0.81)$. Each $p_i\ge r$. The width sum forces $p_i\le R-2r^2/R$ and hence $t_i>0.680$. Concavity of $\arccos$ on $[0,1]$ gives $\sum p_i/3\le R/2$. The inverse $t=(1-p^2)/(1+p^2)$ is decreasing and concave on the relevant interval since $p^2<1/3$. Its secant evaluated at $R/2$ gives $M>0.766$. The endpoint roundings in [delaunay_geometry.py](delaunay_geometry.py) enlarge the interval and increase the argument of the decreasing secant.

## The other nineteen points

For $v=P\cdot B>-1$, define $n_B$ analogously. The Voronoi inequality from $B$ is redundant. Thus $n_B/p(v)$ is in the convex hull of $n_i/p_i$. Otherwise a separating functional, scaled so its maximum on the triangle is one, would violate redundancy. The antipode $v=-1$ needs no estimate.

Take the sector between $n_i$ and $n_j$ containing $n_B$, put $\Delta=\Delta_{ij}$ and $\delta=\angle(n_i,n_B)$. Intersecting its ray with the segment from $n_i/p_i$ to $n_j/p_j$ gives
$$
p(v)\ge\frac{p_i\sin(\Delta-\delta)+p_j\sin\delta}{\sin\Delta}.
$$
If $v\ge\beta$, pair separation further implies
$$
\cos\delta\le\frac{0.81-t_i v}{\sqrt{(1-t_i^2)(1-v^2)}}
\le\frac{0.81-t_i\beta}{\sqrt{(1-t_i^2)(1-\beta^2)}}.
$$
The second step follows from $0.81v<t_i$. The derivative in $t_i$ has the sign of $0.81t_i-\beta$, so the maximum on a radial interval occurs at an endpoint. This gives a lower bound $\phi_i$ on $\delta$ and likewise $\phi_j$ on $\Delta-\delta$.

The lower bound for $p(v)$ is concave in $\delta$ throughout $[0,\Delta]$. Its minimum on the restricted interval is at one of the two ends. At $\delta=\phi_i$ its value is
$$
p_i\cos\phi_i+\frac{p_j-p_i\cos\Delta}{\sin\Delta}\sin\phi_i.
$$
The opposite endpoint interchanges $i,j$. Here $\cos\Delta<0$, as also checked in the calculation. An upper bound on this cosine and lower bounds on both $p$ values therefore give lower bounds at the endpoints. Exceeding $p(\beta)$ at both ends rules out $v\ge\beta$.

## Finite calculation and energy tests

The [integer check](delaunay_geometry.py) partitions $[0.680,0.810]$ into 130 closed intervals of length 0.001 and considers all 374,660 sorted triples of intervals. It discards a box only when a lower bound for $\cos(w_i+w_j)+\cos w_k$ is positive. For the other 59,248 boxes it tests all three sectors with both endpoint orders. The calculation uses integer square roots and directed rounding at scale $10^9$.

In detail, `wc(i,j)` rounds $\cos(w_i+w_j)$ down at the upper product endpoints. This is negative. With $a,b$ the corresponding downward bounds for the pairs $ik,jk$, an upper bound on $\cos\Delta$ is $ab-\sqrt{1-a^2}\sqrt{1-b^2}$ rounded up. Indeed the complementary angle $(w_i+w_k)+(w_j+w_k)$ lies between $\pi$ and $2\pi$ in a feasible box. Each summand is obtuse. The bounds on $A_i\cdot A_j$ follow from $t_i t_j+\sqrt{1-t_i^2}\sqrt{1-t_j^2}\cos\Delta$.

The first applicable row is assigned using a lower bound for $M$. The ceilings increase down the table. Every row thus holds under its indicated hypothesis, including endpoints.

| $M$ at most | $P\cdot B$ below | $A_i\cdot A_j$ below |
|---:|---:|---:|
| .770 | .460 | .458 |
| .775 | .471 | .470 |
| .780 | .484 | .482 |
| .785 | .496 | .495 |
| .790 | .509 | .508 |
| .793 | .517 | .516 |
| .795 | .522 | .521 |
| .800 | .536 | .535 |
| .805 | .549 | .548 |
| .810 | .560 | .560 |

The two [valence checks](verify_degree.py) use the same four-class summation as the main graph estimates. The classes are now the three selected neighbors and the other 19 points. For a test of $M\ge M_0$, the additional term on each occurrence of $P A_i$ in a triple is $\mu(M_0-t_i)/21$, where $\mu\ge0$. This sums to a nonpositive quantity under the excluded hypothesis, so the resulting lower bound remains valid.

* The last row gives $v<0.560$. [The first witness](certs/vorH.json) allows $v\le0.565$ and all products up to 0.811. If $M\ge0.795$ it proves $E>203.934364805$.
* Hence $v<0.522$. [The second witness](certs/vorJ28.json) allows $v\le0.540$ and all products up to 0.810. If $M\ge0.793$ it proves $E>203.931149491$. The radial approximations in this witness use tensor degree 28.

Both conclusions use the exact rational comparisons with the sublevel ceiling. Returning to the row for $M\le0.793$ proves the stated restrictions.
