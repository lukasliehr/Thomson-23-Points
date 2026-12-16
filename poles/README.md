# Universal exclusion of degree three for N23

**Claim.** Every stationary configuration of 23 distinct unit vectors with unordered Coulomb energy $E\le203.930190663$ has minimum degree at least four in every triangulation of its convex hull. In particular this holds for a global minimizer. The same proof excludes several degree-three vertices by marking any one of them.

The [539-byte witness](pole.json) gives the conditional lower bound
$$
 E\ge 203.93398378234889761887.
$$
This eliminates **all** insertion sites on **all** cores of orders 19 through 22. Neither a graph list nor a site search enters this proof. In particular it covers the 181 previously unresolved placements and arbitrary edge choices on the rest of the map.

## Dependencies and replay

Use the following earlier bounds.

* The [separation proof](../anchored/README.md) gives the upper product cap $b=.808$.
* The [covering proof](../faces/README.md) gives supporting-plane distance greater than $c=.81$. Thus every hull edge has product greater than $l=2c^2-1=.3122$, and the radial map tiles the sphere.
* The [area argument in HULL.md §2](../HULL.md) shows that in any 3-cycle the smaller spherical triangle contains at most one label. It uses only covering and separation.
* For ordinary hull faces use the [peak angular inequality](../angles/README.md), with precisely the [peak coefficients](../angles/peak.json). The 36 unmodified faces need only the nonnegative baseline residual. No supplementary degree-three bonus is charged.

After these inputs, run `bash poles/check.sh` with Python 3 and python-flint, with assertions enabled. [Recorded replay](check.log). No plantri, graph-distance bounds, contact threshold, one-pole valence SDP, additional degree estimates, CPU-specific instructions or numerical solver are needed for this step.

## Local geometry

Let $P$ have degree three, with rim vertices $A_1,A_2,A_3$. The faces incident to $P$ are the three $PA_iA_j$. Each rim edge $A_iA_j$ has an exterior face $Q_kA_iA_j$, where $k$ is the remaining index. The union of the three incident faces is one entire side of the rim cycle on the sphere and contains only $P$ in its interior. Since the other side has 19 interior labels, it cannot be a face. In particular no $Q_k$ is the third rim vertex.

**The three $Q_k$ are distinct.** If the same exterior vertex occurred at two rim edges, it would be adjacent to every rim vertex. That vertex and the rim would give an embedded $K_4$ subdividing the sphere into four triangular regions. The rim region not containing the fourth vertex contains precisely $P$. The other three regions together have 18 interior labels. One therefore contains at least two labels. Its complementary side also has at least two labels, namely $P$ and the fourth corner of the $K_4$ outside that region. This contradicts the area lemma. Consequently the six exterior edges $Q_kA_i,Q_kA_j$ are distinct and each is charged by exactly one of the designated exterior faces.

Two coarse interval bounds are sufficient. Use the tangent plane at $P$ and put $p(t)=\sqrt{(1-t)/(1+t)}$, $R=\sqrt{1-c^2}/c$, $r=p(b)$, $m=\arccos(r/R)$. For a face $PA_iA_j$ scale its supporting normal to $P+y$ with $y\perp P$. Then $\|y\|\le R$ and $n_i\cdot y=p(t_i)$ where $t_i=P\cdot A_i$ and $n_i$ is the unit tangent direction of $A_i$. Hence $p(t_i)\le R$. The face angle at $P$ is at most $w_i+w_j$, where $w_i=\arccos(p(t_i)/R)\le m$. The angles around $P$ sum to $2\pi$, giving $\sum_i w_i\ge\pi$ and $w_i\ge\pi-2m$. Thus
$$
 p(t_i)\le R-2r^2/R,\qquad t_i>.68.
$$
Each face angle at $P$ is also at least $2\pi-4m$. Its cosine is at most $\cos(4m)=8(r/R)^4-8(r/R)^2+1<0$. Consequently
$$
 A_i\cdot A_j \le b^2+(1-b^2)\cos(4m)<.56.
$$
[geometry.py](geometry.py) checks the scalar comparisons exactly.

## Replacing the terms on six faces

For a face with products $T=(u,v,w)$, let
$$
 D=\sqrt{1-u^2-v^2-w^2+2uvw},\quad
 J_i=(1+2T_i-\sum_jT_j)/D,\quad
 \Omega=2\arctan\big(D/(1+u+v+w)\big).
$$
Here $u,v$ meet at the pole or the exterior vertex and $w$ lies on the rim. Use the peak parameters $\lambda,L,B,H$, including the $10^{-12}$ scaling. Write $B(t)$ for the peak Chebyshev polynomial without constant term, evaluated at $(t-.56)/.26$. The ordinary residual is
$$
 R_f=\lambda(\Omega-4\pi/42)-L-\sum_i[B(T_i)+H(T_i)J_i]\ge0.
$$

Divide the witness vector `x` by $10^{10}$ and use zero-based indices. Put $k=x_0$ and $h(w)=x_1+x_2z+x_3z^2$ with $z=(.516-w)/.158$. The sign check uses $z\ge-44/158$, nonnegative coefficients and $158x_1\ge44x_2$. Each row in this table starts at $T_1$ of the indicated argument, with no constant term.

| Polynomial | Coefficients | Argument |
|---|---|---|
| $S(t)$ | $x_4,\ldots,x_6$ | $(t-.744)/.064$ |
| $R(t)$ | $x_7,\ldots,x_9$ | $(t-.437)/.079$ |
| $R'(t)$ | $x_{10},\ldots,x_{12}$ | $(t-.437)/.079$ |
| $V(t)$ | $x_{13},\ldots,x_{18}$ | $(t-.56)/.26$ |

Here $R'$ denotes a separate polynomial. In the six special faces replace $H$ on rim edges by $h$ and on spokes by zero. Leave all other hinge weights unchanged. Call the resulting residual $\widetilde R_f$. On the three pole faces [angular.py](angular.py) verifies
$$
 \widetilde R_f+k(\alpha_P-2\pi/3)-S(u)-S(v)-R(w)>.036299
$$
on the entire spoke-and-rim box. On the three exterior faces it proves
$$
 \widetilde R_f-V(u)-V(v)-R'(w)>-.021846
$$
on $u,v\in[l,b]$, $w\in[l,.56]$ with the necessary covering inequality
$D^2\ge 2c^2(1-u)(1-v)(1-w)/(1-c^2)$.

Both checks use Arb enclosures, split boxes in half and require both children. The order $u\le v$ exploits symmetry. Derivatives of the covering constraint suffice to reject infeasible exterior boxes. To bound a residual, a derivative of fixed sign moves that coordinate to the minimizing endpoint on the full box. The remaining coordinate radii times the absolute derivative bounds are deducted. The derivative identities are
$$
 D\partial_i\Omega=-\frac{1+2T_i-\sum_jT_j}{1+T_i},
 \quad D\partial_u\alpha_P=\frac{v-uw}{1-u^2},
 \quad D\partial_v\alpha_P=\frac{u-vw}{1-v^2},
 \quad D\partial_w\alpha_P=-1.
$$
For $J_i$ the program differentiates the whole numerator $\sum_i h_i(T_i)(1+2T_i-\sum_jT_j)$ before dividing by $D$.

Set $C(t)=2B(t)+2L/3$. The modifications give the following extra edge polynomial $D_e$.

| Edge class | Additional term |
|---|---|
| Three spokes | $2S$ |
| Three rim edges | $R+R'$ |
| Six designated exterior edges | $V$ |
| Other edges | 0 |

Every hinge still has the same nonnegative weight on its two faces. Its two signed $J$ terms sum to a nonnegative number, including a flat hinge. The added angle terms at $P$ cancel. Summing all 42 residuals, using the area sum $4\pi$, gives
$$
 \sum_{e\in T}(C(t_e)+D_e(t_e))+G<0,
 \qquad G=3(.036299-.021846)=.043359.
$$

## Six rank-one Legendre forms

Use three vertex classes consisting of $P$, the three $A_i$, and the other 19 vertices. At each order $j=1,\ldots,6$, the corresponding row of `factors` divided by $10^{10}$ supplies a scalar $a_j(v)$ on each class. Let $s$ and $\beta$ be `scale` and `price` in the same units. The verifier requires $s\ge0$. There are 51 remaining edges after the three spokes, three rim edges and six exterior edges. Add $\beta$ to each of those 51 pair terms and subtract $51\beta$ once.

With $e$ the indicator of an edge and $d$ the indicator of a remaining edge, every pair contribution to be bounded below is
$$
 (2-2t)^{-1/2}+e s(C(t)+D_e(t))+d\beta
 -2\sum_{j=1}^6 a_j(i)a_j(k)P_j(t).
$$
The six rows of `lower` in units of $10^{-10}$ give the respective lower bounds. The assigned intervals are closed.

| Pair | Count | Edge range | Nonedge range |
|---|---:|---|---|
| Pole to rim | 3 | $[.68,.808]$ | — |
| Pole to other | 19 | — | $[-1,.808]$ |
| Rim to rim | 3 | $[.3122,.56]$ | — |
| Designated exterior | 6 | $[.3122,.808]$ | — |
| Remaining rim to other | 51 | $[.3122,.808]$ | $[-1,.808]$ |
| Other to other | 171 | $[.3122,.808]$ | $[-1,.808]$ |

[dual.py](dual.py) substitutes $t=1-r^2/2$ and multiplies by the positive chord $r$. Integer square roots enclose the endpoints outwards. Rational Bernstein subdivision proves nonnegativity in all eight interval checks.

The Legendre addition formula gives $\sum_{i,k}a_j(i)a_j(k)P_j(t_{ik})\ge0$ at every order. Thus the original energy satisfies
$$
 E\ge sG-51\beta -\sum_{j,v}a_j(v)^2 + \sum_i n_i\,\mathrm{lower}_i,
$$
where the numeric lower bounds have been divided by $10^{10}$. The exact rational value in [check.log](check.log) exceeds the trial ceiling. This excludes the marked pole and proves the claim without any hypothesis on how many other degree-three poles are present.

The [optional proposal scripts](search/README.md) regenerate this degree-three witness. A separate [supplement](seven/README.md) excludes exactly seven contacts at a degree-eight hull vertex. The main degree-three proof does not use this supplement.
