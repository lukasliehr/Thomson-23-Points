# Continuing the four-graph proof

[Baseline proof](../DISK.md) · [Coverage data](coverage.json.xz) · [Interval checker](refinement.py)

The baseline is frozen at the [four-triangulations tag](https://github.com/lukasliehr/Thomson-23-Points/tree/four-triangulations). Its partial trees have terminal regions marked false. This directory continues just those regions. Each new stream has the SHA-256 digest of the preceding stream for its graph. This avoids repeating the coefficients of any earlier exclusion.

## Replay

From the repository root on Worldstream with the baseline environment, run

~~~bash
JOBS=8 bash continuation/replay.sh
~~~

This builds the original directed checkers and verifies the extra streams. This includes the final orbit check on graph 486. The result uses the baseline exclusions as inputs. Run `bash parallel.sh` for the whole reduction including these new exclusions. With `--lists` the continuation script checks just the splitting, hashes, permutations and output file. Use the normal mode for the arithmetic.

## Proof of coverage

An edge bit is low if its product is at most $576/1024=9/16$. Classify equality as low, but allow it in both closed children when checking the energy. Each graph uses the 63 edges sorted lexicographically in its **queue labeling**.

1. Parse the [original streams](../rapid/partial/) in the order of the previous verifier. Keep the low/high conjunction at each unproved leaf, in left-to-right order, before quotienting by automorphisms.
2. Process the numbered stage directories in increasing order. Missing graphs have no new exclusions at that stage. Every present stream must have one root per current unproved conjunction. A split chooses a previously unclassified edge, includes both children, and the two children use the low and high restrictions in that order. Require the exact sum of the numbers of binary assignments of the children to agree with the parent.
3. At a new proof leaf call the [packed interval checker](../rapid/README.md) on the actual inherited edge intervals. Only a strictly positive lower-bound excess over the rational energy ceiling closes the leaf. At an unproved leaf retain its entire conjunction for the next stage.
4. Only after the last stage, intersect the remaining disjunction with every checked adjacency automorphism image. Any physical configuration gives a consistent binary assignment, including ties. That assignment must have survived in every labeling. The resulting disjunction is a necessary condition, and its size does not measure continuous volume or computational cost.

The file [coverage.json.xz](coverage.json.xz) is compressed JSON. For each graph the field `edges` gives the queue-label order and `open` gives the low and high bit masks as hexadecimal strings. The [last orbit check](CLASSIFICATION.md) closes the nonempty intersection left by stage 04. The candidate itself, queue 1755, is not tested by these streams. Its separate comparisons remain necessary.

## Byte format

Each stream is compressed with XZ. The first uncompressed line is JSON containing the queue index, parent digest, and the ordered array of trees. A triple consists of edge number, low child and high child at the standard split. A four-entry node contains an edge number, an integer numerator for a split in units of $1/1024$, and both children. Such a node starts a fully certified subtree, decoded by the original dyadic checker. No unresolved children are allowed below it. A JSON null denotes a certified leaf and a JSON false denotes an unproved one. The rest of the stream is a [four-plane array of 4,952 signed integers per proof leaf](../rapid/README.md), in the order of traversal. Numerical optimization and choice of the next subdivision play no role in the validity of this check.
