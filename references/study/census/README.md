# A planar census for choosing the next Thomson proof

All counts are conditional on stated graph restrictions. Graphs are counted up to relabelling and reflection. A 3-connected planar graph has a unique spherical embedding up to reflection. The analytic prerequisites and the energy tests on survivors are separate arguments.

## N18 with a three-connected contact graph

At contact threshold \(0.37\), assume a simple 3-connected plane graph with every triangle facial and degrees 4 through 6. Write \(m\) for the contact count, \(T\) for 3-cycles, \(d=3n-6-m\), and \(n_4\) for the number of degree-four vertices. Euler's formula gives

\[
H=T-2m+4(n-2)=\sum_{F:\,|F|\ge4}(|F|-4).
\]

For \(H=0\) there are \(d\) quadrilaterals, and for \(H=1\) there is one pentagon and \(d-2\) quadrilaterals. All other faces are triangles.

Use the [N18 count bounds](../counts/README.md) \(H=0,\ m\ge43,\ n_4\le\min(6,4+d)\). The [nine pair histogram inequalities](../special/README.md) additionally assume stationarity, energy at most 120.084467448, pair products at most 0.744, and that products of pairs without common neighbours avoid \((-0.08,0.56)\). Every contact has at most two common neighbours by the facial triangle assumption. No restriction beyond the degree bound is imposed on the common neighbours of noncontacts.

| Graph family | Before histogram | After histogram | After histogram and at least 1, 2, 4 incident triangles for degrees 4, 5, 6 |
|---|---:|---:|---:|
| 4-connected | 10,103,396 | 2,292,053 | 2,225,924 |
| 3-connected with a separating triple | 1,124,209 | 320,718 | 206,998 |
| Combined | **11,227,605** | **2,612,771** | **2,432,922** |

All 2,612,771 graphs were supplied to the [zonal screening](../zonal/) without imposing the optional triangle minima. Counts by deficit from 0 to 5 are 115, 4,309, 74,061, 508,211, 1,247,956 and 778,119. See [the full table](histogram_all.txt), [4-connected part](histogram.txt) and [separating triples](histogram_extra.txt). The additional rows on adjacency of degree-four vertices and stronger triangle minima illustrate possible future cuts. No such inequality is assumed for the 2,612,771 count.

The [direct 3-connected scan](allpoly.c) does not classify separators. It uses plantri with face sizes at most four and counts all 3-cycles, accepting exactly \(2m-64\) of them. This is equivalent to requiring every 3-cycle to be facial. During the edge deletion phase each vertex of degree four keeps its incident edges, so \(n_4\) can only increase. With \(m-43\) deletions available, a degree over \(6+(m-43)\) cannot reach six. These two observations justify the early exits in [capped.c](capped.c). The four generator shards used 58.49 CPU seconds combined before the histogram tests.

[compare.py](compare.py) checks the direct scan against a split enumeration from the [4-connected run](capped.c) and the [separating-triple run](../geometry/links.sh). All 5,109 nonempty cells agree, jointly classified by \(d,n_4\), the common-neighbour counts attained on degree-four pairs joined by an edge, triangle profiles, and histogram exclusion status. Both enumerations use plantri. Confidence in this generator remains a separate dependency.

### Replay of the N18 results

Run from a scratch copy of this directory with the sibling folders in place. The scripts use the shared Worldstream compiler and Python when available. They need a C and C++20 toolchain, shell utilities and Python 3. [plantri_setup.sh](plantri_setup.sh) fetches the pinned generator release unless its tarball is already present. The histogram script checks the exact digest of the [generated integer header](../special/hist18.h). See [the certificate replay](../special/replay.sh) to validate the header's mathematical premises.

For the direct count, run

    bash plantri_setup.sh
    bash allpoly.sh

To regenerate the actual graph6 inputs in the labelling and order used by the zonal pilot, additionally run

    bash histogram.sh
    bash survivors.sh
    (cd ../geometry && bash links.sh)
    bash histogram.sh extra
    bash survivors.sh extra
    python -B compare.py

The [4-connected survivor digests](18-hist.sha256) and [extra survivor digests](18-extra-hist.sha256) fix the lists. The Python check and a breakdown of the table can also be run from the included CSVs alone.

    python3 -B compare.py
    python3 -B histogram.py --external all18-?.csv

## Four-connected comparison across sizes

The remaining tables concern only simple 4-connected planar graphs with degrees 4 through 6. Every triangle is facial automatically.

| Conditions | N15 | N16 | N17 | N18 |
|---|---:|---:|---:|---:|
| Any edge count and faces | 666,448 | 5,369,792 | 43,820,636 | 361,888,758 |
| \(H\le1,\ d\le6-H\) | 532,567 | 3,488,851 | 21,155,969 | 118,252,029 |
| Previous row plus N16 degree-four and link rules | 192,532 | 1,288,969 | 8,241,687 | 49,050,660 |
| \(H=0,\ d\le6\) only | 378,838 | 2,503,835 | 15,681,504 | 91,456,373 |
| \(H=0,\ d\le6,\ n_4\le6\) | 73,962 | 386,891 | 1,994,880 | 10,218,820 |

The [N16 stationary count table](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/bounds/README.md#5-stronger-counts-at-stationarity) caps \(n_4\) at 4, 5, 6, 7, 7, 8, 9 in deficit order for \(H=0\), and at 4, 5, 6, 6 for \(H=1,d=2\ldots5\). In a 4-connected planar graph the possible links are subsets of the cyclic edges on the neighbours. The [N16 link table](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/reduction/links.txt) then requires at least 1, 2, 4 incident triangles for degrees 4, 5, 6 respectively. When a degree-five vertex has exactly two, they must be nonconsecutive. Applying these rules to other sizes is a sensitivity test. They have only been proved for the N16 argument's own parameters.

The [N16 planar replay](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/maps/planar/README.md) additionally uses 6,132 pattern exclusions to reach 68,205 graphs before the sharper degree-four cap, then [53,790](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/partition.py) afterwards. Our N16 triangulation row before the exclusions agrees with the [independent N16 enumeration](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/reduction/PROOF.md#test-case-with-only-triangles), including the counts 2, 5, 30, 50, 55, 8, 3 by degree-four count. The [N15 direct proof](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/twelve/PROOF.md) permits crossings, so the N15 column above measures a hypothetical common graph family.

### Two useful local tests

The first two columns start from \(H=0,d\le6,n_4\le6\). The rightmost column uses \(H=0, m\ge43, n_4\le\min(6,4+d)\) for N18. Each row varies one condition. Here \(c\) is the number of common neighbours of an adjacent pair of degree-four vertices. The triangle conditions concern every degree-four vertex.

| Further requirement | N17 | N18 | N18 with sharper counts |
|---|---:|---:|---:|
| None | 1,994,880 | 10,218,820 | 10,103,396 |
| Exclude \(c=2\) | 446,111 | 2,504,934 | 2,470,619 |
| Exclude \(c=1,2\) | 83,169 | 512,608 | 511,037 |
| No adjacent degree-four vertices | 77,676 | 471,271 | 470,352 |
| At least two incident triangles | 1,894,251 | 9,595,835 | 9,510,237 |
| At least three incident triangles | 776,191 | 3,734,028 | 3,728,485 |
| Four incident triangles | 12,074 | 51,560 | 51,420 |
| Four incident triangles and no adjacent degree-four vertices | 2,972 | 12,997 | 12,988 |

The first proposed pair tests are \(c=2\) and \(c=1\). A typed energy or stationarity inequality could use two singleton centres, \(c\) shared neighbours, two classes of \(3-c\) exclusive neighbours, and \(n-8+c\) other points. Fix all pairs incident to either centre. The single-centre alternative for N18 would exclude every degree-four star whose four neighbours do not form a cycle. These proposals need fresh inequalities. At threshold 0.37 the numerical N17 candidate has five degree-four vertices with two incident triangles each, so demanding three triangles would exclude that candidate. The numerical N18 candidate has two antipodal degree-four vertices and each sees four incident triangles.

Without a cap on \(n_4\), for \(H=0,d\le6\) the no-adjacency test leaves 77,931 and 476,950 graphs for N17 and N18. The [N15 expansion condition](https://github.com/lukasliehr/Thomson-15-Points/blob/dfd99ebf0dd46cd001c20d7a79033d0934b56c69/Certificates/Reference/reduction/day/GRAPH.md#2-vertex-expansion) would instead leave roughly 0.90 and 5.66 million, estimated from the [sample](cut_stats.txt). The expansion calculation uses just the four-vertex cuts in 4-connected graphs. A minimal four-cut has at most two components after deletion since each touches all four separator vertices, and three would give a \(K_{3,3}\) minor.

### Reproduction of the four-connected comparison

The [plantri 5.8 distribution](https://users.cecs.anu.edu.au/~bdm/plantri/) and its guide document the generator. [replay.sh](replay.sh) uses the same pinned tarball, compiles the plugins and reruns the tables. The main N18 run used 4 shards, visited 1,485,904,627 graphs and took 797.46 CPU seconds. [census.c](census.c) counts all generated graphs without pruning, checking link incidences around each vertex. [pairs.c](pairs.c) separately tallies the adjacency tests with the face and edge bounds applied during generation. [no44.c](no44.c) repeats the no-adjacency count with pruning. A degree-four endpoint cannot lose any more edges in the plantri deletion phase, so its edge to another degree-four endpoint persists. The pruned and unpruned runs agree on every \((d,n_4)\) cell.

From this directory, the stored CSVs suffice to replay the table arithmetic with ordinary Python 3.

    python3 -B summarize.py
    python3 -B pairs.py
    python3 -B profile.py

See [counts.txt](counts.txt), [pairs.txt](pairs.txt) and [profile.txt](profile.txt). The optional [graph6.sh](graph6.sh) regenerates the screening lists after the main replay. Files named N-dD.g6 cover the entire \(H=0\) stratum at deficit D from 0 to 2. Files named N-rD.g6 select the 8,000 smallest SplitMix64 priorities per stratum from 0 to 6, or all graphs where fewer exist. The sample is deterministic and was used for exploratory work. [extra.c](extra.c) adds a separate N17 list for simple 3-connected graphs with a separating triple, degrees 4 to 6, the same faces and no nonfacial triangles, yielding 0, 116 and 8,469 extra graphs at deficits 0, 1 and 2. SHA-256 digests are recorded in [graph6.sha256](graph6.sha256). Full proof use would require trusting or auditing the generator, or replaying an independent enumeration. The [environment recovery record](recovery/README.md) documents a temporary shared-toolchain interruption.

