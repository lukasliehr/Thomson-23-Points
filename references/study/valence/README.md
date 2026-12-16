# Exact degree and triangle bounds

The [one-pole search note](../degrees/README.md) explains the four-class model. Here is the full accounting for its exact checker and a further application at $N=18$. All counts are for a graph defined by $t_{ij}\ge a$. At a global minimizer stationarity follows from smoothness away from the collision set. Use the independent [separation check](../separation/README.md) for the ceiling $b$ on pair products, and the [normalized competitor](../counts/replay.py) for the energy threshold.

| $N$ | $a$ | $b$ | Excluded condition at a vertex | Certified energy strictly above | Evidence |
|---|---:|---:|---|---:|---|
| 17 | .35 | .734 | degree at most 3 | 106.05106504 | [json](N17d3.json) |
| 17 | .35 | .734 | degree at least 7 | 106.06029324 | [json](N17d7.json) |
| 18 | .37 | .744 | degree at most 3 | 120.08833538 | [json](final3.json) |
| 18 | .37 | .744 | degree at least 7 | 120.08582969 | [json](final7.json) |
| 18 | .37 | .744 | degree 4 with no incident triangle | 120.09204100 | [json](link4_0.json) |
| 18 | .37 | .744 | degree 5 with at most 1 incident triangle | 120.09150313 | [json](link5_1.json) |
| 18 | .37 | .744 | degree 6 with at most 3 incident triangles | 120.08742285 | [json](link6_3.json) |

Thus the minimum numbers of incident triangles for $N=18$ are **1, 2 and 4** in degree order. In the planar map these bounds allow at most 3, 3 and 2 incident quadrilaterals respectively. The proof does not assume planarity.

From this directory on the calculation host run

~~~sh
g++ -std=c++20 -O3 ../counts/ref/bern.cpp -o bern
python -B check_degree.py ./bern N17d3.json N17d7.json final3.json final7.json link4_0.json link5_1.json link6_3.json
~~~

## Why the four checks add up

Mark a vertex $P$ and partition the others into classes $A,B$ of sizes $d,n-1-d$. With exact degree $d$, take the neighbors as $A$. For the two tail cases pad a neighborhood of size at most three to three, or select seven neighbors arbitrarily. The unconstrained side of such a split uses the full interval $[-1,b]$. Denote the energy kernel by $f(t)=(2-2t)^{-1/2}$.

At each root use the squared complex harmonic sums described in [degrees](../degrees/README.md). Their matrix factors in the JSON define positive semidefinite forms by multiplication with their transpose. At a pole the extra radial slots distinguish endpoints in $A$, and at ordinary roots they distinguish the pole. Subtract these nonnegative forms from the energy. Also subtract the inner product of the tangent force with a freely weighted sum of tangent projections at each root. The force term vanishes. The four weight polynomials, evaluated on the global rescaled coordinate $(2t+1-b)/(1+b)$, are called r, o, w and s respectively on $P\to A,P\to B,(A\cup B)\to P$ and ordinary directed pairs. A diagonal term of that product equals $\lambda(t)(1+t)f(t)/2$. The remaining radial terms therefore have potential $f(t)(1-(1+t)(\lambda_1(t)+\lambda_2(t))/2)$. Cross terms at each root are subtracted in the corresponding distinct triple. Their angular polynomial is the real part of powers of the complex inner product, with $Q_1=w-uv$.

For a pair of classes $i,j$ put
$$
Z_{ij}(t)=\sum_{\ell}\left[M^\ell_{ij}P_\ell(t)+
   (M^\ell_{ii}+M^\ell_{jj})/(2(n-1))\right].
$$
The sum of these quantities over unordered pairs is half a nonnegative addition-formula sum. Subtract it. The checker uses the following distribution among triples, with a pair always charged exactly once.

* Distribute the radial potential and diagonal angular terms of a pole pair evenly over the $n-2$ triples containing it. Do the same for its $Z_{Pi}$. A share correction for an endpoint in class $i$ has coefficient $-(|B|-1_{i=B})/(n-2)$ when the other endpoint is in $A$, and $(|A|-1_{i=A})/(n-2)$ when it is in $B$. The total is zero.
* Distribute the radial and diagonal angular terms of an ordinary pair over its $n-3$ ordinary triples, together with $-Z_{BB}-h$ for a freely chosen polynomial $h$. Assign $Z_{BB}-Z_{ij}+h$ to the triple containing that pair and the pole. Thus all ordinary triples share a single test.
* For a link bound add $\mu(1_{t\ge a}-s/\binom d2)$ to a $PAA$ triple, with $t$ the product of its two ordinary vertices. This sums to $\mu(T_P-s)\le0$ under the excluded hypothesis $T_P\le s$. The checker requires $\mu\ge0$, splits the interval at $a$ and takes the greater loss of the two closed boxes. The two formulas at the common endpoint cover either designation.

The four multiplicities are $\binom d2,d(n-1-d),\binom{n-1-d}2,\binom{n-1}3$. A constant per box minus its certified loss, multiplied by these counts and summed, is a lower bound. All seven displayed checks had zero additional loss after choosing the constants.

The exact radial polynomials are verified on the chord interval by multiplying through by the positive chord or its cube. Errors in the approximation to $f'$ are multiplied by the sum of absolute Chebyshev coefficients since $|w-uv|\le1$ on realizable triples. The resulting polynomials on three products are checked by the [N16 Bernstein routine](../counts/ref/bern.cpp), with slack rounded down and Gram determinant rounded up. See [check_degree.py](check_degree.py).

The optional [search extension](link_probe.py) adds one nonnegative multiplier to the one-pole program. To regenerate numerical proposals from this directory run `bash link_build.sh`, then for instance `python link_probe.py 6 3 30 1` and `python export.py link6_3_1.npz trial.json`. Check the result independently. Exploratory tests of stronger restrictions such as four triangles at every degree-four point failed to yield certificates. Those restrictions are absent from this proof.
