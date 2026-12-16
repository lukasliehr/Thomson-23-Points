# Can a complete 23-point proof fit in one day on Worldstream?

> Historical checkpoint. See the [final proof](PROOF.md) and [current verification instructions](VERIFICATION.md) for the complete argument.

**The bulk computation looks affordable. The final exclusions remain the obstacle.** I estimate about **15.6 CPU-hours** to reach the difficult cases, before accounting for the unresolved part of the proof. I cannot yet support a 24-hour claim for the complete CAP. The largest advance since the first study is a global restriction proved by exhausting 46,196,160 cores. A triangulation of a minimizing hull has **at most one degree-three vertex**.

[Proof of that restriction](next/PROOF.md) · [Verification guide](next/README.md) · [Measured counts](next/summary.log) · [Candidate endgame](endgame/README.md)

## 1. What changed

The earlier [hull proof](HULL.md) reduced the problem to 4-connected sphere triangulations with 19 through 23 vertices and maximum degree eight. Each deleted degree-three vertex had to be restored in a triangular face, and the selected faces had to be edge-disjoint. The refined calculation eliminates all cores of orders 19 through 21, including every compatible insertion and every designation of the weak edges.

| Core vertices | Degree-three insertions | Complete list | After the first test | After fitting | Still open after all site tests |
|---:|---:|---:|---:|---:|---:|
| 19 | 4 | 1,788,526 | 8,745 | 35 | 0 |
| 20 | 3 | 8,051,023 | 26,063 | 224 | 0 |
| 21 | 2 | 36,356,611 | 249,840 | 1,579 | 0 |

The proof relies on plantri 5.8 for exhaustive map generation. All 42 residue runs were checked against their generated counts and the existing degree census. The filters for these 46 million records took a total of 2,603 CPU seconds, about **56 microseconds per input**, excluding generation. I repeated the order-19 calculation in a fresh directory, checked the last 1,838 cases of all three orders again, and compared the vectorized arithmetic with an independently written scalar calculation on selected inputs. I have not independently recertified the plantri implementation.

Four developments made this possible.

1. **A fast proposal at each graph.** The [template](next/predict.h) takes the normalized adjacency matrix, powers of it, degree deviations, neighborhood averages and two- and three-step walk information. It produces six Gram factors. The same 9,840 bytes of fitted coefficients suffice for all five orders. Every positive decision uses a new integer inequality on the entire product intervals. Floating-point prediction can fail without compromising coverage. The queue retains every failure.
2. **Stronger pair information.** All nonedges now have product below $.5264$. A nonedge with no common hull neighbor is below $.105$, and any nonedge that is not opposite across a shared edge is below $.460$. With a unique length-three path the cap is zero. At distances at least 4, 5 and 6 the respective caps are $-.259,-.690,-.950$. The diameter is at most six. These follow from [five- and six-cycle inequalities](distances/STRONG.md), [supporting planes](distances/README.md), [graph distances](distances/PATHS.md) and [the new mixed crossing bound](distances/OPPOSITE.md). The bulk code deliberately uses weaker supersets in several stages.
3. **A sharper shared angular inequality.** The [new degree-six correction](angles/README.md) retains the signed convexity condition at a shared edge. Its hinge weight uses truncated quadratic powers at four breakpoints. A separate [local inequality](angles/d3/README.md) gives another **0.01974 per inserted vertex** for the peak correction. The degree-three comparison needs 6,591 boxes once, across all graphs. A derivative transposition found in the initial version was corrected and the complete box was rechecked before using the gain. The [combined replay](next/logs/math.log) includes the corrected calculation.
4. **Charging an insertion site without expanding all choices.** Start with the bound on the core and add the least cost of replacing the three rim terms and inserting the spoke and outside terms at one face. Independent minima give a lower bound for all compatible joint choices because no rim term is replaced twice. Only three of the 46 million cores required splitting sets of insertion sites. They used 75 positive leaves. [The derivation](next/PROOF.md) gives the exact covering rule.

## 2. A larger certified neighborhood of the answer

Let $P$ be the isolated $D_3$ solution, with local energy beginning $203.93019066287853616257$. For the candidate triangulation, let $\tau$ be the rounded center vector in unordered pair products, with one entry per label pair. The new [two-face comparison](endgame/README.md) proves
$$
 E(Y)-0.0053\sum_{i<j}(t_{ij}(Y)-\tau_{ij})^2>203.92985167525147
$$
whenever **just the 63 hull-edge products** are within $.033$ of their prescribed values. The previous sufficient tolerance on the same edges was $.0065$. All 190 nonedges keep their geometric restrictions without a new proximity condition.

The 63 pairs opposite the 63 edges are distinct on this graph. The sign of the normal coordinates therefore lets each opposite product be written exactly as a function of its five hinge products. The comparison combines these local functions through a single positive-definite matrix on 63 edge deviations. The squared remainder in the vertex angle equations controls directions normal to the angle constraints. This makes it possible to move curvature between neighboring faces.

A global minimizer satisfies $E(Y)\le203.930190663$. The displayed inequality implies distance below $.253$ from $\tau$, well inside the [local uniqueness radius](candidate/README.md) of $.37$. This suffices to identify the minimizer **if** it reaches this neighborhood. There are still [22 explicit exterior tests](endgame/open-slabs.json). On pair $(2,6)$ the new cuts are $t\le.580598595$ and $t\ge.646598593$. No symmetry is assumed of a competitor.

The [other two target graphs](alternatives/README.md) also have stronger necessary conditions. Graph 744 must have a hull edge below $.520$. Graph 486 must have one below $.545$. The first result covers a range of weak edges. Both broader cells remain open.

## 3. What the current search has covered

Use the statistic
$$
 b=n_4+\sum_v(\deg v-6)_+
$$
on the core. Small $b$ means a nearly regular graph, the difficult end of the search. Every core with $b\le6$ in orders 22 and 23 has undergone a full first pass. Across the two orders these are 2,414,715 cores. The order-19 through order-21 result has no restriction on $b$.

| Order | $b$ | Examined | Open after grouped or angular bounds | Open after further tests |
|---:|---:|---:|---:|---:|
| 22 | 0–4 | 57,958 | 76 cores | 32 cores with 181 possible sites |
| 22 | 5 | 162,528 | 0 | 0 |
| 22 | 6 | 496,855 | 0 | 0 |
| 23 | 0–4 | 123,052 | 8,439 | Combined with the next row |
| 23 | 5 | 371,850 | 3,513 | 7,638 across $b\le5$ |
| 23 | 6 | 1,202,472 | 2,232 | 1,108 |

The 31-node trees removed 4,292 of the 11,952 first two order-23 lists and 1,123 of the 2,232 in the last list. Matching deeper pilot successes back to the same graph bytes removes another 22 and one, respectively. All unfinished trees retain the original graph. For order 22, each surviving site specifies a full triangulation after placing its one missing vertex. A graph may have several viable sites.

The working queues are

* [181 one-insertion assignments](next/queues/order22-sites.txt) using graph6, a zero-based site index and a bit mask of its three vertices.
* [8,746 order-23 graphs through defect six](next/queues/order23-through-six.g6), including the candidate. Thirty-eight of the 45 fullerene duals are still in this list. [The index check](next/index.py) uses full adjacency comparisons to match these to the earlier graph numbers.
* [Four open order-23 graphs from the higher-defect sample](next/queues/order23-sampled-above-six.g6). This last list is only a sample.

For $b>6$ the sampled coverage adds 3,428,866 records beyond the completed bands. Thus 52,039,741 of the 959,339,558 original core records have been examined in the disjoint accounting, and **907,299,817 still require a bulk pass**. Examined records include open records. The package does not treat an unexamined graph as excluded.

## 4. Runtime, evidence and uncertainty

The server was a 32-core, 64-thread AMD EPYC 9355P. I used process CPU time rather than extrapolating wall time from a machine shared with other calculations. One CPU-hour is an hour on one worker. Parallel efficiency, memory contention and other users affect the conversion to elapsed time.

For a separate size and throughput check I chose 16 of 4,096 plantri residues at each remaining order and evaluated all their graphs with $b\ge6$. This deliberately overlaps the complete $b=6$ calculation. Of 651,692 sampled order-22 inputs none remained after the site tests. Of 2,784,271 order-23 inputs 25 remained after the angular tests. Ten of those 25 have $b=6$. Of the other 15, eleven closed during further subdivision.

**The estimate is fragile in the tail.** Two of the 16 order-23 residues contained 22 of the 25 survivors. The 25 are not independent uniform samples of the graph population. There is also no inference from a zero sample count to an empty family. In particular these data do not establish an upper confidence bound for the running time.

[The budget calculation](next/summary.py) scales the sampled CPU times by 256, separately includes the measured low-defect and complete small-order passes, and adds 2,267.35 CPU seconds for generation. It deliberately double charges $b=6$ in this timing scenario. The resulting figure is **56,195 CPU seconds, or 15.61 CPU-hours**. It includes the specified short-tree passes on the measured bands. It excludes discovery and proof development, the final hard-cell work, a second independent replay and orchestration costs. It is an estimate, not a timing guarantee.

For a planning scenario take $8,746+181+15\cdot256=12,767$ residual cells before further work on the high-defect population. This intentionally does not extrapolate the extra successes from the 4,095-node pilot. The following budgets use $(86,400p-56,195)/12,767$.

| Effectively available cores $p$ | Mean CPU seconds per residual within one day |
|---:|---:|
| 8 | 49.7 |
| 16 | 103.9 |
| 24 | 158.0 |
| 32 | 212.2 |

These numbers are **allowances**. They have not been achieved on the full residual population. The candidate itself has 22 external obligations, and some graphs can have unusually long trees.

## 5. What must improve for the one-day goal

The limiting evidence comes from 96 sampled failures in the $b\le4$ order-23 list. At a 127-node budget 32 closed. A 1,023-node retry closed 12 more. Of eight sampled from the 52 then open, just two closed at 8,191 nodes. Some trial branches reached the depth limit. The uncertainty is concentrated in these hard domains. I would not spend the remaining budget uniformly raising the tree limits.

The most promising next calculation is a **joint bound on two adjacent faces, with smaller intervals chosen by the tree**. The verified $.033$ comparison proves that the following mechanism works near the target.

1. Keep the individual angle closure equations and the shared-edge sign. At a troublesome hinge replace the free opposite product by its exact signed rank-three expression. When the same opposite pair occurs several times, charge it with nonnegative shares summing to one.
2. Reuse the assembled quadratic form and the squared angle-remainder inequality from [the candidate comparison](endgame/README.md). Local blocks may be indefinite if the complete quadratic form passes. Fit on the intervals where the pair-only tree has stalled. A case need only beat the ceiling, so most noncandidate cells need no distance penalty.
3. First test the weakest candidate edge and the forced low-edge regions of 744 and 486. Their [orientation charts](targets/README.md) have 43 independent input products and 20 closure edges. Substitute the smaller [new slab list](endgame/open-slabs.json) for the old cuts embedded in the candidate chart.
4. Time the 52 open pilot graphs with an explicit CPU cap and record every unfinished region. With 16 effective cores and a 20% reserve, the planning scenario permits about 82 CPU seconds per cell. The mean is meaningful only if the rare long cases and the candidate are included. A separate budget is needed for an independently repeated computational proof.

The [replay guide](next/README.md) gives separate commands for checking the structural inputs, proving the completed core orders, and running the remaining front end. All compilation for these results was on Worldstream under `/home/lukas/N23-route`. No global exclusion is inferred from sampled data, least-energy searches or a solver's failure to find a counterexample.
