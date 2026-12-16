# Replaying the accelerated N23 reductions

[The proof for orders 19 through 21](PROOF.md) · [Results and computational budget](../DAY.md) · [New candidate comparison](../endgame/README.md)

## Reproduction on Worldstream

Run in a fresh extraction of the **new** package. The working prefix used here is `$HOME/N16/env/py/bin`. This does not require the setup scripts from the earlier projects. Use Python 3 with assertions, NumPy, python-flint, C++20 with signed 128-bit integers, GCC and an x86-64 CPU with AVX-512 including AVX512DQ. The production checks ran on an AMD EPYC 9355P with GCC 15.3.0. No external solver is needed by these commands.

~~~sh
export PATH="$HOME/N16/env/py/bin:$PATH"
JOBS=3 bash next/prerequisites.sh
CORES=8 bash next/filter.sh certified
~~~

The first command after setting PATH rechecks the old compact result, the three input charts, distance restrictions, angular certificates and new local and alternative comparisons. The second reconstructs **all** the graphs for the theorem in [PROOF.md](PROOF.md). It checks each graph by exact integer bounds and requires an empty final queue. Every invocation prints the directory where it keeps its logs, generated tables and unresolved records. The order-19 replay is available on its own with `bash next/filter.sh one`. For a quick test of just the final 1,838 cases use `bash next/filter.sh tail`. It uses stored keys and does not prove that earlier passes were exhaustive. No script needs a credential, a network connection or formal verification software.

The [original census](../census/degrees.csv) is included. The [filter plugin](bands.c) builds against the included plantri 5.8 source after checking the hash of `plantri.c`. The graph generator is a common dependency. Different numerical proposals may lead to different intermediate counts. The convergence of a numerical search never authorizes skipping a case.

## Running the next global pass

~~~sh
export PATH="$HOME/N16/env/py/bin:$PATH"
CORES=16 bash next/filter.sh remaining
~~~

This is a **large continuation job**. It is included for a dedicated computation. It streams the remaining full orders 22 and 23 through the fast filter, refines failures, and records the remaining problems. It does not assert an empty queue. The census and the first refinement are parallel. Later stages are serial in this convenience driver. Shard them by whole graph records for throughput when the queue is large. CORES sets worker count for parallel stages. The code creates a new scratch directory on each invocation. Reuse an existing one only when inputs, tables and code match. The [residue driver](sweep.sh) recognizes completed chunks in its current directory. [gather.py](gather.py) checks their hashes and totals.

For order 22, `results/remaining22` contains graph6 of the core, zero-based candidate site index, its vertex bit mask and an exploratory solver deficit. A label is a corner exactly when its bit is set. No numerical field is an asserted lower bound. For order 23 the driver writes `results/remaining23` with one graph6 key per remaining core, after the three palettes. A tree can be run on this file with the compiled program in the scratch directory. For example,

~~~sh
ulimit -s 65536
./tree results/remaining23 results/after31.g6 31 low.pt 1 2000000000 v > tree31.log
~~~

The arguments specify the input and output lists, the node budget per graph, palette, split heuristic, input count limit and optional diagnostics. Check the last log line against the input and output line counts. Both children are mandatory. An incomplete graph is returned in full. Retain the larger stack for recursive tests. The initial exploratory run with an 8 MiB stack hit its limit, and none of that truncated output is counted.

## How to reproduce the stress tests

From the package root prepare a work directory and copy the sources into it. These optional commands perform substantial computation. The complete orders 19–21 are already covered by the certified mode. The stress tests also inspect the low-degree end in isolation, record partial results at orders 22–23 and sample higher degree patterns.

~~~sh
export PATH="$HOME/N16/env/py/bin:$PATH"
export N23_BASE="$PWD"
scratch=$(mktemp -d "$PWD/pilot.XXXXXXXX")
cp next/*.{h,c,cpp,py,sh,bin} "$scratch/"
cd "$scratch"
export CORES=8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -s 65536
bash compile.sh full
bash pipelines.sh
~~~

[pipelines.sh](pipelines.sh) lists the component commands. Regenerated witnesses can change the queue if numerical kernels, hardware or compilation settings differ. The measurements in [performance.py](performance.py) are for the supplied logs. The independent graph trials and the candidate chart use separate list orderings. [index.py](index.py) checks the fullerene matches by exact adjacency bijections.

The challenge statistic is $b=n_4+\sum_v(\deg v-6)_+$ on the core. For the two runs with $b\le4$ and $b=5$ the [plugin](bands.c) also uses $b_{\rm current}\le b_{\max}+3r$ with $r$ insertions left. A four-extension can remove at most one degree-four label, a five-extension at most two and the triangular patch cannot reduce the number of degree-four labels. The excess can fall by at most one per added vertex. The final counts agree with the full table. For larger $b$ the [sample](hold.sh) uses 16 distinct residues out of 4,096 per order, drawn before solving using seed 625018. The [exact residue list](logs/holdout/tasks) and per-residue logs are preserved. For the larger tree pilot we sampled 96 records with seed 230816 from the 8,439 remaining at order 23 and $b\le4$ before tree subdivision. From the 52 remaining after 1,023 nodes the eight further tests used seed 815.

## Audit boundaries

* The [vector checker](screen.h) takes dyadic factors, forms their Gram matrices, and evaluates the lower support tables by integer multiply and minimum operations. The checked tables are generated from rational polynomials at each build. [audit.cpp](audit.cpp) supplies scalar checks of the pair and site formulas. The [audit log](logs/audit) covers 455 graphs at all three table depths and 24 grouped tests. These are implementation cross-checks, separate from the complete enumeration.
* The [predictor](predict.h) uses [weights.bin](weights.bin). The stored floats are merely starting parameters. [train.py](train.py) and the related numerical scripts describe their discovery. The initial template is checked graph by graph after rounding to integers. Further proposed factors use [solve.h](solve.h). Numerical grid values and convergence messages are not evidence.
* [The site comparison](group.h) evaluates all permissible faces. [bonus.py](bonus.py) generates the three programs with the stronger degree-three constant, only for the peak correction. [divide.cpp](divide.cpp) implements the covering induction. [The chord splits](splitgen.py) index closed subintervals of the exact table. The numerical mask can direct the proposal differently without affecting a proof, since the decision reads the exact specified runs.
* [The palette tables](palette.py) combine two face incidence polynomials per edge. A downward bound on the constant uses Arb. [The path labels](pathlabels.h) apply only when the graph is the complete 23-vertex triangulation without degree-three insertions. [The full palette proof](../angles/README.md) explains why the third common neighbor of an edge in a separating triangle cannot be used as if it were the opposite vertex.
* [The coverage logs](campaign/) are an audit trail. The `.done` files identify the large intermediate graph queues on Worldstream. They are regenerated by the verifier. They are not a replacement for rerunning the proof.
* The [new local verifier](../endgame/check.sh) and the [two alternative tests](../alternatives/check.sh) can also be run separately. The [candidate slab list](../endgame/open-slabs.json) is a list of obligations. No slab is certified by merely generating its endpoints.
