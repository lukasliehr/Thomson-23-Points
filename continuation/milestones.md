# Extensions of the four-graph reduction

## Stage 01

All three streams were [replayed](logs/check01) from the packed integers. A total of 3,584 new leaves required 793.69 CPU seconds on Worldstream. The smallest certified excess above the ceiling was greater than $2.15\cdot10^{-6}$. The binary mass in the table counts admissible low/high assignments after intersection over graph automorphisms. It is not a volume bound.

| Graph | New leaves | Previous fraction | Remaining fraction |
|---|---:|---:|---:|
| 486 | 1,207 | $49869/33554432$ | $74073/1073741824$ |
| 800 | 1,187 | $49/16384$ | $157/4194304$ |
| 130 | 1,190 | $157/65536$ | $37/16777216$ |

All three alternatives still have unresolved regions. The two exterior comparisons on the candidate remain open.

## Stage 02

[Graph 130 is excluded in full](TWO.md). Its remaining 72 conjunctions were covered by 505 leaves, verified in 101.23 CPU seconds. [The resulting chart](two.json.xz) uses two disjoint quadrilaterals.

## Stage 03

The [1,301 added leaves](logs/check03) exclude graph 800. The interval replay used 245.62 CPU seconds and the minimum lower-bound excess was greater than $1.49\cdot10^{-6}$. The final trees in this stage include adaptive subdivisions below depth 38. Both children of every adaptive split were checked. With graphs 130 and 800 excluded, only the candidate and graph 486 remain.

**Every minimizing hull is simplicial.** Suppose a facet had four or more vertices. Triangulate it and switch a diagonal separating two of its triangles. The modified triangulation would also have to be one of the two remaining classes. The [full list of switches](logs/topology03) verifies that not one of the 63 possible changes on either graph yields either of the two classes, including self-isomorphisms. This is impossible. In particular every edge is a strict convex hinge. No numerical lower bound on its bending angle is claimed.

## Stage 04 and the last orbit check

[Stage 04](logs/check04) proves 2,395 more leaves on queue 530 (graph 486). It leaves 25 disjoint binary conjunctions. Intersecting with the image under the nonidentity graph automorphism leaves 19 conjunctions. Three of these are fixed by the automorphism and the other 16 form eight pairs. The [last certificate](last.xz) excludes all 11 representatives by 43 verified leaves. See [the proof](CLASSIFICATION.md) and [the final replay](logs/last).

**Only the candidate triangulation remains.** This result does not imply the uniqueness of its coordinates.
