# Compact replay of the graph-dependent comparisons

The [replay list](replay.log) attaches 5,214 direct comparisons and 374 complete trees to exact graph keys. In total **24,539 leaves** passed, with over twenty billion one- and three-variable boxes examined. The separate [partial list](partial.log) excludes 2,867 subdomains of graphs that are still open. These two lists play different roles in the proof.

## The inequality being verified

The arithmetic uses the [joint comparison](../link/README.md) with its [degree-ten transfers](../charges/extended/README.md), [opposite pair bound](../regular/README.md) and [geometric and arithmetic inputs](../stage3/README.md). In brief, for each harmonic $l=1,\ldots,6$ use any matrix $Z_l=F_l^TF_l$. Set
$$
 g_{ij}(t)=\tfrac12(2-2t)^{-1/2}-\sum_l(Z_l)_{ij}P_l(t).
$$
Start with the negative trace sum. The addition formula permits replacing each unordered energy term by $2g_{ij}$. For a hull edge use $g_{ij}$ on each incident face. Its two signed transfers cancel. The incident hinge contributions have nonpositive sum, including at a flat hinge. The linear angle correction is offset by the exact $2\pi$ angle sum at a vertex. The two midpoint and normal projections onto a hinge, combined with one univariate correction on its opposite pair, add at most zero. At most one hinge uses any given opposite pair for this correction. The degree-three exclusion justifies identifying faces by graph triangles.

[The scalar code](../link/verify.cpp) constructs all data for a graph, checks factors, recomputes univariate minima, tracks signed terms, and compares an outward lower energy bound to an upper enclosure of the exact rational $U=203930190663/10^9$. Numerical target values affect work allocation only. If a target is missed, the lower bound actually established is charged. The final strict comparison must still pass.

## Byte format and coverage

[check.py](check.py) reads all records as little-endian arrays of 4,952 signed 32-bit integers. Each $24\times23$ factor has scale $2^{-25}$. Scaled by $2^{-28}$ are 23 angle coefficients, 63 rows of 12 hinge coefficients, 63 rows of 10 Chebyshev coefficients, 63 opposite triples and 42 numerical target values. Rows use lexicographic vertex, edge and face order. Unused coefficients are zero.

* [simple.g6](simple.g6) gives the graph for each consecutive record of [simple.xz](simple.xz). The decompressed stream consists of four byte planes, least significant first. Within each plane record index varies slowest and coefficient index fastest.
* A file in [trees](trees/) decompresses to one JSON line followed by the same four-plane array. The first line is a two-element list consisting of the original queue index and the tree. Each node $[e,m,L,R]$ takes edge $e$ and restricts its product to $t_e\le m/1024$ in $L$, and $t_e\ge m/1024$ in $R$. Roots use $[319/1024,828/1024]$ for every edge. The checker only accepts interior splits and traverses **both** closed children. Each JSON null corresponds to one proof leaf, in left-to-right order.
* [partial](partial/) uses the same format, with an additional marker false denoting an unproved region. Such a region has no certificate. [unfinished.py](unfinished.py) retains it in the output, checks all closed regions, and intersects necessary conditions under exact graph permutations. The [chart guide](../families/README.md) describes the resulting disjunctions. The script [strata.py](../families/strata.py) translates their labels.

To reduce the archive, [merge.py](merge.py) and [condense.py](condense.py) try a singular-value decomposition on each factor, discard small modes and round the rest to coarser dyadic grids. The angle and transfer coefficients are rounded separately. This procedure can weaken or invalidate the bound. **All compact witnesses were rechecked after rounding.** The proof only needs the final integers. Neither singular-value calculations nor floating-point solver decisions are repeated by the checker.

## Eight simultaneous face boxes

[build.sh](build.sh) compiles the original scalar verifier and a version with the face traversal replaced by [octets.hpp](octets.hpp). AVX-512 lanes are independent closed domains of the same face. A partial batch fills unused lanes by copying one actual lane, then ignores those results. Every inconclusive box is split into both halves. Sibling inclusion at the shared boundary is exact by the dyadic depth guards. No interval is dropped by a time limit.

Let $D^2=1-\sum_i t_i^2+2t_0t_1t_2$, $c$ the box center and $r$ its radii. The enclosure at the center is enlarged on both sides by
$$
 R=\sum_i r_i\big(2|c_jc_k-c_i|+r_i\big)
   +2\sum_i c_i r_jr_k+2r_0r_1r_2,
$$
where $i,j,k$ vary cyclically. This follows by exact expansion. All centers are positive. The determinant of the Gram matrix after subtracting $.81^2\mathbf1\mathbf1^T$ is bounded with the mean-value theorem. A negative upper endpoint proves infeasibility. Only a strictly positive lower endpoint above $.001$ for $D^2$ allows an energy decision. Other lanes use harmless dummy denominators and are subdivided unless already infeasible.

All interval endpoints for these tests use [outward-directed operations](interval8.hpp) including divisions and square roots. The product routine with a positive left factor uses the lower or upper endpoint of that factor according to the sign of the other endpoint. Clipping uses monotonicity. Arctangent takes three half-angle reductions and verifies the reduced argument has absolute value below $.2$. Horner evaluation uses the signed coefficients of the polynomial through degree 23 with outward padding and an added error of $2\cdot10^{-19}$ before rescaling. This exceeds $.2^{25}/25$. Thresholds, splitting priorities and the proposed nonnegative multiplier of the altitude determinant may use ordinary floating point. Their eventual lower bounds and total use enclosures.

The [independent long-double check](audit.cpp) covered 255,112 direct face values and 80,000 arithmetic and arctangent samples. [A scalar cross-check](logs/sample) also rechecked 49 compressed records. Neither sample is used to infer a proof on an untested region. All complete and partial records are checked by the full traversal. The vectorized replay can fall back to the original scalar verifier on an unresolved record. The original, pre-compression certificates for the first 111 of the new graph exclusions were also run through the separate scalar implementation on Worldstream before release.

## Replay

From the full extraction, run `JOBS=8 bash rapid/replay.sh`. This stage does not generate graphs. The entry point [reduction.sh](../reduction.sh) ties the key list to graph generation and all other stages. Discovery scripts are optional, and some expect scratch files from earlier searches.

## Candidate cross-checks

The compact tree stream and the separate terminal candidate certificate have different inputs. The official terminal replay uses the scalar checker. A second [direct scalar pass](../terminal/direct.log) read all 1,400 candidate leaves from the finished archive and reproduced the two remaining comparisons. The additional [vectorized experiment](logs/comparison) needed scalar fallback on one record, zero-based leaf 284. Its default box traversal gave a lower-bound excess of about $-1.51\cdot10^{-7}$, which gives no exclusion. The scalar calculation on the same input gave $+5.47\cdot10^{-8}$. Asking the vector checker for tighter local bounds on the same leaf gave [$+7.25\cdot10^{-6}$](logs/tight). The adaptive target controls the work and the strength of the lower bound. It never replaces the final energy comparison.

For the optional diagnostic, run `python3 -B compare.py` and `bash tight.sh 284` from this folder after building both libraries, with N23_BASE set to the absolute package root. The compact replay of 24,539 records used no scalar fallback.

## Small positive margins

The refined scalar check examined every complete graph tree with minimum certified excess below $10^{-6}$. The [first run](logs/close) found (queue 692, leaf 60), (700, 94), and (3824, 121). The [second run](logs/close5) found (2493, 696) and (3821, 246). Numbering starts at zero.

The default scalar pass missed (692, 60), giving an inconclusive excess of about $-1.21\cdot10^{-6}$. An initial experiment with a tenfold tolerance reduction also hit the subdivision guards. [close.sh](close.sh) keeps the same coefficients, splits and formulas, uses a smaller local slack and permits a deeper traversal. The exact dyadic index guard still applies independently to each axis. All five leaves then gave positive scalar excesses above $9.10\cdot10^{-5}$. For this supplementary check run `JOBS=8 bash rapid/close.sh` after the normal compact build. This diagnostic is additional to the full vector replay.

A [further diagnostic](logs/closepart) on partial records identified one excess below $10^{-6}$, queue 2458, leaf 711. The tighter scalar excess was above $9.06\cdot10^{-5}$. Run `JOBS=8 bash rapid/close.sh --partial` for that check. Thus all six graph leaves with the smallest positive bounds in the complete and partial archives also passed a separate scalar subdivision.
