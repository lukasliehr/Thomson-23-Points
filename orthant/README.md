# An angular certificate using positive and negative edge deviations

[Four test domains](boxes.json) · [Witnesses](samples.xz) · [Arithmetic log](test.log) · [Matrix assembly](orthant.hpp)

On each of the four closed boxes in the table of test domains the interval kernels prove $E>203.930190663$ under the candidate hull and geometric hypotheses of the link comparison. Their smallest verified excess exceeds $0.0000271$. These are four individual exclusions. They make no coverage claim beyond the listed boxes. The array `X` gives all 63 pairs of bounds on inner products in the lexicographic *queue* edge order for graph 1755. Divide both columns by 1024. The sample names are identifiers.

## Inequality

Use the edge centers $c_e$, face angles $a_f$ and centered angles $y_f=a_f-\bar a_f$ from the angular comparison. Evaluate the three angles at the center of each triangular face and subtract at each corner its vertex's total angular excess over $2\pi$ divided by its degree. These corrected center angles $\bar a$ sum to $2\pi$ per vertex. Thus the 126 entries of $y$ satisfy 23 independent homogeneous equations.

For each of the 63 edges write $t_e$ for its product. Set

$$
z_e=\max(t_e-c_e,0),\qquad z_{e+63}=\max(c_e-t_e,0).
$$

For a face $f$, let $z_f$ consist of its three positive parts in opposite-corner order, followed by its three negative parts in the same order. Take symmetric $6\times6$ matrices $B_f$, symmetric $3\times3$ matrices $W_f$ and real $3\times6$ matrices $G_f$. Subtract the following local quantity in the face comparison.

$$
L_f=\tfrac12 z_f^T B_f z_f +(y_f-G_f z_f)^T W_f (y_f-G_f z_f).
$$

To justify the subtraction, supply a symmetric $126\times126$ matrix $N$ with zero diagonal and nonnegative entries. Eliminate one angle variable per vertex using the homogeneous equations. The checker requires the quadratic form

$$
2\sum_f L_f-z^T N z
$$

to be positive definite in the 126 edge variables and the 103 remaining angles. Since $z$ is componentwise nonnegative, $z^T N z\ge 0$. This gives $\sum_f L_f\ge 0$ exactly. No sign requirement is imposed on individual $L_f$. The matrix $N$ need not be positive semidefinite.

This test also accommodates ordinary quadratic corrections in $d_e=t_e-c_e$. Replace $d_f$ by $[I,-I]z_f$ in such a correction. The resulting lifted quadratic form can have a nullspace. A positive diagonal perturbation of the $B_f$ gives strictness when the original test was strictly positive definite. The corresponding change in the face charges is always paid in full.

## Arithmetic and sign cases

The [assembly](orthant.hpp) checks the sign of every supplied cross coefficient. It forms the 229 by 229 interval matrix $Q$ after subtraction of $N$. It computes a tentative square matrix $P$ using floating-point Cholesky and triangular solves. Verified strict diagonal dominance of $P^TQP$ with positive diagonal proves its positive definiteness, hence also the invertibility of $P$ and positive definiteness of $Q$. Failure of any required inequality rejects the witness.

For each face the [generator](make_verifier.py) inserts into the existing comparison an exhaustive split of each edge interval at its center. At most eight rectangular boxes result. A boundary at the center belongs to both adjacent closed intervals. When the center is an original endpoint, the one nondegenerate interval suffices. For each sign choice there is a fixed $6\times3$ signed selection matrix $S$ with $z_f=S d_f$. The ordinary differentiable angular check applies with $G_f S$ and $S^T B_f S$. It differentiates one fixed polynomial extension of the split expression on each closed box. The least verified bound among the boxes is charged for the face. The 42 faces require separate three-dimensional checks, without a global enumeration of $2^{63}$ signs.

The edge centers are dyadic with at most 20 fractional bits. The initial local midpoints and radii have at most 21 fractional bits. The unchanged per-axis limit on the binary subdivision index allows at most 29 additional bisections. Midpoints, radii and endpoints therefore remain exactly representable in binary64. The interval sine-free angle formula, derivative bounds, hull tests and nonedge comparisons are inherited from the scalar and vector angular kernels. As in that comparison the final lower bound must exceed the upper endpoint of the energy target.

## Format and replay

After XZ decompression the witness stream has four byte planes of little-endian signed 32-bit words. Its order matches `boxes.json`. Every row contains the original 4,952 link words and 9,828 additional words, in the order below.

| Count | Unit | Contents |
|---:|---:|---|
| 63 | $2^{-20}$ | Centers |
| 882 | $2^{-28}$ | $B_f$ by face, diagonal then strict upper triangle in row order |
| 756 | $2^{-26}$ | Corrections to $[J_f,-J_f]$, row order, where $J_f$ is the angle Jacobian at the center |
| 252 | $2^{-28}$ | $W_f$ by face in order $00,11,22,01,12,02$ |
| 7,875 | $2^{-28}$ | Strict upper triangle of $N$ in row order |

Run `N23_BASE=/absolute/path/to/Thomson-23-Points bash check.sh` from this folder on a machine with AVX-512, g++, Python and NumPy. The base must contain `crown`, `link`, `rapid` and `next` from the disk proof. The script builds in a temporary directory. The [test driver](test.py) accepts each record only after both arithmetic kernels pass and checks that two deliberate corruptions are rejected by each kernel. No numerical fitting runs during replay.
