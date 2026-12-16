# Optional proposal scripts

The proof reads the compressed certificate only. Its local boxes include a breakpoint for each of the five edges in a hinge, wherever the corresponding orbit has a wider upper bound. A linear program fits new transfers simultaneously across all boxes and projected Newton iterations add trial points. The resulting signed transfer coefficients are integers scaled by $10^{-12}$, adjusted after rounding so that edge coefficients cancel exactly.

From a scratch copy of this folder in the same parent on Worldstream with NumPy, SciPy, python-flint and Clarabel, run

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
D=2 W=.066 python -B many.py trial 41 42 43 44 45 46 47
python -B propose.py both 0 2
python -B propose.py both 1 2
python -B merge.py both full.xz
python -B compress.py full.xz reduced.xz
python -B trim.py reduced.xz proposal.xz bred.log
python -B -c "import sys; sys.path.insert(0, '..'); from check import verify; verify('proposal.xz')"
~~~

The first step is optional and creates a new proposal trial.json. The subsequent commands use the saved both.json. The first compression drops small columns and rounds factors. The last uses a pivoted QR factorization and approximate tolerances from a previous replay of reduced.xz. All proposal steps are untrusted. Numerical tolerances and solver statuses can change across machines. The independent verification is essential after either compression.
