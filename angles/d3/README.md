# Extra constant for peak

Use [peak.json](../peak.json) with multiplier one, including on all inserted spokes and rim edges. The following gains are independent of any added nonpositive radial slope term. In particular **add 0.01974 per degree-three insertion** with no change in pair polynomials. A stronger combined version follows below. Neither formula applies unchanged to the other angular palettes.

For face $f$ with products $t_i$, let $D$ be its positive determinant square root. Set $A_i=1+2t_i-\sum_jt_j$ and $J_i=A_i/D$. Using the [peak notation](../README.md) write
$$
R_f=\lambda(\Omega_f-4\pi/42)-L-\sum_i\big(B(x(t_i))+H(t_i)J_i\big).
$$
The baseline check here shows $R_f>.000020$ on every face. For selected degrees $d$ the stronger bound for a face at vertex $v$ is
$$
R_f+k_d(\alpha_v-2\pi/d)
+\sum_{e\text{ spoke at }v}(H(t_e)-q_d(t_e))J_e > g_d.
$$
The [degree-three test](check.py) uses $k_3=-.048$, $q_3=H$ and $g_3=.00658$. The domain is the whole Cartesian product of the two spoke intervals $[.680,.808]$ and rim interval $[.358,.516]$ by [the degree-three lemma](../../structure/DELAUNAY.md). In direct variables $u,v,w$ with $w$ the rim product,
$$
 D\,\partial_u\alpha_v=(v-uw)/(1-u^2),\quad
 D\,\partial_v\alpha_v=(u-vw)/(1-v^2),\quad
 D\,\partial_w\alpha_v=-1.
$$
Here the angle subscript denotes the selected corner. The derivative of $\sum_iH(t_i)A_i$ in coordinate $t_j$ is $H'(t_j)A_j+2H(t_j)-\sum_iH(t_i)$.

[The other checks](starcheck.py) use the complete hull-face domain and [the circumference parameterization](../../faces/README.md). Each [record](star.json) gives $g_d,k_d$ and the Chebyshev coefficients for $q_d$, all in units of $10^{-12}$. A null vector retains $H$. The signs of the replacement weights are checked on $[.3122,.808]$. The angular derivative formula is the same as in the main check with the selected angle multiplier increased by $k_d$.

## Summing without double counting

Assign weights $\eta_v\ge0$ to selected vertices and zero elsewhere, with sum at most one on each face. Use the stronger tests with those weights and fill the remaining fraction of each face with the baseline check. All angle deviations cancel at their vertices. At edge $ij$ the net hinge weight on both faces is
$$
(1-\eta_i-\eta_j)H+\eta_iq_{d_i}+\eta_jq_{d_j}\ge0.
$$
Thus the signed hinge sum is nonnegative. Add the following constant to the peak lower bound
$$
.00084+\sum_v\eta_vd_v(g_{d_v}-.000020).
$$
The net increments for degrees 3, 4, 7 and 8 are respectively **.01968, .00004, .00056 and .00920**. Taking weight one on all degree-three vertices and zero elsewhere is valid because they are nonadjacent. A further disjoint vertex may take weight one. For ambiguous insertion locations use a lower bound valid across every permitted choice.

Run `bash angles/d3/replay.sh` after the main angular replay. The scripts use python-flint directed ball arithmetic, on closed intervals with both children required at every subdivision. The numerical scout scripts are optional and play no role in verification.
