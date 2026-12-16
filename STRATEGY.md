# A route to a small computer-assisted proof for 23 charges

> Historical checkpoint. See the [final proof](PROOF.md) and [current verification instructions](VERIFICATION.md) for the complete argument.

See [the follow-up](DAY.md) for completed full orders, new inequalities, refined intervals and measured timings. The calculations below describe the initial study.

**Recommendation.** Work with triangulations of the actual convex hull. Eliminate a whole triangulation, including every compatible set of weak edges, in one comparison whenever possible. The [hull reduction](HULL.md), [universal edge polynomial](faces/README.md) and [local comparison](candidate/README.md) are proved. The number of difficult triangulations and the cost of the last comparisons are open. I would test the difficult end of the search before committing to a complete run.

## 1. What transfers from 15, 16 and 18

I used the nonformal proof arguments at the linked revisions. I did not repeat the three historic full verifications. Here and below the energy counts unordered pairs on the unit sphere.

| Case | Contact cutoff | Product cap | Key global reduction | Main list | Late comparison |
|---|---:|---:|---|---:|---|
| [15](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/twelve/PROOF.md) | .20 | .701 | Mark the crossing four-cliques, erase their diagonals, reconstruct disks with closed stars and excluded small patterns | 250,732 | Seven special keys, including the candidate |
| [16](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/PROOF.md) | .30 | .717 | Pay for crossing geometry in an energy bound, impose 4-connectivity, use affine face and degree counts | 53,790 after 68,205 complete keys | 25 special keys including the candidate, then a quadratic penalty |
| [18](https://github.com/lukasliehr/Thomson-18-Points/blob/df53ccf91e3eb253ad31dd84a2e85274766072ff/AnalyticArguments/PROOF.md) | .37 | .744 | Prove 3-connectivity and at most five quadrilaterals, complete and reverse-delete, test nine pair histograms | 2,612,771 after the histograms | 3,503 after the first pass, 70 after splitting, 15 in the last joint comparison |

The list sizes refer to different stages. They are useful for planning verification and do not compare the underlying numbers of local minima.

**The first saving is logical.** Give collisions infinite energy and exhibit a finite trial. A global minimizer exists, is collision free, has energy at most the trial ceiling and satisfies
$$
 G_i=\sum_{j\ne i} f'(t_{ij})(x_j-t_{ij}x_i)=0,\qquad
 t_{ij}=x_i\cdot x_j,\quad f(t)=(2-2t)^{-1/2},\quad f'=f^3 .
$$
A bound may add $G_i\cdot V_i(X)$ with a freely selected vector field. At a marked pair $x,y$ this gives
$$
 (1+t)f(t)+\sum_z\big[(y\cdot z-t x\cdot z)f'(x\cdot z)
 +(x\cdot z-t y\cdot z)f'(y\cdot z)\big]=0.
$$
This is particularly valuable when a marked pair is unusually close. It also explains why an unconditioned energy estimate may be much weaker than a stationary one.

**The second saving is to share one inequality across many graphs.** For a root $i$, use the complex tangent coordinates $\zeta_i(j)$ of the other points. Squaring a linear combination of $\zeta_i(j)^k$ times radial features produces a three-point inequality whose cross term depends on the three products via a polynomial recurrence. Its feasible domain includes the zero Gram determinant. Separating features on the two sides of a contact threshold lets the same inequality count wedges and triangles. If $m,T_3,W_2$ count edges, triangles and wedges, the counts of triples with respectively $3,2,1,0$ edges are
$$
 T_3,\quad W_2-3T_3,\quad (N-2)m-2W_2+3T_3,\quad \binom N3-(N-2)m+W_2-T_3.
$$
This turns certified losses by triple type into graph inequalities. At 18 the same mechanism assigns different polynomial shares to a pair according to the other two edges of the triple. Their multiplicities depend only on whether the pair is an edge, the sum of endpoint degrees and their common-neighbor count. One small table screens many maps.

**The third saving comes after labeling.** Given pair intervals, take $Z_\ell=R_\ell^T R_\ell$. The addition formula gives
$$
 E\ \ge\ -\sum_\ell \operatorname{tr}Z_\ell
 +\sum_{i<j}\min_{t\in I_{ij}}\left[f(t)-2\sum_\ell (Z_\ell)_{ij}P_\ell(t)\right].
$$
The PSD matrices distinguish all labels and each minimum needs only one real variable. A floating-point solver proposes factors. The exact checker proves the polynomial inequalities on chord intervals. Every split covers both children. At 18 a further spectral bound uses the rank-three Gram constraint, which ordinary pair positivity does not enforce.

**The last saving is to merge the hard cases.** The [15-point endgame](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/twelve/TOP.md) uses 2,922,165 ordinary and 4,022,952 ordered leaves in the candidate trees alone. At 16 there were 96 candidate inequalities. At 18 one labelled penalized three-point comparison handled the candidate and fourteen deletions together. It proved Gram distance below .0311 inside a local radius .0865. The 23-point graph has exactly six permutations, all realized by its isolated local solution. Earlier at 15 and 16 the graph groups were twice as large as the geometric groups. A proof must allow different products in the same graph orbit until uniqueness is proved.

## 2. First build the smallest useful global index

For 23 the stationary three-point checks give the [global lower bound and counts](structure/README.md). At $.53$ they still permit 13 missing edges, faces of length seven, and degrees 3 and 7. A direct enlargement of the 18-point deletion tree is unattractive. In contrast the [exposed-edge and area arguments](HULL.md) give the following index.

* Generate a simple 4-connected sphere triangulation $C$ of order $n=19,\ldots,23$ and maximum degree eight.
* The remaining $23-n$ labels have degree three in the full hull. Every allowed choice comes from inserting them into edge-disjoint triangular faces of $C$. Do not choose those faces yet.
* The original $.53$ contact graph is a subgraph of that full hull. Keep the weak edges implicit. The contact geometry, angular identities, and convexity conditions always apply where their hypotheses have been established.

The [degree table](census/degrees.csv) is a complete **count** from plantri 5.8, up to relabeling and reflection, subject to the generator and plugin. It is not a complete energy calculation. Here $s=\sum_v(d_v-6)_+$ in the core.

| $n$ | Insertions | All cores | $s=0$ | $s=1$ | $s=2$ | Maximum degree at most 7 |
|---:|---:|---:|---:|---:|---:|---:|
| 19 | 4 | 1,788,526 | 536 | 5,945 | 36,708 | 268,303 |
| 20 | 3 | 8,051,023 | 820 | 10,595 | 76,795 | 920,548 |
| 21 | 2 | 36,356,611 | 1,174 | 18,337 | 152,665 | 3,150,948 |
| 22 | 1 | 164,728,376 | 1,735 | 30,718 | 293,277 | 10,789,970 |
| 23 | 0 | 748,415,022 | 2,418 | 50,193 | 542,018 | 36,908,150 |

This gives **959,339,558 core inputs** before feasibility filters. A core can encode numerous insertions and contact choices. For the census the plugin rejects an intermediate degree greater than eight plus the number of vertices still to insert. Each allowed extension can lower an existing degree by at most one per new vertex. At final order it checks the actual degrees. Summing the 131 runs took about 2,267 CPU seconds on Worldstream. The exact graph count is not needed for any of the analytic conclusions.

For a final coverage proof one can duplicate the enumeration by the contraction and splitting argument in section 10 of the [18-point proof](https://github.com/lukasliehr/Thomson-18-Points/blob/df53ccf91e3eb253ad31dd84a2e85274766072ff/AnalyticArguments/PROOF.md). Start at the octahedron. Split a vertex along two nonconsecutive neighbors in its induced cycle. In reverse there is a contractible edge in no induced four-cycle, by the minimal disk argument. Retain all 4-connected intermediate types unless a pruning rule is proved for those moves. In particular do **not** impose maximum degree eight at intermediate orders for this alternative recursion. Deduplicate using full adjacency strings. To make canonical generation independently checkable, root at a directed triangular face and use the orientation to order links. Minimize the resulting full adjacency encoding over all starts and both orientations. Comparing the complete encodings suffices. Counts or digests alone cannot justify a dropped record.

## 3. The first energy pass covers all insertions and weak edges at once

Use the [universal polynomial](faces/README.md) with $x=(t-.56)/.26$ and $\lambda\ge0$. Define
$$
 L_{ij}(t,e)=f(t)+2\lambda e F(x)-2\sum_{\ell=1}^6 (Z_\ell)_{ij}P_\ell(t),
$$
where $e$ encodes **full hull** incidence. The proved area inequality is $2\sum_{ij\in T}F(x(t_{ij}))<0$. Subtract the traces and sum the following independent minima.

| Pair | Value of $e$ | Allowed product |
|---|---:|---|
| Core edge | 1 | $[.3122,.808]$ |
| Core nonedge, no common core neighbors | 0 | $[-1,.338]$ |
| Core nonedge, one common core neighbor | 0 | $[-1,.515]$ |
| Core nonedge, two or more | 0 | $[-1,.53]$ |
| Two added labels | 0 | $[-1,.517]$ |
| Added label and core label | 0 or 1 | Minimum of the two bounds on $[-1,.517]$ with $e=0$ and $[.680,.808]$ with $e=1$ |

For a nonedge having $m>0$ common neighbors also intersect with $t\ge2m(.3122)^2/(1+(m-1).808)-1$. Indeed the sum of its endpoints has dot product at least $2m(.3122)$ with the sum of their common neighbors. Cauchy–Schwarz gives the bound. Taking $\min(m,4)$ weakens it safely. An added vertex cannot become a common neighbor of two nonadjacent core vertices, since all its neighbors are corners of the same triangle. This is what makes the core nonedge rows valid uniformly.

The final row takes the lower of two functions on disjoint intervals. It even allows inconsistent decisions across different pairs. The resulting lower bound remains valid for every actual insertion. No enumeration of face placements, weak-edge subsets or orientation choices is needed at this step. The [checker for smaller cores](experiments/checkinsert.py) implements the union literally by concatenating Bernstein tables.

### What the test has actually done

The direct factors in the research package are checked with integer arithmetic. The sample uses single plantri residues at each size and seeded subsampling within each residue. This is a feasibility test with a reproducible selection bias, not a random estimate of the number of unresolved cores.

| Inputs | Exact exclusions | Scope |
|---|---:|---|
| 256 sampled 23-vertex cores, no area term | 192 | Whole hull cells |
| The same 256, degree-six area correction | **256** | Whole hull cells, no branching |
| 72 sampled cores of each of orders 19, 20, 21, 22 | **288 of 288** | All compatible insertions simultaneously |
| All 2,418 degree-4–6 triangulations at order 23 | 537 | All compatible weak edges |
| All 1,893 4-connected triangulations at order 23 of minimum degree five and maximum degree at most eight | 612 | All compatible weak edges |
| The 45 degree-5–6 triangulations within the preceding families | **0** | All compatible weak edges |

On the 256, the successful values of $\lambda$ were $.45$ for 239, $.65$ for 13, and $.23$ for four. The smallest checked margin exceeded $.0000352$. The overall improvement compares the two implemented searches, whose iteration budgets differ. There is no assertion that the other 64 pair-only programs are infeasible. The last three rows overlap. The results are deliberately recorded for a hard family as well as a favorable sample. Do not extrapolate 544 successful checks to a billion cases.

If every hull edge is known to be a $.53$ contact, the separate [narrower tests](maps/README.md) exclude 2,014 of 2,418 and 1,859 of 2,070 on their respective lists. On the 45 fullerene duals, seven are removed by this narrower pair pass. An additional one is removed by angles. These results have different hypotheses from the broad hull pass. A still tighter hypothetical gap eliminates 44 out of 45. There is no proof of that gap and it is unnecessary in this route.

### Why use a generated proof instead of storing one factor per core?

The six factor matrices here have 34 rows and 23 columns altogether, with signed two-byte entries. One raw factor per core would cost about 1.50 TB before splitting. A final compact replay should generate each graph, reconstruct factors by a fixed numerical recipe, round, and run the integer test. Accept only if it passes. Keep a sparse exception list with full graph keys, alternative weights, factors or the next proof instruction. The optimizer is outside the trusted calculation even when it runs during verification. A separate direct version can store the exception data and stream bulk records in shards. Writing out all successful bulk factors is unnecessary for the compact version.

## 4. Improve the first pass before scaling up

The next goal is to reduce the population of nearly regular cores. The small parameter $n_4+s$ gives a sensible order for stress tests. Across all five sizes, only 8,588 cores have $n_4+s\le2$, 48,564 have it at most three, and 225,455 have it at most four. These are counts, not structural bounds. Run this end of the distribution first.

**Keep the cost of choosing faces, without branching on them.** For a fixed collection of matrices compute the baseline using ordinary core edge intervals and the nonspoke interval for every added-to-core pair. For each permissible face $f$ and added label $i$, compute the change $D_{if}$ on replacing its three radial terms by spoke minima and its three boundary terms by rim minima on $[.358,.516]$. For the spokes one can use the stronger mean bound by adding $\eta(.766-t)$ with $\eta\ge0$ to each affected spoke. The sum is nonpositive. Charge boundary changes only once. The proved edge-disjointness makes these increments additive for a true choice. Now add a lower bound for
$$
 \min\sum_{i,f} D_{if}z_{if},\qquad \sum_f z_{if}=1,\quad
 \sum_{i,f\ni e}z_{if}\le 1,\quad z_{if}\ge0 .
$$
A feasible rational dual suffices. Explicitly, take nonnegative edge prices $p_e$ and numbers $a_i\le D_{if}+\sum_{e\in f}p_e$ for every admissible $f$. Add $\sum_i a_i-\sum_e p_e$. Extra incidence caps at vertices follow from [the deletion lemma](HULL.md). This removes a source of combinatorial duplication. The 288 checked smaller examples used the simpler independent minima.

**Keep the cost of weak edges in the same way.** For a fixed full hull, baseline all edges at $[.53,.808]$. Each weak alternative replaces that interval by $[.3122,.53]$. The change is a known scalar per edge. A crude valid correction is the sum of the 13 most negative changes, padded by zeros. A stronger one uses the dual graph. Every weak set is a matching plus at most three further edges. Thus an upper bound on the saving is a maximum weight matching bound plus the three largest positive savings, with repeated charges allowed in this upper bound. Nonnegative dual vertex prices covering all dual edge weights already suffice. Bound the total independently by the 13-term rule and take the better estimate. A sharper joint linear program allows a matching variable and an exception variable per edge, constrains their sum by one, and imposes $3\le d_v-\sum_{e\ni v}w_e\le7$. These are safe relaxations, with all equalities of threshold products retained by closed intervals. Do not sum two corrections which have charged the same interval replacement.

**Reuse geometry across many maps.** The universal polynomial is the first member of a larger family. A small bank of such polynomials can be fitted on the failure lists, then checked once. A more discriminating version assigns a weight $\lambda_d$ per vertex degree to $\alpha-2\pi/d$, and a nonnegative $H_{de}(t)$ per endpoint degree pair to the signed hinge term. The lower bound on each triangle then depends on only three degrees and three scalar products. A prechecked table of face constants and edge polynomials can be summed on each graph before a labelled solve. Using the same coefficient on both sides of each hinge is essential. The global angular certificate for degrees 9 and 10 and the universal edge polynomial are working examples of this principle.

## 5. What to do with the hard graphs

The [graph 744 test](maps/README.md) is the decisive diagnostic. Its rational pair distributions have expected energy below $203.910084723764$ and PSD Legendre matrices at **every degree**, even with tighter pair intervals. Thus increasing just the degree cannot close that unsplit cell by the pair-only formula. A single angular witness at the weaker $.53/.816$ contact bounds proves $E>203.93440326323945$. There is no physical counterexample here. The distributions need not have a joint realization.

For the next comparisons use arbitrary polynomial transfers $p_{Fe}$ on each face-edge incidence. Add them in the faces and subtract them from the corresponding pair terms. In the faces also add $\lambda_i(\alpha_i-2\pi/d_i)$ and subtract $q_e(t_e)J_e$ with $q_e\ge0$. In the full hull formulation use the three-variable parameterization of [the face proof](faces/README.md). Enforce feasible intervals, angle closure and convexity together. One may strengthen the hinge charge using any odd nondecreasing function of $J$ at a fixed product, because $J+J'\ge0$ implies $h(J)+h(J')\ge0$. No monotonicity in the product is needed. The numerical [hinge pilot](experiments/hinge.py) on graph 744 at 15/65 samples per edge/nonedge reduced the sampled deficit from .12131 to .01997. At 20/85 samples the latter deficit was .03128. These are guidance for the search only. The broad 744 hull cell remains open.

When adjacent face marginals disagree, keep the full pair of triangles at selected edges. For oriented edge $ij$ with product $s$ and opposite labels $k,l$, set
$$
 a_k=t_{ik},\quad b_k=(t_{jk}-s a_k)/\sqrt{1-s^2},\quad
 h_k=\sqrt{1-a_k^2-b_k^2}.
$$
The opposite-product identity
$$
 t_{kl}=a_k a_l+b_k b_l-h_k h_l
$$
is exact. Include weighted differences of functions of these two expressions, or verify a five-variable inequality with the correct number of uses of each edge and opposite pair. Introduce these only at offending edges. This enforces orientation and rank three where pair and triangle marginals are too weak. The [rigidity proof](candidate/README.md) already verifies the sign logic on the candidate. A second source of strength is the signed stationary force correction, especially on nearly feasible flips.

**The first four tests I would run are** the whole broad hull cells 744 and 486, the candidate with its weakest orbit on the weak side of $.53$, and the penalized candidate after proving all its edges are contacts. The [initial closed pair intervals and 43-input charts](targets/README.md) are included for all three graphs. Indexing uses [min5.g6](maps/min5.g6), starting at zero. The candidate is 600. On the all-contact graph 486 the degree-six angular pilot went from a sampled surplus .00201 to a deficit .00265 on grid refinement. This makes it a better diagnostic than another easy graph. On the candidate at 18/80 samples and with the true approximate atoms included, the degree-six pair relaxation had deficit .11201 and the angular one .01833. The order-eight angular estimate was almost unchanged. These results argue for selective two-face constraints, stationarity and splitting. They do not predict a short final tree.

## 6. The endpoint and a complete fallback

For a fixed labeling of the candidate hull, all modeled nonedges have product below $.53$, in particular opposite vertices across a shared edge. Use the existing [22 half-space tests](candidate/open-slabs.json) on the 11 edge orbits. This cover works even if a hull edge might be weak, as long as each exterior proof actually uses the broader domain. The [existing narrowing cuts](candidate/README.md) require their own lower edge bounds and cannot yet be used on that broader domain. For a violated direction send an extreme member of its orbit to the representative. Only interval-preserving permutations are used. The competitor need not have any symmetry.

An attractive alternative is one penalized bound on a domain containing the candidate and troublesome nearby cells. Let $g$ list unordered products and $\|\tau-g(P)\|<10^{-6}$ for the isolated local solution $P$. It suffices to prove
$$
 E(X)-\frac1{5000}\|g(X)-\tau\|^2
 \ >\ 203.93016328447998 .
$$
Indeed the right side equals $U-.36999^2/5000$. A minimizer then has $\|g(X)-g(P)\|<.37$. The [local comparison](candidate/README.md) proves uniqueness. This is the precise analogue of the joint 18-point comparison, with a much larger permissible deficit.

**Finite fallback.** On a fixed oriented triangulation one can use just 43 continuous inputs. Choose an initial triangular face, then walk a spanning tree of the face adjacency graph. Use its three products and two new ones whenever a new label appears. All other products are computed. With one overall reflection fixed the new vertex is
$$
 x_k=a_k x_i+b_k\frac{x_j-sx_i}{\sqrt{1-s^2}}
      \ \pm h_k\frac{x_i\times x_j}{\sqrt{1-s^2}},
$$
with sign prescribed by the orientation. There are $3+2(23-3)=43$ inputs. The determinant on actual faces is bounded away from zero by the covering and chord bounds. In particular $D^2=2d_f^2(1-t)(1-u)(1-v)/(1-d_f^2)$ and $h_k^2=D^2/(1-s^2)$. This allows certified interval intersections before taking square roots. The remaining 20 hull edges and all other pairs give consistency and energy tests. Split the most sensitive input if a comparison is inconclusive, with a fair longest-side schedule as fallback. Verify interval nonintersection, a nonzero force component, energy above an enclosed trial, or inclusion in a checked local neighborhood. Keep only the reason and any needed coefficients at the leaf.

There is a conditional termination guarantee. Use a sequence of outward trial ceilings converging to the local energy if the fixed $U$ is insufficient. Work on closed supersets, retaining equality at thresholds. If the proposed solution really is uniquely optimal, an infinite unresolved branch of shrinking boxes would give an actual normalized limiting tuple of energy at most $E(P)$, hence a relabeling of $P$. Test all compatible relabelings when near the local region. Equivalently, on hull inputs the 63 known products of $P$ above $.61359$ must be exactly the 63 modeled edges since all nonedges are at most $.53$. The local neighborhood is open around those copies, so sufficiently small boxes must have closed. This gives a completeness argument under the proposed theorem, without any useful running-time estimate. The 43-dimensional fallback should be reserved for a short list.

## 7. Assessment

I have high confidence in the **validity of the reduction and a route to exhaustive coverage**. The crucial observation is that even the choice of inserted faces can disappear from most first-pass energy comparisons. A small final CAP depends on the cost of the remaining nearly regular maps and the candidate. No successful unsplit certificate for those cells or reliable overall runtime follows from the present work. I would require verified results on the four hard tests above and a survivor histogram over $n_4+s\le4$ before forecasting the final computation.
