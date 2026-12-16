# The 23-point Thomson problem reduced to four triangulations

> Historical checkpoint. See the [final proof](PROOF.md) and [current verification instructions](VERIFICATION.md) for the complete argument.

[Graph keys](families/open/graphs.csv) · [Three quadrilaterals](families/NEAR.md) · [Compact tests](families/open/three.json) · [Second cover](families/open/tests.json) · [Coverage audit](families/logs/coverage) · [Replay](reduction.sh)

**Status.** The computer-assisted reduction excludes **125 of the previous 129 triangulations**. All four remaining graphs have twelve vertices of degree five and eleven of degree six. Each of the three alternatives differs from the proposed minimizer by just one or two diagonal exchanges after a suitable relabeling. The complete proof still requires two continuous exclusions. The first includes all three alternative graphs. Neither exclusion is established here. Global minimality and uniqueness remain open.

## Statement

Let $U=203930190663/10^9$ and $t_{ij}=x_i\cdot x_j$ for 23 distinct unit vectors. Consider $E=\sum_{i<j}(2-2t_{ij})^{-1/2}$. The [reference solution](candidate/README.md) is stationary, locally isolated up to congruence, and has energy beginning $203.93019066287853616<U$. A global minimizer exists by compactness, is collision-free, and satisfies the tangential stationarity equations. We therefore work in the stationary sublevel $E\le U$.

Subject to the verified inequalities, the plantri 5.8 enumeration and the arithmetic replay described below, **in every triangulation of a minimizing hull**
$$
\boxed{d_i\in\{5,6\},\qquad (n_5,n_6)=(12,11).}
$$
In fact the graph restrictions apply to the entire stationary sublevel. Euler's count gives 63 edges and hence the degree counts. In the zero-based [minimum-degree-five list](maps/min5.g6) the only remaining graph numbers are $130,486,600,800$. Number 600, queue 1755, is the candidate.

The last degree-seven cases were queues 3997, 692 and 2170. The final degree-four case was queue 516. Its [complete interval replay](rapid/logs/finish516) used 3,007 leaves with certified excess over $U$ greater than $1.72\cdot10^{-6}$ on every leaf. The argument allows arbitrary diagonal choices in a flat facet throughout.

### The geometric hull before triangulation

Every vertex of the actual polyhedron has degree five or six. Every facet is a triangle or a quadrilateral, and **the quadrilateral facets are vertex-disjoint**. Indeed, at a vertex $v$ triangulate all incident polygons first with no added diagonals at $v$ and then with a fan at $v$. The difference of the two degrees equals $\sum_{F\ni v}(|F|-3)$, which is at most one. There can be at most three quadrilateral facets. The last bound follows by [checking all simultaneous changes of diagonal](families/TIES.md) against the remaining keys. Thus the original hull has between 60 and 63 edges.

Write $s_1\le s_2\le\cdots\le s_{63}$ for the sorted edge products of a triangulation. **$s_1\ge542/1024=.529296875$ forces the candidate graph.** This follows by adding [42 verified leaves](terminal/README.md) to the earlier bounds. Only the candidate graph can have 63 contacts at threshold $.53$. Even on this graph the positions require proof.

An additional [323-leaf comparison](families/SECOND.md) shows that each of the three alternatives must satisfy
$$s_1<542/1024, \qquad s_2<566/1024=.552734375.$$
The bound on $s_2$ depends more precisely on the location of the weakest edge. At threshold $.53$, a putative alternative with exactly 62 contacts has only **13 possible representatives for the exceptional edge** across the three graphs. The calculation does not assume the exceptional edge is a changed diagonal.

## A shared disk and two labelings

There is a triangulated disk passing through all 23 vertices. Its 43 products determine the positions up to a common orthogonal transformation. A single formula adds each new vertex in the positive orientation of a shared face. The [disk proof](families/README.md) checks the permutations and face orientations. It uses no symmetry assumption on a competing configuration.

In the main labeling all remaining cases have **58 fixed edges and 32 triangular faces in common**. The remaining faces triangulate five quadrilateral patches. The only possible binary patterns in the specified labeling are $0,15,19,27$. Mask zero is the candidate. A determinant selects the diagonal of each patch with ties allowed. The candidate uses the diagonal $(2,6)$ of the quadrilateral with vertices $2,13,6,17$. Every alternative uses $(13,17)$ instead. It also omits $(0,17)$ and at least one of $(5,7)$ and $(14,21)$. Applying the [nonedge bound](distances/OPPOSITE.md) gives
$$
 T\ne T_{600}\quad\Longrightarrow\quad
 t_{2,6}<.5264,\qquad t_{0,17}<.5264,\qquad \min(t_{5,7},t_{14,21})<.5264.
$$
This is a statement in the assigned labels.

The [second labeling](families/NEAR.md) gives the smallest common description found. **60 edges and 36 oriented triangles are shared simultaneously.** Each alternative retains at least 61 candidate edges and 38 candidate faces. Only three quadrilateral patches vary, all on the two open candidate orbits. Write $A$ for replacing $2$–$6$ by $13$–$17$, $B$ for replacing $0$–$2$ by $17$–$22$, and $C$ for replacing $5$–$7$ by $15$–$18$. The [exact verification](families/logs/hinges) gives the following representatives.

| Graph | Queue | Changes | Three-patch code |
|---:|---:|---|---:|
| 600 | 1755 | None | 0 |
| 800 | 2458 | $A$ | 1 |
| 130 | 3822 | $B$ | 2 |
| 486 | 530 | $B,C$ | 6 |

These are combinatorial exchanges. No geometric flippability of a bent patch is assumed. The checker verifies each adjacency bijection and all 42 oriented faces. Both labelings use the same seed and 43 input pairs. They need not assign the same physical pair to an input coordinate.

## The remaining proof

For a putative global minimizer not congruent to the reference, the following ordered tests suffice **in the main labeling**. In each, proving $E>U$ on the stated region is sufficient. One could also prove $E>E(P)$ directly or rule out global minimality by another rigorous argument.

1. **Exclude $t_{2,6}\le0.580598595$ on all four masks.** This includes every alternative by the preceding implication. It also covers the first lower deviation on the candidate up to candidate automorphisms.
2. **Exclude $t_{0,2}\le0.591942365$ on mask 0 only.** After closing the first region, every candidate edge in the orbit of $(2,6)$ has product greater than $0.580598595$. It is safe to use the closed lower bound on $(2,6),(3,6),(5,21),(6,9),(11,21),(14,21)$ throughout the second test. These six restrictions are invariant under the group that moves the second violating edge to its representative.

In each test choose the representative to minimize the product over its images under the verified automorphisms of its own graph. The [test file](families/open/tests.json) lists these inequalities. In particular, in a band $a\le t_{2,6}\le b$ on the candidate, impose $t_e\ge a$ on all five other images as well.

An equivalent route uses [three quadrilaterals](families/open/three.json). Apply the same two ordered comparisons to the candidate. Group graph 800 with test 1 using $t_{2,6}<.5264$. Group graphs 130 and 486 with test 2 using $t_{0,2}<.5264$. On 486 we can additionally impose $t_{0,2}\le t_{5,7}<.5264$ by a verified automorphism of that graph. **The six earlier floors apply only to the candidate.** In either route the alternatives all require a weak triangulation edge. Its location remains free.

If neither candidate test occurs on any image, the [new chamber argument](terminal/CANDIDATE.md) forces congruence. It uses a largest-deficit ordering on the other nine edge orbits, with dyadic priorities only for eligible edges. It then verifies six upper bounds. The [recorded verification](terminal/proof.log) includes **1,400 signed leaves**, with minimum excess over $U$ greater than $5.47\cdot10^{-8}$, and 341 local Taylor and sums-of-squares cases. The resulting estimate
$$
 E(Y)-0.0053\sum_{i<j}(t_{ij}(Y)-\tau_{ij})^2>203.92985167234725
$$
puts a possible minimizer within unordered Gram distance $.253$ of the rounded center, safely inside the [local uniqueness radius](candidate/README.md) of $.37$ after center error. These strengthened chamber bounds apply on the complement of the two lower tests. They cannot be assumed while trying to exclude either test.

The two tests compress the description of the remaining domain. Each region is a continuous problem with all the position, orientation, support and stationarity conditions. Their cost is unknown. A single evaluation at each endpoint would be insufficient.

## Case accounting

The [earlier global argument](GLOBAL.md) supplies the initial separation, covering, angular and graph-distance estimates. A [539-byte certificate](poles/README.md) excludes degree three and therefore all insertion cases. [Three affine degree bounds](universal/README.md) remove 576,468,935 of 748,415,022 order-23 graphs. The 400 residue runs include 172,608,360 distinct keys, with an overlap of 662,273 already excluded by the affine bounds. The arithmetic $576468935+172608360-662273=748415022$ accounts for the complete census under the generator assumption. Plantri is a dependency and the comparison with its earlier census is not an independent certification of its source code.

The [bulk ledger](stage3/logs/ledger) leaves 5,603 keys. [Full adjacency permutations](stage3/proofs/relabel.json) identify 21 label changes. The compact record layout gives the following disjoint count after deduplication.

| Stage | Additional exclusions | Remaining |
|---|---:|---:|
| Direct signed witnesses | 5,214 | 389 |
| 20 fullerene records, nine overlapping | 11 | 378 |
| Earlier joint comparisons | 249 | 129 |
| First new complete trees | 111 | 18 |
| Final degree-seven, degree-four and regular trees | 14 | **4** |

The first 111 new trees were checked in their original integer form by the scalar verifier and again, after rounding and refactorization, by the [compact implementation](rapid/README.md). The last fourteen trees use the compact checker. All 24,539 records in the complete stream passed without fallback. The five smallest graph-proof margins were rechecked with finer scalar subdivision in [two](rapid/logs/close) [batches](rapid/logs/close5). All gave excesses greater than $.000091$ with that refinement. A separate [direct scalar replay](terminal/direct.log) checked all 1,400 candidate leaves. An optional vectorized run needed scalar fallback at one tight candidate leaf, which also [passed with finer vector refinement](rapid/logs/tight).

## Exact restrictions on the three alternatives

The [partial arithmetic replay](rapid/partial.log) proves another **2,867 exclusions**. Use one bit per edge for the classification $t_e\le9/16$ or $t_e>9/16$, putting ties in the first class. Each unfinished tree partitions the $2^{63}$ assignments. A possible minimizer must avoid all excluded parts in every labeling of its graph. Intersect the remaining disjunctions over the automorphisms, as verified in [strata.py](families/strata.py). The resulting [exact lists](families/open/subregions.json.xz) give the following bounds.

| Graph | Proved leaves | Fraction of binary assignments left | Remaining conjunctions | Up to relabeling |
|---:|---:|---:|---:|---:|
| 800 | 907 | $49/16384$ | 156 | 156 |
| 130 | 956 | $157/65536$ | 132 | 132 |
| 486 | 1,004 | $49869/33554432$ | 1,219 | 628 |

Thus each alternative retains less than **0.3%** of its binary assignments. These fractions do not measure geometric volume, probability, or the share of computing time remaining. Every unfinished case still has a nonempty disjunction. The one partial proof leaf with excess below $10^{-6}$ also passed [finer scalar subdivision](rapid/logs/closepart).

The last column uses [one conjunction per orbit](families/open/quotient.json), for a total of 916. Each conjunction specifies a region of edge products, generally with many unrestricted products. For graph 486 this last relabeling can reverse the order of $t_{0,2}$ and $t_{5,7}$. Use **either** the 628 representatives without that ordering **or** all 1,219 conjunctions with it. [The interval filter](families/filter.py) distinguishes these options. There is no analogous binary restriction here on the two open parts of graph 600.

## Runtime and the one-day goal

The [timed parallel replay](disk-audit/timed/progress) on Worldstream completed in **10 minutes 30.577 seconds** from an extracted package. The [process times](disk-audit/timed/full.time) sum to 24,837.046 CPU seconds, about 6.90 CPU-hours. This includes compilation, regeneration of all 400 census shards, verification of all 24,539 complete records and 2,867 partial leaves, the candidate comparisons, and the final combinatorial audit. The complete compact graph stream traversed 20,015,055,591 face and univariate boxes.

| Concurrent stage | Wall seconds | User CPU seconds |
|---|---:|---:|
| [Enumeration and integer filtering](disk-audit/timed/bulk.log) | 621.355 | 15,627.405 |
| [Compact complete and partial streams](disk-audit/timed/compact.log) | 542.637 | 6,197.891 |
| [First-edge caps and candidate](disk-audit/timed/endpoint.log) | 449.109 | 2,037.664 |
| [Earlier structural and local inputs](disk-audit/timed/inputs.log) | 371.068 | 709.632 |
| [Shared face inequalities](disk-audit/timed/shared.log) | 63.480 | 191.800 |
| [Specialized fullerene comparisons](disk-audit/timed/regular.log) | 36.051 | 35.958 |
| [Final audit after all six stages](disk-audit/timed/audit.log) | 8.769 | 8.490 |

The [supplementary second-edge comparison](rapid/logs/second) was added after the timed run and measured separately at 30.73 CPU seconds. The current replay driver includes it. The checksum file inside the timing directory identifies the earlier timed archive. The current archives have their own external checksums. Numerical discovery, optional cross-checks, and exclusion of the two remaining regions are outside these measurements. The [regression test](rapid/logs/audit) and [scalar sample](rapid/logs/sample) are additional diagnostics. Numerical search has no authority to exclude a box.

A planning allowance of 30,000 CPU seconds for completed work leaves 1,352,400 CPU seconds in a day with 16 effective cores. An equal split across four first-test masks and one second-test mask would be about 270,480 CPU seconds per region. This is only an allocation. The time needed for the hardest mask can dominate, and the shared machine was heavily loaded. A full proof in under a day has **not** been demonstrated.

## Reproduction on Worldstream

Use a fresh extraction of the new package. The recorded environment has GCC 15.3, binary64 IEEE arithmetic, AVX-512, Python with assertions, NumPy and python-flint. No solver is required to validate the supplied certificates.

~~~bash
export PATH="$HOME/N16/env/py/bin:$PATH"
bash reduction.sh audit
nice -n 12 bash parallel.sh
~~~

The audit checks the pole and affine results, the recorded key ledger, exact label matches, common geometry and final files. It relies on earlier input lemmas and recorded individual arithmetic checks. [parallel.sh](parallel.sh) reconstructs those inputs, regenerates the graphs and checks the packed witnesses in isolated directories. The timed run used its defaults, with 30 census workers, 12 compact workers, six for the final comparisons, four for the shared faces and three for the earlier inputs. Extra graph keys from a new pass cannot be silently discarded.

For a lower-concurrency replay use `CORES=12 JOBS=8 bash reduction.sh full`. Other modes are `records` to skip graph generation, `enumerate` to repeat the bulk pass, `endpoint` for the first minimum-product and candidate tests, or `lists` for the final bookkeeping. The second-edge supplement is run with the compact records.

[The remaining-domain files](families/README.md) include a [working interval filter](families/filter.py), which can reject a 43-product box simultaneously across masks. The filter has been tested on the full starting box and at the reference in both labelings. Exhaustive subdivision of those domains is open. The next comparison can use the exact signed opposite product on the distinguished quadrilateral in both orientations. For the alternatives in the main labeling the known diagonal is $(13,17)$, while for mask 0 the known diagonal is $(2,6)$. This allows a single joint local bound before splitting other diagonals.

## Relationship to the earlier files

The 129-key list in stage3 remains a frozen input for the old threshold checks. The current operative files are in [families/open](families/open/). The original queue, names and maps are retained for reproducibility. The new package uses [reduction.sh](reduction.sh) and the compact numerical archive. It omits superseded large streams from the earlier GLOBAL and DAY notes. Their old reproduction commands apply to their original packages. The [terminal comparison](terminal/CANDIDATE.md) supersedes the earlier candidate cut lists.
