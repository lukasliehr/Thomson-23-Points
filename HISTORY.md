# Thomson 23 — a rigorous reduction and a route to the global proof

> Historical checkpoint. See the [final proof](PROOF.md) and [current verification instructions](VERIFICATION.md) for the complete argument.

## Current reduction to a common disk

**[Two remaining comparisons](DISK.md)** · [Graph keys](families/open/graphs.csv) · [Shared chart](families/README.md) · [Compact verification](rapid/README.md) · [Timed parallel replay](parallel.sh)

The compact reduction leaves four hull graphs on one set of 43 products. Every triangulation has exactly twelve degree-five and eleven degree-six vertices. The three alternatives share 60 edges and 36 triangles with the candidate in the [three-patch labeling](families/NEAR.md). In another labeling they all omit the candidate edges 2–6 and 0–17. There are two ordered continuous regions left to exclude. Global optimality remains open. Earlier notes below are historical.

The full four-graph reduction replayed on Worldstream in [10 minutes 31 seconds](disk-audit/timed/progress). The [second-edge refinement](families/SECOND.md) took another 30.73 CPU seconds in a separate verification. These timings exclude the unresolved regions.

## Full graph pass on 16 December

**[Earlier result and replay](GLOBAL.md)** · [129 outstanding graphs](stage3/remaining/open.csv) · [Candidate exterior](chamber/open-slabs.json) · [Complete graph pass](stage3/README.md)

Every remaining graph has only degrees four through seven, at most two vertices of degree four and at most two of degree seven, with at most three such vertices in total. Every alternative requires some hull edge product below 0.545. The remaining proof consists of the 128 alternatives and the candidate exterior. The older counts and candidate cuts below are superseded by [the new results](GLOBAL.md).

## Earlier progress on 16 December

**[One-day feasibility report](DAY.md)** · [Proof of at most one degree-three vertex](next/PROOF.md) · [Accelerated replay](next/README.md) · [Updated 22 exterior comparisons](endgame/open-slabs.json)

The complete order-19, 20 and 21 sweeps have now closed. This eliminates all hull triangulations with two or more degree-three vertices, assuming plantri coverage. The candidate edge tolerance has increased to 0.033. The remaining global computation is open. The [new report](DAY.md) supersedes the pilot counts and planning estimates below.

## Initial study

[Strategy and assessment](STRATEGY.md) · [Geometric proof](HULL.md) · [Independent replay](REPLAY.md) · [Three open hull cells](targets/README.md)

**The main recommendation is to enumerate the triangulated convex hull after removing degree-three vertices.** A single univariate energy calculation can cover all placements of the removed vertices and all choices of which hull edges are contacts. A degree-six polynomial derived from spherical area and convexity makes this substantially stronger on the sampled maps.

This package proves necessary global restrictions and local uniqueness. **The 23-point global minimum and uniqueness are still open in this work.** Especially important are the remaining nearly regular maps and the exterior of the candidate cell. No global symmetry, antipodality, degree-five lower bound or distance gap is assumed.

## Rigorous results

Use the unit sphere, $t_{ij}=x_i\cdot x_j$, and $E=\sum_{i<j}(2-2t_{ij})^{-1/2}$. The exact checks give

$$
 \boxed{203.860291683<E_{23}^{\min}<203.930190663.}
$$

The candidate is a strict local minimum with group $D_3$ of six rotations. Its energy begins with $203.93019066287853616257117463759218736$. The [local computation](candidate/README.md) encloses this local energy to 100 decimal places. Its 63 hull edges have products above $.6135985937$, and the other 190 products are below $.3016112476$. All 6 graph automorphisms are realized by the local solution. These facts identify the target without forcing a competitor to have its symmetries.

Every global minimizer satisfies the following.

| Proven restriction | Source |
|---|---|
| All pair products are below $.808$. Two short arcs with products at least $.501$ and sum at least $1.032$ cannot cross. | [Marked-pair and four-point checks](anchored/README.md) |
| For every direction $p$, $\max_i p\cdot x_i>.81$. | [Vacant-cap proof](faces/README.md) |
| Every pair with product at least $.53$ is an exposed hull edge. The resulting contact graph is 2-connected, has 50 to 63 edges and degrees 3 to 7, and all faces have at most seven sides. | [Support-plane proof](HULL.md) and [count inequalities](structure/README.md) |
| Every triangulated hull has degrees 3 to 8. Its separating triangles each isolate just one vertex. There are at most four degree-three vertices and their rims are edge-disjoint. | [Cyclic link checks](faces/README.md), [degree-three geometry](structure/DELAUNAY.md) and [area argument](HULL.md) |
| After removing those vertices, the remaining triangulation is 4-connected and has order 19 to 23. At most 13 edges are weak in the original hull. In the dual they are a matching after removing at most three exceptions. | [Core and weak-edge proof](HULL.md) |

The most reusable output is [the area inequality](faces/README.md#4-a-single-polynomial-usable-on-every-hull-map). For every full hull triangulation $T$,
$$
 \sum_{ij\in T}F((t_{ij}-.56)/.26)<0.
$$
Only seven rational coefficients of $F$ are needed in the search. Adding a nonnegative multiple of this polynomial to the energy on hull edges preserves the lower-bound calculation. The verifying argument uses a second polynomial, the sign across each shared edge, and the total spherical area $4\pi$.

## How far this gets

On 256 sampled order-23 triangulations, 192 passed the uncorrected labelled pair test. **All 256 passed with the area correction.** On 288 more sampled cores of orders 19 through 22 one exact comparison per core also eliminated every allowed insertion choice. These results have [stored factors and an integer replay](trial-replay.log) in the research package. They are a pilot. The [full count](census/degrees.csv) is 959,339,558 cores under the proven order, degree and connectivity restrictions.

The difficult end looks different. On 2,418 triangulations of degrees four through six the whole-hull test eliminated 537, including none of the 45 fullerene duals. For **contact** triangulations with all 63 edges above the cutoff the simpler pair check did much better. On one such alternative, graph 744, an [exact obstruction and angular certificate](maps/README.md) establish that every degree of the unsplit pair-only method is insufficient, while vertex angle sums close the cell in one comparison.

At the candidate, any one of the following suffices for uniqueness after relabeling.

* Euclidean distance at most **0.37** between the vectors of unordered Gram entries.
* Uniform error at most **0.028** in all entries.
* Uniform error at most **0.0065** in the 63 edge products, with opposite vertices across an edge at product at most $.53$.

The third condition reduces the candidate exterior to [22 specified half-spaces](candidate/open-slabs.json). They remain to be excluded. Alternatively, a single penalized comparison with the threshold in [`6 of the strategy](STRATEGY.md#6-the-endpoint-and-a-complete-fallback) suffices.

## What to read or run

1. [STRATEGY.md](STRATEGY.md) compares the 15-, 16- and 18-point proofs, derives the comparison per core and prioritizes the remaining work.
2. [HULL.md](HULL.md) and [faces/README.md](faces/README.md) give the supporting arguments and verifier identities.
3. [REPLAY.md](REPLAY.md) gives the dependencies. Run `bash check.sh` for the compact reduction. The [clean replay](replay.log) passed on Worldstream. The research archive additionally supports `bash replay-all.sh`.
4. [targets/](targets/README.md) contains exact interval inputs and 43-variable orientation charts for graphs 486, 600 and 744. The comparison on these cells is a much better test of the remaining cost than another run on easy graphs.

The public reference arguments are [Thomson 15](https://github.com/lukasliehr/Thomson-15-Points/tree/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/twelve), [Thomson 16](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller) and [Thomson 18](https://github.com/lukasliehr/Thomson-18-Points/blob/df53ccf91e3eb253ad31dd84a2e85274766072ff/AnalyticArguments/PROOF.md). The pre-existing 17–32 survey supplied the starting N23 local witness and several numerical and verification tools. All new compilation was on Worldstream. The checks are computer-assisted mathematics with rational, integer and ball arithmetic. They have not had independent external review.