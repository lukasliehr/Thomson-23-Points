# Individual transfers with the bounded odd hinge

This is a second, separate comparison on selected records of [the 5,384-row list](../open-first.g6). The graph keys come from the prior [order-23 queue](../../next/queues/order23-through-six.g6), numbered from zero. The [index file](indices.txt) enumerates only successful records. The verifier checks each graph on the full product intervals. It uses no stage3 fit, search log or solver to decide an exclusion.

**332 of 389 selected records passed.** The 228 selected rows with a nonnegative preliminary margin all passed. In the interval from $-.007$ to zero another 104 of 161 passed. The [57 unresolved rows](unresolved.txt) are the remainder of this selection. They do not describe the rest of the full queue. The earlier individual verifier also accepted 78 of these 332 rows after its arithmetic correction, so the two lists must be combined using their index sets.

[The search log](search.log) records the zero-based key, result, raw proposal, preliminary floor estimate, checked excess or failure marker, numbers of face and pair boxes, search time and verification time. The recorded times sum to about 931 CPU seconds for proposals and 560 for corrected checks. They exclude the initial exploratory arithmetic, bulk scan and repeat replay.

## Replay

Run `bash charges/extended/replay.sh` from the project root on Worldstream with Python 3 and a C++20 compiler supporting the usual IEEE binary64 operations. Set `N23_BASE` to the root of the extracted older lab package if needed. `JOBS` is one to three, default three. The [attachment check](unpack.py) checks unique sorted indices, graph membership and exact stream length. It matches the signed integers in [certs.xz](certs.xz) to the indicated original graph6 strings. The [standalone checker](verify.cpp) then verifies every record. It is compiled with floating-point contraction disabled, without fast-math.

[The standalone replay](replay.log) verified all 332 records in 178 seconds on three workers, using about 513 CPU seconds. Its smallest reported excess above the ceiling exceeded 0.0001585.

The preliminary version of the interval arctangent inherited a Horner-sign error from the first stage3 implementation. This was corrected before the records were accepted. In [box.hpp](box.hpp) each coefficient of the series already has its alternating sign, so Horner's rule adds the square times the preceding value. All records from the preliminary pass were subjected to the corrected test. Only a successful corrected test counts. The earlier **shared** comparison uses Arb and integer Bernstein bounds, independently of this implementation.

## Comparison

Assume the same geometric restrictions as in [the main note](../README.md), with the sharper [mixed crossing](../../distances/OPPOSITE.md), [cycle](../../distances/STRONG.md) and [graph-distance](../../distances/PATHS.md) bounds. Degree-three insertions are absent. Every edge has two common neighbors and the 42 triangles are facial. For the six Gram matrices $Z_l=F_l^TF_l$ on labels, put
$$
g_{ij}(t)=\tfrac12(2-2t)^{-1/2}-\sum_{l=1}^6 (Z_l)_{ij}P_l(t).
$$
Start with $-\sum_l\operatorname{tr}Z_l+2\sum_{ij}\min g_{ij}$ over nonedges only. A nonedge with $m$ common neighbors has lower endpoint $2m(.3122)^2/(1+(m-1).808)-1$. Use upper endpoint .5264 if two common neighbors are adjacent, .460 otherwise when $m>0$. With none, use the distance table, including the zero cap on a unique three-edge path.

For each triangular face, use the sum over its three corners $i$ of
$$
 g_e(t_e)+\sigma_{fe}\sum_{j=1}^{10}\beta_{ej}T_j((t_e-.56)/.26)
 +\lambda_i (\alpha_i-23\pi/63) - H_e(t_e)J_e-G_e(t_e) h(J_e),
 \qquad h(y)=y/(1+10|y|).
$$
Here $e$ is the edge opposite $i$ and $\sigma_{fe}=+1$ on the first incident face in lexicographic vertex order, $-1$ on the second. The two polynomial transfers cancel exactly. The angle offset is $\sum_i\lambda_i\pi(23d_i/63-2)$ added once to the total. The hinge weights $H_e,G_e$ are nonnegative combinations of the [six functions](../../angles/README.md) with knots .808, .808, .47, .51, .56, .63. Both sides of an edge use the same weights. The odd increasing function $h$ preserves nonnegativity of the hinge sum. The Legendre addition formula, the angular sums and convexity therefore give a lower bound on $E$ by adding the 42 face minima and the offset to the starting expression.

The dimension of the extra edge transfer is independent of the number of Legendre orders. Using ten coefficients per edge lets the face residual move more curvature between its two incident faces. The bounded odd term allows an additional slope close to a flat hinge without requiring the same slope when $|J|$ is large.

## Integer record

Each row holds 4,763 little-endian signed 32-bit integers in C array order. The first 3,312 numbers are six $24\times23$ factors in units $2^{-25}$. In units $2^{-28}$ the remaining blocks are 23 angle multipliers, $63\times12$ nonnegative hinge coefficients (first $H$, then $G$ on each edge), $63\times10$ signed transfers, and 42 numerical target values. Targets only guide the search. Edge enumeration uses lexicographic pairs. The factor magnitude check $|a|<2^{26}$ bounds every 24-term integer scalar product below $2^{57}$.

## Interval arithmetic

The proof kernel extends [the stage3 verifier](../../stage3/verify.cpp). Its [elementary arithmetic](box.hpp) pads endpoints by $(|x|+1)2^{-50}$, working in binary64 round-to-nearest. This covers the last rounding of the indicated operations. Addition, multiplication, division by a positive interval and square roots use endpoint formulas. The magnitude and least absolute value give exact endpoints of an absolute-value interval. For arctangent it uses reciprocal reduction if appropriate, followed by two or three half-angle reductions. A checked $|z|<.2$ allows truncation through degree 23 with absolute loss $2\cdot10^{-19}$.

Each triangle is tested in the product coordinates on $[319/1024,828/1024]^3$. Dyadic bisections have exact centers and endpoints under the per-coordinate index limit. Let $A_i=1+t_i-t_j-t_k$, $D^2=1-\sum_i t_i^2+2t_0t_1t_2$, $J_i=A_i/D$. The square root is only used after proving $D^2>.001$ on a box. Otherwise subdivide or reject a box if it violates $g=\det(\operatorname{Gram}-.81^2\mathbf1\mathbf1^T)\ge0$. At an actual hull face this follows by orthogonally projecting away from its normal. On retained boxes the lower estimate may subtract any nonnegative multiple of $g$. Its sign is checked before use.

For the hinge derivatives put $Q_i=H_i+G_i/(1+10|J_i|)^2$ and $R_i=H'_i+G'_i/(1+10|J_i|)$. The contribution from differentiating the **negative** hinge sum with respect to $t_i$, multiplied by $D$, is
$$
 \sum_k Q_k-2Q_i-A_iR_i+
 \left(\sum_s Q_s A_s\right)(t_j t_k-t_i)/D^2
$$
where $j,k$ are the other two indices in the final factor. The angular derivative multiplied by $D$ is
$$
 -\lambda_i A_i/(1+t_i)
 +[(\lambda_j-\lambda_i)(t_k-t_i t_j)+(\lambda_k-\lambda_i)(t_j-t_i t_k)]/(1-t_i^2).
$$
The sum of derivative magnitude bounds times the coordinate radii is deducted from the center lower bound. If a target is missed, a smaller checked bound may be retained and charged in full. Both children of any split must pass. Nonedge minima are checked with derivative signs and a mean-value bound. The final comparison uses the lower endpoint of the sum and the upper endpoint of $203930190663/10^9$.

## Search and replay boundaries

[The optimizer](design.py), [proposal kernel](fit.cpp) and [rounding script](cert.py) are separate. They extend the earlier individual implementation with a second six-term hinge bank and four more Chebyshev coefficients per incidence. The selected rows were drawn from failures of a preliminary score run, using sampled excess at least $-.007$. This was a prioritization rule. No conclusion relies on those scores, including their sign. A record also proved by another method counts only once when taking the union of successes.

To repeat discovery from a scratch copy, set `N23_BASE` to the project root and prepend the Worldstream Python prefix as in the main note. Copy `next/weights.bin` from the project root into the scratch copy. Run `bash build.sh`, extract the first column of `eligible.log` into `selected.txt`, and run `bash run.sh selected.txt batchB` followed by `python3 collect.py`. This is a new proposal search and its numerical results can change. Independent replay of the supplied records uses only the signed integers and the earlier graph keys. The two arctangent identities checked at startup of the standalone binary are a regression test for the fixed sign.
