# Optional proposal search

The parent directory already contains all four verification inputs. These scripts only regenerate numerical proposals. The cubic search adapts the [18-point generator](../../references/study/inner/generate.py). The degree-eight factor optimizer extends the [16-point C++ search](../../references/study/zonal/fast16.cpp).

Run from a disposable copy of this directory under the same parent with NumPy, SciPy and g++ available. The commands below were tested on worldstream. The numerical search may round differently on other machines.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH="$PWD/.."
python -B gram.py
python -B packtensor.py certificate 10000 ball
python -B weighted.py
python -B packtensor.py weighted 10000 box
g++ -DSUBDIVIDE -Ofast -march=native -funroll-loops -std=c++20 -fPIC -shared origin.cpp -o origin.so
python -B searchcuts.py 0 2 --tight
python -B searchcuts.py 1 2 --tight
python -B pack.py
mv cuts.xz cuts-tight.xz
python -B searchcuts.py 0 2
python -B searchcuts.py 1 2
python -B pack.py
mv cuts.xz cuts-wide.xz
~~~

Compare the generated files with their counterparts one level up. The angular group acts by signed coordinate permutations in the basis proposed by the quaternion in each tensor. The reported compression error is the discrepancy between the full numerical tensor and its orbit average before rounding. The verifier repairs the cubic in the exact reference enclosure. The C++ search measures an approximate objective on a grid. Only the integer replay determines whether a cut is valid.
