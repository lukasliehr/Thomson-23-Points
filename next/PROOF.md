# At most one degree-three vertex

## Statement and dependence

Assume the earlier [structural reduction](../HULL.md), the [two sharper nonedge bounds](../distances/README.md), the two one-color [angular inequalities](../angles/README.md), the [extra slack at a degree-three vertex](../angles/d3/README.md), and exhaustive generation by plantri 5.8 as specified below. All estimates here use $U=203.930190663$ and unordered Coulomb energy on the unit sphere.

**Theorem under these computer-assisted checks.** Every global minimizer has at most one vertex of degree three in any given triangulation of its convex hull. In fact the exclusion works for every stationary configuration in the sublevel $E\le U$. The allowed core orders are now 22 and 23.

The [signed angular comparisons](../faces/README.md) include flat diagonals. If a configuration admits several hull triangulations, the argument applies to each of them separately. The theorem does not assert that every minimizer has a degree-three vertex, or that the remaining order-22 family is realizable.

## 1. Finitely many graph inputs

By the area and separation arguments an admissible hull can be obtained from a simple 4-connected sphere triangulation $C$ of maximum degree eight, by inserting $k=23-n$ vertices in distinct, edge-disjoint faces. Here $19\le n\le23$ is the number of core vertices. Insertions do not join each other and every insertion has three spokes to the vertices of its chosen face. Their endpoints in the core increase in degree. Thus a degree-eight core vertex belongs to no such face. Every edge in a 4-connected core has exactly two common neighbors and its faces are precisely its graph triangles.

[The generator plugin](bands.c) uses `-m4c4g`. In the complete runs `BMAX=100` makes the degree statistic filter vacuous. An existing vertex loses at most one in degree per new vertex in the minimum-degree-four extensions. In the four-extension the endpoints of the deleted edge gain the new incident edge. In the five-extension the common endpoint of the two removed edges regains one. The triangular patch insertion adds incident edges. Thus an intermediate degree greater than $8+$ the remaining order increment is impossible for a retained output. The final filter tests the actual degrees. No condition on the unembedded configuration's symmetry, equalities of Gram entries, or orientation of a flat diagonal is used.

The complete split schedules were residues $0,\ldots,m-1$ with $m=6,12,24$ for $n=19,20,21$ respectively. All first-pass input totals were checked against generator output, and their full degree-statistic histograms were checked against the separate [original census](../census/degrees.csv). See [gather.py](gather.py) and the [per-residue logs](campaign/). Both runs use plantri, so agreement is not an independent proof of the generator. No graph keys are merged by fingerprints. The arguments below use only the adjacency matrices from the generator, and include every allowed insertion.

## 2. A correction that costs only one variable per pair

For an angular record with one dummy color, let $L$ be its floor and $B$ its Chebyshev polynomial without constant term. At $x(t)=(t-.56)/.26$ use
$$
     C(t)=2B(x(t))+\lfloor 2L\,10^{12}/3\rfloor\,10^{-12}.
$$
Each face counts its three corners once and each edge occurs twice. The signed hinge terms have nonnegative total. Since the angles sum to $46\pi$, the [angular proof](../angles/README.md) gives
$$
       \sum_{ij\in T} C(t_{ij}) < 0
$$
for the full 23-vertex triangulation $T$. Rounding the constant down preserves the direction. At the final insertion stage use the `peak` record. Its stronger residual lower bound, $0.00658$ per incident face, gives
$$
      \sum_{ij\in T} C_{\rm peak}(t_{ij})+0.01974\,k<0 .
$$
No two inserted vertices are incident to the same face. The added angle-deviation terms sum to zero at each selected center. The [corrected derivative check](../angles/d3/check.py) covers the whole spoke-and-rim box. The two polynomial identities are tied to the exact JSON coefficients by [pin.py](pin.py). The $0.01974k$ term is used only with `peak`.

Let $F_l$ be any real $24\times23$ matrices, $Z_l=F_l^TF_l$, $1\le l\le6$. For pair $ij$ define
$$
 H_{ij}(t,e)= (2-2t)^{-1/2}+e C(t)-2\sum_{l=1}^6 (Z_l)_{ij}P_l(t).
$$
Here $e=1$ means an edge in the full hull. By the Legendre addition formula the energy is bounded below by
$$
 \gamma-\sum_l\operatorname{tr}Z_l+\sum_{i<j} H_{ij}(t_{ij},e_{ij})
$$
with $\gamma=0$ for the initial record and $\gamma=.01974k$ for the strengthened record. Substituting lower bounds for the individual summands is safe.

### First two tests

Use `anon.json`. A core edge has interval $[.3122,.808]$ with $e=1$. The upper endpoints for core nonedges with zero, one or more than one common core neighbors are $.338,.515,.53$, respectively. New vertices cannot be common neighbors of a pair of nonadjacent core vertices. For $m\ge1$ common core neighbors impose the lower endpoint
$$
 \frac{2m(.3122)^2}{1+(m-1).808}-1,
$$
by Cauchy–Schwarz on the sum of those neighbors. Replacing $m$ by $\min(m,4)$ weakens the bound. Otherwise use $-1$.

Two inserted vertices use $[-1,.517]$ with $e=0$. Each inserted-to-core pair takes the lesser of the minima on $[-1,.517]$ with $e=0$ and $[.68,.808]$ with $e=1$. This relaxes the requirement that the selected spokes terminate at a face. It even allows inconsistent decisions across different pairs. See [the degree-three lemma](../structure/DELAUNAY.md).

### Third test with exact dependence on a single insertion site

Use `peak.json`. For core nonedges the upper endpoints now become $.105,.460,.530$, by [the two cycles](../distances/STRONG.md). The simpler $.193,.498,.530$ rule already suffices for the object called `sharp.gt` in exploratory tests. The proof of the theorem uses `strong.gt`. Two inserted vertices can have at most one common neighbor because selected faces have no common edge. Hence they use $[-1,.460]$.

Write $L_{ij}$ for a checked minimum on the ordinary core domain. For each permitted core face $f$, let $R_{ij}$ be the minimum for a rim edge in $[.358,.516]$ with $e=1$. If added label $a$ is placed in $f$, let $S_{av}(f)$ be the minimum for its interaction with core vertex $v$. The domains are

| Relation of $v$ to $f$ | $e$ | Interval |
|---|---:|---|
| Corner of $f$ | 1 | $[.680,.808]$ |
| Outside, adjacent to no corner | 0 | $[-1,.105]$ |
| Outside, adjacent to one corner | 0 | $[-.49,.460]$ |
| Outside, adjacent to two or three corners | 0 | $[-.49,.517]$ |

The negative lower endpoint follows from a two-edge path consisting of a spoke and a core edge. It is below $.68(.3122)-\sqrt{(1-.68^2)(1-.3122^2)}$. The upper endpoints use the hull common-neighbor count and the special bound at a degree-three center.

Start with all core pair minima and all insertion-to-insertion minima. Add, for each inserted label $a$,
$$
 \min_{f\in{\cal A}_a}
 \left[\sum_{ij\subset f}(R_{ij}-L_{ij})+\sum_{v\in C}S_{av}(f)\right].
$$
The sum of these expressions at any actual placement charges each rim change exactly once by edge disjointness. Independent minimization over the faces therefore gives a valid lower bound, even if the minimizing choices would overlap. The signed differences use the *same* $L_{ij}$ as the baseline, so they cancel exactly. Subtracting a distinct lower approximation without that cancellation would be unsound. [group.h](group.h) implements this arithmetic and [bonus.py](bonus.py) generates the variant that includes the degree-three gain.

## 3. Covering the last three input graphs

In the completed orders only three order-21 graphs remained after the site test. They are listed in [all21.b](results/all21.b). Apply [divide.cpp](divide.cpp), with the same gain. Suppose the first $p$ insertions are fixed, the next is in $H$, and all later insertions are in $R\supseteq H$. Discard any sites for later labels incompatible with **every** member of $H$, where incompatibility means sharing an edge. Too few possible faces implies the branch is empty.

If a lower bound fails and $|H|>1$, choose any proper nonempty subset $S\subset H$. Check first $H=S$ with the later choices retained. For the other child replace $H$ by $H\setminus S$ and $R$ by $R\setminus S$. This covers all possibilities because, if *any* of the unfixed labels occupies $S$, permuting the unfixed labels brings such a label to the first unfixed position. When $H$ is a singleton, fix it and continue with the compatible choices. This argument uses indistinguishability of charges. It never imposes equal products in an unknown configuration. If all sites are fixed and a bound still fails, the graph remains in the queue.

## 4. Integer acceptance

The purely numerical prediction uses powers of the degree-normalized adjacency matrix, diagonal and neighborhood features and diagonal products of these matrices. A fixed array of 9,840 bytes contains the fitted coefficients. For each degree the output has one distinguished row and 23 centered rows. The [predictor](predict.h) exploits graph structure to avoid fitting a semidefinite program at each of nearly a billion graphs. Its accuracy has no logical role. The optional [limited-memory BFGS](solve.h) proposes different factors if the prediction fails. Every accepted matrix, from either source, is a set of signed 16-bit integers scaled by $2^{-15}$. Even arbitrary coefficients could only give a valid lower bound or a failure to exclude.

[build_tables.py](build_tables.py) and [big_tables.py](big_tables.py) make exact rational tables. For $r=\sqrt{2-2t}$ the polynomial argument is $(22-25r^2)/13$. Multiplication by $r$ clears the Coulomb denominator and gives degree at most 13, including the area correction. On each closed chord interval or subinterval a lower bound for the ratio to $r$ is the least ratio of corresponding degree-13 Bernstein coefficients. This follows by using the positive denominator coefficients to reweight the basis. All component ratios are rounded down at scale $2^{26}$. A negative integer multiplier requires one additional unit times its absolute magnitude to be deducted. This is the `loss` adjustment in [screen.h](screen.h).

Each Gram diagonal is checked at most $2^{30}$ in integer units. Cauchy–Schwarz then bounds every partial dot product in magnitude by $2^{30}$. The seven signed integer terms in a support value have total absolute magnitude at most $7\cdot 2^{30}2^{28}<2^{61}$. The final totals use signed 128-bit arithmetic at scale $2^{56}$, including the downward-rounded angular gain and exact trace deductions. The only successful energy decision is a strict integer comparison against $\lfloor U2^{56}\rfloor$. The AVX-512 instructions evaluate eight independent integer support values at a time. The [scalar audit](audit.cpp) evaluates them by a separate scalar loop in 128-bit arithmetic and also reconstructs the site choices from adjacency.

## 5. Counts

| Order | Enumerated | After the fast template | After fitting | After the site comparison | After site splitting |
|---:|---:|---:|---:|---:|---:|
| 19 | 1,788,526 | 8,745 | 35 | 0 | 0 |
| 20 | 8,051,023 | 26,063 | 224 | 0 | 0 |
| 21 | 36,356,611 | 249,840 | 1,579 | 3 | 0 |

All 46,196,160 cores were processed. The final three used 147 nodes with 75 positive leaves. These counts describe the run on the specified hardware and compiler. A compatible replay is permitted to find different witnesses and intermediate counts. It must still account for the entire input and end with zero outstanding cases. [Replay instructions](README.md) distinguish this computation from the separate stress tests on orders 22 and 23.
