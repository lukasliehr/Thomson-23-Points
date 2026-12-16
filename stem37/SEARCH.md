# Search notes for orbit 37

The release files contain only signed witnesses, branch covers and arithmetic replay. These notes describe how numerical proposals were found. Neither conditioning nor numerical optimizer convergence enters the proof.

## Center adjustment

The angular penalty at each triangular face is
$$
q(d,r)=r^TWr-2r^TU d+\tfrac12 d^THd,\qquad
d=t-c,\quad r=\alpha(t)-a(c)-J(c)d.
$$
Here $a$ means vertex-sum recentering, $J$ is the differential of the three angles at the reference triangle, and the lift predictor is $J+h$. Thus $U=Wh$ and $H=B+2h^TWh$. For numerical fitting $W=LL^T+10^{-4} I$. Eliminating the 23 sums of free corner variables gives the Schur complement on 63 edge variables. This computation permits an inexpensive spectral shift of $B$ during the optimization. Its numerical result is never itself used as a certificate.

Introduce 63 free shifts $p$ of the edge centers. An occurrence of $p$ below is restricted to that face. Keep the linear predictor fixed during each coordinate transformation. In the original basis the new deviations are $d-p,r-b$ with
$$
b=a(c+p)-a(c)-J(c)p.
$$
In the negative penalty the new linear terms have coefficients
$$
L_d=Hp-2U^Tb,\qquad L_r=2Wb-2Up.
$$
The new constant is $-(p^TL_d+b^TL_r)/2$. The numerical gradient of the reference angles applies the transpose of the vertex mean subtraction and then the face differentials at $c+p$. During export the old correction $h$ becomes $h+J(c)-J(c+p)$. The final signed proposal therefore uses exactly the published angular verifier. See `affine.cpp`, `forward.inc`, `backward.inc` and `advanced.py`.

## Sampling

Each pricing iteration approximates the worst value of every face on a uniform product grid. At local minima the three first and six second finite differences give a local quadratic. Four cycles of coordinate descent on that quadratic, fixing coordinates already at the boundary, propose a point no farther than 0.88 grid steps in each direction. The iteration retains these samples, the grid minima, some additional low grid points, a coarse cube and selected previous points. See `interpolate.py`. The fitted dual is rounded and checked by the ordinary published directed verifier over closed boxes.

## Restarting and encoding

A tree under `mtree/<tag>` has a binary `root` of 63 pairs of little-endian 32-bit integers. Each visited path has a record `n<path>.json` with its proposed split or a null action. A zero bit fixes a higher lower endpoint, and a one bit fixes a lower upper endpoint. The signed leaf is `n<path>.bin`. Internal states keep numerical arrays and optional floating centers solely for resuming a proposal run. The packed file writes the lower child first with the paired header and byte planes. A separate replay reads the header, independently rebuilds each domain using the original baseline and checks every leaf. A name with a lower maximum-score cap must also encode the matching score in its sole case.

The main search drivers progressed from `hybrid.py` through `lite.py` to `steady.py`. The restricted-score driver `capwork.py` imports broad-box proposals only at unchanged splits and explicitly verifies inherited leaves on the changed domains. Numerical inspection tools and trials that change the mathematical objective do not publish witnesses.
