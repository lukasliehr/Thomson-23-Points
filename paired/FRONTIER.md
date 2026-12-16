# What remains after the graph classification

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

[Graph classification](../continuation/CLASSIFICATION.md) · [Coupled proof](README.md) · [Arithmetic log](logs/check90)

Let $a$ and $b$ be the minimum edge products on the following two orbits in the [reference labeling](../candidate/graph.json).

| Minimum | Orbit | Pairs |
|---|---:|---|
| $a$ | 37 | 2–6, 3–6, 5–21, 6–9, 11–21, 14–21 |
| $b$ | 38 | 0–2, 0–11, 3–7, 4–9, 4–14, 5–7 |

A global minimizer that is not congruent to the isolated reference must satisfy
$$a<543/1024\quad\text{or}\quad b<545/1024.$$
In particular any global minimizer with all 63 edge products at least $545/1024=0.5322265625$ is congruent to the reference. This gives no guarantee that a global minimizer meets that hypothesis.

## How the previous 17 boxes closed

The [earlier partial proof](https://github.com/lukasliehr/Thomson-23-Points/tree/123a810fd7eac7ccf6ef632c0ff9bb84691bbc9e/paired) used 749 leaves and left 17 boxes in the level-90 comparison on orbit 37. The updated level file contains those 749 leaves and 38 additional ones. For the latter the search often chose the center of the angular quadratic correction using products sampled at a constrained numerical configuration. No assertion concerning optimality, stationarity or even exact feasibility of that numerical configuration is needed. The checker reads the dyadic center, recomputes the corrections, verifies positive definiteness on the linear subspace, and compares energy using interval arithmetic.

[The resulting proof](level90.xz) covers all 292 leaves on orbit 37, 118 on orbit 38, and 377 on higher-score cases. The new stage has minimum excess over the ceiling greater than $5.76\cdot10^{-7}$. The decoder accepts no unproved leaves for this file.

## Further work

One sufficient plan is to choose a minimum edge of orbit 37 and exclude $1024a\le543$ on the whole candidate domain. Then exclude $1024b\le545$ assuming all six products in orbit 37 are at least $543/1024$. Each representative is justified by the graph action. Bounds proved only inside the higher rectangle cannot be used unconditionally here. The cost of the missing regions is unknown.

[The later 63-contact result](../toward/README.md) removes every configuration whose 63 edge products are all at least $542/1024$.
