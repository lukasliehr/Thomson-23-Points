# A second weak edge is necessary on the candidate graph

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

Let $s_1\le s_2\le\ldots\le s_{63}$ be the hull-edge products in nondecreasing order with multiplicities. Every global minimizer not congruent to the isolated reference would have to satisfy
$$s_1<542/1024,\qquad s_2<576/1024=9/16.$$

The first inequality is the [63-contact theorem](README.md). For the second, argue by contradiction and suppose $1024s_2\ge576$. There is exactly one edge with product below $542/1024$. If this edge belonged to neither orbit 37 nor orbit 38, the [coupled result](../paired/README.md) would already imply congruence, since all products in those two orbits would be at least $576/1024$. Thus the exceptional edge belongs to one of these two orbits. Relabel it to the representative. This uses the verified edge permutation action, without assuming any symmetry of the point configuration.

[The verifier](weak.py) starts with product intervals $[576,828]/1024$ for the other 62 edges. It uses four consecutive closed intervals for the exceptional edge, covering $[319,542]/1024$. The geometric lower bound $.3122$ is strictly above $319/1024$.

| Exceptional product in units of $1/1024$ | Orbit 37 leaves | Orbit 38 leaves |
|---|---:|---:|
| 319 to 440 | 1 | 1 |
| 440 to 480 | 10 | 11 |
| 480 to 510 | 39 | 29 |
| 510 to 542 | 195 | 144 |

All 430 leaves passed the [interval replay](logs/weak) with smallest certified energy excess over $1.89\cdot10^{-7}$. An [additional scalar replay](logs/weak-scalar) of all 430 leaves also passed, with minimum excess over $7.18\cdot10^{-7}$. This excludes the supposition. The argument does not require either of the two smallest products to lie in a particular orbit once the assumption on $s_2$ is removed.

The [data](weak.xz) have one JSON header containing the cases, interval endpoints, other-edge lower bounds, subdivision trees and record count. The array of 4,952 signed integers per leaf has four separate byte planes, in traversal order. The proof uses the ordinary verifier and requires both closed children at each split. Run `JOBS=8 bash toward/trigger.sh` after the preceding stages.

The conclusion leaves open, among other possibilities, exactly 62 contacts at threshold $0.53$ with a second-smallest edge product in $[0.53,0.5625)$.
