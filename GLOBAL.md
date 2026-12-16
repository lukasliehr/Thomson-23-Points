# The 23-point Thomson problem reduced to 129 triangulations

> Historical checkpoint. See the [final proof](PROOF.md) and [current verification instructions](VERIFICATION.md) for the complete argument.

[Open graphs and degrees](stage3/remaining/open.csv) · [Combined check](stage3/logs/combine) · [Conditional comparisons](stage3/logs/charts) · [Candidate exterior](chamber/open-slabs.json) · [Replay](global.sh)

The full census has been covered. Subject to the mathematical inputs, plantri 5.8 generation and the arithmetic checks below, a stationary configuration of 23 distinct unit vectors with
$$
 E=\sum_{i<j}(2-2x_i\cdot x_j)^{-1/2}\le U=203.930190663
$$
has **one of 129 possible triangulated hulls**, up to a relabeling. The candidate is included. This is a necessary-condition theorem. Global minimality and uniqueness of the candidate remain open.

## Structural conclusion

In **every** triangulation of such a hull, including any choice of diagonal in a flat facet,
$$
 4\le d_i\le7,\qquad n_4\le2,\qquad n_7\le2,\qquad n_4+n_7\le3.
$$
Every graph is 4-connected. The complete remaining degree profiles are as follows.

| $n_4$ | $n_5$ | $n_6$ | $n_7$ | Graphs |
|---:|---:|---:|---:|---:|
| 0 | 12 | 11 | 0 | 18 |
| 0 | 13 | 9 | 1 | 30 |
| 0 | 14 | 7 | 2 | 2 |
| 1 | 10 | 12 | 0 | 26 |
| 1 | 11 | 10 | 1 | 37 |
| 1 | 12 | 8 | 2 | 5 |
| 2 | 8 | 13 | 0 | 3 |
| 2 | 9 | 11 | 1 | 8 |

Let $s=\min_{ij\in T} x_i\cdot x_j$ over the 63 hull edges. This is the product at a longest chord. The following two consequences are useful for a final proof.

* **If $s\ge.545$, the triangulation must be the candidate graph.** This does not yet identify its realization.
* **If $s\ge.53$, only five triangulations remain.** Their zero-based numbers in [min5.g6](maps/min5.g6) are 130, 486, 600, 800 and 1049. All five have only degrees five and six. By the exposed-edge result, this case is exactly the case of 63 contacts at threshold $.53$. All 124 other surviving graphs must have a weak edge. The 18 five-six graphs in the list are 129, 130, 142, 486, 600, 744, 800, 821, 1044, 1049, 1052, 1068, 1069, 1072, 1075, 1076, 1077 and 1081.

Here are the strict bounds $s<a$ on the 128 alternatives, including [earlier bounds](alternatives/README.md) where stronger. A graph contributes once.

| $a$ | Graphs | $a$ | Graphs |
|---:|---:|---:|---:|
| .48828125 | 6 | .5283203125 | 25 |
| .50390625 | 63 | .529296875 | 2 |
| .515625 | 27 | .544921875 | 3 |
| .520 | 1 | .545 | 1 |

The certificate at $.545$ for graph 486 and the one at $.520$ for graph 744 use their minimum-degree-five list labels. Full adjacency permutations in [the index](regular/index.json) carry these conditions to the graph queue.

## How the computation was reduced

1. A global minimizer exists, is collision-free, and satisfies the tangential force equations. The [isolated stationary candidate](candidate/README.md) has energy beginning $203.93019066287853616$, so the stated ceiling applies. The [anchored separation argument](anchored/README.md), [covering and cyclic link tests](faces/README.md), [hull proof](HULL.md) and [geometric nonedge bounds](distances/OPPOSITE.md) supply the initial restrictions.
2. **Remove every insertion problem at once.** Mark one degree-three vertex. The [six-face replacement and three vertex classes](poles/README.md) give the rational bound $E\ge203.93398378234889761887$. A 539-byte certificate suffices regardless of other degree-three vertices. A separating triangle would enclose just one such vertex on its small side. Thus the hull itself is a simple 4-connected triangulation on 23 vertices. All nineteen- through twenty-two-vertex core calculations in the earlier study can be omitted.
3. **Eliminate graph families before generating their members.** The [three affine inequalities](universal/README.md) use 1,167 bytes of numerical data, 73 univariate panels and 252,466 face boxes. They bound the degree statistic $b=n_4+n_7+2n_8$ by 14, 13, 11, 6 when $n_8=0,1,2,3$ respectively, and forbid $n_8\ge4$. They remove **576,468,935** of the 748,415,022 graphs in the 23-vertex census.
4. [The bulk calculation](stage3/README.md) scanned **172,608,360** graphs in 400 shards, including 662,273 already covered by step 3. This accounted for the balance of the census and left **5,603** graphs. The three filters use integer Legendre Gram matrices, shared angular prices and short subdivisions. Of the 5,603, all 212 from $b=7,8,9$ and seven additional low-band keys have direct witnesses. For the other 5,384, transfers between the two incident faces, the [bounded odd hinge](charges/extended/README.md), and the [fullerene comparisons](regular/README.md) left 378. These counts use unions of keys, with every relabeling checked by a complete adjacency bijection.
5. [Joint face and opposite comparisons](link/README.md) excluded another 249 graphs in full. These used 125 single comparisons and 124 complete trees, with 719 verified leaves in total. The 129 outstanding keys give the degree theorem by inspection. Imposing a lower bound on **every** edge in each alternative then permits the two additional implications about $s$.

The [enumeration ledger](stage3/ledger/) and [combined replay output](stage3/logs/combine) distinguish graph coverage from the validity of individual lower bounds. The census comparison depends on plantri. It is not an independent certification of that generator. All positive decisions after fitting use integer, rational or outward interval arithmetic. An initial arctangent sign error in the graph-specific face checker was corrected. Every proposal was checked again, and the final packed witnesses passed standalone replay. The code also contains [an independent numerical regression check](chamber/audit/README.md). One rebuilt numerical executable differed from the one used during discovery. Repeating its stage on all 400 shards produced identical output files on every shard.

## Candidate graph 600

The [new endgame](chamber/README.md) permits all upper deviations on edge orbits 43–47 simultaneously, doubles the upper widths on orbits 41–42 to $.066$, and keeps $.033$ on the other upper and all lower widths. The local comparison gives
$$
 E(Y)-.0053\sum_{i<j}(t_{ij}(Y)-\tau_{ij})^2>203.92985167234725
$$
in that region. A potential minimizer in the region has unordered Gram distance less than $.253$ from the rounded center, safely within the proved radius $.37$. This forces congruence to the isolated candidate. Symmetry is used to transfer tests between labeled cases. A competing realization need not be symmetric.

The complement has **17 closed comparisons**, 11 lower and six upper, specified in [open-slabs.json](chamber/open-slabs.json). The conditional ordering in [the hinge floor test](chamber/hinge_floor.py) narrows the weak part of the lowest orbit to $.38355<t_{2,6}\le.53$ once the indicated other lower conditions have been handled. None of those 17 comparisons is asserted to be excluded.

## How to use the remaining problem

The [chart archive](stage3/remaining/charts.jsonl.xz) contains one JSON object per line. [Field descriptions and formulas](stage3/remaining/README.md) explain the 43 independent input products, 20 closure edges, orientations, nonedge domains and automorphisms. The 128 alternative graph records admit 7,186 minimum-edge representatives in total. There is no need to process these representatives when one joint certificate already excludes a whole graph. If splitting is necessary, any actual minimum can be moved to one of the recorded representatives, with ties covered. Start with the necessary cap on that edge. The remaining edges must be at least as large as the selected product.

A focused next calculation is to resolve the four remaining all-contact alternatives. In an interval $s\in[l,h]$ impose $t_e\ge l$ on all edges and $t_{e_*}\le h$ on a selected minimum edge. Improve all common-neighbor lower bounds with these new spoke minima. Then use the oriented hinge formula in the chart to substitute the opposite product on the selected edge. Sharing this one five-variable calculation with the two adjacent face terms avoids pricing their opposite product independently. The [successful local comparison](endgame/README.md) illustrates the full quadratic-matrix check and treatment of the angular remainder. The unresolved step is obtaining adequate bounds far from the local configuration. The numerical failures on 486 and 744 in the [earlier conditional work](alternatives/README.md) caution against assuming a uniform per-graph cost.

## Runtime on Worldstream

These are sums of process CPU times on the EPYC 9355P. They are useful for budgeting a replay. They exclude discovery, I/O and coordination, fresh compilation, a complete second independent proof and the still-open comparisons.

| Completed component | CPU seconds |
|---|---:|
| Generation and bulk pass | 16,691 |
| Plain, opposite and extra continuous records | 2,200 |
| Individual degree-ten records | 511 |
| Fullerene comparisons | 58 |
| Joint single comparisons and trees | 1,765 |
| Alternative minimum-product records and trees | 74 |
| **Subtotal** | **21,299** |

The subtotal is **5.92 CPU-hours**. The earlier [structural and local replay](next/logs/math.log) used another 870 user CPU seconds in its recorded run. Allow additional time for the shared angular checks, the new degree-three and affine bounds, the enlarged candidate region and setup. The subtotal is not a measured runtime for a complete solution.

For planning, reserve 30,000 CPU seconds for completed work. With 16 effective cores available for a day, this leaves $(86400\cdot16-30000)/(7186+17)\approx188$ CPU seconds per representative if all are treated separately. With 32 effective cores the corresponding allowance is about 380 seconds. These figures are budgets. The server was shared during the experiments, with substantial unrelated load. The four all-contact competitors, candidate exterior and cells near changes of triangulation may cost much more than average. **A complete proof within a day has not yet been established.**

## Reproduction on Worldstream

Extract the full package into a new project directory. Keep assertions enabled. Use the existing environment with GCC 15.3, C++20, NumPy, python-flint and AVX-512 support. The proof does not call an external optimization solver or a formal proof assistant.

~~~bash
export PATH="$HOME/N16/env/py/bin:$PATH"
bash global.sh audit
CORES=12 JOBS=8 bash global.sh full
~~~

The first command after setting the path rechecks the pole and affine bounds and audits archived graph keys, permutations, checksums and chart reconstruction. It assumes the earlier input lemmas and the recorded case decisions. The second runs the earlier structural inputs, the new shared face checks, all 400 graph shards and all final numerical proof records. It creates private scratch directories. Use `enumerate` to repeat just the bulk stage with the two new degree checks, `witnesses` for arithmetic replay without generating the graph streams, or `checklists` for bookkeeping alone. The stages were run and checked separately during development. The complete combined command is supplied for independent repetition.

Earlier notes describe earlier states of the search. For the present list, the controlling files are [the final graph keys](stage3/remaining/open.g6), [the conditional charts](stage3/remaining/charts.jsonl.xz) and [the new candidate exterior](chamber/open-slabs.json).
