# Remaining mathematical problem

**The global minimizer is not yet identified up to congruence.** The [hull classification](continuation/CLASSIFICATION.md) forces one graph. The [isolated stationary reference](candidate/README.md) is a strict local minimum with energy beginning $203.93019066287853616$. The missing step is to rule out noncongruent global minimizers on the same graph.

Let $X$ be such a competitor. Work in the stationary sublevel $E(X)\le U=203.930190663$ and use the candidate labeling in [graph.json](candidate/graph.json). Set $t_{ij}=x_i\cdot x_j$, with $x_i$ on the unit sphere. Write $a$ and $b$ for the smallest edge products in orbits 37 and 38, respectively. Their [six pairs each](paired/FRONTIER.md) are explicit. Use the scaled coordinates $u=1024a$, $v=1024b$. Let $s_1,s_2$ be the two smallest products among all 63 edges.

## Uniform conditions

All of the following hold simultaneously.

* The convex hull has 42 triangular faces and 63 edges. All products of distinct points are below $.808$, [every hull-edge product is above $400/1024$](floors/README.md), and every nonedge product is below $.5264$.
* The [extended comparison](beyond/README.md) gives $u<528$ or $v<510$. Consequently $400<1024s_1<528$.
* The [earlier order-statistic result](toward/SECOND.md) gives $1024s_2<576$.

The case of 63 contacts at threshold $.53$ is settled. A contact here means a pair with $t_{ij}\ge.53$. The theorem does not prove that the minimizer must have that many contacts.

## Remaining cases

Use the [previous score definition](paired/README.md) on orbits 39 through 47. For an eligible edge of orbit $k$, the score is $T_k+\beta_k-1024t_e$. Write $M$ for the maximum eligible score, with value zero if none is eligible.

The following two cases suffice. Use the [new individual floors](floors/README.md) on the other edges. These imply $M<245$ by taking the maximum of $T_k+\beta_k-L_k$ for $39\le k\le47$. The [latest higher-score proof](beyond/logs/high125) gives the extra restriction in the first case. Also, throughout the cover, $u\ge508$ and $485\le v\le510$ require $M>150$ by [the new orbit-38 proof](beyond/README.md).

| Conditions on $u$ | Conditions on $v$ | Additional necessary condition |
|---|---|---|
| $400<u<528$ | Any | If $u\ge508$ and $v\ge510$, then $M<125$ |
| $u\ge528$ | $400<v<485$ | |
| $u\ge528$ | $485\le v<510$ | $M>150$ by the [next orbit-38 test](beyond/logs/second150) |

In the first row move a smallest orbit-37 edge to $(2,6)$. In either of the last two rows one can move a smallest orbit-38 edge to $(0,2)$. If a different edge is chosen as the score maximizer and moved to its representative, transport the first representative as well or retain every possible location. The symmetries only relabel a configuration. They do not allow different edges in one orbit to be identified numerically.

For an exclusion it suffices to prove $E>U$ in the relevant domain. A separate proof of $E>E(P)$ for the stationary reference $P$, or a proof that the configuration cannot be a global minimum, also suffices. No numerical estimate of the outstanding time follows from the count of these cases.
