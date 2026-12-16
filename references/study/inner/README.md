# A Gram box for 18 points

Let $P$ have stationary unit rows $p_i$ in the coordinate enclosure of the
[local proof](../study/local.py), within $10^{-43}$ in each coordinate of the
row-normalized [integer table](../N18/reference.txt). Take any 18 unit vectors
$Y$ and fix a labeling. Write $\Delta=YY^T-PP^T$ and
$\delta^2=\sum_{i<j}\Delta_{ij}^2$. If $|\Delta_{ij}|\le w=0.032$ for every
pair, then

$$
 E(Y)-E(P)\ \ge\ 0.003\,\delta^2+
 0.0005\min_{O\in O(3)}\|YO-P\|_F^2 .
$$

Thus a configuration with $E(Y)\le E(P)$ in this box is congruent to $P$.
Membership in the box up to relabeling remains a global problem. A search
using the normalized integer table as center can safely use halfwidth
$0.031999$ since the product error is at most $2\sqrt3\,10^{-43}$.

Run both commands from the study root using Python with python-flint 0.8.0.

~~~sh
python -B study/local.py 18
python -B inner/check.py
~~~

[check.py](check.py) uses 250-bit Arb enclosures and positive pivots in
interval elimination. The [witness](certificate.gz) contains integer weights
and 55 symmetric matrices stored as lower triangles in units of $10^{-8}$.
The [optional NumPy search](generate.py) regenerates a witness using
matrix exponentials to put more weight on poorly controlled directions of
the cubic. It can round differently across machines. The two checks above
use only the saved data. See the [replay](replay.txt).

The alignment and growth estimates build on the
[15-point local comparison](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/LOCAL.md)
and the [16-point bridge from an inner certificate](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/reduction/PROOF.md#the-bridge-from-the-inner-certificate).
Here the cubic and quartic estimates directly prove the Gram penalty.

## Alignment and row sizes

Align $Y$ by an orthogonal matrix so $P^TY\succeq0$ is symmetric, using
singular value decomposition. This minimizes the Frobenius distance.
Let $D=Y-P$, with rows $d_i$, and set $s_i=|d_i|^2$, $S=\sum_i s_i$,
$M=D^TD$, $A=P^TD=A^T$, $C=P^TP$. The check gives
$C\succ\rho I$ with $\rho=5.975$. Put $r^2=153w^2/5.95$.
Expansion gives

$$
\begin{aligned}
 \delta^2
 &=\operatorname{tr}(CM)+\|A+M\|_F^2-\|M\|_F^2/2 \\
 &=\|M+\sqrt2 A\|_F^2/2+
 \operatorname{tr}\big[M(C+(2-\sqrt2)A)\big].
\end{aligned}
$$

Since $A\succeq-C$, the second line gives $S\le3\delta^2/\rho$.
The first gives $S(\rho-S/2)\le\delta^2$ since $\|M\|_F\le S$.
Inserting the coarse bound in this last inequality, then inserting the
improved bound once more, yields $S\le r^2$ and $\rho-S/2\ge5.95$.

For each row, use $\Delta P=DC+YA$ and $\|PC^{-1}\|_2\le1/\sqrt\rho$.
The first trace identity bounds $\|A\|_F$ by $S+\sqrt{5.95(r^2-S)}$.
Consequently

$$
\max_i |d_i|\le \sqrt{17/\rho}\,w+
 \frac{S+\sqrt{5.95(r^2-S)}}{\rho}.
$$

Multiply by $\sqrt S$ and use $\sqrt{S(r^2-S)}\le r^2/2$.
The checker verifies

$$
\sum_i s_i^2\le S\max_i s_i
\le r^4\left(\sqrt{17/\rho}\frac{w}{r}+\frac{r}{\rho}
 +\frac{\sqrt{5.95}}{2\rho}\right)^2<r^4/3.
$$

## Pair bound

For each pair suppress $i,j$ and put
$a=p_i\cdot p_j$, $b=(2-2a)^{-1/2}$,
$L=p_i\cdot d_j+p_j\cdot d_i$, $q=d_i\cdot d_j$.
Then $\Delta_{ij}=L+q$. Let $u=b^2(L+q)$, $v=b^2q$.
The reference squared chords exceed $0.649$, so
$|u|\le w/0.649$ and $|v|\le r^2/(2\cdot0.649)$.
The degree-five Taylor polynomial of $(1-2u)^{-1/2}$ is a lower bound,
since the sixth derivative is positive on the segment from zero to $u$.
It gives

$$
 b(1-2u)^{-1/2}-b
 \ge b^3(L+q)+1.5b^5(L^2+2Lq)+2.5b^7L^3-1.95b^5q^2 .
$$

Indeed the difference between the Taylor polynomial and the proposed
minorant, after division by $b$ and matching constants, is

$$
 (4.375+7.875u)u^4+7.5u^2v+(1.95+1.5-7.5u+2.5v)v^2 .
$$

As a quadratic form in $u^2,v$ this is positive semidefinite. The first
coefficient is positive and the checker verifies the product of the
diagonal coefficients exceeds $3.75^2$ at both ends of the $u$ interval
with the lowest allowed $v$. The product is concave in $u$.

## Reducing to a cubic

View $D$ as a 54-vector $d$. Define $(Ud)_i=p_i\cdot d_i=-s_i/2$,
$J=I-U^TU$ and $Rd=\sum_i p_i\times d_i=0$ by alignment.
Write $c=0.003$. Stationarity of $P$ gives
$\sum_{i<j} b^3 L=-\sum_{i<j} b^3 a(s_i+s_j)/2$
by eliminating tangential components. Define the symmetric matrix $Q$
and cubic $C_3$ by

$$
\begin{aligned}
 d^TQd&=\sum_{i<j}\left[b^3(q-a(s_i+s_j)/2)+(1.5b^5-c)L^2\right],\\
 C_3(d)&=\sum_{i<j}\left[(3b^5-2c)Lq+2.5b^7 L^3\right]
           - s^TUQJd .
\end{aligned}
$$

Split $d=Jd-U^Ts/2$. This gives the last term of the cubic and the
quartic $s^TUQU^Ts/4$ from the quadratic form. Put

$$
 B_0=JQJ+9U^TU+10R^TR,\qquad
 K=(9I-UQU^T)/4+K_0,
$$

where $K_0$ has zero diagonal and off-diagonal entries $(1.95b^5+c)/2$.
Summing the pair inequality, subtracting $c\delta^2$, and using
$q^2\le s_i s_j$ yields

$$
 E(Y)-E(P)-c\delta^2\ge d^TB_0d+C_3(d)-s^TKs.
$$

For every row $i$ the first witness matrix $T$ dominates the diagonal
matrix with entries $K_{ij}$ repeated three times each. Multiply its
quadratic inequality by $s_i$ and sum. Since $T\succ0$,
$s^TKs\le S d^TTd\le r^2d^TTd$. The checker proves
$B=B_0-r^2 T\succ0.05I$.

## Bounding the cubic in the Gram box

Let $W$ be the symmetric matrix of witness weights with zero diagonal.
Its entries lie in $[0,2]$, the support is bipartite, and $W\prec6.75I$.
Use $L=\Delta_{ij}-q$. The weighted sum of the $q^2$ terms is at most
twice the product of the two part sums of $s_i$, at most $S^2/2$.
The cross terms are bounded by $w\,z^TWz\le6.75wS$ with $z_i=|d_i|$.
Thus, writing $d^T Vd=\sum_{i<j}W_{ij}L_{ij}^2$, we have

$$
 d^T Vd\le \tau^2=w^2\sum_{i<j}W_{ij}+6.75wr^2+r^4/2 .
$$

Together with $\|Ud\|^2=\sum_i s_i^2/4\le r^4/12$ and $Rd=0$, this gives
$d^THd\le1$ for

$$
 H=\frac{0.025I/r^2+0.975V/\tau^2+20U^TU/r^2+10R^TR}{1+20r^2/12}.
$$

The remaining 54 witness matrices form a tensor $F^0$ symmetric in its
last two slots. Let $F=F^0+\operatorname{Sym}(C_3-F^0)$, using any
coefficient tensor of the cubic symmetric in the last two slots.
The symmetrization averages three cyclic permutations. This exact repair
ensures $C_3(d)=\sum_i d_i^{\rm flat} d^TF_i d$, where $d_i^{\rm flat}$
denotes scalar coordinate $i$ of the 54-vector.

The last check is $G\prec0.99^2H$, with
$G_{ij}=\operatorname{tr}(B^{-1}F_i B^{-1}F_j)$.
It follows that $B^{-1/2}(\sum_i d_i^{\rm flat}F_i)B^{-1/2}$ has
Frobenius norm at most $0.99$. Its operator norm is at most as large,
so $|C_3(d)|\le0.99 d^TBd$. This leaves at least
$0.01d^TBd\ge0.0005 S$ after the penalty, as claimed.

## A larger sufficient region

For a subdivision algorithm the same witness allows unequal intervals.
The proof still goes through if the following four bounds hold jointly.

* $\delta^2\le153w^2$ for the alignment estimate.
* $\sum_j\Delta_{ij}^2\le17w^2$ for every row $i$.
* $|\Delta_{ij}|\le w(2-2p_i\cdot p_j)/0.649$ for the Taylor estimate.
* $|\Delta_{ij}|\le w$ on the 32 pairs with positive witness weight.

These are the only places where the uniform box enters. The third
condition can allow deviations above $0.09$ on long chords if the row
and total budgets permit them.
