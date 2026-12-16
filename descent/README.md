# One descending pass through the score bounds

[Verifier](descend.py) · [Arithmetic log](proof.log) · [Additional first trigger](../beyond/logs/first125)

This is a shorter proof of the sufficient condition $u\ge508$, $v\ge510$, using the [same notation](../paired/README.md) and the [terminal theorem](../terminal/CANDIDATE.md). It starts at the weakest floors and works back toward the terminal theorem. No contact-count hypothesis is used.

## Why an interval can be checked just once

Suppose we know $M<R$ when the current two floors hold. At the next step it suffices to exclude a maximum in $[L,R]$ to deduce $M<L$. The original proof repeated the entire interval $[L,420]$ each time. The previous higher-score bound continues to apply, because each step raises the floors for both of the weakest orbits or leaves them unchanged. At the first step use $M\le420$.

The following table gives the induction. First check a maximum in the indicated band by moving a maximizing edge to the representative of its orbit. Every row uses the indexed floors at the right endpoint of each original certificate interval. Next, with $M<L$, rule out the first trigger and then the second. Each trigger marks an edge of just one orbit. The second may use the improved first floor.

| $L$ | Floors on entry | Band needed for $M$ | Floors obtained |
|---|---|---|---|
| 125 | 508, 510 | 125 to 420 | 528, 530 |
| 105 | 528, 530 | 105 to 125 | 543, 545 |
| 90 | 543, 545 | 90 to 105 | 559, 561 |
| 74 | 559, 561 | 74 to 90 | 573, 575 |
| 60 | 573, 575 | 60 to 74 | 584, 586 |
| 49 | 584, 586 | 49 to 60 | 595, 597 |
| 38 | 595, 597 | 38 to 49 | 595, 607 |

The second trigger at 49 and the last row use [the earlier single-orbit data](../crown/README.md). Their first floor of 594 is sufficient for checking because the first trigger at 49 gives $u>595$ before they are needed. At 38 there is only a second trigger. The final floors imply both strict lower bounds from [the terminal pair](../terminal/remaining.json), since $595/1024>0.580598595$ and $607/1024>0.591942365$.

## Replay

Run `JOBS=10 bash descent/replay.sh --125`. The decoder checks coverage of the required intervals separately for all nine possible maximizing orbits in every row. It keeps whole comparison trees whenever their lower score is less than the current upper endpoint. Thus the last interval retained may extend beyond the band required.

The [4,499-leaf run](proof.log) starts with the stronger entry floor $u\ge528$ and skips only the first trigger at 125. This smaller run is the default. The [799-leaf run](../beyond/logs/first125) checks precisely that additional trigger. Including it gives 5,298 leaves instead of 6,402, a saving of 1,104. The shorter argument does not require the separate 63-contact or order-statistic calculations. They remain available for reproducing those historical statements.
