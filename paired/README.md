# Coupled lower bounds on the candidate edges

[Checked levels](levels.json) · [Coverage and arithmetic verifier](check.py) · [Orbit-38 input](../crown/README.md) · [Original chamber](../terminal/CANDIDATE.md)

This calculation starts after [the hull classification](../continuation/CLASSIFICATION.md). Let $a$ and $b$ be the smallest inner products in edge orbits 37 and 38 respectively, in the [candidate labeling](../candidate/graph.json). They are minima of six products each. No symmetry of the point configuration is assumed.

A global minimizer with
$$1024a\ge559,\qquad1024b\ge561$$
is congruent to the isolated candidate. The [replay through level 74](logs/check74) verifies 1,293 additional leaves, 361 at level 49, 384 at level 60 and 548 at level 74. Independently, [the orbit-38 reduction](../crown/proof.log) gives the same conclusion for $a>0.580598595$ and $1024b\ge545$. These two sufficient conditions apply on different rectangles. The two loosest thresholds cannot be combined.

## Proof of the coupled condition

Let $T_p$ be the ceiling of 1024 times the original rational lower boundary on orbit $p$ in the [earlier list](../chamber/open-slabs.json). Thus $T_{37}=595$, $T_{38}=607$. For $p\ge39$ take $\beta_{39}=19$, $\beta_{40}=9$, and zero on orbits 41 through 47. A physical edge in these nine orbits is eligible if $1024t_e\le T_p$. Use the maximum of $T_p+\beta_p-1024t_e$ over eligible edges. Put it at zero if the set is empty. The maximum is at most 420 by the initial edge bounds. For any upper bound $v$ on this maximum, every edge of orbit $p\ge39$ obeys
$$1024t_e\ge\max\{319,\min(T_p-1,T_p+\beta_p-v)\}.$$
Eligibility gives this by the score, and ineligibility is even stronger. These floors are invariant under all verified graph automorphisms.

At level $L$ the two desired floors in units of $1/1024$ are $633-L$ and $635-L$. The first step has $L=49$ and previous index $P=38$. Subsequent steps use the preceding level as $P$. Assume the new lower bounds, then argue as follows.

* If the maximum exceeds $L$, choose one maximizing eligible edge and move it to the representative of its orbit. For each orbit $k=39,\ldots,47$ cover $[L,420]$ by the consecutive closed intervals $[u,v]$ in the data. Use the higher floors displayed above at $v$ and require $1024t_{e_*}\le T_k+\beta_k-u$. Keep both of the new lower bounds on orbits 37 and 38.
* Otherwise use the higher floors at $L$. If $1024a\le633-P$, move a violating edge of orbit 37 to its representative. This is the first trigger. Its verified tree covers both new floors and this upper constraint.
* The remaining case has $1024a>633-P$. At the first step this implies $a>0.580598595$, and $1024b\ge586$ suffices by the orbit-38 input. At a later step test $1024b\le635-P$ by moving an edge of orbit 38 to its representative and using the old lower bound on orbit 37 and the new one on orbit 38. If this test does not occur, both previous floors hold. Apply the previous conclusion.

All numerical comparisons here are closed and include their splitting endpoints. The sufficient conditions above arise by ruling out competitors in the stationary sublevel, except for the use of local uniqueness in the earlier chamber.

## Replay

Run `JOBS=8 bash paired/replay.sh` after the baseline and the orbit-38 input. The [independent decoder](check.py) regenerates every required domain from the stated levels. A level file contains one JSON header and two byte-plane streams, with the [same scalar and angular-metric records](../crown/README.md) as the orbit-38 proof. The first 4,952 words of each witness are mandatory. The additional 945 words occur exactly at a leaf marked 1. Leaf 0 is an ordinary signed comparison. Every other node gives an edge index, a dyadic split numerator, the low child and the high child.

No bound stated here is assumed on a configuration outside the union of the proved rectangles. In particular, proving the hull graph has not established that its coordinates lie in either rectangle.
