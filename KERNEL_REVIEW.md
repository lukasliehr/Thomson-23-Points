# Review of the scalar, eight-lane and angular kernels

This review covers the arithmetic used for graph 600 in `link/box.hpp`, `link/verify.cpp`, `rapid/interval8.hpp`, `rapid/octets.hpp`, `crown/metric.hpp`, `crown/metric.cpp` and `crown/metric8.inc`. The argument assumes the geometric inputs on the hull, the nonedges and the angle sums. Those inputs need their own proofs.

## Determinants and the multiplier

For a cyclic triple $i,j,k$, put
$$
q_i=t_jt_k-t_i,\quad a_i=1+t_i-t_j-t_k,\quad D^2=1-\sum_i t_i^2+2t_0t_1t_2.
$$
Write the box center and radii as $c,r$. Expanding $D^2(c+e)-D^2(c)$ gives the three linear terms $2q_i(c)e_i$, the pure squares $-e_i^2$, the three terms $2c_i e_j e_k$ and the triple product $2e_0e_1e_2$. Taking absolute values yields precisely the vector radius. The scalar derivative bound $2\sum_i r_i\sup|q_i|$ is another valid enclosure.

There is a separate check on the whole initial cube. The Gram determinant is concave in each coordinate separately, so a minimum occurs at a corner. For $l=319/1024$ and $h=828/1024$ the four distinct corner values are $(1-l)^2(1+2l)$, $(1-h)(1+h-2l^2)$, $(1-l)(1+l-2h^2)$ and $(1-h)^2(1+2h)$. The smallest is the third, $2865120/2^{30}>.0026$. Thus the angles are differentiable even on the portions of the product boxes subsequently removed by the supporting-plane test. Centers used in the angular quadratic can be outside this cube and receive their own determinant test.

For $b=.81^2$, $s_i=t_i-b$ and $u=1-b$, the necessary supporting-plane constraint is
$$
G=u(u^2-\sum_i s_i^2)+2s_0s_1s_2\ge0,\qquad
\partial_i G=2(s_js_k-us_i).
$$
A strictly negative upper endpoint excludes a box. For every $\nu\ge0$, the expression $f-\nu G$ is a lower bound for $f$ on the retained physical domain. Its centered enclosure can therefore be used even if an ordinary floating-point calculation suggested $\nu$. The vector implementation compares all such lower endpoints with the zero-multiplier endpoint. The accepted bound is the one actually enclosed even when a trial target was unattainable.

## Face differentiation

Let $\alpha_i$ be the spherical angle opposite edge $i$. Differentiating the arccosine of the projected dot product gives
$$
D\partial_i\alpha_i=-1,\qquad D\partial_i\alpha_j=-q_k/(1-t_i^2).
$$
Consequently,
$$
D\partial_i\sum_\ell\lambda_\ell\alpha_\ell=
-\lambda_i a_i/(1+t_i)
-\big[(\lambda_j-\lambda_i)q_k+(\lambda_k-\lambda_i)q_j\big]/(1-t_i^2).
$$
The vector and scalar versions use these equivalent signs. The common angle coefficient is evaluated against the area $\sum_i\alpha_i-\pi$, and the constants agree because $3(23\pi/63)=\pi+4\pi/42$.

For the hinge terms write $J_i=a_i/D$, $w_i=(1+10|J_i|)^{-1}$ and $K_i=H_i+G_iw_i^2$, where $G_i$ denotes the second hinge weight. The function $J\mapsto J/(1+10|J|)$ has derivative $(1+10|J|)^{-2}$ including at zero. Thus
$$
D\partial_i\left[-\sum_j(H_j+G_jw_j)J_j\right]
=\sum_jK_j-2K_i-(H_i'+G_i'w_i)a_i+
q_i\sum_jK_ja_j/D^2.
$$
The opposite transfer uses the clipped coordinate $y=\operatorname{clip}((.69-t_i)/.24,0,1)$, giving $\partial_i[y^2(3-2y)]=-25y(1-y)$ even at the clipping endpoints. For $p=(t_j+t_k)/\sqrt{2+2t_i}$ and $h=D/\sqrt{1-t_i^2}$ one has $\partial_i p=-p/(2+2t_i)$ and $\partial_l h=h(q_l/D^2+\mathbf{1}_{l=i}t_i/(1-t_i^2))$. Each characteristic sign appears in both implementations.

## Angular quadratic

The recentered angle deviations sum to zero at each vertex. Elimination of the last corner at each vertex identifies this subspace with 103 free angle coordinates. The remaining 63 coordinates are shared edge deviations. With $L_f$ taking these coordinates to the residual vector in face $f$, and $E_f$ selecting its edges, the matrix checked by the kernel is
$$
 Q=\sum_f\big[2L_f^TW_f L_f+E_f^TB_f E_f\big].
$$
The expression removed from the total is half the corresponding quadratic form. The derivative of the subtraction on a face is $-2(\nabla R)^TW_fR-B_f d$. The residual is enclosed throughout its box by adding the radius bound for its three first derivatives to its center value.

The initial Cholesky solve need only propose a finite square matrix $P$. The checker encloses every entry of $P^TQP$ and proves its diagonal lower bounds strictly exceed the sums of the off-diagonal magnitudes. The enclosed real matrix is symmetric, so this gives strict positivity, which also implies $P$ has trivial nullspace. The congruence then proves $Q$ positive definite.

## Arithmetic and traversal

* A coefficient product in the integer Gram factors has magnitude below $2^{52}$. Each sum has 24 terms, hence magnitude below $2^{57}$. Conversion and dyadic rescaling are enclosed by the scalar padding. The transfer sign is applied only after checking the strict $2^{30}$ bound on its integer coefficient.
* Every positive-left interval multiply in the vector expressions has nonnegative first factor. Denominators are positive on the lanes used to accept boxes. A lane with inconclusive $D^2$ uses dummy denominators and cannot accept an energy bound. Its physical impossibility or both of its children must be accounted for.
* Three half-angle reductions and a checked reduced argument below $.2$ permit the odd arctangent expansion through degree 23. The absolute tail before rescaling is at most $.2^{25}/25<2\cdot10^{-19}$.
* On an axis the initial center and radius have denominator $2^{11}$. The index starts at 1 and at least doubles at each split. The test against $2^{28}$ allows at most 29 halvings on that axis, so all split points have denominator at most $2^{40}$. These positive unit-scale dyadics are exactly representable.
* The finite lower sentinel $-10^{30}$ is below any admissible face value. Center products are multiples of $2^{-28}$, so a strictly positive center Gram determinant is at least $2^{-84}$. The center restriction $.3<c<.82$ and shifts bounded by 32 give predictor entries below $1.4\cdot10^{13}$ in absolute value. Edge deviations are below $.52$ and the recentered angles are bounded by a few multiples of $\pi$. Therefore each residual has magnitude below $2.2\cdot10^{13}$. Entries of $W$ have magnitude at most 8, giving $|R^TWR|<3.5\cdot10^{28}$. The remaining terms are far smaller with $D^2>.001$, unit-scale products, bounded degree-ten transfers and integer factor bounds.
* Trial thresholds, branch priorities and the local stopping tolerance influence how finely the domain is subdivided. The accepted value always comes from a proved lower endpoint, and the final total is compared strictly to the outward upper endpoint of the rational ceiling.

The [optional cross-checks](audit/README.md) independently reconstruct the angular matrices, differentiate complete face expressions on sampled boxes and recheck selected narrow margins with the scalar kernel.
