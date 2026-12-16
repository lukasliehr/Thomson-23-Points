# Tighter candidate comparison for the N23 hull

[Operative cuts](open.json) · [Verification](validate.sh) · [Replay output](proof.log)

Use the original N23-disk archive as the mathematical input. Assume a global minimizer in the candidate triangulation, queue index 1755. Its labeled edges and automorphisms are those of the candidate chart. The two closed comparisons in [open.json](open.json), with integer boundaries divided by $10^9$, suffice in place of the previous pair for this graph. The original first comparison is unchanged. The second can be restricted as shown once all images of the first comparison have been excluded. The reductions use no symmetry assumption on the actual minimizer.

For a separate copy of the input archive use

~~~bash
export PATH="$HOME/N16/env/py/bin:$PATH"
N23_BASE="$PWD/N23-disk" JOBS=6 bash crown/validate.sh
~~~

If this folder sits directly in the extracted N23-disk package, omit N23_BASE. Use Worldstream with C++20, IEEE binary64, AVX-512, Python and NumPy. Keep assertions enabled. The script compiles the scalar and vector verifiers in fresh scratch, reconstructs the branch cover and checks the regenerated JSON against the supplied file. Set SCALAR=1 for scalar-only replay. Replaying the base archive separately establishes the earlier inputs.

## Coverage by successive floors

Let $p$ be a candidate edge orbit, $t_e$ the corresponding product on a particular physical edge, $b_p$ its original lower-test boundary from the 17 earlier comparisons, and $T_p=\lceil1024b_p\rceil$. Priorities are 19 on orbit 39, 9 on orbit 40, and zero on orbits 41 through 47. For $p\ge39$ an edge is eligible if $1024t_e\le T_p$. Its score is $T_p+\beta_p-1024t_e$. These are the earlier terminal scores.

Assume $t_e>0.580598595$ on every image of orbit 37. The proofs may round this floor down to $594/1024$. The previous candidate result handles all orbit-38 products above $0.591942365$, in particular those at least $607/1024$. Suppose inductively the previous result suffices when every product in orbit 38 is at least $H/1024$. At the next stage suppose they are all at least $h/1024$, with $h<H$. One may assume some orbit-38 edge has $1024t_e\le H$. Let $M=635-h$.

1. If all eligible scores are at most $M$, move such an orbit-38 edge to its representative. For any orbit $p\ge39$ impose
$$1024t_e\ge\max(319,\min(T_p-1,T_p+\beta_p-M)).$$
An eligible edge obeys this by its score and an ineligible edge exceeds $T_p/1024$. This case includes the possibility that no edge is eligible. The first row of each stage uses group 38 and the endpoints $635-H,635-h$.
2. Otherwise choose an edge of largest eligible score and move it to the representative of its orbit $k$. The maximum is in $[M,420]$, since every product is at least $319/1024$. In each closed score interval $[a,b]$ of this cover, apply the same floors with $b$ in place of $M$ and impose $1024t_{e_*}\le T_k+\beta_k-a$. No particular orbit-38 edge need retain its upper restriction in this case.

The floors are group invariant before choosing the representative. Ties are covered. In both cases upper endpoints start at $828/1024$ apart from the stated upper restriction. [validate.py](validate.py) checks that all required cases occur exactly once. Within a case both closed children at each dyadic split must pass. Therefore any possible noncongruent minimizer satisfying the orbit-37 hypothesis has some orbit-38 product strictly below the final $h/1024$. The output test rounds this value upward to an integer times $10^{-9}$.

## Angular quadratic correction

Ordinary leaves use the original joint face, hinge, opposite and Legendre comparison. Other leaves add the following term, with all data checked separately at the leaf. The correction need only be nonpositive after summation over the full triangulation.

For every edge choose a center $c_e$, and put $d_e=t_e-c_e$. For each face $f$, order its three edges opposite the three sorted vertices and use $d_f$ for the three deviations. Write $\alpha_f$ for the vector of spherical angles. Evaluate the angles at the centers and recenter them at each vertex by subtracting the mean discrepancy from $2\pi$ over its incident corners. Call the resulting values $a_f$. The actual deviations $z_f=\alpha_f-a_f$ have zero sum around every vertex. Choose a real matrix $G_f$ with three rows and three columns, represented as the differential at the centers plus an arbitrary correction. Define
$$R_f=z_f-G_f d_f.$$
From the face charge subtract
$$R_f^T W_f R_f+\tfrac12 d_f^T B_f d_f$$
for symmetric matrices $W_f,B_f$. Their entries need not have prescribed signs. Require the total of the expressions being subtracted to be nonnegative for **all** shared edge deviations and all corner deviations satisfying the vertex sum equations.

[metric.hpp](metric.hpp) eliminates the last corner at each vertex using those equations and assembles the symmetric matrix $Q$ of twice the total subtraction on $63+126-23=166$ scalar variables. It constructs a real preconditioner $P$ by approximate Cholesky and triangular solves. Every entry of $P^TQP$ is then enclosed with outward interval arithmetic. Each diagonal lower endpoint must strictly exceed the sum of absolute bounds for the other entries of its row. This proves positive definiteness by symmetric diagonal dominance. Since the matrix is square it also proves that $P$ is invertible, hence $Q$ is positive definite.

For each face the center value of the added term and its first derivatives over the current box are enclosed. The angular differential for a corner opposite $s$, with other products $u,v$, is
$$D\,d\alpha=-ds+\frac{v-us}{1-u^2}du+\frac{u-vs}{1-v^2}dv,\qquad D^2=1-s^2-u^2-v^2+2suv.$$
The range of $R_f$ uses its midpoint enclosure plus the radii times the corresponding absolute derivative bounds. The extra derivative is $-2(\nabla R_f)^T W_f R_f-B_f d_f$. The [scalar code](metric.cpp) and [vector code](metric8.inc) add these terms before the original centered mean-value test. Validity depends only on the arithmetic tests. No optimizer runs during replay.

## Encoding

Decompression of crown.xz yields one JSON header line followed by two byte-plane streams of signed little-endian 32-bit integers. Each stage lists its successive cutoffs and its exact cases. Each node is either zero for an ordinary comparison, one for a quadratic comparison, or an array of edge number, cut numerator, lower child and upper child. All edge numbers are zero-based in the queue's lexicographic labeling. The first stream holds 4,952 words per leaf in the original link format, ordered by stage and case, lower child first. The second stream holds 945 words per quadratic leaf in this same order. The extra fields are the 63 centers, 42 rows of six symmetric coefficients for $B$, 42 row-major three-by-three gradient corrections, and 42 rows of six symmetric coefficients for $W$. Their units are $2^{-28}$ except for the gradient corrections in $2^{-26}$. The six symmetric entries use the order $00,11,22,01,12,02$.
