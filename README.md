# Thomson problem for 23 points

**Status — open.** This repository contains a computer-assisted reduction of the Coulomb energy problem on the unit sphere. The proposed minimizer is locally isolated. Establishing global minimality and uniqueness still requires the continuous exclusions below.

[Proof of the reduction](DISK.md) · [Remaining cases](families/NEAR.md) · [Milestones](MILESTONES.md) · [Verification logs](disk-audit/timed/)

**Latest progress** · [Only two possible triangulations remain](continuation/milestones.md#stage-03), the proposed minimizer 600 and graph 486. In the [common labels](continuation/TWO.md) both disjoint diagonals must change to get the alternative. Every minimizing hull is simplicial. The two candidate exterior comparisons and one alternative remain open.

For 23 distinct unit vectors put $t_{ij}=x_i\cdot x_j$ and

$$E=\sum_{i<j}(2-2t_{ij})^{-1/2}.$$

The [reference solution](candidate/README.md) has energy beginning $203.93019066287853616$. The graph enumeration and certified inequalities apply to stationary configurations with $E\le203.930190663$, including any global minimizer. Completeness of the graph generation relies on plantri 5.8.

## Baseline reduction to four possible triangulations

At the four-graph checkpoint, every triangulation of a minimizing convex hull has twelve degree-five and eleven degree-six vertices. After relabeling, all remaining cases have **60 edges and 36 oriented triangles in common**. The only possible changes are to three diagonals. Write $A$ for replacing 2–6 by 13–17, $B$ for replacing 0–2 by 17–22, and $C$ for replacing 5–7 by 15–18. The numbers in the two index columns are zero-based.

| Graph in the minimum-degree-five list | Queue index | Changes |
|---:|---:|---|
| 600 | 1755 | None, the reference graph |
| 800 | 2458 | $A$, excluded in stage 03 |
| 130 | 3822 | $B$, excluded in stage 02 |
| 486 | 530 | $B,C$ |

The [three-patch comparison](families/NEAR.md) covers the candidate exterior with two ordered tests on $t_{2,6}$ and $t_{0,2}$. The three alternatives each require a separate exclusion, which can be grouped with these tests. The two labelings in [the disk guide](families/README.md) use the same 43 input pairs. Their coordinate values can represent different physical pairs. The [second-edge comparison](families/SECOND.md) and [binary restrictions](families/open/README.md) narrow the alternatives further.

## Reproduce the checked part

Use a fresh clone or an exported source tree. The reference environment is Linux on Worldstream with AVX-512, GCC 15.3, Python 3.12, NumPy and python-flint. Keep assertions enabled. The verification reads integer certificates and needs no optimization solver.

~~~bash
bash reduction.sh audit
nice -n 12 bash parallel.sh
~~~

The audit checks recorded data, some initial inequalities and the final combinatorics. The parallel replay regenerates the graphs and reruns the mathematical checks. It creates private scratch directories beside the repository. For a lower worker count run `CORES=12 JOBS=8 bash reduction.sh full` instead. Use [the complete instructions](DISK.md#reproduction-on-worldstream) for the other modes.

The [Worldstream run](disk-audit/timed/progress) took 10 minutes 31 seconds for the four-graph reduction. The later [second-edge proof](rapid/logs/second) took 30.7 CPU seconds separately. These timings concern the proved portion. The cost of the missing exclusions remains undetermined.

The repository includes the numerical certificates in their replayable layout. The [historical notes](HISTORY.md) and [method comparison](STRATEGY.md) describe earlier stages. The current case files take precedence over earlier counts.
