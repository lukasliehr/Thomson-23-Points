# Replaying the 23-point work

> Historical checkpoint. See the [final proof](PROOF.md) and [current verification instructions](VERIFICATION.md) for the complete argument.

There are two packages. The reduction package is sufficient for the new structural results, the isolated solution and the two comparisons on graph 744. The research package adds the sampled hull cells, two complete small map families with partial exclusions, the uncorrected contact pilots, proposal scripts and the counting source. **Neither package asserts global optimality.**

All compilation was on Worldstream under `/home/lukas/N23-route`. I used the existing `$HOME/N16/env/py/bin` toolchain as a PATH prefix. The checked environment included Python 3.12.16, python-flint 0.8.0, NumPy 2.5.5 and a C++20 compiler supporting signed 128-bit integers. Use an x86-64 little-endian build with assertions enabled. No solver, numerical fitting, Lean installation or graph generator is needed for the compact replay.

## Small replay

Extract `N23-reduction.tar.xz` and in its top-level directory run

~~~sh
export PATH="$HOME/N16/env/py/bin:$PATH"
bash check.sh
~~~

The [combined log](replay.log) comes from an isolated extraction of the verifier files. The archive was subsequently repacked with the written notes and logs. A missing input, failed inequality, unresolved interval or assertion failure aborts the run. The printed time is a single measurement on a shared machine.

| Check | What it establishes |
|---|---|
| [candidate/check.sh](candidate/check.sh) | Local existence, energy precision, permutation group, three sufficient uniqueness neighborhoods, covering by 22 outstanding slabs, partial exclusions under two different input domains |
| [anchored/check.sh](anchored/check.sh) | Finite trial, ordinary separation, improved separation to .808 and the mixed crossing exclusion |
| [faces/check.sh](faces/check.sh) | Directional covering, exclusion of degrees at least nine and the universal degree-six area correction |
| [structure/replay.sh](structure/replay.sh) | Degree and count restrictions on the $.53$ graph, and a stationary global lower bound |
| [structure/replay_delaunay.sh](structure/replay_delaunay.sh) | Conditional restrictions for a degree-three hull vertex |
| [geometry.py](geometry.py) | Connections among constants, area estimates and the order and orientation of the candidate symmetries |
| [maps/replay.sh](maps/replay.sh) with `compact` | Positive angular exclusion and an all-degrees pair-relaxation obstruction on graph 744 |

The additional command `python -B targets/make.py` reproduces the open hull charts from adjacency data, without solving them. It was checked separately.

The small checker is accompanied by mathematical arguments. In particular the statements about covering by maps, support planes, rim disjointness and inequalities obtained by summing local terms require the [written hull proof](HULL.md) and [face proof](faces/README.md). Code does not establish those implications by itself. Some links within inherited documentation refer to the full earlier studies. The numerical data needed by the small replay are embedded.

## Additional direct witnesses

From the full research directory run `bash replay-all.sh`. It includes the small replay. To repeat only the extra checks, use

~~~sh
bash experiments/replay.sh
bash maps/replay.sh
~~~

See [the supplementary log](trial-replay.log). These checks were run from a separate research extraction. The second script builds its checking kernel alongside the proposal code in the extracted folder. The decisions use the rational tables and the integer kernel. To avoid numerical code in the hull-cell verifier, the first script builds just `experiments/verify23.cpp` in a temporary directory. The two sets of graph tests use **different domains** as specified in the [strategy](STRATEGY.md).

The extra hull checkers import [probe.py](maps/probe.py) and the [rational table builder](references/study/zonal/table.py). With $r=\sqrt{2-2t}$, multiply a residual by $r$. Its degree is at most 13, including the area correction. On each closed subinterval the ratio of this polynomial to $r$ is bounded below by the least ratio of their degree-13 Bernstein coefficients because all denominator coefficients are positive. Split each chord range into 32 segments. Entries are floored at scale $2^{26}$ and a negative coefficient incurs one unit of additional loss times its magnitude. Factor entries are signed 16-bit integers scaled by $2^{-15}$. Each table entry has magnitude at most $2^{28}$ and the checked sum of absolute multipliers including the constant $2^{30}$ is below $2^{34}$. The multiply-adds fit signed 64 bits. The total including traces uses signed 128 bits. The checker returns a downward-rounded lower bound in units $2^{-42}$. Graph6 decoding is in increasing order of larger endpoint, then increasing smaller endpoint. Indices in the lists are zero-based.

The supplemental proof records contain actual witnesses for the lists tested. They do not generate or assume the rest of the 959 million cores. For reproducibility the 256 order-23 examples were chosen with NumPy generator seed 81523 from plantri residue `1221/32768` after the degree filter. For each of orders 19 through 22 the 72 examples were selected with seed $108+n$ from `17/1000`. The graph6 bytes, not the random procedure, are the precise inputs. All nontrivial insertion choices are covered simultaneously per smaller input. The [small](experiments/small.xz) and [minimum-five](experiments/min5.xz) outputs have an explicit skip byte 255 for open cases. No skipped case counts as an exclusion. The generator is not needed to verify any one energy inequality.

## Counting and sources

The optional independent census command in the research package is

~~~sh
CORES=12 bash census/run.sh
~~~

It builds the pinned plantri 5.8 source in `census`. The stored input source has SHA-256 `3f70de5a3cacc78b2ed25b6a257588da94a518d8ae1dae74bcd0bf259cea07e8` for `plantri.c`. The plugin and the complete split schedule are in [core.c](census/core.c) and [run.sh](census/run.sh). The check of each split's total, degree identities and histogram aggregation is in [collect.py](census/collect.py). The archived [summary](census/census.log) and [degree table](census/degrees.csv) are outputs. Use a fresh extraction for regeneration. No complete exclusion sweep over this census was performed. The smaller map counts can separately be reproduced as described in [maps/README.md](maps/README.md).

The original 15-, 16- and 18-point references, including revisions, are linked in [the strategy](STRATEGY.md). The working material also used the pre-existing Worldstream study `~/thomson-17-32-study/package`. In particular the integer reference, the initial local comparison with radius .0846, and the graph permutation check came from that study. They were rechecked. The stronger neighborhoods, global restrictions, hull arguments, universal area correction and 23-point graph tests here go beyond that starting point. The rational tensor code descends from the 16-point calculation and the independent labelled integer checker adapts the 18-point study. Numerical search scripts may depend on previous research checkouts or on SciPy and Clarabel. Exploratory logs and failed numerical proposals serve no role in the proof.

The compact and research archives are built by `bash compact.sh` and `bash trial-package.sh` in the working project. The full research archive contains the compact checker inputs as well. If the two archives are copied elsewhere, verify their bytes against `SHA256SUMS` before extracting.
