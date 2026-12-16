# Optional proposal search for split edge deviations

The search fits the [orthant inequality](../orthant/README.md) using floating-point arithmetic. The independent replay uses only the integer record. The added coordinates are useful on some difficult individual boxes. Current broad-box trials still have a negative sampled margin. This method alone does not close either of the broad orbit-37 bands below.

The optimizer parametrizes the angular weights as $W_f=L_f L_f^T+10^{-4} I$. Given matrices $G_f$ and $B_f$, let $A$ map the 126 split-edge coordinates to the 23 sums of $G_f z_f$ at vertices. Write $C$ for the vertex-sum operator on the 126 angles, $W$ for the block diagonal matrix of $W_f$ and $B$ for the assembly of the $B_f$ in the global edge order. Minimizing the quadratic charging term over angle displacements subject to $Cy=0$ gives the Schur complement

$$
Q=B-N+2 A^T (C W^{-1} C^T)^{-1} A.
$$

The proposal generator subtracts half the smallest eigenvalue of $Q$ from each local diagonal of $B_f$. Every edge occurs in two faces, so this shifts the global matrix by that eigenvalue. The search smooths this minimum eigenvalue and the face and pair minima during fitting. It adds a small diagonal padding to the proposed integer record before replay. Sign checks and directed interval tests of the full 229-dimensional quadratic form determine validity.

## Use

On Worldstream, set `N23_BASE` to an absolute path to the disk proof containing its optional `search` directory. From a fresh build directory run the following with the path to this folder as `FIT`. The build also needs the sibling `orthant` folder. Python with NumPy and SciPy, g++, AVX-512, BLAS and LAPACK are used.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -s 65536
bash "$FIT/build.sh"
python replay.py "$FIT/example.bin"
python fit.py "$FIT/start.npz" record.bin
python replay.py record.bin
~~~

The included [initial fit](start.npz) is a numerical seed for a single box. The [example record](example.bin) is one accepted result on this box. The NPZ input has three arrays.

* `X` is a little-endian signed 32-bit array of shape (63,2). Each row is an interval with denominator 1024 in the queue edge order.
* `center` is a binary64 array of length 63 giving the metric centers. It is rounded to units of $2^{-20}$ before fitting.
* `x` contains 3,871 binary64 parameters of the ordinary angular fit, or 12,754 binary64 parameters of a previous split-edge fit. The last 7,875 entries of a split-edge fit give the strict upper triangle of the nonnegative matrix.

Each cycle saves the current parameters to `record.bin.npz` for resumption. A new `record.bin` is created only on acceptance by both interval kernels. Its first 126 words are the box, followed by 4,952 link words and 9,828 orthant words. An unresolved run exits with status 2. `NIT` sets the number of cycles and `ITS` scales the optimizer iterations per cycle. The default `MODE=2` uses four grid sizes. `MODE=3` spends more time on fine grids. The command `CHECK=1 python replay.py "$FIT/example.bin"
python fit.py "$FIT/start.npz" record.bin` also compares the native objective and gradient with the numerical reference calculation. The check is for discovery diagnostics.

## Numerical trials

For orbit 37 and the score offsets $(38,28,19,9,0,\ldots,0)$ on orbits 37 through 47, with the marked edge upper bound $(633-a)/1024$ and all floors computed at $b$, representative proposal runs gave the following sampled margins relative to the energy ceiling. They are numerical diagnostics and supply no lower bound.

| Score interval $[a,b]$ | Ordinary after two extra cycles | Split coordinates after two extra cycles |
|---|---:|---:|
| [105,125] | −0.02639 | −0.02204 |
| [150,180] | −0.04682 | −0.04135 |

These tests used the six-grid schedule with a common starting fit and the original angular center. The time per cycle increased. Their main benefit was the improvement on narrower boxes with small negative margins, as illustrated in the independent replay examples. No extrapolation to a complete proof follows from the numerical gains.
