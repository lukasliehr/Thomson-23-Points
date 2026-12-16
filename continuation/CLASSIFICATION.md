# Graph 600 is forced

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

Write $E(X)=\sum_{i<j}(2-2x_i\cdot x_j)^{-1/2}$ for 23 distinct unit vectors. Subject to the [earlier lemmas and exhaustive plantri enumeration](../DISK.md), every stationary configuration with $E\le203.930190663$ has a simplicial convex hull whose graph is isomorphic to **600** in the [minimum-degree-five list](../maps/min5.g6), equivalently queue 1755. All indices start at zero. In particular this holds for a global minimizer, since the [validated reference solution](../candidate/README.md) has smaller energy than this ceiling.

The [four-graph reduction](../DISK.md) and [continued interval comparisons](milestones.md) leave two cases after stage 03. All 63 single changes of diagonal on each remaining triangulation have been checked. None yields either of those two graphs. Hence the actual hull must be simplicial, since a flat facet would allow another triangulation by changing a diagonal. The stage 04 comparison leaves 25 unresolved conjunctions for graph 486 and the candidate. The following last step removes graph 486.

## The involution

Use queue labels for graph 486, queue index 530. Order the 63 edges lexicographically. Let a bit be low when $t_e\le9/16$ and high otherwise. This convention assigns equality consistently. The arithmetic uses relaxed closed domains on both sides.

Let $P$ denote the 25 unresolved conjunctions at the end of stage 04, each encoded by disjoint masks $L,H$ of low and high bits. The [last checker](last.py) reconstructs $P$ by traversing the original partial stream and every extension of its unresolved leaves. It verifies the nonidentity permutation $g$ on the actual graph edges and checks $g^2=1$. If $X$ is a realization with the hypothesized energy, its assignment must lie in the union of $P$. The same is true after relabeling by $g$. Therefore we can intersect the union of $P$ with its image. This step requires no symmetry of the point configuration.

For $(L,H),(L',H')\in P$, the intersection with the second conjunction relabeled by $g$ is inconsistent precisely when $L\cap gH'$ or $H\cap gL'$ is nonempty. Otherwise the conjunction is $(L\cup gL',H\cup gH')$. The checker obtains exactly 19 pairwise disjoint nonempty intersections. They form 11 orbits under $g$. This count concerns Boolean consistency and makes no assertion that these assignments are realized.

## The final 43 inequalities

Keep the lexicographically smaller ordered pair of integer masks in each orbit, including the three fixed points. The resulting 11 masks are checked against the exact identifiers of [the last trees](last.xz). The verifier requires every subtree to cover both closed children at each dyadic split. It assembles the domain of every leaf directly from that mask and all inherited restrictions. It then invokes the same [signed arithmetic](../rapid/README.md) on graph 486, with 4,952 integers per leaf. There are no unproved children in these trees.

All 43 leaves passed with [minimum certified excess](logs/last) greater than $5.30\cdot10^{-6}$. The 11 representatives cover the 19 conjunctions up to relabeling. This rules out the last alternative. The [stage-04 data](coverage.json.xz) intentionally preserve the 25 pre-intersection assignments through the streams and the 19 intersections through the recorded output. The subsequent orbit check must be run to get the final result.

## Remaining proof

On graph 600 use the [candidate labeling](../candidate/graph.json). The [chamber proof](../terminal/CANDIDATE.md) gives congruence to the isolated local solution whenever neither of the following deviations occurs on any image.

1. $t_{2,6}\le0.580598595$.
2. $t_{0,2}\le0.591942365$.

With this ordering, the second comparison can assume the six products of orbit 37 are at least $0.580598595$. The representative of each orbit may be chosen at its minimum product. No other products within that orbit have to equal it. These are continuous exclusion problems on the candidate graph. The graph classification alone supplies no bound on their cost.
