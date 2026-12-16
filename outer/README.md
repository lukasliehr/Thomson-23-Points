# The exterior of the two-orbit rectangle

[Verifier](verify.py) · [Prefix log](logs/prefix) · [Continuation log](logs/tails)

Use the [classification](../continuation/CLASSIFICATION.md), the [individual lower bounds](../floors/README.md), and the [coupled result](../beyond/README.md). Write $u$ and $v$ for 1,024 times the minimum products in orbits 37 and 38. The coupled result proves congruence when $u\ge508$ and $v\ge485$. Below, all edge indices are zero-based in the queue labeling, and products are scaled by 1,024.

## Every orbit-38 product exceeds 485

Suppose $v\le485$. Move an edge attaining this minimum to the orbit representative, the image of $(0,2)$ in the reference labeling. The [first tree](blocks/prefix.xz) allows the larger upper endpoint 545 there. All 62 other edges initially use the entire interval $[319,828]$. At a split both children include the cut. In the first tree 1,686 leaves have [verified energy excess](logs/prefix) above $5.79\cdot10^{-6}$. The 280 remaining nodes are all at depth 19.

At each such node keep every inherited restriction, reduce the marked upper endpoint to 485, and impose the [eleven individual floors](../floors/check.log). The [second file](blocks/tails.xz) supplies a complete subdivision for every one of these intersections. All 1,203 continuation leaves have [verified energy excess](logs/tails) greater than $1.42\cdot10^{-6}$. There is no assumption on $u$ beyond the individual floors in that computation. Thus $v>485$.

## The final orbit-37 comparison

Suppose $u\le508$. We have proved $v>485$. Move an orbit-37 edge attaining its minimum to the representative $(2,6)$. The [last tree](blocks/case37.xz) imposes an upper bound of 508 on this one product, a lower bound of 485 on all six images of orbit 38, and the eleven individual floors everywhere. In particular it allows the other five products in orbit 37 to vary independently.

All [3,209 leaves](logs/case37) passed with certified excess greater than $7.62\cdot10^{-7}$. This is a complete tree, with no markers for continuations. Consequently $u>508$. Both sufficient conditions for the [coupled theorem](../beyond/README.md) hold. This finishes the global argument.

## Replay

Run `JOBS=10 bash outer/replay.sh` after the preceding stages. Each archive begins with one JSON line, followed by four byte planes of 4,952 signed words per leaf in the [ordinary format](../link/README.md). An internal node is $[e,m,L,R]$. A zero consumes the next signed record. A one is permitted only at depth 19 of the first tree. It requires a continuation whose exact path is checked, with 1 for the lower child and 0 for the upper child. The verifier derives the continuation boxes from the first tree, and checks their number and order. The higher and lower product conditions use closed endpoints.
