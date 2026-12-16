# Optional proposal search

These scripts are outside the proof. They fit the local face corrections and the three-class Legendre factors jointly, with nonnegative hinge coefficients and small positive semidefinite blocks. The free scalar on ordinary edges accounts for their known total of 51. The fit samples pair intervals and two families of faces. It adds low-slack samples and repeats. The export keeps the leading rank-one part of each three-by-three block and rounds it. Changes in solver versions or hardware can affect the proposal.

Set `N23_BASE` to an absolute path to the N23 research directory with `angles/peak.json` and `faces/faceLP.py`. Use NumPy, SciPy and Clarabel. From this directory in a scratch copy run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
python3 trio.py 6 trial 65
python3 encode3.py trial trial.json
python3 ../angular.py trial.json
python3 ../dual.py trial.json
```

The last two commands check the new proposal. The main verifier uses only the stored JSON in the parent directory and the peak angular coefficients.
