# Extending the coupled comparison through two higher-score tests

[Independent verifier](high.py) · [First replay](logs/high105) · [Certificate](blocks/high105.xz)

Use the [candidate graph](../continuation/CLASSIFICATION.md) and [the notation of the joint comparison](../paired/README.md). Let $u$ and $v$ be 1024 times the minimum products in orbits 37 and 38. Let $M$ be the maximum eligible score on orbits 39 through 47, with value zero if none is eligible.

**A global minimizer with $u\ge528$ and $v\ge510$ is congruent to the isolated reference.** In particular this holds if all 63 hull-edge products are at least $528/1024=0.515625$. The weak-edge region is still open.

## Level 105

Assume first $u\ge528$, $v\ge530$. If $M\ge105$, choose a maximizing eligible edge and move it to the representative of its orbit $k$. The maximum does not exceed 420. For each of the nine orbits the proof covers $[105,150]$ and $[150,420]$. In each interval $[c,d]$, every product of orbit $j\ge39$ obeys
$$1024 t_e\ge\max(319,\min(T_j-1,T_j+\beta_j-d)),$$
and the marked product satisfies $1024t_{e_*}\le T_k+\beta_k-c$. This follows from the score of the marked edge and the same eligibility argument as in the coupled proof. The two assumed floors are invariant before the relabeling.

[The 502 verified leaves](logs/high105) exclude all 18 cases. The smallest certified energy excess over $U$ is greater than $6.74\cdot10^{-6}$. The decoder reconstructs every root from the earlier rational ceilings, and checks that every required interval appears exactly once. It requires both closed children at each split. The ordinary comparison uses the original 4,952 signed integers in four byte planes per leaf.

We can therefore assume $M<105$. Use the above floors with $d=105$ in both of the following steps.

1. If $u\le543$, move a smallest orbit-37 edge to the representative. The [375 angular comparisons](logs/first105) cover $528\le u\le543$ with $v\ge530$. The least certified energy excess over $U$ is greater than $3.42\cdot10^{-6}$. The [decoder](first.py) checks every split and recovers the first trigger using the [same floor function](../paired/check.py) as in the coupled proof. Each leaf in the [data](blocks/trigger37-90-105.xz) also contains the 945 words of the [angular correction](../crown/README.md).
2. Thus $u>543$. If $v\le545$, move an orbit-38 edge attaining its minimum to the representative. The [240 earlier comparisons](../toward/logs/bands) apply because $530\le v\le545$.

The remaining case $u>543$, $v>545$ follows from [level 90](../paired/logs/check90). This proves the claimed sufficient condition. The three tests use 1,117 leaves altogether, of which 877 are new beyond the preceding contact and order-statistic results. In each test we relabel one edge and impose only invariant lower bounds on other orbits.

## Extending the second bound

Under $u\ge508$, $v\ge510$ the argument of the first paragraph applies to $[125,150]$ and $[150,420]$. The [1,122 verified leaves](logs/high125) of the [second higher-score calculation](blocks/high125.xz) prove $M<125$ with smallest energy excess greater than $2.47\cdot10^{-6}$.

Now impose $u\ge528$, keeping $v\ge510$. The case $v\ge530$ is already proved. For $510\le v\le530$ use $M<125$ and the [637 earlier leaves](../toward/logs/bands) for the corresponding orbit-38 trigger. This proves the stated sufficient condition. For the larger rectangle with $u\ge508$, $v\ge510$ the remaining case has $508\le u<528$ and $M<125$.

## The next orbit-38 test

[Another 1,233 leaves](logs/second150) rule out $u\ge508$, $485\le v\le510$ under $M\le150$. Indeed, move a minimum orbit-38 edge to its representative, keep all six orbit-37 products at least $508/1024$ and use the higher floors at 150. The [archive](blocks/trigger38-125-150.xz) has the same two streams as the first trigger, with the second-trigger formula for the orbit-37 floor. The [verifier](first.py) checks the marked edge, both floors and all splits. The minimum excess is greater than $1.86\cdot10^{-6}$. Configurations with $M>150$ need separate treatment.

## Replay

From the repository root on Worldstream run `JOBS=10 bash beyond/replay.sh`. This supplementary calculation relies on the preceding proofs in the repository. The main replay also calls it. The numerical fitting algorithm does not participate in verification.
