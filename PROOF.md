# The Thomson problem for 23 points

[Run the checks](VERIFICATION.md) · [Reference coordinates](candidate/reference.txt) · [The last two trees](outer/README.md)

The [complete replay](verification/run/README.md) passed on 16 December 2026. A second decoder reconstructed the 14,470 exterior records and their domains [byte for byte](verification/compare.log).

## Statement and normalization

For an ordered tuple of 23 unit vectors in $\mathbb R^3$, put

$$
t_{ij}=x_i\cdot x_j,\qquad
E(X)=\sum_{i<j}\frac{1}{\sqrt{2-2t_{ij}}}.
$$

**Computer-assisted theorem.** Subject to the enumeration and arithmetic checks below, the global minimizer is unique up to permutations and the action of $O(3)$. It is the isolated configuration $P$ specified by the [local comparison](candidate/README.md). Its energy satisfies

$$
203.93019066287853616257 < E(P) < 203.93019066287853616258.
$$

Its full orthogonal symmetry group is the rotational dihedral group $D_3$ of order six. Up to rotations and permutations alone, there are two mirror-related classes. The proof does not impose any symmetry on an unknown minimizer.

The integer rows in the reference table specify $P$ as follows. Divide each row by its Euclidean norm to form $P_0$. The exact $P$ is the unique local solution selected by minimizing in the small Gram ball around $P_0$, up to a common orthogonal transformation. It can be aligned within $10^{-43}$ coordinatewise of $P_0$. The rounded table itself is used only as a center.

## 1. A local comparison and a global ceiling

Write $g(Y)$ for the 253 unordered off-diagonal entries of the Gram matrix. At collisions set the energy to positive infinity. Compactness, lower semicontinuity and the finite reference energy give a global minimizer $X$. It has no coincidences and satisfies

$$
 E(X)\le U=203.930190663,\qquad
 \sum_{j\ne i}(2-2t_{ij})^{-3/2}(x_j-t_{ij}x_i)=0.
$$

The [small-ball proof](references/study/study/LOCAL.md) first gives existence of $P$ and a decimal energy enclosure of width $10^{-100}$. To see why an approximate center suffices, the gradient at $P_0$ has norm below $10^{-105}$. On the ball of Gram radius $0.0846$ the aligned comparison at $P_0$ gives growth at least $10^{-6}r^2-10^{-105}r$, where $r$ is aligned displacement. A minimum on the ball lies within $10^{-99}$ in displacement, hence in its interior. The comparison at that stationary minimum gives uniqueness. The [weighted cubic comparison](candidate/check.py) then proves, after optimal orthogonal alignment,

$$
 E(Y)-E(P)\ge 0.001\,\|g(Y)-g(P)\|^2+0.001\,\|Y-P\|_F^2
 \quad\text{if } \|g(Y)-g(P)\|\le0.37 .
$$

Obtaining the hypothesis of this last inequality, with a suitable labeling of $X$, suffices.

## 2. From the sphere to a finite set of maps

The [separation and crossing estimates](anchored/README.md), [covering proof](faces/README.md) and [geometric argument](HULL.md) apply to the entire stationary sublevel. Every distinct product is below $0.808$. The origin lies inside the hull, and every supporting face plane has distance greater than $0.81$ from it. Radial projection of any triangulation of the hull gives a sphere triangulation with 63 edges and 42 faces. Its edge products exceed $2(0.81)^2-1=0.3122$. All nonedge products are [below $0.5264$](distances/OPPOSITE.md). Flat facets are allowed at this step.

The [degree-three argument](poles/README.md) singles out one putative trivalent vertex and gives $E>203.93398$. This excludes all placements at once. The spherical area estimates imply that a separating triangle would cut off a trivalent vertex. Hence the triangulation is simple and 4-connected. Every graph triangle is a face. Degrees lie between four and eight.

With $n_d$ the number of degree-$d$ vertices put $b=n_4+n_7+2n_8$ and $k=n_8$. Three [affine estimates](universal/README.md) give

$$
10^6(E-U)\ge\max\{-138933+9604b+10533k,\;
 -145589+8228b+25253k,\;
 -162582+6371b+39668k\}.
$$

Thus $k\le3$ and the upper bounds on $b$ are $14,13,11,6$ respectively for $k=0,1,2,3$.

The [bulk computation](stage3/README.md) uses plantri 5.8 with the stated plugins and **every** residue in three disjoint bands. There are 748,415,022 maps before the affine restriction. The degree inequalities exclude 576,468,935. The bulk pass scans 172,608,360, including 662,273 already excluded by degree, so their union accounts for the census. Generation of the admissible classes and the pruning argument establish coverage. The counts also check the bookkeeping. The dependence on plantri is explicit.

## 3. Inequalities and graph coverage

One device handles entire families of edge-product assignments. Let $P_l$ denote the Legendre polynomial with $P_l(1)=1$ and put $Z_l=F_l^T F_l$. The addition theorem makes the matrix $[P_l(t_{ij})]$ positive semidefinite. Taking its trace product with $Z_l$ gives

$$
 E(X)\ge-\sum_l\operatorname{tr}Z_l+
 2\sum_{i<j}\left[\tfrac12(2-2t_{ij})^{-1/2}
 -\sum_l (Z_l)_{ij}P_l(t_{ij})\right].
$$

For the fast pass, polynomial and angular lower estimates give [integer tables](next/PROOF.md). The [more precise inequalities](link/README.md) keep each triangle's three products together. An edge contributes half in each of its two faces. A signed univariate transfer cancels between them. The incident angles sum to $2\pi$ at every vertex, allowing a multiplier for each vertex. The convexity of a hull hinge and the projections of the opposite pair permit further corrections with nonpositive sum. For nonedges the [distance restrictions](distances/PATHS.md) and the elementary common-neighbor bound apply. For example, if $i,j$ have $m>0$ common neighbors, take the inner product of $x_i+x_j$ with the sum of those neighbors. Cauchy–Schwarz gives

$$
 t_{ij}\ge\frac{2m(0.3122)^2}{1+(m-1)0.808}-1 .
$$

Some final comparisons use an additional [angular quadratic form](crown/README.md). Recenter the angle deviations at each vertex so they sum to zero. Eliminate one corner per vertex. Positivity on the resulting 166 variables permits subtracting a sum of face quadratics even when an individual summand has either sign. A preconditioned, outward-enclosed matrix test proves positivity.

In each exclusion test the energy must have a certified lower endpoint strictly above $U$. Every interval split requires both closed children. A potential minimum located by the optimizer is only a way to propose signed coefficients. The interval check accounts for all products in the box. In particular no approximate minimization, numerical Hessian sign or sample grid is a proof of exclusion.

| Exhaustive step | Remaining graph keys |
|---|---:|
| [Bulk pass](stage3/README.md) | 5,603 |
| [5,214 direct comparisons](rapid/README.md) | 389 |
| 20 [degree-five/six records](regular/README.md), nine already excluded | 378 |
| 249 complete joint comparisons | 129 |
| 111 further complete trees | 18 |
| Fourteen final trees | 4 |
| [Continuation and involution argument](continuation/CLASSIFICATION.md) | 1 |

The [coverage checker](families/coverage.py) uses full adjacency, including the 21 relabeled inputs. The last four queue indices are 1755, 2458, 3822 and 530. The continuation follows every outstanding branch of the three alternatives. In the last alternative any realizable low/high assignment must survive also under a graph involution. Intersection leaves 19 consistent conjunctions in 11 orbits, all closed by 43 more inequalities.

We are left with graph 600 in the minimum-degree-five list, queue 1755. Its degrees are twelve fives and eleven sixes. The actual hull is simplicial. Indeed, if a facet were flat with at least four vertices, changing a diagonal in a triangulation of it would give a second admissible triangulation. No such change on graph 600 preserves its isomorphism class. For an elementary check count degree-five vertices having exactly one degree-five neighbor. Initially the count is six. Among the 63 flips, 51 violate the degree profile, six give count four and six give count five. See [the integer check](verification/exact.py).

## 4. What suffices on the candidate graph

Use the [reference labeling](candidate/graph.json). The graph has six automorphisms, with eleven edge orbits numbered 37 through 47. Relabeling can move one designated edge to its chosen representative. It preserves all bounds imposed uniformly on an orbit. It does not give equality of the endpoint products of different edges.

Write $u,v$ for the minimum products in orbits 37 and 38 multiplied by 1,024. The [first orbit](paired/FRONTIER.md) has representative $(2,6)$, the second $(0,2)$, with labels starting at zero. The [terminal comparison](terminal/CANDIDATE.md) proves the following implication for a global minimizer on this graph.

$$
 u/1024>0.580598595,\qquad v/1024>0.591942365
 \quad\Longrightarrow\quad X\cong P.
$$

Here is the quantitative content. Given those two inequalities, a largest-deviation argument on the other nine edge orbits proves all eleven lower bounds $t_e\ge\tau_e-0.033$ about decimal centers $\tau$. Six upper tests then give widths $0.100,0.100,0.106,0.093,0.066,0.066$ on orbits 37 through 42. The universal cap suffices on the rest. The [signed tests](terminal/inner.py) for these conclusions use 1,400 leaves.

For each edge $ij$ with opposite vertices $k,l$, write $s=t_{ij}$, $a=t_{ik}$, $b=t_{jk}$, $c=t_{il}$, $d=t_{jl}$ and $D(s,a,b)^2=1-s^2-a^2-b^2+2sab$. Projection onto the span of $x_i,x_j$ and its normal gives

$$
 t_{kl}=\frac{ac+bd-s(ad+bc)-D(s,a,b)D(s,c,d)}{1-s^2}.
$$

The sign follows from the opposite sides of the two faces. All 63 opposite pairs are distinct nonedges of this graph. The [two-face comparison](endgame/README.md) combines the central edge with its opposite pair. Angle closure supplies both linear and quadratic corrections. Signed transfers cancel over the incidences of the same physical face. For each of eleven representative hinges, [the extended checker](terminal/upper.py) covers the original cube and each of the $2^5-1$ nonempty patterns of upper extensions. It bounds an eighth-order Taylor remainder and checks the polynomial lower bound by sums of squares and an absolute residual. Importantly, these 341 extra patterns are counted locally on a hinge.

The resulting estimate is

$$
 E(X)-0.0053\,\|g(X)-\tau\|^2 >203.92985167234725 .
$$

Since $E(X)\le U$, it gives $\|g(X)-\tau\|<0.253$. Each center error at $P$ is below $10^{-10}$. Thus $\|g(X)-g(P)\|<0.253+16\cdot10^{-10}<0.37$ and Section 1 applies.

## 5. Removing the two hypotheses

All numerators here are on the scale $1024t$. No restriction from the interior of Section 4 is used in proving the two initial bounds.

### Unconditional lower endpoints

Start each edge at $[319,828]$. At a step of the [720-leaf proof](floors/README.md), choose an orbit and mark the representative of an edge violating its proposed stronger lower bound. Keep only the floors already established on the eleven orbits. A complete exclusion raises the floor on the entire orbit. The resulting **strict** lower bounds are

| Orbit | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Numerator | 400 | 400 | 410 | 438 | 432 | 456 | 494 | 552 | 570 | 622 | 611 |

### A single largest score

For orbits 39 through 47 use the following integers. The $T_k$ are ceilings of the scaled rational lower cuts in the [earlier chamber](chamber/open-slabs.json). The differences $C_k-T_k$ are priorities.

| $k$ | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
|---|---|---|---|---|---|---|---|---|---|
| $T_k$ | 626 | 655 | 677 | 678 | 715 | 716 | 726 | 734 | 734 |
| $C_k$ | 645 | 664 | 677 | 678 | 715 | 716 | 726 | 734 | 734 |

An edge in orbit $k$ is eligible if $1024t_e\le T_k$. Let $M$ be the maximum of $C_k-1024t_e$ over eligible edges, or zero when none is eligible. If $M\le d$, every edge of orbit $k$ satisfies
$$
 1024t_e\ge \max(319,\min(T_k-1,C_k-d)).
$$
For an eligible edge this follows by rearrangement, and an ineligible edge exceeds $T_k$. If $M\in[a,d]$ with $a>0$, move one maximizing edge of orbit $k$ to the representative and impose the upper endpoint $C_k-a$ there. This covers ties. The initial geometric bound gives $M\le420$, and the new individual floors give $M<245$.

### Descent from $u\ge508$, $v\ge510$

Assume these floors. At the first step rule out $M\ge125$ by the preceding maximum comparison over the nine orbits. In the remaining case $M<125$, impose the higher-orbit floors at 125. If $u\le528$, mark a minimum orbit-37 edge. Its [799 leaves](beyond/logs/first125) exclude this case. Thus $u>528$. If $v\le530$, mark a minimum orbit-38 edge. The [637 leaves](toward/logs/bands) exclude this case under the improved first floor.

Repeat this reasoning according to [the descent table](descent/README.md). Each step raises the lower endpoints. An upper bound already proved for $M$ therefore continues to hold. The next comparison only has to test the interval down to the new score bound. The successive floor pairs are

$$
 (508,510)\to(528,530)\to(543,545)\to(559,561)\to(573,575)
 \to(584,586)\to(595,597)\to(595,607).
$$

The [verifier](descent/descend.py) checks these transitions with 5,298 leaves. At the last step only the second floor is raised. Since $595/1024>0.580598595$ and $607/1024>0.591942365$, Section 4 proves congruence.

### Reaching $v\ge485$

Suppose $u\ge483$ and $v\ge485$. A competitor with $M\ge150$ must have a maximizing edge in orbits 39 through 45, since the last two orbits have scores strictly below 112 and 123, respectively. The [seven comparisons](beyond/logs/march150) cover all such maxima with 1,121 new leaves. Three further branches reach $u\ge508$, $v\ge510$, where the already checked maximum comparison gives $M<125$, a contradiction. These three references only point to earlier results.

Consequently $M<150$ for any competitor in this rectangle. When $u\ge508$ and $485\le v\le510$, the [1,233-leaf comparison](beyond/logs/second150) now applies. Together with descent this proves congruence under $u\ge508$, $v\ge485$.

### The two exterior trees

Suppose first $v\le485$. Move an orbit-38 edge realizing $v$ to $(0,2)$. The [initial tree](outer/logs/prefix) uses the weaker upper bound 545 there. It excludes 1,686 regions and leaves 280 regions at depth 19. Intersect each of these with the individual floors and the actual upper bound 485. The [continuation](outer/logs/tails) excludes **all 280** with 1,203 additional leaves. Hence $v>485$.

Now suppose $u\le508$. Move an orbit-37 edge realizing $u$ to $(2,6)$. Keep the upper bound 508 on this edge only, the lower bound 485 on all six edges of orbit 38 and the individual floors. The [final 3,209 leaves](outer/logs/case37) exclude the entire resulting box. Hence $u>508$.

Thus $u\ge508$ and $v\ge485$. Applying the sufficient condition just proved and then the local comparison gives $X\cong P$. This proves the claimed minimum and uniqueness. The last part of the proof uses exactly $720+5298+1121+1233+1686+1203+3209=14470$ signed leaves.

## 6. The symmetry and reflection distinction

[The permutation calculation](references/study/study/graph.py) enumerates the automorphisms of a strict product-threshold graph at $P_0$. All pairs clear its threshold by more than $10^{-12}$, so it is unchanged at $P$. The six automorphisms preserve the approximate Gram matrix to less than $10^{-80}$ per entry. Each permuted $P$ thus lies in the same small Gram ball, with the same energy. Small-ball uniqueness realizes every permutation by an orthogonal map. Conversely every symmetry preserves the threshold graph.

The [integer check](verification/exact.py) gives permutation orders $1,2,2,2,3,3$. For the first three normalized rows and their images the signed determinants are all greater than $1/2$. Replacing those rows by their exact aligned counterparts changes a determinant by less than $6\cdot10^{-43}$ by multilinearity and telescoping. Thus every realizing orthogonal map has determinant $+1$. The group is $D_3$ and the reflected set cannot be obtained by a proper rotation and relabeling.

## Verification boundary

The argument uses the geometric and algebraic lemmas in the linked sections, exhaustive generation by the included plantri 5.8 source with the specified filters, and the correctness of the arithmetic programs and runtime. It is a computer-assisted mathematical proof. It makes no claim of formal verification. [The replay guide](VERIFICATION.md) distinguishes the required calculations from independent cross-checks and older research files.
