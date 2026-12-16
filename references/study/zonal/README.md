# Graph-specific energy tests for 17 and 18 points

The later [full N18 histogram pass](HISTOGRAM.md) uses stronger intervals and covers all supplied histogram survivors. The comparison below documents the earlier, broader boxes for 17 and 18.

At contact threshold $a=0.37$, five Legendre degrees eliminate nearly all the supplied dense planar graphs in one box. Degree six helps more for 18 points. The difficult cases are concentrated near changes of a few diagonals. These are **conditional graph exclusions**. A complete proof also needs the reduction to the graph lists, coverage of the remaining graphs and the local argument for the candidate.

## Inputs and arithmetic

Call a pair a contact when $t_{ij}=x_i\cdot x_j\ge a$. The graph lists come from [the census](../census/) and [the extra three-cut enumeration](../geometry/). Here $d=3N-6-|E_{\rm graph}|$, all degrees are 4 through 6, and every face is a triangle or a quadrilateral ($H=0$). The input includes the four-connected lists and the additional three-connected graphs with a separating triple and every triangle facial. Counts refer to these supplied lists. The replay compares whole graph6 labels and makes no completeness claim about the lists.

For the main runs, [separation and common-neighbor checks](../separation/) give the following constants for stationary configurations below the cutoffs. The interval in the last column is forbidden for pairs with zero common neighbors.

| $N$ | Energy cutoff | $b$ | Forbidden interval |
|---|---:|---:|---|
| 17 | 106.050404829 | .734 | [−.04, .50] |
| 18 | 120.084467448 | .744 | [−.08, .56] |

[replay.py](replay.py) normalizes the saved decimal vectors, encloses each square root by integer squaring, and checks strict upper bounds of 106.0504048286188 and 120.0844674474924 respectively. No stationarity of those decimal vectors is needed. A contact uses $[a,b]$ and a noncontact $[-1,a]$, intersected with the appropriate side of the forbidden interval when applicable. For $m>0$ common neighbors, Cauchy–Schwarz applied to $x_i+x_j$ and their sum gives
$$
t_{ij}\ge 2ma^2/(1+(m-1)b)-1.
$$

For factors with $N$ columns let $Z_\ell=F_\ell^T F_\ell$. The addition theorem implies that $[P_\ell(t_{ij})]$ is positive semidefinite. Thus for the corresponding chord intervals $I_{ij}$,
$$
E\ge-\sum_\ell\operatorname{tr}Z_\ell+
\sum_{i<j}\min_{r\in I_{ij}}
\left(1/r-2\sum_\ell(Z_\ell)_{ij}P_\ell(1-r^2/2)\right).
$$

The method follows [N16's five-degree certificate](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/zonal/README.md) and its [search and replay programs](https://github.com/lukasliehr/Thomson-16-Points/tree/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/zonal). The two C++ source snapshots are from that revision. [prepare.py](prepare.py) changes the dimensions and cutoff, and supports a sixth degree with four more rows. Ranks are $(9,3,4,3,2)$ or $(9,3,4,3,2,4)$. Only factors rounded to integer multiples of $2^{-15}$ are checked. [table.py](table.py) computes rational Bernstein coefficients on 16 chord segments for a whole graph, or 32 for subdivision. It divides by the positive chord coefficients and rounds down in units $2^{-26}$. The integer kernel charges one rounding unit times the magnitude of each negative multiplier. It checks the signed 64-bit bounds on the linear forms and uses a signed 128-bit accumulator for the whole sum. The output is rounded down in units $2^{-42}$. Every accepted leaf must exceed the cutoff strictly. Binary splits partition the exact segment indices and both children must pass.

## Main results

| $N$ | $d$ | Four-connected keys | Pass degree 5 | Added by degree 6 | Open after one box | Open after 31 nodes | Additional three-cut keys, all passed degree 5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 17 | 0 | 230 | 220 | 0 | 10 | 7 | 0 |
| 17 | 1 | 8,414 | 8,312 | 0 | 102 | 58 | 116 |
| 17 | 2 | 136,860 | 136,268 | 9 | 583 | 214 | 8,469 |
| 18 | 0 | 373 | 333 | 5 | 35 | 16 | 0 |
| 18 | 1 | 16,589 | 16,205 | 67 | 317 | 116 | 174 |
| 18 | 2 | 337,823 | 335,904 | 473 | 1,446 | 401 | 17,238 |

The 31-node pass permits at most 16 leaves per resolved graph. It uses degree five for 17 and degree six for 18. The first-pass witnesses and the binary trees were read back, with input hashes and counts in the [N17](replay17.log) and [N18](replay18.log) replay logs, the [N17](cut17-replay.log) and [N18](cut18-replay.log) tree logs, and the [N17](extras17-replay.log) and [N18](extras18-replay.log) three-cut logs. The graph6 files in [full](full/) give the actual unresolved keys after one box, 31 nodes and 4,095 nodes in files ending in `.left`, `.remaining` and `.after` respectively.

For $d=3,4,5,6$ we took **separate samples of 8,000 graphs per stratum** using the census reservoirs. Numbers left by the one-box test were [28, 10, 1, 3 for 17](replay17r.log) and [6, 2, 1, 0 for 18](replay18r.log). These are sample counts. In particular zero failures in one sample cannot exclude an entire stratum. [profile-left.log](profile-left.log) records the presence of adjacent degree-four vertices in unresolved keys.

## Triangulation follow-up

With 4,095 nodes per triangulation, [N17](deep17-replay.log) retains four and [N18](deep18-replay.log) retains eight. Every one of the four graphs for 17 is isomorphic to a graph obtained by choosing a diagonal in each of the candidate's five quadrilateral faces. The two diagonal products in each face are about .30902 and .25688. For 18, one survivor is [the candidate](candidate.log), and four others are obtained by replacing one or two edges of product .45582 by their opposite diagonals of product .20341. [neighbors.log](neighbors.log) supplies explicit permutations, found by [neighbors.py](neighbors.py).

Further [triangulation checks](ledger.log) leave one N17 key and four N18 keys including the N18 candidate. The N17 tree with 52,361 leaves uses [planarity at .33](../cross/N17-330.log). A graph with 45 edges at .37 cannot gain an edge at .33, so its noncontacts have product at most .33 and the .33 zero-common-neighbor cutoff applies. These triangulation results concern the earlier lists. The [full N18 reduction](HISTOGRAM.md) credits four relevant trees only after explicit relabeling and replay.

## Numerical diagnostics

The [collocation experiment](extra.log) uses [pilot.py](pilot.py) and [extra.py](extra.py), adapted from N16's [search.py](https://github.com/lukasliehr/Thomson-16-Points/blob/094168ed9815742b62607a49b38f8a9c9fc9f3be/Certificates/Reference/smaller/zonal/search.py). It samples each interval, solves an SDP, projects onto positive semidefinite matrices, and adds approximate critical points of the degree-$2L+1$ derivative equation in the chord. Both objective columns are numerical diagnostics. Adding a .30902 diagonal in N17 at threshold .35 gives a deficit of about .05171 at $L=5$ and .05084 at $L=6$. Deleting a .45582 edge in N18 at threshold .39 gives deficits of .04888 and .03895. For comparison, deleting a .47254 edge in N16 at threshold .30 gives .04740 at both degrees.

The [boundary experiment](boundary.log) starts at the numerical candidate and moves one product to the threshold by constrained optimization. The resulting energy increases, about .000157 at threshold .35 for N17 and .001227 at threshold .39 for N18, describe feasible nearby examples up to numerical tolerance. They give no lower bound. [minima.py](minima.py) used 384 independent random starts per size, finding only the candidate energy for 17 and 18 and two energies for 16. This gives no guarantee that all stationary points were found.

## Reproduction

The bundled `inputs.tar.gz` contains the exact graph6 inputs. On little-endian Linux, with Bash, g++ supporting C++20 and signed 128-bit integers, Python with assertions enabled, NumPy, SciPy and Clarabel, run

```bash
bash reproduce.sh 5
```

[reproduce.sh](reproduce.sh) writes a fresh working folder, searches for new witnesses, and replays them from disk. Floating searches can produce different factors and trees on other hardware. Acceptance uses the fixed-point checks described above. The original search ran on worldstream under `~/thomson-17-32-study/zonal/` with `~/N16/env/py/bin/python`. The uncompressed graph labels, all original witness streams and the compiled libraries remain there. The local package omits the large generated streams. To replay a whole-graph stage without any new numerical search, run `OUT=full python3 replay.py 1 17,37 18,37` in the folder containing those streams and libraries.
