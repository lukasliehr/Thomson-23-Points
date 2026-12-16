# Three quadrilaterals suffice for the four remaining graphs

[Exact tests and all faces](open/three.json) · [Graph records](open/near.json.xz) · [Permutation checker](near.py) · [Three-patch verification](hinges.py) · [Log](logs/hinges) · [Other labeling](README.md)

After a separate permutation of each surviving key, **60 of the 63 hull edges and 36 of the 42 oriented triangular faces are shared**. The only possible changes are to three candidate edges from the two orbits still needing proof. All indices are zero-based.

| Change | Oriented rim | Candidate diagonal | Replacement | Candidate orbit |
|---|---|---|---|---:|
| $A$ | 2, 13, 6, 17 | 2–6 | 13–17 | 37 |
| $B$ | 0, 22, 2, 17 | 0–2 | 17–22 | 38 |
| $C$ | 5, 15, 7, 18 | 5–7 | 15–18 | 38 |

The three patches share no triangle. The first two share one boundary edge. Each row below is one representative of an isomorphism class. For example, exchanging $C$ alone would give an isomorphic copy of the $B$ case, since the candidate group moves the two pairs into one another. The proof does not claim that a diagonal can be exchanged at fixed physical positions.

| Queue | Index in min5 | Changes | Three-patch code | Mask in the other labeling |
|---:|---:|---|---:|---:|
| 1755 | 600 | none | 0 | 0 |
| 2458 | 800 | $A$ | 1 | 19 |
| 3822 | 130 | $B$ | 2 | 15 |
| 530 | 486 | $B,C$ | 6 | 27 |

## The two comparisons in this labeling

Write $a=t_{2,6}, b=t_{0,2}, c=t_{5,7}$. In the table, all product bounds are necessary for the region being tested. The strict bounds on missing diagonals come from the [uniform nonedge inequality](../distances/OPPOSITE.md). They may be relaxed to closed bounds for verification.

| Order | Code | Region needing exclusion |
|---:|---:|---|
| 1 | 0 | $a\le.580598595$, with $a$ smallest in its six-element candidate orbit |
| 1 | 1 | $a<.5264$ |
| 2 | 0 | $b\le.591942365$, with $b$ smallest in its six-element candidate orbit and all six products in orbit 37 at least $.580598595$ |
| 2 | 2 | $b<.5264$ |
| 2 | 6 | $b\le c<.5264$ |

The ordering $b\le c$ on code 6 is justified by an automorphism of **that graph**, verified explicitly. The previous six floors in the second comparison apply only to code zero. On every nonzero code one must additionally have a triangulation edge with product strictly below $542/1024$ and a second one below $566/1024$. The [marked-edge comparisons](SECOND.md) give the more precise thresholds, including only thirteen possible representatives for the exceptional edge if 62 products are at least $.53$.

The three alternative exclusions can be handled independently. Only the two rows on code zero have a logical order. In these two rows, the group action moves the smallest product of the relevant orbit to its representative. It does not impose equality of any two products. Outside the tested regions the [candidate chamber proof](../terminal/CANDIDATE.md) gives congruence to the isolated solution.

## Verification

Start with the candidate adjacency matrix. Remove the indicated edges. For each removed edge $ij$, determine its two common neighbors $k,l$ in the reference graph. Check that the four rim edges remain and that $kl$ was a nonedge, then insert $kl$. The checker verifies a full permutation to the target graph and reconstructs its oriented face table. It also checks the entire disk used in [the other labeling](README.md), so both use **the same 43 input pairs, seed, and reconstruction order**. The disk was selected specifically to work for both families. The checker verifies all 36 fixed triangles and all six remaining triangles on every code. A Delaunay sign can be used on each patch, with both choices admitted at equality. All faces retain their supporting inequalities.

The determinant of a patch and the exact signed opposite product can be substituted into a joint bound on its two faces. This representation allows separate comparisons on orientation $A$ and on orientations $B,C$, with a common formula on the rest of the sphere. It does not transfer a reference energy inequality to different edge or nonedge intervals.

## Using the files

Run `python3 -B families/filter.py box.json near37` or `python3 -B families/filter.py box.json near38` for the two grouped comparisons. Output numbers are the **three-patch codes**. The option `near` tests just the three alternative graphs and returns their identifiers in the other labeling. Supply 43 pairs of integer endpoints in billionths in the order of `inputs` from [common.json.xz](open/common.json.xz).

In the [graph records](open/near.json.xz), `mask` is used as a graph identifier. The actual changes are given by `omitted` and `added`. The permutation `to_main` sends a label in this chart to the label of the same physical point in the other chart. It lets us transfer all the graph-specific restrictions from the subregion file. The two sets of product variables have the same indices, but the values at a fixed pair of indices may represent different physical pairs.

One may instead use only the [main labeling](README.md), which puts all alternatives in the first comparison. These are sufficient covers. They can be used interchangeably on a whole graph, with the appropriate permutation applied to any additional restrictions.
