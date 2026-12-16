# Reproducing the proof

[Theorem and derivation](PROOF.md) · [Code and witness snapshot](https://github.com/lukasliehr/Thomson-23-Points/tree/4536096ad973dddecf3cca77d64c4e58e8be81fc) · [Final interval results](outer/logs/)

## Completed replay

[All eight stages](verification/run/summary.json) passed on Worldstream in 3,843.171 seconds of wall time. The [run directory](verification/run/README.md) records the inputs, timings, exit statuses and logs. The graph generation reproduced all 2,800 intermediate and final streams in the published ledger. These measurements include compilation and verification, and exclude discovery.

## Environment

The reference platform is Worldstream, x86-64 Linux, little endian, IEEE binary64 with AVX-512, GNU C and C++ 15.3, Python 3.12.16, NumPy 2.5.5 and python-flint 0.8.0. Use the shell tools invoked by the scripts including Bash, GNU coreutils, tar, gzip, xz, sed, awk and xargs. The included generator archive provides plantri 5.8. The verifier checks the source hash. The bulk code proposes coefficients numerically and proves acceptance by integer inequalities. No external optimization solver is required.

Use a clean checkout or an extracted source archive. The parent directory must be writable and have room for scratch copies, generated tables, programs, streams and logs. Keep Python assertions enabled. Retain the supplied compiler flags. In the Worldstream account the environment is selected by prepending the existing Python installation to the path.

~~~bash
export PATH="$HOME/N16/env/py/bin:$PATH"
bash check.sh
~~~

[check.sh](check.sh) invokes [parallel.sh](parallel.sh). It prints the name of a new sibling directory beginning with `full.`. The individual stages write `.log`, `.time` and `.status` files there. Success requires status 0 throughout and the final pass line. The final bookkeeping audit runs after the other stages. Worker counts are configurable. To use fewer simultaneous workers, run `CORES=12 JOBS=8 bash reduction.sh full` in a fresh tree. That alternative performs the major stages in sequence.

## What is checked

| Stage | Work |
|---|---|
| inputs | [Initial estimates](initial.sh), local existence, symmetry, separation, covering, distance and angular lemmas, and the chamber |
| shared | Face bounds for each degree triple in the degree-ten comparison |
| bulk | [Recompile](stage3/bulk-replay.sh), generate all required residues and compare the resulting graph streams to the ledger |
| regular | Check the 20 degree-five/six exclusions, including any repeated keys |
| compact | Check the direct records, complete and partial trees, and [all continuations](rapid/replay.sh) |
| endpoint | Check conditional thresholds and the [terminal comparison](terminal/check.sh), including 1,400 leaves and the 341 extended local patterns |
| exterior | [One run](descent/complete.sh) covering all eleven orbit floors, the shorter score descent, seven higher cases, the orbit-38 trigger and the two final trees |
| audit | Recheck the degree-three exclusion, affine degree bounds and graph-key, labeling and coverage identities |

The [exterior checker](descent/complete.sh) compiles the scalar and vector verifiers in fresh temporary space. Each positive decision uses a strict lower enclosure. Numerical coefficients, matrix preconditioners and proposed thresholds need no optimality certificate. The scalar implementation is available as a fallback. The full proof requires the geometric reductions and interval implications in the [proof guide](PROOF.md), as well as successful computation.

## Extra checks

~~~bash
python3 -B verification/exact.py
bash verification/review.sh --lists
JOBS=8 bash verification/review.sh --only-final
~~~

The [integer check](verification/exact.py) verifies the orientation and orders of all six symmetries, the 20 regular-case identifiers, arithmetic margins and an elementary diagonal-flip invariant. The [second decoder](verification/review.py) reconstructs the orbit labels and interval schedule independently of the principal Python decoders. It uses the same C++ arithmetic kernels. The first review command checks domain coverage only. The second repeats the 3,209 final arithmetic comparisons. Omitting both flags rechecks the arithmetic for all 14,470 selected leaves. These controls are separate from discovery.

For the three terminal regions in isolation run `JOBS=8 bash descent/complete.sh`. This alone does not establish the needed graph classification or geometric input bounds. `bash reduction.sh audit` alone also omits arithmetic stages. Earlier partial schedules are preserved as research history.

## Independent reconstruction and diagnostics

* The [two decoders](verification/compare_readers.py) built identical multisets of 14,470 complete records. This [comparison](verification/compare.log) checks byte equality of the interval matrices and signed coefficients, including multiplicities. Run `bash verification/compare_readers.sh` to repeat it.
* The second decoder passed [all 3,209 final comparisons](verification/final.log) and [320 checks spread over the input files](verification/spot.log). For the latter use `JOBS=4 bash verification/review.sh --spot`.
* The [kernel review](KERNEL_REVIEW.md) derives the enclosure formulas. The [arithmetic diagnostics](audit/README.md) include a numerical eigenvalue check of all 4,383 angular matrices, independent differentiation at selected boxes, and a tighter scalar replay of 16 narrow-margin leaves. These controls are additional to the directed proofs.

## Export a source archive

From a Git checkout run `bash package-disk.sh`. This exports the entire tracked revision with its witnesses and writes a SHA-256 file next to the repository. A directory can be passed as the first argument. Run the verification directly after extracting the archive. The export never depends on untracked files in a research directory.

## A smaller logical schedule

[Reordering the last comparisons](verification/SHORT.md) saves another 366 signed leaves. The rerun of the full pipeline includes the superset of all these comparisons and checks the stronger intermediate statements as well.

## Reading a fresh run

Point the following commands at the sibling directory printed by `bash check.sh`. The first summarizes the logged results and requires all eight statuses to be zero. The second requires the fresh generated files and makes the extra comparison against all archived stream digests. A different toolchain can propose different coefficients and leave a smaller list. The main coverage test permits a subset of the archived survivors, while this additional check tests for exact reproduction.

~~~bash
python3 -B verification/report.py /path/to/full.XXXXXXXX
python3 -B verification/streams.py /path/to/full.XXXXXXXX
~~~

With no path, `verification/report.py` summarizes the published run. Checking logs is a consistency check. Repeating the mathematical verification requires `bash check.sh`.
