# Removing 366 additional comparisons by reordering

This is an optional smaller proof of the same candidate implication. It keeps the individual signed witnesses and their original domains unchanged. The main run deliberately replays the larger list so that the individual intermediate theorems remain available.

Assume the [hull classification](../continuation/CLASSIFICATION.md), the [terminal chamber argument](../terminal/CANDIDATE.md) and its local inputs. Use $u,v,M,C_j,T_j$ as defined in the [proof](../PROOF.md). Count the 1,400 terminal signed leaves separately from the 14,470 exterior leaves. The full list has 15,870 entries.

## Reordering

1. First prove all eleven [unconditional floors](../floors/README.md). Check both [direct exterior trees](../outer/README.md) before the score comparisons. Neither uses a score hypothesis. Thus $u>508$ and $v>485$ everywhere still under consideration.
2. On the subset $v\ge510$, prove $M<125$ with the higher-score cases of level 125. At this point no lower bound for $v$ greater than 485 has been assumed outside this subset.
3. Prove $M<150$ everywhere. In the [seven higher-score cases](../beyond/README.md), any leaf with all six lower bounds on orbit 38 at least 510 is already excluded by step 2. At every leaf we may also discard a product interval whose upper endpoint is at most an established **strict** lower bound. The orbit-38 trigger at level 150 now gives $v>510$ and hence $M<125$ globally.
4. Proceed down the [descent table](../descent/README.md). On reaching a bound $M<H$, every product in orbit $j\ge39$ satisfies $1024t>C_j-H$ as long as $H>19$. An eligible edge obeys this by its score. An ineligible edge exceeds $T_j\ge C_j-H$. At a new level the incoming bound applies to each higher case and the new bound to the two subsequent triggers.
5. The final row leaves $M<38$. The nine scores in [the terminal verifier](../terminal/inner.py) are precisely the same. Apply the same strict interval test before retaining a terminal leaf. The proof of the high-width masks and the local comparison are unchanged.

| Signed comparisons | Main run | Smaller argument |
|---|---:|---:|
| Initial floors and outer trees | 6,818 | 6,818 |
| Seven higher-score cases at 150 | 1,121 | 846 |
| Second trigger at 150 | 1,233 | 1,233 |
| Descent | 5,298 | 5,288 |
| Terminal comparisons | 1,400 | 1,319 |
| **Total** | **15,870** | **15,504** |

The 275 savings in the second row consist of 259 applications of step 2 and 16 strict cuts. In particular this shortened proof does not establish the stronger intermediate statement about $M$ on the larger rectangle with $u\ge483$ without first using the outer exclusions.

## Verification

Run `bash verification/short.sh --lists` to reconstruct the count. The [filter](short.py) uses the original decoders. It deletes cases without changing the coefficients or limits of any retained test. Therefore all needed comparisons are already included in the main arithmetic replay. The shortened signed arithmetic can also be run separately with `JOBS=8 bash verification/short.sh`. This calculation by itself does not include the graph enumeration, chamber polynomials or local proof.

The [recorded check](short.log) used `--only-terminal`. It reconstructed the complete shorter schedule and repeated all 1,319 retained terminal comparisons. One vector assessment was inconclusive and the scalar checker proved the positive lower bound. The 14,185 retained exterior entries already occur unchanged in the [full exterior calculation](../descent/complete.sh).
