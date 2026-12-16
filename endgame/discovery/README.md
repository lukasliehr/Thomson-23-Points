# Generating a numerical proposal

The only verification inputs are the compressed certificate, the graph and the existing candidate data. The proposal scripts use NumPy, SciPy and Clarabel. They are unnecessary for verification. Run the following in a disposable copy of this folder under the same parent on Worldstream.

~~~bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
REG=4.5e-6 python -B newton.py 6 .034 cn34fresh
python -B make.py cn34fresh .033 .0053 proposal
python -B ../replay.py proposal.xz
~~~

For the shorter rerun, omit the first Python call and use the saved cn34 in place of cn34fresh in the second call. The numerical estimates can vary by machine.

The search restricts the degree-six family of labelled positive matrices to the approximate nullspaces of the reference harmonic Gram matrices. At each degree it uses the invariant subspaces of the six permutations. It then imposes central curvature conditions on each five-variable hinge together with one positive matrix over the 63 shared variables, samples pair and hinge inequalities, and imposes cancellation of first derivatives. This is a search constraint. The final check instead charges every residual linear coefficient.

After a solve, a few projected Newton steps over faces of the five-dimensional cubes identify violations. Add the most violated points and repeat. The saved iterate contains the angular weights, the hinge matrices, the cubic transfers and the labelled matrices. Finally, the generator proposes a degree-six sum of squares for each of the eleven Taylor models. Even an inaccurate solver termination can yield useful factors. The exact residual and the verification test in the parent directory decide whether the result is usable.
