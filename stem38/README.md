# Further orbit-38 exclusions for the candidate graph

[Signed witnesses](records/) · [Independent replay](verify.py) · [Replay logs](prooflogs/)

Use the candidate graph and the score definition of [the coupled comparison](../paired/README.md). Write $u$ and $v$ for 1024 times the minimum products in orbits 37 and 38. Let $M$ be the largest eligible score on orbits 39 through 47, with value zero when no edge qualifies.

The [first record](../beyond/blocks/trigger38-125-150.xz) is part of the main proof. The [second record](records/trigger38-150-180.xz) is supplementary. For each completed row, simultaneous satisfaction of the three indicated conditions is impossible for a global minimizer.

| Floor on $u$ | Closed interval for $v$ | Ceiling on $M$ | Leaves | Certified excess over $U$, rounded down | CPU seconds |
|---:|---|---:|---:|---:|---:|
| 508 | [485,510] | 150 | 1,233 | 0.00000186418 | 325.27 |
| 483 | [455,485] | 180 | 1,334 | 0.00000941288 | 337.36 |

For a row with score endpoints $a,b$, take a minimum-product edge in orbit 38 and relabel it to the representative. The six edges in this orbit have products at least $(635-b)/1024$. The representative has product at most $(635-a)/1024$. The other six products in orbit 37 have the lower bound $(633-a)/1024$. For each remaining orbit $k$, eligibility and $M\le b$ imply the lower bound
$$
1024t_e\ge\max\{319,\min(T_k-1,T_k+\beta_k-b)\}.
$$
All these lower restrictions are invariant under the relabeling. The edge products within an orbit can differ.

The checker regenerates this entire root table via [the paired verifier](../paired/check.py), tests the representative and the two main floors, and checks both closed children at every split. Each leaf uses [the verified angular and pair comparisons](../crown/README.md). Its bound proves energy above $U=203.930190663$. No optimizer participates in the replay. Cases where $u$ is smaller or $M$ larger need independent arguments.

In a copy of the repository on Worldstream, after verifying the preceding inputs, run

~~~bash
JOBS=6 bash stem38/replay.sh "$PWD/beyond/blocks/trigger38-125-150.xz" "$PWD/stem38/records/trigger38-150-180.xz"
~~~

For a different location of this directory set N23_BASE to the absolute path of the proof repository. The archive uses the [two coefficient streams](../paired/README.md) with one case in the header, indexed by orbit 38 and the two score endpoints. Only a complete tree passes the default command.
