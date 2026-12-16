# Completing the coupled comparison through level 125

[Independent verifier](high.py) · [First replay](logs/high105) · [Certificate](blocks/high105.xz)

Use the [candidate graph](../continuation/CLASSIFICATION.md) and [the notation of the joint comparison](../paired/README.md). Let $u$ and $v$ be 1024 times the minimum products in orbits 37 and 38. Let $M$ be the maximum eligible score on orbits 39 through 47, with value zero if none is eligible.

**A global minimizer with $u\ge508$ and $v\ge485$ is congruent to the isolated reference.** This holds if all 63 hull-edge products are at least $508/1024=0.49609375$, in particular if all hull edges have length at most one. The [outer argument](../outer/README.md) proves these two lower bounds for every global minimizer.

## Level 105

Assume first $u\ge528$, $v\ge530$. If $M\ge105$, choose a maximizing eligible edge and move it to the representative of its orbit $k$. The maximum does not exceed 420. For each of the nine orbits the proof covers $[105,150]$ and $[150,420]$. In each interval $[c,d]$, every product of orbit $j\ge39$ obeys
$$1024 t_e\ge\max(319,\min(T_j-1,T_j+\beta_j-d)),$$
and the marked product satisfies $1024t_{e_*}\le T_k+\beta_k-c$. This follows from the score of the marked edge and the same eligibility argument as in the coupled proof. The two assumed floors are invariant before the relabeling.

[The 502 verified leaves](logs/high105) exclude all 18 cases. The smallest certified energy excess over $U$ is greater than $6.74\cdot10^{-6}$. The decoder reconstructs every root from the earlier rational ceilings, and checks that every required interval appears exactly once. It requires both closed children at each split. The ordinary comparison uses the original 4,952 signed integers in four byte planes per leaf.

We can therefore assume $M<105$. Use the above floors with $d=105$ in both of the following steps.

1. If $u\le543$, move a smallest orbit-37 edge to the representative. The [375 angular comparisons](logs/first105) cover $528\le u\le543$ with $v\ge530$. The least certified energy excess over $U$ is greater than $3.42\cdot10^{-6}$. The [decoder](first.py) checks every split and recovers the first trigger using the [same floor function](../paired/check.py) as in the coupled proof. Each leaf in the [data](blocks/trigger37-90-105.xz) also contains the 945 words of the [angular correction](../crown/README.md).
2. Thus $u>543$. If $v\le545$, move an orbit-38 edge attaining its minimum to the representative. The [240 earlier comparisons](../toward/logs/bands) apply because $530\le v\le545$.

The remaining case $u>543$, $v>545$ follows from [level 90](../paired/logs/check90). This proves the claimed sufficient condition. The three tests use 1,117 leaves altogether, of which 877 are new beyond the preceding contact and order-statistic results. In each test we relabel one edge and impose only invariant lower bounds on other orbits.

## Level 125

Under $u\ge508$, $v\ge510$ the argument of the first paragraph applies to $[125,150]$ and $[150,420]$. The [1,122 verified leaves](logs/high125) of the [second higher-score calculation](blocks/high125.xz) prove $M<125$ with smallest energy excess greater than $2.47\cdot10^{-6}$.

When $508\le u\le528$, mark a minimum orbit-37 edge and use the higher floors at 125. The [799 new leaves](logs/first125) cover this case in full, with $v\ge510$. The [data](blocks/trigger37-105-125.xz) include the angular corrections, and the least certified excess is greater than $2.96\cdot10^{-6}$.

We are left with $u>528$. For $510\le v\le530$ use $M<125$ and the [637 earlier leaves](../toward/logs/bands) for the corresponding orbit-38 trigger. Otherwise $v>530$, and level 105 finishes the proof.

Any noncongruent global minimizer must therefore have a hull edge with product below $510/1024$. Its squared length exceeds $2-2(510/1024)=257/256$, so the subtended angle exceeds $60^\circ$. This conclusion concerns actual hull edges, independent of the products of nonedges.

## The next orbit-38 test

[Another 1,233 leaves](logs/second150) rule out $u\ge508$, $485\le v\le510$ under $M\le150$. Indeed, move a minimum orbit-38 edge to its representative, keep all six orbit-37 products at least $508/1024$ and use the higher floors at 150. The [archive](blocks/trigger38-125-150.xz) has the same two streams as the first trigger, with the second-trigger formula for the orbit-37 floor. The [verifier](first.py) checks the marked edge, both floors and all splits. The minimum excess is greater than $1.86\cdot10^{-6}$. Configurations with $M>150$ need separate treatment.

## The next higher-score proof

Under $u\ge483$, $v\ge485$, any competing minimizer must have **$M<150$**. Assume otherwise. Relabel a maximizing eligible edge to its orbit representative. Intersect the earlier higher bound at $[150,420]$ with the [independently proved lower endpoints](../floors/README.md). The last two orbits cannot attain this maximum since $734-622<150$ and $734-611<150$. On the first seven possible orbits one may round the lower endpoints outwards to the earlier vector stored in the [verifier](bridge.py).

There are [1,121 new interval leaves](logs/march150) and three branches whose lower endpoints on all twelve weak products already imply $u\ge508$, $v\ge510$. On each such branch the previous higher-score proof gives $M<125$, contradicting the marked score. In [this archive](blocks/march150.xz) a zero consumes one ordinary 4,952-word record and a one is a reference to that previous bound. The checker verifies both lower bounds before accepting a reference. This use of an earlier result does not require either trigger at the new level.

It follows that **$u\ge508$, $v\ge485$ suffice for congruence**. Indeed, $485\le v\le510$ is excluded by the preceding orbit-38 test and $v\ge510$ is covered by level 125. The [two direct comparisons](../outer/README.md) complete the proof.

## Replay

From the repository root on Worldstream run `JOBS=10 bash beyond/replay.sh`. This supplementary calculation relies on the preceding proofs in the repository. The main replay also calls it. The numerical fitting algorithm does not participate in verification.
