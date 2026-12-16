# Numerical proposals for the final comparisons

The [main verification](../VERIFICATION.md) uses the recorded mathematical witnesses directly. This directory also preserves the fitting routines and starting data for exploring the final regions. Use a disposable checkout on Worldstream with the main environment plus SciPy, BLAS and LAPACK. The searches write their own caches.

## Setup and short tests

Run these commands at the repository root. The C++ optimization code uses fast floating-point arithmetic. The independent interval checker is built separately.

~~~bash
export N23_BASE="$PWD" PYTHONPATH="$PWD/search"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
bash search/final_build.sh
(cd search && python3 -B dpack.py prefix && cmp prefix.xz ../outer/blocks/prefix.xz)
(cd search && python3 -B weak.py 37 508 485 1 1)
(cd search && python3 -B weak.py 38 485 0 1 1)
(cd stem37 && LIMIT=1 DELTA=4 ITS=.47 python3 -B steady.py 90 105 orig ../search/seeds/a105.npy 1)
(cd stem38 && LIMIT=1 python3 -B wedge.py 125 150 508 orig ../search/seeds/j150.npy 1)
~~~

The last four calls visit one new node each. Pending children are expected. The [setup](final_seeds.py) combines the 1,686 signed leaves and the tree topology in [the prefix](../outer/blocks/prefix.xz) with numerical proposals at its 280 continuation nodes and 15 other starting fits in [final.xz](seeds/final.xz). The original exploratory run that selected the prefix is unnecessary. The setup checks the tree depth, stream lengths and file names and refuses to replace conflicting state. The prefix comparison above tests that this reconstruction round-trips exactly.

## Resuming a search

With the same environment, invoke the following from the indicated directory. Supply the desired number of workers and budget of new nodes. The optimizer trajectory can vary by machine, and no new floating-point run is guaranteed to reproduce an old tree.

| Directory | Example | Output after completing both children at every split |
|---|---|---|
| search | `python3 -B weak.py 37 508 485 8 10000` | `python3 -B dpack.py case37` |
| search | `python3 -B weak.py 38 485 0 8 10000` | `python3 -B dpack.py tails` |
| search | `python3 -B march.py 150 8 6000` | `python3 -B stack.py march` |
| search | `python3 -B middle.py 8 6000` | `python3 -B stack.py mid` |

Set `TUNED=1` for the late search with extra samples at estimated face minima and cap boundaries. The orbit-37 and orbit-38 drivers use [scaled products](../outer/README.md). The 0 in the orbit-38 command is an unused argument. For the optional angular searches see [the first trigger](../stem37/SEARCH.md), [the second trigger](../stem38/README.md) and the packer in each directory. The supplied `a105.npy`, `a125.npy`, `a150.npy`, `j150.npy`, and `j180.npy` contain the numerical starting vectors. The driver for the restricted first trigger uses the state of a prior broader trial in `mtree/a150`.

Never substitute a proposed tree for a proof without a separate arithmetic replay of every leaf and an exact check of the covered domain. The [final two-tree verifier](../outer/verify.py) reconstructs the direct domains. The [score verifier](../beyond/bridge.py) checks each reference to an earlier bound.
