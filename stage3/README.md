# The complete graph pass and continuous checks

[Case flow](logs/ledger) · [Continuous replay I](logs/repeat) · [Continuous replay II](logs/repeat-broad) · [Remaining graphs](remaining/open.csv)

## Scope and coverage

The stationary sublevel is $E\le U=203.930190663$ on 23 unit points. Use [the hull proof](../HULL.md), [degree three](../poles/README.md) and [the affine bounds](../universal/README.md). Every triangulated hull is simple, 4-connected, has degrees 4 through 8, and each edge has exactly two common neighbors. All graph triangles are faces. Set $b=n_4+n_7+2n_8$. This run has no order-22 search and no assumed set of weak edges.

The full order-23 count before the affine restriction is 748,415,022. The plantri 5.8 option is `-m4c4g`. The two lower bands use [the existing plugin](../next/bands.c). For completeness, with $r$ vertices left to add, a degree $>8+r$ cannot come down to eight. A four-extension removes at most one degree-four label, a five-extension at most two, and the triangular patch removes none. A positive excess above six decreases by at most one per added vertex in total. Thus $b_{\rm current}>b_{\max}+3r$ can be pruned. The highest band uses [capped.c](capped.c), with the affine restrictions on completed graphs only. The 64, 144 and 192 parts run all residue classes for their respective filters. No sampling enters this calculation. Completeness depends on plantri and the specified filters. Checking against the separate [degree census](../census/degrees.csv) is a test of filters and coverage bookkeeping using the same generator.

| $b$ | Generated | After template | After fitting | Peak | Low | High | Degree ten | Short trees |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0–6 | 1,697,374 | 563,308 | 53,193 | 21,897 | 14,962 | 14,187 | 5,396 | 5,391 |
| 7–10 | 57,753,808 | 2,546,235 | 17,304 | 2,643 | 1,881 | 1,711 | 212 | 212 |
| 11–14 with the degree caps | 113,157,178 | 725,457 | 123 | 2 | 2 | 2 | 0 | 0 |

The degree cuts leave 171,946,087 maps. The computation scanned 172,608,360 distinct maps because the lower bands include 662,273 that already violate the cuts. Those maps are counted once in coverage. The exact count is $172608360+576468935-662273=748415022$. These three runs took about 16,691 CPU seconds including graph generation. [The ledger](ledger/) stores the case counts, hashes, per-stage logs and output graph keys of each residue. [census.py](census.py) also checks that each successive output is an ordered subsequence when constructing the ledger. Arithmetic replay requires regenerating the streams. An empty input to a late numerical stage can print a nonfinite mean number of calls. Its checked input and output counts must both be zero.

For the bulk inequalities use the [integer acceptance argument](../next/PROOF.md), restricted to the full 23-vertex case. The first two filters use the anonymous area rule and the peak pass uses sharp.gt. The last three palettes use the [path labels](../next/pathlabels.h), [low and high angular bounds](../angles/README.md) and the [degree-ten bound](../charges/README.md). All successful decisions use integer lower support tables with rational or directed generation. The numerical fit does not need to converge. At a tree cut the two closed intervals must cover the old one and both subtrees must pass. An unfinished tree returns the original graph. [bands.sh](bands.sh) gives the exact schedule. On rebuilding in a clean directory, the tables and four of the five numerical programs were byte-identical. The group executable differed. Repeating that stage with the rebuilt executable on every shard gave [400 identical output streams](logs/group-repeat.log).

## Matching the queue

The 5,391 low-band keys consist of 5,363 byte matches to [the earlier 5,384 keys](../charges/open-first.g6), 21 relabelings of the other keys, and seven additional graphs. [match.py](match.py) verifies the [bijections](proofs/relabel.json) by equality of the entire adjacency matrix. All 5,384 earlier keys are thus used exactly once. The seven additions and all 212 keys in bands 7–10 are checked directly in [the 219-record stream](proofs/broad.xz). The older four high-band sample witnesses are redundant and are never added to coverage.

| Check on the 5,384 mapped keys | New graph exclusions | Remaining |
|---|---:|---:|
| Graph-specific factors and signed transfers | 4,720 | 664 |
| Added opposite-pair terms | 21 | 643 |
| [Bounded hinge and degree-ten transfer](../charges/extended/README.md) | 254 | 389 |
| [Fullerene checks including trees](../regular/README.md) | 11 | 378 |

The third and fourth rows contain 332 and 20 certificates respectively before removing overlaps. The remaining [378](proofs/open-base.g6) are the inputs to [the joint comparison and deeper trees](../link/README.md). [combine.py](combine.py) constructs the final list by exact keys. A numerical deficit is never a certificate of a possible minimizer.

## A graph-specific face inequality

Let $F_l$ be a $24\times23$ real matrix and $Z_l=F_l^T F_l$ for $l=1,\ldots,6$. Put
$$
 g_{ij}(t)=\tfrac12(2-2t)^{-1/2}-\sum_l (Z_l)_{ij}P_l(t).
$$
The addition formula gives $E\ge-\sum_l\operatorname{tr}Z_l+2\sum_{i<j}g_{ij}(t_{ij})$. Bound the nonedge terms $2g_{ij}$ on the entire necessary intervals from [the cycle proof](../distances/STRONG.md), [graph distances](../distances/PATHS.md), and [the mixed crossing proof](../distances/OPPOSITE.md). With $m$ common neighbors the lower endpoint is $2m(.3122)^2/(1+(m-1).808)-1$. Indeed the sum of those neighbors has squared norm at most $m(1+(m-1).808)$, and its product with $x_i+x_j$ is at least $2m(.3122)$. When $m=0$ the lower endpoint is $-1$. The upper endpoint for a pair opposite an edge is $.5264$. Other distance-two pairs use $.460$. At distance three use $.105$, or zero with a unique three-step path. At distances four, five and six use $-.259,-.690,-.950$.

Split the edge contribution equally between the two incident faces. On each face, let $t_i$ be the product at the edge $e=jk$ opposite vertex $i$. Set $D^2=1-\sum_i t_i^2+2t_0t_1t_2$, $A_i=1+t_i-t_j-t_k$, $J_i=A_i/D$. Bound from below the sum over its three corners
$$
 g_e(t_i)+\lambda_i(\alpha_i-23\pi/63)
 +\sigma_{fe}B_e(t_i)-H_e(t_i)J_i .
$$
Here $\alpha_i$ is the spherical angle, $\sigma_{fe}$ is positive on the first incident face in lexicographic order and negative on the second, and $B_e$ is a linear combination of $T_1,\ldots,T_6$ in $(t-.56)/.26$. The two transfers cancel. $H_e$ is a nonnegative combination of the [six angular basis functions](../angles/README.md). Its contribution is nonpositive when summed at a hinge, even with a flat facet. The angle sum is corrected once by adding $\sum_i\lambda_i\pi(23d_i/63-2)$. This calculation preserves the dependence of the three edge costs within a face. It uses no symmetry of the competitors.

The optional opposite transfer uses [the midpoint and normal inequalities](../regular/README.md). It is permitted at most once per unordered opposite pair, enforced when reading the six Gram matrices. A correction at an unselected edge has all three coefficients zero. If several edges have the same opposite pair the choice of which one to use is immaterial.

## Continuous arithmetic and validation

[verify.cpp](verify.cpp) and [box.hpp](box.hpp) need no optimizer. Each plain record has 4,133 signed little-endian 32-bit entries. The six factors use scale $2^{-25}$, then the 23 angle coefficients, 63 rows of six hinge weights, 63 rows of six transfer coefficients and 42 trial floors use scale $2^{-28}$. Opposite records insert $63\times3$ additional coefficients before the trial floors. The magnitude guard on factors makes all partial 24-term integer scalar products smaller than $2^{57}$. The archives separate the four byte planes before XZ compression. [unpack.py](unpack.py) restores exact graph-key and witness order.

All proof arithmetic is binary64 round-to-nearest with contraction disabled. Basic operations and square roots are enclosed by padding each computed endpoint $x$ by $(1+|x|)2^{-50}$ outward, which covers both roundings even near zero. The arctangent uses reciprocal reduction, halving twice or three times and a checked $|z|<.2$. The alternating series through degree 23 has error at most $.2^{25}/25<2\cdot10^{-19}$. The original exploratory checker had an incorrect double alternation in this series. It was corrected before the 5,388 proposals were rechecked, including the failures. The stored decisions all come from the corrected version. The current [test](test.cpp) and [long-double cross-check](../chamber/audit/README.md) are regression tests. The proof uses the enclosures.

Edge-product boxes start at $[319/1024,828/1024]^3$. Dyadic centers, radii and endpoints stay exact under the index limit. Let $G=\det(\operatorname{Gram}-.81^2\mathbf1\mathbf1^T)$. The supporting plane implies $G\ge0$. A negative upper bound rejects a box. Otherwise, when $D^2$ is proved above $.001$, the verifier encloses the face value at the midpoint and its derivatives over the box. It may subtract $\mu G$ for any $\mu\ge0$. The midpoint lower bound minus each coordinate radius times the maximum absolute derivative is valid throughout the box. The two children are necessary whenever this bound fails. The centered angular derivative (times $D$) is
$$
 -\lambda_i A_i/(1+t_i)
 +[(\lambda_j-\lambda_i)(t_k-t_it_j)+(\lambda_k-\lambda_i)(t_j-t_it_k)]/(1-t_i^2).
$$
The derivative of the negative hinge sum times $D$ is
$$
 \sum_l H_l-2H_i-H_i'A_i+(\sum_l H_l A_l)(t_jt_k-t_i)/D^2 .
$$
The univariate verifier uses derivative signs and a centered Taylor bound, with exact closed coverage at splits. A trial floor controls refinement only. Every actual shortfall is charged and each final total uses the lower endpoint against an upward enclosure of the rational ceiling. An exhausted node budget cannot pass.

## Replay

Run the commands in [the global guide](../GLOBAL.md) in a fresh extraction. The full generation driver is [bulk-replay.sh](bulk-replay.sh). For the two continuous checks alone use `JOBS=8 bash stage3/replay.sh base broad`. These checks process 4,745 and 219 signed records, including the four redundant sample records. The helper for examining the final keys is `(cd stage3 && python3 -B combine.py)`. The comparison script checks aggregate coverage and assumes all individual programs have been verified separately.
