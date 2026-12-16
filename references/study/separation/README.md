# Pair separation and common neighbors

All claims concern stationary configurations of distinct unit vectors in three dimensions. Write $t_{ij}=x_i\cdot x_j$, $f(t)=(2-2t)^{-1/2}$ and $E=\sum_{i<j}f(t_{ij})$. The following energy ceilings hold for minimizers by the explicit competitors in this folder. The competitors themselves need no stationarity assumption.

| $N$ | Assumption | Conclusion for every pair | Initial cutoff from energy alone |
|---:|---:|---:|---:|
| 17 | $E\le 106.05040484$ | $t_{ij}<0.734$ | $0.82$ |
| 18 | $E\le 120.08446745$ | $t_{ij}<0.744$ | $0.824$ |

A contact means $t_{ij}\ge\theta$. A pair in a listed **closed interval** must have at least one common contact. Each row is a separate choice of threshold.

| $N$ | $\theta$ | Interval |
|---:|---:|---:|
| 17 | .33 | [−.14, .55] |
| 17 | .35 | [−.10, .53] |
| 17 | .36 | [−.07, .51] |
| 17 | .37 | [−.04, .50] |
| 17 | .39 | [.01, .47] |
| 17 | .40 | [.035, .45] |
| 17 | .43 | [.16, .36] |
| 18 | .35 | [−.12, .58] |
| 18 | .36 | [−.10, .57] |
| 18 | .37 | [−.08, .56] |
| 18 | .39 | [−.04, .55] |

For $N=18$ and $\theta=.37$, the additional marked and unmarked three-point checks extend the interval requiring a common contact to **[−.18, .60]**. They also give **at least two common contacts for $t_{ij}\in[.25,.45]$**. This follows by ruling out exactly one and using the no-common-contact result above. These restrictions leave the global classification of configurations open.

## Replaying the pair bounds

Run from this directory. The first command uses only the Python standard library. The second runs a single threshold with its prerequisite bounds.

```sh
python3 check.py
python3 -c 'import check; check.replay(18,"cert18.json","gap18_370.json")'
```

The pair method follows the [N15 marked-pair proof](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/AnalyticArguments/analytic_arguments.tex#L383-L442) and the [N16 stationary checker and derivation](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/stationary). The files `univariate.py`, `kernel.py` and `cone.py` use the corresponding N16 arithmetic and search code. This adaptation changes the point counts and adds interpolation and projection bounds.

1. Normalize each nonzero integer row of `pN.json` exactly. For each dot product, bound its denominator by the integer square root of the product of squared norms, rounded down for nonnegative numerators and up otherwise. An integer square root then bounds the reciprocal chord from above.
2. The initial minorant $h=\sum h_lP_l$ has $h_l\ge0$ for $l>0$, and $h+g\le f$ above the initial cutoff, $h\le f$ everywhere. A pair at the cutoff would give $E\ge\binom N2 h_0-N\sum_{l>0}h_l/2+g$ by the Legendre addition formula. Bernstein subdivision proves both comparisons after passing to chords.
3. For anchors $X,Y$, write $t=X\cdot Y$, $a=X\cdot z$, $b=Y\cdot z$, $m=N-2$ and $R=(b-ta)f(a)^3+(a-tb)f(b)^3$. The two force equations give $(1+t)f(t)+\sum_z R=0$. Complete squares in the Legendre bound on the other $m$ points using the shifts $L$ and cost $C$ of the N16 derivation. Exclude a band by checking positivity for each allowed third point of
   $$(1+c(1+t))f(t)+\binom m2 h_0-\tfrac m2\sum_{l>0}h_l-C-U +m(f(a)+f(b)+L+cR).$$
   Its average is at most $E-U$. A degree-three lower Taylor polynomial at the left endpoint is valid since $c\ge-1/2$. Multiply by the positive product of the two cubed chords. A two-witness band takes the sum of these polynomials weighted by the distances to the opposite endpoints. Each weight is nonnegative, and their sum is the band length. The two witnesses need only work after weighting.
4. The Bernstein layers in $t$ are checked by integer midpoint subdivision in the other two chords. A box can be discarded if $|a\pm b|^2\le 2\pm 2t$ is impossible for the entire band. With no common contact the symmetric check can take $a\le\theta$, $b$ below the proven cutoff.

`replay.txt` and `replay36.txt` contain the pair replays. Discovery uses NumPy, SciPy and Clarabel. To regenerate from stored points, use `python3 search.py 18` followed by e.g. `python3 gap.py 18 .37 -.08 .56 3`. Run these in a scratch copy to retain the supplied witnesses. The optional scripts in `experiments/` are numerical probes with no role in verification. Run them with this directory on `PYTHONPATH`.

## Checking the extra one-neighbor exclusion

The complete replay of the additional restrictions is `python3 replay.py 6` from [threepoint](../threepoint/). It runs both unmarked and marked checks, including positive semidefiniteness, on the same input files. This command requires Python 3, python-flint and a C++20 compiler supporting signed 128-bit integers.

For the marked part of the one-neighbor exclusion alone, run the following from this directory. The optional argument to `run_marked.py` is the worker count.

```sh
g++ -std=c++20 -O3 -o marked marked.cpp
python3 run_marked.py 6
```

The marked part processes ten adjacent closed bands of width .02, with the endpoint .37 stored in `exact12.json`. To replay a single band use e.g. `python3 marked.py ../threepoint/exact.35.json,../threepoint/exact12.json .35 .37`. The two programs check complementary terms in one summation argument, so both parts must use the same files.

Let $\Delta=1+2abt-a^2-b^2-t^2$. Choose the unit normal to the anchor plane so the unique common neighbor lies on the positive side. Its normal coordinate is $+\sqrt{\Delta/(1-t^2)}$. All other third points allow either sign and, by symmetry, $a\le\theta$. In a Schur block of angular order $k$, apply a congruence multiplying each extra coordinate by $d_k(1-t^2)^{k/2}$, where $d_k$ is the $k$th power of a rational approximation of $(1-t_0^2)^{-1/2}$ at the witness endpoint $t_0$. This preserves positive semidefiniteness and leaves the unmarked principal block unchanged. Rescale the normal force multiplier by the order-one factor. The drift of the factors with $t$ is allowed because all summations concern one fixed pair.

After the rescaling, the angular powers use $b-ta+i\sigma\sqrt\Delta$ and $a-tb+i\sigma\sqrt\Delta$. Expanding by parity and clearing cubed chord denominators gives $P+\sigma Q\sqrt\Delta$. On $[l,h]$ combine the two full inequalities with weights $(h-t)/(h-l)$ and $(t-l)/(h-l)$. This also combines the unmarked bounds with the same weights.

`marked.py` forms exact rational polynomials in the three chords. In the first two variables it computes tensor Bernstein coefficients. In the centered third variable it takes degree-four Bernstein coefficients and bounds the tail by the sum of absolute power coefficients since the variable lies in $[-1,1]$. It rounds $P,\sigma Q$ downward and $\Delta$ in both directions. `marked.cpp` uses midpoint subdivision with directed integer rounding. If $z=\sqrt\Delta$ lies in $[L,U]$, then
$$
\frac{\Delta+LU}{L+U}\le z\le\frac{\Delta+(L+U)^2/4}{L+U}.
$$
For any chosen constant $v$, split $\sigma Qz=(\sigma Q-v)z+vz$. Use either endpoint of $[L,U]$ for the first term coefficient by coefficient, and apply the displayed secant or tangent bound to the second according to the sign of $v$. The upper endpoint is rounded strictly up. The floating square root provides a starting estimate only, followed by exact integer comparisons. An unsuccessful leaf causes the checker to fail.
