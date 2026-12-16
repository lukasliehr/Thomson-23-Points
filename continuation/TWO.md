# Two disjoint quadrilaterals at stage 02

[Verification](topology.py) · [Common coordinates](two.json.xz) · [Verified counts](logs/topology02) · [Exclusion of graph 130](logs/check02)

At stage 02 the two remaining alternative triangulations are the graphs numbered 800 and 486 in the minimum-degree-five list. They and the proposed solution 600 admit a common labeling in which only two quadrilaterals vary. Both diagonals belong to candidate orbit 37. The following symmetries are graph relabelings. None requires positions to be symmetric.

| Patch | Oriented rim | Candidate diagonal | Exchanged diagonal |
|---|---|---|---|
| First | 2, 17, 6, 13 | 2–6 | 13–17 |
| Second | 11, 20, 21, 15 | 11–21 | 15–20 |

The quadrilaterals share no vertices. The [disk](two-disk.json) has 21 triangles, 43 edge products and maximum reconstruction depth six. Its orientation fixes the reconstruction up to an orthogonal transformation by the [original formula](../families/README.md). Every one of its triangles occurs in the 38 fixed oriented faces, and all its products belong to the 61 fixed edges. Of the 20 remaining closure products, 18 are fixed edges and two are chosen diagonals.

## Checking all four choices

For the unmodified candidate graph the identification uses the certified reference labels. Determine the two common neighbors of each candidate diagonal and check the four edges of its rim. For each of the four possible sets of exchanges, compute the changed adjacency and the 42 oriented triangular faces. The verifier checks a complete adjacency bijection to the corresponding graph in the queue, and checks that all disk faces have the required orientation.

| First exchanged | Second exchanged | Queue | Graph |
|---|---|---:|---:|
| No | No | 1755 | 600 |
| Yes | No | 2458 | 800 |
| No | Yes | 2458 | 800 |
| Yes | Yes | 530 | 486 |

Therefore every alternative admits a labeling with $t_{2,6}<0.5264$ by the nonedge theorem. In the last row $t_{11,21}<0.5264$ as well. Choose the first one-change representative for graph 800. The file [two.json.xz](two.json.xz) contains entries for the codes that remain after the latest stage. See [the milestones](milestones.md) for subsequent exclusions. For each entry `label_to_queue` translates the common labels into the labels of its graph in [the continued coverage data](coverage.json.xz). The original binary conjunctions must be transformed by this permutation. The five-patch and three-patch labelings from the previous reduction are different.

## Actual flat facets

The [degree argument](../families/TIES.md) shows that the only possible nontriangular facets are vertex-disjoint quadrilaterals. For each retained edge the checker computes the graph after a single change of diagonal, then enumerates vertex-disjoint choices and checks **every subchoice** against the remaining keys. The maximum size is now two. Thus the original hull has at least 61 geometric edges. The enumeration concerns necessary conditions for an exactly flat facet. It gives no uniform lower bound on a nonzero bending angle.

## Remaining proof

On graph 600 use the same two ordered exterior comparisons and the verified local conclusion. On graphs 800 and 486 the first comparison suffices as a covering region, with the stricter nonedge threshold in the new labels. The six conditional floors used in the second candidate comparison apply exclusively to the candidate. A graph change does not transport a proved energy bound from the candidate to an alternative.

The proof of exclusion of graph 130 first uses the 956 baseline leaves and 1,190 new leaves of stage 01. The remaining 72 binary conjunctions become the roots of stage 02. Three difficult regions at depth 37 were further split at dyadic values selected separately for their respective domains. The checker verifies both closed children at each such split. All 505 leaves in this stage passed with excess over the ceiling greater than $1.16\cdot10^{-5}$. There is no unproved assignment left on this graph.
