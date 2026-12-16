# Pair histograms for 18 charges

The test assigns each pair a lower bound based on the sum of its endpoint degrees and the number of common neighbors. One verified table is reusable on every graph. It gives a cheap filter before the labelled zonal tests. The proof of the bound is conditional on the assumptions below. None of these files establishes a complete Thomson theorem.

The [three-connected census](../geometry/README.md) starts with 11,227,605 maps after the degree and edge count cuts. [Applying the nine tables](../census/histogram_all.txt) removes 8,614,834 and leaves **2,612,771**. At 48 through 43 edges respectively the numbers left are 115, 4,309, 74,061, 508,211, 1,247,956 and 778,119. The [four-connected subfamily](../census/histogram.txt) accounts for 2,292,053 of those survivors. The geometry and coverage arguments are separate from verification of the nine inequalities.

## Assumptions and conclusion

Use 18 distinct unit vectors at a stationary point. Assume energy at most 120.084467448. Write $t$ for pair inner products, join pairs when $t\ge 37/100$, and assume the following.

* Every product is at most 93/125. A pair without a common neighbor has product outside the open interval $(-2/25,14/25)$. See [separation](../separation/).
* Each vertex has degree 4, 5 or 6. This is a separate hypothesis.
* Each contact has at most two common neighbors. A crossing-free drawing with empty short triangles suffices. See [the count proof](../counts/README.md). **Noncontacts can have up to six common neighbors.** The checker includes every feasible count from zero to six.

For each pair let $e$ be its edge indicator, $d$ the sum of the two degrees, and $c$ the common-neighbor count. Bin it at index $35e+7(d-8)+c$. Each certificate supplies an integer table of 70 entries with common denominator $2^{49}$ and a verified rational base margin $B$. For any graph, the energy minus 120.084467448 is at least $B$ plus the sum of these table entries over all 153 pairs after scaling. A positive result excludes the graph. The generated C header rounds the scaled base down strictly, so a nonnegative integer score suffices for exclusion.

The separate [conditional certificate](certs/n18_m47_n4_6.json) proves that $m\ge47$ implies $n_4\le5$. It does not need the common-neighbor bound on contacts. The margin is at least 0.006871683. This conclusion also follows from the count certificates in the sibling directory.

## Derivation

The starting point is the one-class stationary three-point inequality in [N16, graph bounds §§2, 4 and 5](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds/README.md). We use the general $N$ [checker](../counts/verify.py) in this study. Compare the [N15 structural inequalities](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/structural12/README.md).

Add six freely signed univariate Chebyshev polynomials $h_{e,r}(t)$. A distinct triple contributes one polynomial per constituent pair. Here $r$ counts the other two edges of the triple. The exact Bernstein check of these modified triple inequalities gives

\[
 E+\sum_{\{i,j,k\}}\sum_{p\subset \{i,j,k\},\ |p|=2}h_{e_p,r_p}(t_p)
 \ \ge\ {18\choose3}(C-\epsilon)-18\sum_l z_l.
\]

The right side comes from the unchanged addition formula, nonnegativity of the root harmonic squares, zero tangential force, and checked per-triple loss. For a fixed graph pair the numbers of third vertices producing each $r$ are exactly

\[
 m_2=c,\qquad m_1=d-2e-2c,\qquad m_0=16-m_1-m_2.
\]

The extra checker proves, on each admissible pair interval, that

\[
 \sum_{r=0}^2 m_r h_{e,r}(t)+w_{e,d,c}\le\eta.
\]

It uses rational univariate Bernstein subdivision. When $c=0$, use the no-common-neighbor gap. Otherwise write $z$ for the sum of all $c$ common neighbors of $x,y$. With $a=37/100,b=93/125$, Cauchy–Schwarz gives

\[
 (2ca)^2\le ((x+y)\cdot z)^2\le (2+2t)c(1+(c-1)b).
\]

Thus $t\ge 2ca^2/(1+(c-1)b)-1$. These inequalities apply to all graph pairs, including types absent from numerical training. Summing and subtracting the threshold gives $B={18\choose3}(C-\epsilon)-18\sum_lz_l-153\eta-120.084467448$ and the stated bound. The training sample affects discovery only.

For the conditional scalar certificate the table entry is a nonnegative linear combination of the statistics $e-47/153$ and $e(d/2-11)+(270-6)/153$. Their sums are $m-47$ and $n_4-6$. The latter uses $\sum_i{d_i\choose2}-10m+270=n_4$ for degrees 4 through 6.

## Reproduction

Run from the special directory with the environment used for the other experiments. The independent certificate check needs python-flint and gmpy2. Scoring graph files also needs NumPy. [replay.sh](replay.sh) checks each certificate, reconstructs the C header from the new rational bounds, compares the header byte for byte, and checks the separate scalar certificate.

```bash
export PATH="$HOME/N16/env/py/bin:$PATH" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bash replay.sh
```

[eval_bins.py](eval_bins.py) can use the sibling census graph6 samples to score the tables, and [make_header.py](make_header.py) generates a C or C++ header from their exact replay logs. The graph6 data are generated by [sample.sh](../census/sample.sh). The rule for each certificate stands independently of graph sampling and any plantri completeness claim.

For the [sample cross-check](sample.txt), both the integer Python calculation and [score.c](score.c) returned the same survivor counts. The sample includes the historical 42-edge trial, since excluded by the separate count proof. The first six rows correspond to 48 through 43 edges.

```bash
python -B eval_bins.py 3 4 5 6 11 12 13 14 15
gcc -O3 -std=c17 score.c -o score
for f in ../census/18-r*.g6
do
  ./score < "$f"
done
```

Numerical search uses [hist.py](hist.py), which compiles an adaptation of the sibling count evaluator, and [export_hist.py](export_hist.py). For the first batch of four tables, the trial graph histograms come from the sample surviving the degree constraints $n_4\le\min(6,52-m)$ with edge deficits $48-m=3,4,5,6$. The search optimizes the bound at the mean histogram of each stratum. To evaluate every graph type afterwards, it computes each proposed table entry from the maximum of the corresponding share polynomial, including types absent from the sample. The verifier checks all the dyadic numbers anew.

```bash
python -B hist.py setup
python -B bins.py gen
for r in 3 4 5 6
do
  python -B hist.py 18 bins --bins "$r" --a .37 --b .744 --cap 6 2 --K 10 --J 8 --r 20 --grid 25 --keep 570 --out "prop$r"
  python -B export_hist.py "prop$r.npz"
done
```

The second batch uses the sample graphs that passed the first four tables. Run the following after regenerating the sibling census samples. As with all numerical searches, rerunning the solver can produce different factors. The exact proofs use the shipped JSON files.

```bash
python -B eval_bins.py --save 3 4 5 6
export COUNT_WIDE=1
for r in 11 12 13 14 15
do
  python -B hist.py 18 bins --bins "$r" --a .37 --b .744 --cap 6 2 --K 11 --J 10 --r 24 --grid 28 --keep 600 --out "prop$r"
  python -B export_hist.py "prop$r.npz"
done
```

The [degree-class trial](runs/degT12.log) fixes the 42-edge subcase with six degree-four and twelve degree-five vertices and adds positive semidefinite two-class Legendre multipliers. Its sampled margin was negative by about 0.000028 at half-degree 12. The independent [count proof](../counts/README.md) closed that subcase with a wider radial basis.

## Alternative route tested for 24 and 18 points

[probe.py](probe.py) augments the stationary untyped three-point bound with cap-indicator radial features, products of consecutive integer factors on cap counts, and angular-sector counts. For a cap at a given root, project its neighbors to the tangent circle. Take a moving circular sector of length $0\le u\le\pi$, and let $k$ count projected directions inside. Integrating $(k-r)(k-r-1)/2\ge0$ over all rotations gives

\[
 \sum_{i<j}(u-\theta_{ij})_+-r u d+\pi r(r+1)\ge0,
\]

where $d$ is the cap count and $\theta_{ij}$ the shorter azimuthal separation. The overlap integral is exact. At the 24-point candidate the cap $t\ge .59$ contains five neighbors per point. The largest consecutive angular gap is about $98.5^\circ$, and the smallest nonconsecutive angle about $126.1^\circ$. Therefore the bound is tight at $r=1,u=117^\circ$.

These changes gave only a small numerical gain. With $K=10$, 27 Legendre coefficients and seven random-cut iterations the remaining sampled deficit for 24 points changed from 0.03405 to 0.03192 (assumed product ceiling .81). For 18 points it changed from 0.01192 to 0.01181 (ceiling .76). These runs are exploratory. They do not prove that the relaxation has a gap. The angular inequality is independent of the histogram certificates.

```bash
export EXTRAP="$HOME/Extrapolation"
for n in 18 24
do
  python -B probe.py "$n" 10 --rounds 7 --rand 40000 --caps
  python -B probe.py "$n" 10 --rounds 7 --rand 40000
done
```
