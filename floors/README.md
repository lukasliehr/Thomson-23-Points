# Unconditional lower bounds for the 63 hull edges

Assume the [hull classification](../continuation/CLASSIFICATION.md) and its input bounds. Label a global minimizer by the [candidate graph](../candidate/graph.json). For **each physical edge** of orbit $k$, the product $t$ of its endpoints satisfies $1024t>L_k$ with the following numerators.

| $k$ | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $L_k$ | 400 | 400 | 410 | 438 | 432 | 456 | 494 | 552 | 570 | 622 | 611 |

In particular the least edge product exceeds $400/1024=0.390625$. Every edge in orbits 44 through 47 is a contact at threshold $0.53$. These bounds still allow missing contacts in other orbits.

## Successive exclusions

Initialize every numerator at 319 using $t>0.3122$. All upper endpoints can be 828 because $t<0.808$. Suppose the current floor vector has been proved and a new stage proposes to raise entry $k$ to $H$. If an edge of this orbit violates the proposed strict bound, transport it to the representative by an automorphism of the graph. Every other edge retains its orbit and hence its previous floor. This step only relabels the points. The realization need have no geometric symmetry.

A stage lists eleven lower endpoints, each at most the corresponding already established floor. The representative receives upper endpoint $H$. The [checker](check.py) reconstructs these closed intervals in the queue labeling, using the [verified orbit action](../terminal/candidate_check.py). Every interior node splits one product interval at a strictly internal dyadic value and must prove both closed children. Each leaf proves that the energy exceeds $203.930190663$ by the existing [interval comparison](../crown/README.md), either with or without the angular quadratic term. Consequently the larger floor holds on the entire orbit. The argument starts at the geometric bound and never requires a lower bound on any count of contacts.

## Replay

From the repository root run `JOBS=4 bash floors/check.sh`. The [arithmetic log](check.log) records 720 leaves with minimum certified excess greater than $2.10\cdot10^{-6}$. Setting `SCALAR=1` uses the scalar verifier alone. The program builds the existing verifiers in fresh temporary space and removes that space after replay.

The [archive](floors.xz) decompresses to one JSON line followed by four byte planes of little-endian signed 32-bit words. Each stage is $[k,H,L,\text{tree}]$, where $L$ lists the eleven allowed lower endpoints. An internal node is $[e,m,\text{low},\text{high}]$ with queue edge index $e$ and cut numerator $m$. A leaf 0 consumes 4,952 words and a leaf 1 consumes 5,897 words, in depth-first order with the low child first. The proof uses the unmodified arithmetic kernels. No proposal optimization runs during replay.

A [geometric consequence](HINGES.md) controls all five edge products adjacent to a large nonedge.
