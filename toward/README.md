# The 63-contact case is sufficient for the reference solution

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

[Arithmetic checker](intact.py) · [Further orbit-38 checks](trigger.py) · [Orbit-38 records](logs/bands) · [Remaining boundary comparisons](logs/intact)

**Theorem.** Assume the hypotheses and verified reductions in this repository. A global minimizer for 23 points whose smallest hull-edge product is at least $542/1024=0.529296875$ is congruent to the [isolated reference solution](../candidate/README.md). In particular this holds if there are 63 contacts at threshold $0.53$. Equivalently a noncongruent global minimizer would have to possess an edge of product strictly below $542/1024$.

A contact is a pair whose product meets the threshold. Only hull edges can be contacts at either of the two thresholds, because the [nonedge bound](../distances/OPPOSITE.md) is strictly below 0.5264. The [classification](../continuation/CLASSIFICATION.md) gives exactly 63 edges. The theorem does not show that a global minimizer has 63 contacts.

## Proof

Use the graph 600 labels. Put $u=1024a$ and $v=1024b$ for the scaled minimum products in orbits 37 and 38. Let $M$ be the maximum eligible score on orbits 39 through 47, with the [same ceilings and priorities](../paired/README.md) as before. The upper endpoint for every edge is 828 in these units. The hypothesis gives the lower endpoint 542. The [level-90 theorem](../paired/logs/check90) covers $u\ge543$ and $v\ge545$.

**First part.** Suppose $542\le u\le543$.

* If $M\le90$, move the small edge of orbit 37 to its representative. Keep all the higher-orbit floors of the 37 trigger at level 90. Lower the floors on orbits 37 and 38 to 542 and require the marked product to be at most 543. The checker uses the original 292-leaf subdivision, reevaluating every witness on its new interval box. It uses 149 replacement witnesses and 143 unchanged witnesses. All splits are checked to be interior. The new smallest certified excess is greater than $7.45\cdot10^{-6}$.
* If $M>90$, move an eligible edge of maximum score to the representative of its orbit $k$. Require the upper bound $T_k+\beta_k-90$ on that product. For $39\le k\le42$ test each of the six possible locations of the original small orbit-37 edge, requiring an upper bound 543. For $43\le k\le47$ even that additional restriction can be dropped. The lower bound 542 holds throughout. The 270 leaves prove all these exclusions.

**Second part.** Suppose $u\ge543$ and $542\le v\le545$.

* If $M\le105$, the first supplemental [orbit-38 tree](triggers.xz) applies. It allows even $v\ge530$. Its 240 leaves use lower bound 543 on orbit 37, upper bound 545 on the marked orbit-38 edge and the higher-orbit floors for score 105.
* If $M>105$, the maximizing edge cannot belong to orbit 39 since $T_{39}+19-105=540<542$. For every remaining orbit $k$ impose the upper bound $T_k+\beta_k-105$ on its representative, keeping the lower bound 543 on orbit 37 and 542 elsewhere. For $k=40,41,42$ check all six images of the small orbit-38 edge under the upper bound 545. For $k=43,\ldots,47$ this last restriction can be dropped. All 48 leaves passed.

Every choice of a representative uses a graph automorphism, with all choices of the other small edge retained when needed. No equality within an orbit is assumed. The two parts and the level-90 theorem cover all cases in the theorem, with the boundary included.

## An extra comparison below the contact threshold

The [second supplemental tree](trigger125.xz) has a separate use. Its 637 leaves exclude $u\ge528$, $510\le v\le530$ when $M\le125$. It is not needed for the theorem above. This is a conditional exclusion only. When applying it one must still cover $M>125$ and the other product ranges.

## Arithmetic and file format

Use `JOBS=8 bash toward/trigger.sh` from the root of the repository after establishing the earlier inputs. The script builds the [angular-metric verifier](../crown/README.md) and checks both trigger trees and all 610 boundary leaves in this folder. The first two archives have a JSON line specifying the score range, orbit-37 floor, full edge table and tree, followed by 5,897 signed 32-bit words per leaf in four byte planes. The trigger decoder recomputes the permitted intervals and asserts the exact stage identifiers.

The [boundary archive](intact.xz) begins with a JSON header. Its two sets of ordinary comparison trees are keyed by $k$ and the position of the original small edge, or $-1$ if that restriction has been dropped. There are 318 ordinary leaves. Each leaf has the original 4,952 words. For the 37 trigger the decoder loads the original tree from the SHA-256-pinned [level-90 archive](../paired/level90.xz). The header gives the paths to the leaves whose coefficients are replaced, using 1 for the low branch and 0 for the high branch. The second array stores the 5,897-word replacements. All coefficient streams are little endian and split into four byte planes. The proof uses the resulting lower bounds over the complete closed domains. Fitted samples and numerical trial values do not exclude any box.
