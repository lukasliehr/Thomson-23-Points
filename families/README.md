# One chart for the remaining hulls

[Shared chart](open/common.json.xz) · [Graph keys](open/graphs.csv) · [Sufficient comparisons](open/tests.json) · [Extra restrictions](open/subregions.json.xz) · [Second labeling](NEAR.md) · [Flat facets](TIES.md)

## Why the same construction applies to all of them

All labels and queue indices are zero-based. The 23-cycle
$$
 (0,11,16,15,5,18,7,10,3,19,17,6,9,13,2,22,8,14,4,12,1,21,20)
$$
is the boundary of a common triangulated disk. The numbers of disk triangles at successive boundary vertices are the digits of `14134414312353214144242`. [The checker](chart.py) removes an ear with current count one, decreases the two neighboring counts, and ends with a triangle. This gives 21 oriented triangles with 43 edges. It checks every triangle in every proposed labeling by rebuilding the full 42-face tiling. The orientation from the disk extends consistently to the whole sphere. This verification needs no assumption of symmetry, and the algorithm used to discover the disk can be discarded.

The [mapping file](disk.json) gives a permutation from common labels to the graph6 labels of each case. Only the keys left by [the coverage check](coverage.py) are used. On the candidate, the common labels are exactly the labels of [the reference](../candidate/graph.json). For each competitor a global reflection may be made to agree with the orientation of the seed face.

There are **58 fixed edges and 32 fixed triangular faces**. The rest of the sphere consists of five combinatorial quadrilateral patches. Each patch has two triangular faces separated by one diagonal. No coplanarity or geometric flippability of a quadrilateral is assumed. The checker [quads.py](quads.py) verifies the four rim edges and the oriented pair of faces in every case. The 58 shared edges include all 43 construction edges. Exactly 15 other shared products and the five chosen diagonals are closure edges.

| Bit | Candidate diagonal | Exchanged diagonal |
|---:|---|---|
| 0 | 0–17 | 2–19 |
| 1 | 2–6 | 13–17 |
| 2 | 5–7 | 15–18 |
| 3 | 11–19 | 0–16 |
| 4 | 14–21 | 1–20 |

Bit zero is least significant. A set bit selects the exchanged diagonal. Only the listed masks in the chart are admitted. Mask 0 is the candidate. **Every nonzero mask contains both bits 0 and 1 and at least one of bits 2 and 4.** Each missing diagonal is a nonedge, so every alternative satisfies
$$t_{2,6}<.5264,\qquad t_{0,17}<.5264,\qquad \min(t_{5,7},t_{14,21})<.5264.$$
The earlier graph-specific minimum-product threshold gives an additional, separate condition. No particular hull edge is assumed to attain that minimum. [The second labeling](NEAR.md) uses the identical disk and makes at most two changes to the candidate.

## Forty-three products determine all positions

Place the first two vectors $x_i,x_j$ of the seed as $(1,0,0)$ and $(s,\sqrt{1-s^2},0)$, where $s=t_{ij}$. For the third vertex of the seed, then for every oriented addition $(i,j,k)$, put $u=t_{ik}, v=t_{jk}$ and
$$
 D=\sqrt{1-s^2-u^2-v^2+2suv},\qquad
 x_k=\frac{(u-sv)x_i+(v-su)x_j+D(x_i\times x_j)}{1-s^2}.
$$
The positive sign is forced by the prescribed orientation. Supporting plane distance above $.81$ gives $D^2>2(.81)^2(1-s)(1-u)(1-v)/(1-.81^2)>.026$, since each product is below $.808$. Every addition traverses a shared edge to a new vertex. The number of input products is $3+2\cdot20=43$. The chosen seed limits the maximum number of successive traversals to six.

There is one exact selector per quadrilateral. Let $(a,b,c,d)$ be its oriented rim, with zero-bit diagonal $ac$. Then
$$
 \Delta=\det(x_b-x_a, x_c-x_a, x_d-x_a).
$$
For diagonal $ac$, face $abc$ points outward and $d$ lies on or inside its supporting plane, giving $\Delta\le0$. For diagonal $bd$, use the outward triangle $bcd$ and reverse the sign by the cyclic change of base vertex, giving $\Delta\ge0$. This permits immediate rejection of incompatible masks. Keep both options at a tie. The selector is a necessary condition, and the full supporting inequalities still apply.

## Sufficient ordered tests

[tests.json](open/tests.json) gives the comparisons in common labels. `upper_e9` is an integer product bound divided by $10^9$. First test $t_{2,6}\le.580598595$ on **all** listed masks. This includes all alternatives and the corresponding candidate region. If that test closes, the relabelings of the candidate show that all its orbit-37 edge products exceed this threshold. For each later test, only mask 0 remains possible. Require the previous lower thresholds on every pair in the indicated orbits. Closed bounds are used for coverage. A violation somewhere in a candidate orbit can be moved to one representative by an adjacency automorphism. The preceding conditions are invariant under these relabelings.

There is an additional ordering restriction in each test. The representative may be chosen to **minimize** the product among its images listed in `representative_at_most` for the relevant mask. The checker verifies the graph permutations and their closure under composition. For the candidate there are six pairs in each of these two orbits. On the first test, a band $a\le t_{2,6}\le b$ therefore permits a lower bound $a$ on the other five products of orbit 37. The same applies to orbit 38 in the second test, independently of the six earlier floors. On a nonzero mask, the first pair and its images under the automorphisms of that graph are all nonedges. Ties are admitted.

Alternatively, on the candidate alone one may choose the largest nonnegative deficit $b_p-t_e$ across the remaining orbits, then move the maximizing edge to the representative of its orbit. Every other edge $f$ in the tested orbits obeys $t_f\ge t_e+b_{p(f)}-b_{p(e)}$. The ordered tests and the largest-deficit tests are two different covers. Do not intersect their extra assumptions without proving coverage. Neither rule imposes an equality between different edges of the same orbit.

## Using the files

The XZ-compressed JSON record in [common.json.xz](open/common.json.xz) contains the seed, inputs, additions, shared faces, quadrilaterals, and cases. Each case has a queue index, graph6 permutation, mask, oriented hinges and pair intervals. Pair bounds are in billionths, in lexicographic order over the 253 pairs. For an alternative, the two integers of `minimum_cap` are the numerator and denominator of the strict upper bound on the smallest hull-edge product. The common pair intervals can be used until graph selection permits stronger ones. [The additional labeling](NEAR.md) permits a direct comparison with 60 edges shared simultaneously.

[Subregions](open/subregions.json.xz) retain partial proofs for the graphs with incomplete trees. Every listed record has its own edge ordering, already translated to common labels. Each pair of hexadecimal strings in `open` is a conjunction. Bit $j$ in the first string requires $t_{e_j}\le9/16$. Bit $j$ in the second requires $t_{e_j}\ge9/16$. Other edges are free. Use the union of these conjunctions. To justify the intersection under graph automorphisms, assign equality consistently to the low class, so relabeling preserves the binary assignment. The signed proof excludes the covered closed boxes on either side of every cut. It follows that the assignment must avoid the proved boxes in *every* labeling. [unfinished.py](../rapid/unfinished.py) computes the intersection of the remaining disjunctions and [strata.py](strata.py) checks the translation. Inclusion of ties on both sides can only weaken the resulting restrictions. The fractions in [the log](logs/strata) count binary assignments. They are not geometric volumes or energy probabilities.

Run `python3 -B families/filter.py` for the regression tests. To test a single input box use `python3 -B families/filter.py box.json 37`. Supply 43 pairs of integer endpoints in billionths in the order of `inputs`. Omit the orbit argument to apply only the common and mask-specific tests. Use `38` for the conditional second test, `near` for the alternative graphs in the second labeling, or `near37` and `near38` for its two grouped comparisons. The filter uses Arb arithmetic, constructs the positions once, and applies product, height, hinge, angle, force, energy and recorded subregion conditions. In the main labeling it also tests the oriented determinants of the five patches. An empty output list excludes the specified domain in that box. Survival is inconclusive. The filter has not been run as an exhaustive 43-dimensional subdivision.

## Choosing a representative of a whole product region

[quotient.json](open/quotient.json) gives an additional option for splitting each alternative graph. It uses zero-based indices into the `open` list of the corresponding record in [subregions.json.xz](open/subregions.json.xz). The [checker](quotient.py) reconstructs the edge permutations and checks the group law. It then verifies that the surviving conjunctions are stable as a set, and that precisely one representative is retained per orbit. The field `minimum_strong` is a lower bound on the number of hull edges above $9/16$. Assign equalities to the low class consistently and count the required high bits in each conjunction.

If all the original conditions except representative order are invariant under these permutations, testing the indicated conjunctions suffices. For each possible configuration the image of its categorical assignment is another possible assignment. The appropriate relabeling puts that assignment at its representative. This remains true at equality because of the consistent assignment convention. Cover the representative by the relaxed closed intervals.

An ordering of continuous products such as $t_{0,2}\le t_{5,7}$ on 486 may be lost by this last relabeling. Use the full conjunction list with the continuous ordering, **or** the shorter list without that ordering. The option `python3 -B families/filter.py box.json quotient` implements the second rule for alternatives in the three-patch labeling. Its output uses the graph identifiers from the main labeling, as with `near`. The two candidate rows are unchanged.
