# Independent checks on the angular and exterior calculations

The main proof uses interval bounds over entire closed boxes. The two optional checks below test the implementations on signed records already present in the archive. They do not enter the proof or its leaf count.

Run the checks on Worldstream from the root of the proof repository, with the same compiler and Python environment as the main replay. The matrix calculation also uses SciPy. If the diagnostic directory is elsewhere, set `N23_BASE` to the absolute path of the proof repository.

~~~bash
bash audit/angular.sh
bash audit/direct.sh
~~~

## Angular comparisons

[The recorded check](angular.log) includes all 4,383 angular records used in the final candidate calculation. There are 16 in the individual floors, 3,134 in the descending comparison and 1,233 in the last orbit-38 trigger.

For each record, [matcheck.py](matcheck.py) recomputes the differential of each corner by differentiating
$$
\alpha_i=\arccos\frac{t_i-t_jt_k}{\sqrt{(1-t_j^2)(1-t_k^2)}}.
$$
It assembles the symmetric form on 63 edge and 126 corner variables, then restricts the corner variables to an orthonormal basis for the nullspace of the 23 sums at the vertices. All 4,383 projected matrices had positive numerical eigenvalues. The smallest was approximately $4.52\cdot10^{-7}$. This check uses ordinary floating point. The proof of positivity uses the interval diagonal-dominance calculation in the main verifier.

The script also captures the interval values immediately before the final mean-value comparison inside the vector kernel. [face.cpp](face.cpp) independently differentiates the whole face expression with long-double dual numbers. It uses arccosines of projected products for angles, Legendre and Chebyshev recurrences, the two hinge terms, both opposite projections and the angular quadratic. It checks center values and derivatives at the centers and corners of sample boxes. Across 50 selected records and 2,100 faces, all 537,600 comparisons at 168,000 points passed. These samples do not certify bounds at unsampled points.

## Exterior comparisons

[direct.py](direct.py) loads 16 selected leaves from the two exterior archives. It performs the original vector and scalar checks and repeats the scalar calculation with smaller local tolerances and larger subdivision limits, as in `rapid/close.sh`. Each reported excess applies to the whole leaf. The indices are zero-based in the lower-child-first traversal of each archive. The selected records had the smallest recorded margins in their respective searches.

[All three replays](direct.log) passed on each selected record. For leaf 2792 of `case37.xz`, the respective excesses were above $7.62\cdot10^{-7}$, $7.45\cdot10^{-7}$ and $1.34\cdot10^{-5}$. Changing local tolerances can change the positive margin because the boxes and the associated lower estimates change.
