# Remaining mathematical problem

**The global minimizer is not yet identified up to congruence.** The [hull classification](continuation/CLASSIFICATION.md) forces one graph. The [isolated stationary reference](candidate/README.md) is a strict local minimum with energy beginning $203.93019066287853616$. The missing step is to rule out noncongruent global minimizers on the same graph.

Let $X$ be such a competitor. Work in the stationary sublevel $E(X)\le U=203.930190663$ and use the candidate labeling in [graph.json](candidate/graph.json). Set $t_{ij}=x_i\cdot x_j$, with $x_i$ on the unit sphere. Write $a$ and $b$ for the smallest edge products in orbits 37 and 38, respectively. Their [six pairs each](paired/FRONTIER.md) are explicit. Use the scaled coordinates $u=1024a$, $v=1024b$. Let $s_1,s_2$ be the two smallest products among all 63 edges.

## Uniform conditions

All of the following hold simultaneously.

* The convex hull has 42 triangular faces and 63 edges. All products of distinct points are below $.808$, [every hull-edge product is above $400/1024$](floors/README.md), and every nonedge product is below $.5264$.
* The [extended comparison](beyond/README.md) and [orbit-38 proof](outer/README.md) give $u<508$ and $v>485$. Consequently $400<1024s_1<508$.
* The [earlier order-statistic result](toward/SECOND.md) gives $1024s_2<576$.

The case of 63 contacts at threshold $.53$ is settled. A contact here means a pair with $t_{ij}\ge.53$. The theorem does not prove that the minimizer must have that many contacts.

## One marked edge suffices

Move the smallest orbit-37 product to the pair $(2,6)$ in the reference labeling. Keep the [individual floors](floors/README.md), raise all six orbit-38 lower endpoints to 485, and impose $1024t_{2,6}\le508$. One complete exclusion on this box suffices. No equality within an orbit is assumed.

Use the [score definition](paired/README.md) on orbits 39 through 47. For an eligible edge of orbit $k$, the score is $T_k+\beta_k-1024t_e$. Write $M$ for the maximum eligible score, with value zero if none is eligible. The individual floors give $M<245$. When $u\ge483$, the [next higher-score proof](beyond/logs/march150) gives $M<150$.

For an exclusion it suffices to prove $E>U$ in the relevant domain. A separate proof of $E>E(P)$ for the stationary reference $P$, or a proof that the configuration cannot be a global minimum, also suffices. No numerical estimate of the outstanding time follows from the count of these cases.
