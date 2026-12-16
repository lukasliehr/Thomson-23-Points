# The two formerly open comparisons

The [hull classification](continuation/CLASSIFICATION.md) leaves graph 600. The [terminal theorem](terminal/CANDIDATE.md) reduces its continuous comparison to two lower tests. The last two tests are now covered. See [the proof](PROOF.md) for the argument and [the verification instructions](VERIFICATION.md) for the global replay.

Let $u$ and $v$ be 1,024 times the minimum products in [edge orbits 37 and 38](paired/FRONTIER.md), respectively. The following three cases cover the entire stationary sublevel on graph 600. They use the [individual lower bounds](floors/README.md).

| Case | Conclusion | Witness |
|---|---|---|
| $v\le485$ | Energy exceeds the ceiling | [1,686 initial leaves](outer/logs/prefix) and [1,203 continuation leaves](outer/logs/tails) |
| $v\ge485$, $u\le508$ | Energy exceeds the ceiling | [3,209 leaves](outer/logs/case37) |
| $v\ge485$, $u\ge508$ | A global minimizer is congruent to the isolated reference | [Coupled proof](beyond/README.md) and [descent](descent/README.md) |

At equality the overlapping cases use the same physical products. No untested gap is left between them. The third case includes the reference itself. Its proof reaches the local minimum by a quantitative Gram bound and does not assert a strict energy exclusion of the whole case.
