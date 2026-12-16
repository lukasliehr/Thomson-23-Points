# Complete hull exclusions in the 38-graph fullerene queue

> This section records one stage of the proof. [The final argument](../PROOF.md) resolves the cases that remained at this checkpoint.

[Replay results](verified.log) · [Excluded graph relabelings](matched.json) · [Remaining graph6 keys](remaining.g6)

**The checker excludes 20 of the 38 graphs.** Fifteen need one comparison each. Five more use complete binary trees with 4, 4, 9, 13 and 14 leaves. The 59 leaves required 39,227,672 interval nodes in all. The recorded verifier times add to 58.077 CPU seconds on Worldstream, excluding compilation, label matching and numerical search. The minimum displayed lower bound across the admitted graphs is 203.93026584453, on graph 139.

Eighteen graphs remain here, including 486, 600 and 744. The two previous necessary [edge cuts](../alternatives/README.md) still apply to 486 and 744. A count of 18 is specific to this sublist. Exclusions from other methods can overlap these, so use the queue bijections when joining results.

**Scope.** These tests use all 63 edges of the actual triangulated hull, with arbitrary weak edges and flat facets allowed. The graphs have twelve vertices of degree five and eleven of degree six. Each accepted graph is excluded on the entire hull domain specified in [HULL](../HULL.md), [the path estimates](../distances/PATHS.md), [the cycle estimates](../distances/STRONG.md) and [the mixed crossing estimate](../distances/OPPOSITE.md). They leave the candidate open.

## Replay

On Worldstream, run `bash regular/check.sh` from the project root. This requires an x86-64 CPU with AVX-512F, GCC supporting C++20, Python 3 and NumPy. Keep assertions enabled. The compact replay uses only `check.sh`, `compile.sh`, `mesh.py`, `verify.py`, `iv.hpp`, `verify.cpp` and both witness directories. The two graph files needed are [min5.g6](../maps/min5.g6) and [the queue](../next/queues/order23-through-six.g6). Set `N23_BASE` to a directory containing those files at these paths if using a separate copy. The mathematical hypotheses need the original geometry and distance checks.

[mesh.py](mesh.py) matches the queue to the minimum-degree-five list by exact adjacency bijections, checking all entries. Each result in [matched.json](matched.json) records the zero-based queue line followed by the permutation from its vertex labels to those in the minimum-degree-five list. That list uses zero-based indices too. The graph verifier checks that the 42 triangles are all graph triangles and that the vertex links are cycles. Any actual hull triangulation realizing the graph therefore has these exact faces. The opposite pairs across the 63 edges are distinct nonedges, also checked directly.

The edge product interval starts at \([.3122,.808]\). Each nonedge with \(m\) common neighbors has lower endpoint \(2m(.3122)^2/(1+(m-1).808)-1\), or \(-1\) if \(m=0\). The upper endpoint is .5264 for opposite pairs and .460 for the other distance-two pairs. Use .105, −.259, −.690, −.950 at distances three through six, and zero when the length-three path is unique. The checker uses exact adjacency powers and rounds outward to millionths. At each split of a tree, both closed children must pass. If a split imposes a lower bound of at least .528 on one edge, its unique opposite pair may be capped at .498. Indeed a product at least .498 forces the opposite arc to cross exactly one edge by [the first and last crossing argument](../distances/OPPOSITE.md). Uniqueness identifies that edge. The sum would then be at least 1.026, contradicting the mixed bound 1.02552.

## One leaf

Write \(s=t_{ij}=x_i\cdot x_j\), \(f(s)=(2-2s)^{-1/2}\) and \(Z_\ell=F_\ell^\top F_\ell\) for six rectangular factors of ranks at most \(11,6,5,4,4,4\). By the addition formula,
\[
 E \ge -\sum_\ell\operatorname{tr}Z_\ell +\sum_{i<j}g_{ij}(t_{ij}),\qquad
 g_{ij}(s)=f(s)-2\sum_\ell (Z_\ell)_{ij}P_\ell(s).
\]
Each nonedge starts with one univariate \(g_{ij}\). For each oriented corner of each face, let \(s\) be the opposite edge product and \(u,v\) the two radial products. Set \(D=\sqrt{1+2suv-s^2-u^2-v^2}\), \(J_s=(1+s-u-v)/D\), and let \(\alpha\) be the spherical angle at this corner. The basic corner charge is
\[
 \tfrac12g_{ij}(s)+\lambda_k(\alpha-2\pi/d_k)-Q_{ij}(s)J_s
        +\epsilon_{\text{face},ij} B_{ij}(s)
\]
where \(k\) is the corner vertex and \(d_k\) its degree. The angular terms sum to zero. The [convex hinge inequality](../faces/README.md) gives \(J_s+J'_s\ge0\). Both sides receive the same nonnegative \(Q_{ij}\). The signs of \(B_{ij}\) are opposite, with plus on the lexicographically first incident face. Its six coefficients multiply \(T_1,\ldots,T_6\) in \((s-.56)/.26\). The six nonnegative coefficients of \(Q\) multiply \(x^2,x^4\), \(x=(.808-s)/.4958\), and \(((r-s)_+/(r-.3122))^2\) at \(r=.47,.51,.56,.63\).

## A correction linking an edge to its opposite pair

This term keeps the face check three-dimensional. For an edge \(ij\) with opposite vertices \(k,l\), write \(r=t_{kl}\). In the face containing \(k\) put \(p=(u+v)/\sqrt{2+2s}\), \(h=D/\sqrt{1-s^2}\), and use primes for the other face. These are projections on the midpoint direction and absolute projections on the edge-plane normal. The two opposite vertices are on opposite sides in the radial triangulation. Consequently
\[
 p+p'\le\sqrt{2+2r},\qquad h+h'\le\sqrt{2-2r}.
\]
For each edge take \(A,B\ge0\), \(C\) signed, and \(w=y^2(3-2y)\), \(y=\operatorname{clip}((.69-s)/.24,0,1)\). Add to each incident corner
\[
 w\{A(p-.75)-C/2\}+(1-w)B(h-.6).
\]
To the opposite nonedge add
\[
 \min\{A(1.5-\sqrt{2+2r})+C,\;B(1.2-\sqrt{2-2r})\}.
\]
The minimum is bounded above by the convex combination using \(w,1-w\). Adding the two corner terms therefore gives at most zero. Both nonedge alternatives are bounded separately on the entire nonedge interval. The constants .75 and .6 center the search and cancel in the argument. A reusable variation may use any \(w(s)\in[0,1]\). If opposite pairs repeat in another graph family, selecting only one incidence per opposite pair suffices. Any unselected edges must have zero correction.

## Angular covariance

A further optional charge is checked on graph 972. For every vertex make one scalar variable per incident angle and one per incident spoke. Define \(y_f=\alpha_f-\theta_f\) and \(x_e=t_e-\mu_e\). The checker centers the supplied angle offsets \(a_f\) by setting \(\theta_f=a_f+(2\pi-\sum a_f)/d\). Thus \(\sum y_f=0\) holds exactly. From the charge on face \(f\) subtract a local quadratic in \(y_f\) and the two corresponding \(x_e\). The six coefficients multiply \(y^2,x_1^2,x_2^2,2x_1x_2,2yx_1,2yx_2\), with the two edges opposite the cyclically next and last vertices of the sorted triangle. Each local matrix can be indefinite. For each vertex, [verify.py](verify.py) assembles the sum over its entire star, eliminates the last angle by the zero-sum relation, and proves positivity by exact fraction-free elimination. This makes the total subtraction nonnegative before its minus sign. No relation between different edge products in the same graph orbit is assumed.

## Directed arithmetic

The matrices, coefficients, offsets and proposed floors are signed integers in units \(2^{-36}\). A [single-cell file](certs/) is XZ-compressed little-endian 64-bit integers. It contains the graph index, 1,561 basic coefficients (782 factor entries, 23 angles, 378 hinge and 378 signed polynomial entries), optionally 189 opposite coefficients, optionally another 945 covariance entries, and 190 nonedge plus 42 face floors. A [tree](trees/) is XZ-compressed JSON. A node is an edge index, a cut in thousandths, and two children. A leaf consists of the same coefficient and floor arrays. Edges and nonedges are ordered lexicographically.

[iv.hpp](iv.hpp) uses binary64 AVX-512 instructions with explicit upward or downward rounding, including square roots. Assertions check that gradual underflow is enabled and exercise the rounding directions. The verifier is compiled without fast math and with FP contraction disabled. Angles use \(\alpha=\pi/2-\arctan((s-uv)/D)\) or spherical excess \(2\arctan(D/(1+s+u+v))\). Each arctangent uses the half-angle reduction twice, then the first 20 alternating terms at \(|x|\le.42\). The total omitted tail is at most \(4(.42)^{41}/41<2^{-53}\). The checker adds \(2^{-52}\) on both sides. It derives \(\pi\) from \(4\arctan(1)\).

[verify.cpp](verify.cpp) encloses each term and its first derivatives. For the potential derivative it uses Taylor expansion with the third derivative of the potential enclosed on the full panel. For instance, on the face with opposite products \(s,u,v\),
\[
 D\,d\alpha_s=-ds+\frac{v-us}{1-u^2}du+\frac{u-vs}{1-v^2}dv,
 \qquad D\,dD=(uv-s)ds+(vs-u)du+(su-v)dv.
\]
The derivative of the cubic weight in the opposite transfer is \(-25y(1-y)\), including at the clipping endpoints. An inconclusive face determinant enclosure forces subdivision. Only a positive determinant permits the angle formulas. The bounds on each box follow from a centered mean-value estimate. The altitude requirement \(d_f\ge c=.81\) implies
\[
 (1-c^2)D^2-2c^2(1-s)(1-u)(1-v)\ge0,
 \qquad G-c^2\mathbf1\mathbf1^\top\succeq0
\]
where \(G\) is the three-vertex Gram matrix. The first test discards boxes with negative upper endpoint. The second permits subtracting a selected nonnegative multiple of \(v^\top(G-c^2\mathbf1\mathbf1^\top)v\) from a face charge. This expression is affine in the three products, so it only changes the center and derivative bounds. Approximate adjugate columns and derivative ratios propose \(v\) and the multiplier. Validity needs only a real vector and a nonnegative multiplier. The test itself uses directed arithmetic.

A proposed floor may only decrease. A harder box can weaken the threshold for that whole term, and all previously verified boxes retain their validity. Every final energy comparison uses the resulting lower floors and a downward accumulated total. The node limit causes rejection. Each accepted leaf must strictly exceed the exact rational \(203930190663/10^9\). The decimal displays in the log are rounded for readability.

## Search diagnostics

The numerical programs are optional. [search.py](search.py) fits the base comparison, [opp.py](opp.py) adds the opposite transfer, [cov.py](cov.py) fits star forms by a projected eigenvalue shift, and [branch.py](branch.py) selects possible splits. [work.py](work.py) and [rescue.py](rescue.py) only write complete trees. They use low-rank L-BFGS and active sets on the circumradius and two Euclidean face angles. Verification uses direct product coordinates instead. [The direct sweep](sweep.log), [opposite pilot](sweep2.log) and [covariance pilot](cov2.log) are numerical diagnostics. Their finite samples cannot certify any exclusion. Graphs 744 and 486 remained well below the target in this family of relaxations. The more expensive joint moment tests from [the earlier study](../alternatives/README.md) give smaller sampled gaps but also remain unresolved.


An optional [independent numerical diagnostic](spot.py) uses 55-digit arithmetic and numerical differentiation on a representative of each of the three certificate formats. All [126 values and 378 partials](spot.log) were enclosed by the directed code. The diagnostic does not establish coverage. From the project root run `cd regular && python3 spot.py` with mpmath installed. The [scratch search](search.sh) illustrates how to regenerate and check proposals for 145 and 147 using the old lab prerequisites and SciPy. Its [log](sample.log) records the result. The accepted witnesses need neither search program.
