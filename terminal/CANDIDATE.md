# Candidate reduction on the full hull domain

[Remaining comparisons](remaining.json) · [Full replay](check.sh) · [Orbit-wise checks](inner.py) · [Local proof](upper.py)

Under [the original hull hypotheses](../HULL.md), assume the candidate triangulation in [its chart labeling](../targets/hull-600.json). Any noncongruent global minimizer in this triangulation must satisfy at least one of the lower tests in [remaining.json](remaining.json), after a verified relabeling. Products on **all** hull edges may initially go down to 0.3122. The reduction of the candidate exterior requires no assumption that all 63 edges are contacts.

Each record uses the same conventions as [the preceding 17 comparisons](../chamber/open-slabs.json). An integer in the field `boundary_e9` is divided by $10^9$ and the comparison includes equality. An obligation applies to the single representative shown. Any edge in the orbit can be moved to that representative. Other products in an orbit need not be equal.

## Derivation

Let $\tau_p$ be the exact decimal center for pair orbit $p$ in [graph.json](../candidate/graph.json). There are eleven edge orbits, numbered 37 through 47. Let $b_p$ be the rational boundary of the earlier lower test on orbit $p$. We consider a hypothetical minimizer for which **every image** of each remaining test fails. [inner.py](inner.py) checks the queue labeling against the full candidate adjacency matrix, compares the older slab data against the archived chart, and verifies all permutation images of the edge orbits.

### Deriving lower bounds on the other orbits

For each remaining lower test its failure implies $t_e>b_p\ge\tau_p-0.033$ on the whole orbit. Use $\lfloor1024(\tau_p-0.033)\rfloor/1024$ as the lower endpoint in the interval tests.

The complementary orbits are 39 through 47. For any one of these, set $T_p=\lceil1024 b_p\rceil$. Call edge $e$ eligible if $1024t_e\le T_{p(e)}$. To rule out all eligible edges, give orbit 39 a priority of nineteen units and orbit 40 a priority of nine units, $\beta_{39}=19$, $\beta_{40}=9$, and set $\beta_p=0$ on orbits 41 through 47. If there is any eligible edge, choose one maximizing the score
$$m=T_{p(e)}+\beta_{p(e)}-1024t_e$$
among eligible edges, including ties. Relabel it to the representative of its orbit $k$. The priority is a computational convenience and is applied only to eligible edges. It makes the narrower bands on the other orbits coincide with an earlier calculation.

For $k=39$ one has $19\le m\le420$ with closed bands at $19,29,44,67,100,150,420$. For $k=40$ one has $9\le m\le420$ and the closed bands have endpoints $9,20,42,60,100,150,420$. For the other choices one has $0\le m\le420$ and the endpoints are $0,3,10,32,76,420$. The upper limits follow from $1024t_e\ge319$. For the band $[a,b]$ containing the maximum, impose
$$1024t_{e_*}\le T_k+\beta_k-a.$$
For every edge of orbits 41 through 47 impose $1024t_e\ge\max(319,T_{p(e)}-b)$. For every edge of orbit $p=39$ or $40$ impose
$$1024t_e\ge\max(319,\min(T_p-1,T_p+\beta_p-b)).$$
An eligible edge obeys the bound from its score. Ineligible edges certainly meet these lower bounds, since $1024t_e>T_{p(e)}$. All hypotheses preceding the choice of representative are invariant under the group. Other edge intervals retain the stated restrictions, with upper endpoint $828/1024$.
The [signed leaf witnesses](inner.xz) bound the energy strictly above $U$ on every such case. A node either provides a comparison or requires both closed children at a dyadic split. The verifier applies the original [link comparison](../link/README.md) with the actual domain endpoints of the leaf. The proof transfers no unstated lower bounds into any case. This excludes every eligible edge and gives $t_e>\tau_{p(e)}-0.033$ throughout the graph.

### Deriving the upper bounds

With these lower endpoints on all edges, six more direct comparisons suffice. They individually test $1024t_e\ge h_p$ on the indicated orbit representative without assumptions on other upper deviations. Define $w_p$ by the new widths below and take $h_p=\lfloor1024(\tau_p+w_p)\rfloor$. The strict energy comparisons imply $t_e<h_p/1024\le\tau_p+w_p$ on all their images.

| Orbit | 37 | 38 | 39 | 40 | 41 | 42 |
|---|---:|---:|---:|---:|---:|---:|
| $w_p$ | .100 | .100 | .106 | .093 | .066 | .066 |
| $h_p$ | 730 | 742 | 767 | 783 | 777 | 778 |

For orbits 43 through 47 use the unrestricted cap 0.808, so $w_p=0.808-\tau_p$.

### Local comparison with every upper width enlarged

The [new local certificate](upper.xz) and [Arb verification](upper.py) extend the [previous chamber proof](../chamber/README.md) using the same two-face expressions, angle equations, and shared positive matrix from [the endgame](../endgame/README.md). Every edge is above 0.56 under the local lower conditions. The checker recomputes the original comparison on the $[-0.033,0.033]^5$ deviation cubes. It also recomputes the nonedge bounds and the allowance for the uncanceled linear terms over the larger region.

On each of the eleven representative hinges, each slot may independently be original or high. A high slot with edge $e$ of orbit $p$ takes the closed interval $[0.033,w_p]$ for $d_e=t_e-\tau_p$ and uses $z_e=(d_e-0.033)/(w_p-0.033)$. The verification covers all $11(2^5-1)=341$ additional masks. Classify an edge at the common endpoint consistently across its occurrences.

The first new transfer subtracts a **quadratic polynomial** in $z_e$ from every high slot, with coefficients in units of $10^{-12}$. For each edge orbit and each coefficient separately, the sum over its slots, weighted by the sizes of the central hinge orbits, is exactly zero. After averaging over all label permutations, each slot visits every physical edge in its orbit equally often, so these quadratic transfers cancel on the actual configuration. The second transfer is the same signed face transfer as in the previous chamber proof. It uses a high triggering edge, a power of its normalized coordinate and a deviation of another edge in the same face. With the verified trivial face stabilizers, the three incidence signs sum to zero. This argument permits arbitrary differences between products in an orbit.

Each transferred local expression minus the earlier floor and its original linear part is checked by the eighth-order Taylor arithmetic and sums-of-squares residual bound of the endgame. Every new mask has a strictly positive residual. Thus the original chamber inequality is retained,
$$
E(Y)-0.0053\sum_{i<j}(t_{ij}(Y)-\tau_{ij})^2>203.92985167234725.
$$
At $E\le U$ this puts the unordered Gram distance below 0.253. Including the center errors leaves it strictly below the [certified local radius](../candidate/README.md) of 0.37. The putative minimizer is congruent to the isolated solution.

The conclusion is a sufficient list of exterior tests. The proof imposes the derived bounds only on the complement of the remaining lower tests. An exclusion attempt for any one of those tests must start on the full hull domain unless other valid restrictions apply independently.
