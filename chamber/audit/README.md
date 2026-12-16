This is an optional numerical regression test of the stage3 checker, independent of the chamber proof. In chamber/audit on Worldstream, build with the same strict flags.

~~~sh
g++ -std=c++20 -O3 -march=native -ffp-contract=off -fno-math-errno -I../../stage3 cross.cpp -o cross
./cross
~~~

An independent direct evaluation in long double uses angle formulas and a complex-step pair derivative. On the tested snapshot, all 48,000 pair values and derivatives lay in their enclosures, and all 63,952 sampled values of face expressions were above the indicated lower bounds. This test does not replace a full replay.

