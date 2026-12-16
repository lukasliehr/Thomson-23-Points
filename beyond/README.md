# Higher-score exclusions below level 90

[Independent verifier](high.py) · [First replay](logs/high105) · [Certificate](blocks/high105.xz)

Use the [candidate graph](../continuation/CLASSIFICATION.md) and [the notation of the joint comparison](../paired/README.md). Let $u$ and $v$ be 1024 times the minimum products in orbits 37 and 38. Let $M$ be the maximum eligible score on orbits 39 through 47, with value zero if none is eligible.

**A global minimizer with $u\ge543$ and $v\ge530$ is congruent to the isolated reference.** There is also a useful implication for a larger domain. Under $u\ge528$ and $v\ge530$, any hypothetical competing minimizer must have $M<105$.

## Proof

Assume first $u\ge528$, $v\ge530$. If $M\ge105$, choose a maximizing eligible edge and move it to the representative of its orbit $k$. The maximum does not exceed 420. For each of the nine orbits the proof covers $[105,150]$ and $[150,420]$. In each interval $[c,d]$, every product of orbit $j\ge39$ obeys
$$1024 t_e\ge\max(319,\min(T_j-1,T_j+\beta_j-d)),$$
and the marked product satisfies $1024t_{e_*}\le T_k+\beta_k-c$. This follows from the score of the marked edge and the same eligibility argument as in the coupled proof. The two assumed floors are invariant before the relabeling.

[The 502 verified leaves](logs/high105) exclude all 18 cases. The smallest certified energy excess over $U$ is greater than $6.74\cdot10^{-6}$. The decoder reconstructs every root from the earlier rational ceilings, and checks that every required interval appears exactly once. It requires both closed children at each split. The ordinary comparison uses the original 4,952 signed integers in four byte planes per leaf.

Now assume the stronger $u\ge543$. If $v\ge545$, apply [level 90](../paired/logs/check90). Otherwise $530\le v<545$ and we just proved $M<105$. This is excluded by the [orbit-38 calculation on scores 90 through 105](../toward/logs/bands). The remaining issue in the rectangle with floors 528 and 530 is orbit 37.

## Replay

From the repository root on Worldstream run `JOBS=10 bash beyond/replay.sh`. This supplementary calculation relies on the preceding proofs in the repository. The main replay also calls it. The numerical fitting algorithm does not participate in verification.
