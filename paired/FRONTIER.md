# The next candidate range

[Exact remaining boxes](frontier.json) · [Certificate](partial90.xz) · [Arithmetic log](logs/check-partial90) · [Replay](partial.sh)

Continue to write $a,b$ for the minimum products in orbits 37 and 38 on the unique possible triangulation. Set $u=1024a$ and $v=1024b$. As in the [coupled proof](README.md), take the maximum eligible score on orbits 39 through 47. The new comparison is on the rectangle $u\ge543,\ v\ge545$. All higher-score cases above 90 and the entire orbit-38 case are proved. The orbit-37 case has 17 boxes left at this checkpoint.

## Consequence valid even with the open boxes

**Any global minimizer with $u\ge559$ and $v\ge545$ is congruent to the isolated candidate.**

Indeed, if $v\ge561$, use the previous result. Otherwise some orbit-38 edge has scaled product at most 561. If the maximum eligible score exceeds 90, the new higher-score comparisons apply under the weaker floors 543 and 545. In the remaining case move the small orbit-38 edge to its representative. The orbit-38 trigger uses its upper bound 561 and the floors 559 and 545, so this is excluded too. This argument includes equality at $u=559$.

## Exact remaining cover

A noncongruent global minimizer must therefore have at least one of the following properties.

* $u<543$.
* $v<545$.
* $543\le u<559$ and $v\ge545$, with one of the 17 recorded conjunctions after moving a minimum edge of orbit 37 to $(2,6)$.

To prove the last statement, first exclude higher scores above 90. Then use the orbit-37 trigger with $543\le1024t_{2,6}\le559$ and $v\ge545$. Its 254 accepted leaves and 17 unproved boxes cover the whole domain. [partial.py](partial.py) reconstructs the exact intervals by traversing both children of every split. Each negative-one leaf is an unproved box. A negative-one leaf is rejected on every case other than orbit 37. All other leaves are checked exactly as in the coupled proof. For the 38 trigger there are 118 accepted leaves. There are another 377 accepted leaves in the higher-score cases.

In the last bullet the other products are quite restricted. The 17 boxes all require $v\ge587$ and at least four of the five other orbit-37 products to be at least $586/1024$. In fact, in these labels only $(2,6)$ and $(11,21)$ can fall below $586/1024$ in orbit 37. These are the two disjoint diagonals that also occur in the [graph reduction](../continuation/TWO.md). This is a necessary condition in this part of the domain. The other two bullets still require proof, and the number 17 does not measure their difficulty.

The entries of `boxes` are integer pairs of endpoints divided by 1024, indexed by `edge_order` in candidate labels. The arrays `lower` and `upper` are the coordinatewise minima and maxima of these endpoints. The verifier regenerates the JSON byte for byte. Run `JOBS=8 bash paired/partial.sh` after the preceding stages.
