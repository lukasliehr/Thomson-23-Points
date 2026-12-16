# Proof milestones

## Four triangulations and the second-edge bound

The [graph coverage ledger](families/logs/coverage) accounts for the order-23 census assuming plantri completeness. The compact witnesses exclude 125 of the earlier 129 possibilities. [Complete replay](disk-audit/timed/progress) and [supplementary replay](rapid/logs/second) passed on Worldstream.

The three possible alternatives require two distinct edge products below 0.552734375, one below 0.529296875. At threshold 0.53 there are only 13 possible representatives for a unique exceptional edge across the alternative graphs. The interval filter and [remaining conditions](families/open/) are included. Global optimality is open.

## Continued exclusions on all three alternatives

[Stage 01](continuation/milestones.md) adds 3,584 verified leaves on graphs 486, 800 and 130. The baseline trees are unchanged. The new streams continue only their unresolved portions.

## Three triangulations on two disjoint quadrilaterals

[Stage 02](continuation/TWO.md) eliminates graph 130. The remaining graphs are 600, 800 and 486. Their actual geometric hulls can have at most two quadrilateral facets. The candidate exterior and the two remaining alternatives are open.

## Two triangulations and no flat facets

[Stage 03](continuation/milestones.md#stage-03) excludes graph 800. The actual hull must have 63 edges and 42 triangular facets. The remaining graph numbers are 600 and 486.

## A single hull graph

[The completed graph classification](continuation/CLASSIFICATION.md) excludes graph 486. The last step uses its nontrivial automorphism to reduce 19 surviving conjunctions to 11 representatives. All 43 resulting leaves passed the interval checker. Global optimality and uniqueness still require the candidate exterior argument.

## Two larger certified regions on graph 600

The new [angular metric](crown/README.md) couples the 126 spherical angles and the 63 edge products. [The orbit-38 proof](crown/proof.log) passed on 647 leaves. A further [361 leaves](paired/logs/check49) give a joint improvement of the two lower bounds. See [the precise union of sufficient regions](paired/README.md). Global uniqueness remains open.

## A second coupled step

The new [level-60 certificate](paired/logs/check60) gives sufficient lower bounds $573/1024$ and $575/1024$ for the two smallest orbit products. The checkpoint uses 142 angular-metric leaves on orbit 37, 39 on orbit 38, and 203 more comparisons on the other orbits. This strictly enlarges the level-49 region.

## A competitor requires an edge product strictly below 561/1024

The [level-74 replay](paired/logs/check74) verified 548 more leaves on the only possible graph. The 37 and 38 trigger regions use 194 and 60 leaves, respectively. It follows that if the 63 hull-edge products are all at least $561/1024=0.5478515625$, a global minimizer is congruent to the isolated solution. This is a sufficient condition. No proof that all global minimizers satisfy it is claimed.

## A sharper joint condition and an explicit remaining cover

[The partial level-90 proof](paired/FRONTIER.md) adds 749 checked leaves. It improves the sufficient joint lower bounds to $559/1024$ and $545/1024$. This is an implication for a global minimizer on the candidate graph. Seventeen explicit open boxes remain within the next rectangle, in addition to the parts below that rectangle.

## The full level-90 comparison

The [new replay](paired/logs/check90) covers the 17 previously open boxes with 38 additional leaves. The complete coupled certificate now has 2,080 leaves. A different global minimizer must have a product below $543/1024$ in orbit 37 or below $545/1024$ in orbit 38. [Remaining proof obligations](paired/FRONTIER.md).

## All 63-contact minimizers

[The completed contact theorem](toward/README.md) covers any global minimizer with all edge products at least $542/1024$. It uses the new 240-leaf conditional trigger and 610 additional verified leaves beyond the level-90 result. Another 637 leaves establish a conditional restriction further below the contact threshold. Configurations with one or more weaker edges still need proof.

## A second weak edge

The [430-leaf check](toward/SECOND.md) proves that a noncongruent global minimizer would have to have at least two hull-edge products strictly below $9/16$, including at least one strictly below $542/1024$. The [remaining regions](OPEN.md) are expressed with both of these necessary conditions.

## First extension below the level-90 rectangle

A further [502 interval leaves](beyond/logs/high105) establish $M<105$ under $u\ge528$, $v\ge530$. This completes the [sufficient condition](beyond/README.md) $u\ge543$ and $v\ge530$. A different minimizer must have $u<543$ or $v<530$.

## Complete level 105

The [first trigger](beyond/logs/first105) closes with 375 angular comparisons. Together with the 502 higher-score leaves and the earlier 240 second-trigger leaves this [proves congruence](beyond/README.md) when $u\ge528$, $v\ge530$. The necessary smallest edge product for a distinct minimizer drops below $530/1024$.

## Upper and lower restrictions on the weak edge

The [234-leaf calculation](floors/check.log) improves all eleven orbit minima without assumptions on contact counts. The [1,122 additional higher-score leaves](beyond/logs/high125) complete the condition $u\ge528$, $v\ge510$. A different minimizer must therefore have $380<1024s_1<528$. The condition on the smallest hull edge alone suffices at threshold $0.515625$. The earlier nonedge cap exceeds this threshold, so a count of all pairs above this lower threshold need not give the same criterion.

## Narrowing the admissible range from below

The [720-leaf proof](floors/check.log) replaces the 234-leaf checkpoint. Every hull edge now has product strictly above $400/1024$, and a competitor still requires one below $528/1024$. In particular the maximum higher score is below 245. The [next conditional comparison](beyond/logs/second150) proves that $u\ge508$ and $485\le v\le510$ would require $M>150$.

## Every competing minimizer needs a chord longer than one

All [799 new leaves](beyond/logs/first125) passed. This [completes level 125](beyond/README.md) and forces $u<508$ or $v<510$ for every competitor. Its longest hull edge would have squared length strictly above $257/256$. The [opposite-vertex geometry](floors/HINGES.md) gives further restrictions where a nonedge has product at least $0.46$.

## Two direct exterior tests

The [seven higher-score cases](beyond/logs/march150) use 1,121 new leaves and three references to the previous level. This proves congruence if $u\ge508$, $v\ge485$. A [shorter descending argument](descent/README.md) eliminates 1,104 repeated interval comparisons from the proof through level 125.

## Only one orbit left

The [complete orbit-38 proof](outer/README.md) has 1,686 initial leaves and 1,203 more covering all 280 pending nodes. Therefore $v>485$ for every global minimizer. The [only unresolved condition](OPEN.md) is $u\le508$ on orbit 37.

## Both exterior tests close

The [3,209-leaf comparison](outer/logs/case37) covers the entire remaining case. The [proof overview](PROOF.md) combines the three regions, with 14,470 interval leaves in the part after the terminal reduction. The last step has no unfinished branches. A clean export of [the operative code and certificate tree](https://github.com/lukasliehr/Thomson-23-Points/tree/4536096ad973dddecf3cca77d64c4e58e8be81fc) is the input for the complete verification.

## Shorter candidate verification

The [optional order of the argument](verification/SHORT.md) uses the outer exclusions first and carries the final strict score bound into the terminal inequalities. It drops a further 366 comparisons. Of 15,870 terminal and exterior leaves, 15,504 suffice. The main run preserves the larger set for verification of the separate intermediate statements.

## Complete verification on Worldstream

On 16 December 2026 [all eight stages](verification/run/progress) passed from one clean source export in 1 h 4 min 3 s. The [generated graph streams](verification/run/streams.log) matched all 2,800 recorded stream digests. The proof uses all 400 enumeration partitions. There are no unresolved graph keys or exterior cases beyond the isolated reference. The [proof](PROOF.md) states the conclusion, the reflection distinction and the verification assumptions.
