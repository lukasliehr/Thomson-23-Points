# Hull-cell stress tests

The [strategy](../STRATEGY.md) gives the domains, lower bounds and quantitative interpretation. The witnesses here use actual 23-label factors on all 253 pairs. No decision about a weak edge or an insertion site is assumed. The companion directory [maps](../maps/README.md) contains different tests which do assume known contacts.

## Replay

Run `bash experiments/replay.sh` in the research package. This checks stored data without an optimizer. The preceding [compact calculation](../check.sh) supplies all geometric hypotheses including [shared.json](../faces/shared.json). The script builds a single integer kernel in a temporary directory. The relevant outputs are at the start of [trial-replay.log](../trial-replay.log).

| File | Meaning |
|---|---|
| `pilot.g6`, `verified.json` | Selected order-23 graphs, with 192 successful ordinary labelled factors |
| `shared.xz` | One successful corrected factor per selected order-23 graph |
| `core19.g6` through `core22.g6` and matching XZ files | 72 smaller cores at each order with one successful union-of-intervals witness per core |
| `small.xz` and `min5.xz` | Partial exclusions in the hard subfamilies from the two fixed lists in `maps`. The order-23 minimum-degree-five list is filtered first by maximum degree and absence of separating triangles |

For each corrected record the first byte gives $100\lambda$ or 255 for an unresolved case. The next 1,564 bytes are the six matrices of factors in row-major order. With 23 columns, row counts $11,6,5,4,4,4$ and units $2^{-15}$, the products give the PSD matrices used in the verification. The checker adds $2\lambda F$ on an edge, using the exact chord polynomial. For a possible spoke it takes the minimum over the two types. The smaller graphs occupy labels $0,\ldots,n-1$. The last $23-n$ labels are the possible inserted vertices. The input labels encode no preferred positions of the inserted vertices.

The `hinge.py` and `rings.py` files are numerical experiments only. The first uses a finite support for face and pair distributions. Modes 0, 1, 2 and 3 include respectively the basic angular equations, signed convexity at each edge sample, additional inequalities for opposite vertices, and signed convexity with step functions. The second assumes a regular ring at a chosen point and searches harmonic-square completions for the rest. The ring examples cannot rule out irregular links, and missing solver values in the log are inconclusive.

## Regenerating proposals

These are optional procedures for discovery, to be run only in a fresh copy. The supplied factors are authoritative for replay. Use Worldstream with `$HOME/N16/env/py/bin` first on PATH and one OpenBLAS/OMP thread. The area multiplier came from a sampled triangle LP followed by a small, directed relaxation of the constant terms. A regeneration must pass the full continuous check.

~~~sh
bash census/build.sh
(cd maps && python -B build.py ../references/study/zonal)
cd experiments
export PYTHONPATH="$PWD/../maps:$PWD/../references/study/zonal"
ln -s ../maps/zonal23.so zonal23.so
../census/cores -m4c4g 23 1221/32768 raw.g6
for n in 19 20 21 22; do ../census/cores -m4c4g "$n" 17/1000 "raw$n.g6"; done
python -B shares.py
python -B sharedata.py .00015
(cd ../faces && python -B checkstar.py share)
python -B bulk.py new
python -B deepen.py
python -B project.py
python -B sharetest.py new
python -B corecells.py
python -B checkinsert.py new
python -B families.py new
~~~

The last generator uses nine workers in the tested setup. Relaxing the iterations or changing floating-point libraries may change the output. An unsuccessful new fit has no effect on a stored exact witness. In particular the 256- and 288-record replays deliberately reject any missing exclusion. The two harder families have explicitly recorded open cases.
