#!/bin/bash
set -euo pipefail
opts=(-std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I"$N23_BASE/link" -I"$N23_BASE/rapid" -shared -fPIC -DSHARED)
sed -e '/^struct Octets:public Face{/a#include "metric8.inc"' -e '/for(int i=0;i<3;i++)transfer/a\       if(extra)residual(*extra,m,t,r,di0,di,val,der);' "$N23_BASE"/rapid/octets.hpp > octetCov.hpp
sed -e 's/struct Verifier {/#include "octetCov.hpp"\nstruct Verifier {/' -e 's/^       Face f;/       Eight::Octets f;/' metric.cpp >vector.cpp
grep -q 'if(extra)residual' octetCov.hpp
grep -q 'Eight::Octets f;' vector.cpp
g++ "${opts[@]}" metric.cpp -o metric.so
g++ "${opts[@]}" vector.cpp -o vector.so
