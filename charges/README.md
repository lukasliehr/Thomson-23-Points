# A shared nonlinear angular correction

**The first pass excludes 3,362 of the 8,746 graph6 rows in the [original order-23 queue](../next/queues/order23-through-six.g6).** The [5,384 remaining rows](open-first.g6) retain the input order. These comparisons cover the whole hull cell for each successful graph. They use the structural results and the distance bounds of the earlier study and make no assumptions about which edges are weak. This result is independent of the later individual fits.

| Core defect | Input | Excluded | Remaining |
|---:|---:|---:|---:|
| 0 | 38 | 0 | 38 |
| 1 | 280 | 20 | 260 |
| 2 | 1,031 | 128 | 903 |
| 3 | 1,980 | 534 | 1,446 |
| 4 | 2,437 | 1,008 | 1,429 |
| 5 | 1,872 | 993 | 879 |
| 6 | 1,108 | 679 | 429 |

The defect is the number of degree-four vertices plus the sum of degrees above six after subtracting six from each. This first shared pass still leaves every originally unresolved fullerene dual. A [further comparison](extended/README.md) uses individual coefficients on selected graphs and certifies 332 more. Of these, 78 also passed the corrected individual pass in the other study, giving 254 additional exclusions when the two individual lists are combined.

## Reproduction

Run `bash charges/replay.sh` from the project root on Worldstream with `PATH=$HOME/N16/env/py/bin:$PATH`. This requires Python with assertions, NumPy, python-flint and the C++20 and AVX-512 toolchain used by [next](../next/README.md). If the older lab package is extracted separately, set `N23_BASE` to that project root. Every build goes in a new scratch directory under charges. The script runs three workers. The ten initial angular checks are also available separately as `python3 charges/pressure.py charges/first.json`. Their logs are [0](first0.log), [1](first1.log) and [2](first2.log).

After those angular checks, `bash charges/replay.sh queue-only` repeats the table generation and all graph tests. The [queue-only repeat](replay.log) rebuilt all three shards and reproduced the survivor file byte-for-byte in 92 seconds of wall time, about 234 CPU seconds. If new floating-point proposals change the output, keep every graph that did not pass. The final byte comparison will report a discrepancy.

## Shared inequality

Let $T$ triangulate the hull as in [HULL](../HULL.md), let $t_e$ be the product at edge $e$ and set $x(t)=(t-.56)/.26$. Choose a color $c_i$ in $\{4,5,6\}$ at every vertex, here the degree $d_i$ clipped to that set. On an oriented face with products $t_0,t_1,t_2$ opposite its three corners, let $\alpha_i$ be the spherical angles and put
$$
 D=\sqrt{1-\sum t_i^2+2t_0t_1t_2},\qquad J_i=(1+t_i-t_j-t_k)/D,\qquad h(y)=\frac{y}{1+10|y|}.
$$
The [new certificate](first.json) proves the following lower bound on every admissible face
$$
 \sum_{i=0}^2\left[\lambda_{c_i}(\alpha_i-2\pi/c_i)
  -H_{c_jc_k}(t_i)J_i-G_{c_jc_k}(t_i)h(J_i)
  -B_{c_jc_k\mid c_i}(x(t_i))\right]>L_{c_0c_1c_2}.
$$
Here $i,j,k$ vary cyclically. The endpoint colors and the triple on the right are sorted. The format is that of [angles](../angles/README.md), with all coefficients divided by $10^{12}$. Each hinge row holds six nonnegative coefficients for $H$ and then six for $G$ in the same truncated quadratic basis. A row of $B$ gives coefficients of $T_1$ through $T_{10}$, without a constant.

The two hinge values at any edge sum to a nonnegative number by the supporting-plane argument. The function $h$ is odd and increasing, so the two transformed values also sum to a nonnegative number. Both sides use exactly the same weights $H,G$. The [interval proof](pressure.py) uses the face coordinates of the original angular proof. The new derivative uses $h'(y)=(1+10|y|)^{-2}$ including at zero. Thus in the partial derivative in $t$ at fixed $J$ the effective weight is $H'+G'/(1+10|J|)$. In the derivative in $J$ it is $H+G/(1+10|J|)^2$.

Sum over faces, using closure of the angles. For edge $ij$ with opposite labels $k,l$ let $C_{ij}$ be the sum of its two incident $B$ terms plus one third of each of the two incident floors $L$. This gives
$$
 \sum_{ij\in T} C_{ij}(t_{ij}) + 2\pi\sum_i\lambda_{c_i}(d_i/c_i-1)<0.
$$
Add this expression to the energy before applying the six labelled Legendre squares. The graph code uses the two common neighbors of a hull edge as the opposite labels, justified by the absence of separating triangles in this queue.

## Degree-ten transfers at the cost of a degree-six table

The [integer table builder](charges.py) writes the existing 36-entry palette format, including the downward-rounded correction for the clipped degrees. It uses $r=\sqrt{2-2t}$ so $x=(22-25r^2)/13$. On each of the 32 chord panels write $r=(a+wz)/d$, $z\in[0,1]$, with integer $a,w,d$. Expand $1+rC(t)$ at a common integer scale. For every power above 13 drop a nonnegative term and replace a negative term $b_jz^j$ by $b_jz^{13}$. Both changes give lower bounds. Convert the resulting polynomial to degree-13 Bernstein coefficients and divide each by the corresponding positive coefficient of $r$. Round down to the usual multiple of $2^{-26}$. The Legendre terms are unmodified. Applying the same generator to the old degree-six record reproduces its table byte-for-byte.

[The build](compile.sh) uses the existing pathcolor generator and verifier from the earlier project. The split into three graph6 shards preserves order. Each graph starts with the existing predictor and uses the iteration setting 92. [The integer acceptance proof](../next/PROOF.md) is unchanged. The solver sees the full degree-ten polynomial when searching. The checker uses only the reduced lower-support tables.

## Discovery

The bounded odd term allows additional weight near a hinge of small signed magnitude without a large cost on the positive side. The floor and transfer coefficients were fitted on six graphs drawn from the old queue. [The numerical fit](enhanced.py) uses the earlier low-degree record as a start and optimizes both the shared coefficients and the labelled Gram factors. The grid and the local [floor polish](roundcash.py) need no correctness assumptions. A separate [ring experiment](ring.py) imposed circulant positive-semidefinite constraints on each root-axis spherical-harmonic component of a cyclic link. These gave little additional progress on the sampled graphs and are absent from the certificate.

To propose a fresh record, use a scratch copy of the search scripts with SciPy installed, `src` set to the absolute N23 project root and BLAS and OMP thread counts one. Run `python3 setup.py`, `python3 enhanced.py h10j 456 10 10 6 10`, `python3 roundcash.py h10j trial.json .000030`, then `python3 pressure.py trial.json`. The accepted record is the one in first.json. The solver and the proposals make no decisions during the angular replay.
