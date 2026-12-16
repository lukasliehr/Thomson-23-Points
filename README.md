# The Thomson problem for 23 points

[Proof](PROOF.md) · [Verification guide](VERIFICATION.md) · [Reference coordinates](candidate/reference.txt) · [Final comparisons](outer/README.md) · [Milestones](MILESTONES.md) · [Download verified archives](https://github.com/lukasliehr/Thomson-23-Points/releases/tag/n23-cap-verified)

**[The complete verification passed](verification/run/README.md)** on 16 December 2026 in **1 h 4 min 3 s** on Worldstream. The [clean run](verification/run/progress) included all 400 graph partitions and all eight verification stages. This time measures verification from the code and witnesses. It excludes the preceding search for the witnesses.

The computer-assisted argument gives a unique minimizing configuration on the unit sphere up to orthogonal transformations and relabeling. Its symmetry group is the rotational group $D_3$ of order six. Reflections exchange the two classes modulo proper rotations.

For energy counted over unordered pairs, the result is

$$
203.93019066287853616257
< \min_{x_i\in S^2}\sum_{i<j}\frac1{\|x_i-x_j\|}
<203.93019066287853616258.
$$

The [integer triples](candidate/reference.txt) are normalized row by row to locate the exact solution. The [local proof](candidate/README.md) encloses its stationary representative and proves strict energy growth in a Gram ball.

## How the proof closes

1. A [trivalent-vertex exclusion](poles/README.md) eliminates all insertion cases. Three [degree inequalities](universal/README.md) and an [exhaustive graph computation](stage3/README.md) reduce the search to 5,603 graph keys.
2. [Signed interval comparisons](rapid/README.md) and [the continued proof](continuation/CLASSIFICATION.md) force graph 600. Every minimizing hull is simplicial with twelve degree-five and eleven degree-six vertices.
3. On this graph the [terminal argument](terminal/CANDIDATE.md) gives a sufficient pair of lower bounds. A [descending score comparison](descent/README.md) and [seven higher-score cases](beyond/README.md) relax them. Each orbit is used only to move one marked edge by relabeling.
4. The [two outer exclusions](outer/README.md) establish the relaxed bounds. They finish with 2,889 leaves for orbit 38 and 3,209 for orbit 37. The proof after the terminal reduction checks 14,470 leaves. An [optional reordering](verification/SHORT.md) saves another 366 comparisons across the terminal and exterior steps.

## Run the verification

From a clean source tree in the [documented Worldstream environment](VERIFICATION.md) run

~~~bash
bash check.sh
~~~

This regenerates the graphs and checks the signed witnesses. The proof relies on the bundled plantri 5.8 source and its filters, the stated mathematical lemmas and the arithmetic implementation. The numerical search that discovered the witnesses is unnecessary for verification.

The [case history](MILESTONES.md) records earlier intermediate results. Open-case descriptions in the development notes apply to their respective checkpoints. [The final case table](OPEN.md) supersedes them.

## Supplementary research

[Additional certificates, proposal code and earlier comparison files](SUPPLEMENTS.md) are available on this branch. The [verified release](https://github.com/lukasliehr/Thomson-23-Points/releases/tag/n23-cap-verified) keeps the proof and replay logs together in their original form.
