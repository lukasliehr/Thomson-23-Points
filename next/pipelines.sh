#!/bin/bash
# All stress tests. Run in a scratch directory with compile.sh full completed.
set -euo pipefail
export LC_ALL=C OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -s 65536
export PT=plantri58/plantri.c
bash generate.sh
for n in 19 20 21 22 23; do
  ./screen inputs/hard$n.g6 results/hard$n.left >results/hard$n.log
done
bash runqueues.sh hard{19..23}
bash bonus.sh hard{19..22}
./bsingle results/hard22.c results/live22 70 strong.gt > logs/live22
./sitetree results/live22 results/open22 151 strong.gt 5000 2000000000 v >logs/sites
./group results/hard23.r results/hard23.s 44 sharp.gt >results/hard23.slog
bash paint.sh hard23
cp results/hard23.deg results/hard23.p
bash band5.sh
bash paint.sh fifth23
bash band6.sh
bash hold.sh
bash smalltrees.sh
bash sixthtrees.sh
