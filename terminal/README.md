# The 63-contact case has only the candidate graph

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

Use the hypotheses and 129 keys of [the global hull reduction](../GLOBAL.md). Let $s$ be the smallest of the 63 edge products in the chosen triangulation. If $s\ge542/1024=0.529296875$, its graph is the candidate, number 600 in [min5.g6](../maps/min5.g6) or 1755 in the [queue](../next/queues/order23-through-six.g6). In particular this applies if there are 63 contacts at threshold 0.53, by the exposed-edge result.

The assertion concerns only the graph. The labeled realization on graph 600 and all weaker-edge configurations still require separate arguments.

## Four new comparisons

The [four witnesses](certs/) use exactly the [joint inequality and binary tree format](../link/README.md) with the same unmodified [interval checker](../link/verify.cpp). Each tree starts at $t_e\in[542/1024,828/1024]$ on every edge, and each internal node splits one product at $607/1024$. Both children contain the splitting value. Edge numbers use zero-based lexicographic order in the queue labeling. The search did not require a fixed minimizing edge, or any symmetry of the realization.

| min5 | Queue | Leaves | Smallest certified excess above $U$, rounded down |
|---:|---:|---:|---:|
| 130 | 3822 | 2 | 0.00058717 |
| 486 | 530 | 34 | 0.00004410 |
| 800 | 2458 | 5 | 0.00001422 |
| 1049 | 4060 | 1 | 0.00048567 |

The [standalone replay](replay4.log) repeated all 42 leaves in 71.62 CPU seconds on Worldstream, excluding compilation. Run from the project root using the original global package, with this folder beside the link directory.

~~~bash
export PATH="$HOME/N16/env/py/bin:$PATH"
JOBS=3 bash terminal/replay.sh
~~~

For a separate copy of the original package set N23_BASE to its extracted root. The script uses a new private scratch directory. It recompiles only the verifier with its strict arithmetic options. The original [conditional driver](../link/cap_trees.py) checks leaf inequalities, graph keys, bounds, and complete split coverage. [join.py](join.py) then checks the conditional implication relative to the archived 129 keys, the earlier [single](../link/caps.csv) and [tree](../link/conditional.csv) records, and the separate [0.520 result on graph 744](../alternatives/README.md). It checks graph-label matches by full adjacency permutations, and requires exactly graph 600 left at this cutoff. Replay assumes the earlier global proofs. Use the original global replay to repeat those independently.

The numerical search only proposed records. The main changes were to count low minima in distinct regions of a face, warm-start from the preceding comparisons, increase the number of fitting steps, and retain separate support sets for selected weak and strong subintervals. On graph 486 the final cuts involved edges 61, 17, 43, 29, 9, 2 and 25, in that order where needed. Intermediate attempts with additional vector-valued hinge projections play no role in these proofs.

## Full candidate-hull improvement

The [additional local comparison and grouped lower tests](CANDIDATE.md) apply to the **full candidate hull**, even if some edges are weak. They give a reduced [sufficient list](remaining.json) in the original candidate labeling. This is separate from the graph-only implication above.

Use [check.sh](check.sh) for all new proofs. It creates private scratch, runs the four alternative graph checks, replays the Taylor and sum-of-squares calculation, verifies the grouped lower tests and final upper cuts, and regenerates the operative list. It compares the list byte for byte with the supplied JSON and prints it. The packaged input includes the earlier 129 keys and unchanged chamber list. Run from the new package root.

~~~bash
export PATH="$HOME/N16/env/py/bin:$PATH"
JOBS=4 bash terminal/check.sh
~~~

Use Python with assertions enabled, NumPy, python-flint and the same C++20 toolchain as the global proof. The combined [proof log](proof.log) reports CPU times for the numerical checks separately. The proof checker needs no numerical optimizer.

For a remaining candidate edge in orbit $p$ with representative product $t_e$ and boundary $b_p$, choose the image having the largest value of $b_p-t_e$ across all remaining orbits. This choice permits the additional restrictions $t_f\ge t_e+b_q-b_p$ on every edge $f$ in every remaining orbit $q$, including $p$. A maximum always exists, and equality includes ties. The bound does not apply to orbits that were dropped.

### Verification while fitting

For this release the scalar interval checks overlapped discovery. The optional [prefetch driver](prefetch39.py) documents how the combined log was produced. It checked proposed leaves in one live process pool using the same scalar library as the ordinary replay. When the complete archive was assembled, it matched **all bytes** of every signed record and **all bytes** of the corresponding reconstructed box against that run's accepted inputs. Any unmatched leaf required a fresh scalar check. It used no decisions from earlier runs. The reported CPU subtotal counts just the final leaves. The prefetch driver expects temporary search files and is unnecessary for reproduction. The supplied `check.sh` reads only the finished archive and rechecks every leaf directly.
