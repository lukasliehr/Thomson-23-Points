# N18 histogram survivors at threshold 0.37

The [final queue](n18-queue.csv) contains **70 graph keys, including the candidate and 69 alternatives**. The checks remove 2,612,701 of the 2,612,771 supplied keys. All 70 need further work to turn this reduction into a global optimality and uniqueness proof.

The [census](../census/README.md) supplies 2,612,771 graph6 records after the [histogram inequalities](../special/README.md). Of these, 2,292,053 are four-connected and 320,718 have a separating triple. Every record enters the energy test. The result is conditional on the combinatorial reduction and those supplied lists.

## Energy boxes

Write $m$ for the number of common contacts of a pair and $d=48-|E_{\rm graph}|$ for the graph deficit. The [separation checks](../separation/README.md) imply the following closed intervals, enlarged at endpoints for safety. The energy cutoff is 120.084467448. Normalizing the saved decimal vectors in [min18/0.txt](min18/0.txt) gives energy below 120.0844674474924 by [integer square-root comparisons](replay18.log).

| Common contacts | Contact | Noncontact |
|---|---|---|
| 0 | [.60, .744] | [−1, −.18] |
| 1 | [.45, .744] | [−.7262, .25] |
| 2 or more | [.37, .744] | $[2m(.37)^2/(1+(m-1).744)-1, h]$ |

Initially $h=.37$. A noncontact with product at least .36 can be added to the drawing by [planarity at .36](../cross/N18-360.log). Its arc must lie inside one face, since a third point on the arc would violate the separation bound. Every face is a triangle or quadrilateral, so this is a diagonal. Every side of that quadrilateral has at most one common contact because every triangle is facial. Let $Q$ be the adjacency matrix restricted to edges having at most one common contact. A possible diagonal must satisfy $(Q^2)_{ij}\ge2$. The test sets $h=.36$ for all other noncontacts with $m\ge2$. It makes no converse assumption. The final 8,191-node pass sharpens .36 to .35 by the [mixed crossing certificate](../cross/N18-mixed.log). A new arc with product at least .35 crossing an existing .37 contact would have diagonal sum at least .72.

The [integer Legendre test](README.md) uses five degrees on the first attempt, six on its failures, then six on binary subdivisions. An unsuccessful search leaves the whole key open. Only full trees with both children accepted remove graph keys. All numbers below count keys still open after each stage. The column before the first stage counts the supplied records.

| Deficit | Input | One box | 31 nodes | 511 nodes | 4,095 nodes | Prior trees |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 115 | 29 | 13 | 11 | 8 | 4 |
| 1 | 4,309 | 175 | 76 | 33 | 21 | 21 |
| 2 | 74,061 | 656 | 210 | 71 | 37 | 37 |
| 3 | 508,211 | 1,102 | 276 | 77 | 26 | 26 |
| 4 | 1,247,956 | 1,022 | 192 | 31 | 12 | 12 |
| 5 | 778,119 | 519 | 56 | 9 | 1 | 1 |
| **Total** | **2,612,771** | **3,503** | **823** | **232** | **105** | **101** |

[One-box replay](hist-replay.log) accepts 2,608,372 degree-five witnesses and 896 additional degree-six witnesses, including all 320,718 three-cut records in degree five. The [31-node](histcut-replay.log), [511-node](histdeep-replay.log) and [4,095-node](histlast-replay.log) stages each re-read every accepted tree from disk. [Four more trees](reuse.log) checked on earlier triangulation labels apply by the [explicit permutations](tri-transfer.log). The [profile counts](hist-last.log) show that every one of the original 3,503 survivors already satisfies the optional triangle minima 1, 2 and 4 for degrees 4, 5 and 6 and the bound of five degree-four vertices at 46 edges. None of those optional conditions was used to remove keys.

## Final pass

The [8,191-node replay](refine-replay.log) removes 31 of the 100 remaining alternatives by 77,770 accepted leaf inequalities. The candidate was retained separately. The [ledger](final.log) checks the exact set difference, including the four prior transfers. The full graph6 record is the key at every transfer and replay.

| Deficit | Final open keys | Matched by eight contact edits | Matched without replacements |
|---|---:|---:|---:|
| 0 | 4 | 4 | 1 |
| 1 | 16 | 12 | 1 |
| 2 | 24 | 16 | 4 |
| 3 | 17 | 10 | 4 |
| 4 | 8 | 5 | 5 |
| 5 | 1 | 0 | 0 |
| **Total** | **70** | **47** | **15** |

The candidate counts in all three columns. Thus 46 alternatives and the candidate have explicit edit descriptions. The remaining 23 require other descriptions. [nearby.py](nearby.py) tested all three choices on each of eight pairs and [recorded](n18-refined.edits.csv) one permutation per matching graph.

## Labels

The [point correspondence](labels.json) maps zero-based row $i$ of [the project points](../N18/points.txt) to row $p_i$ of [the pilot](min18/0.txt). It verifies the .37 threshold graph and the eight weak edges by rational comparisons of normalized decimal vectors. Their normalized Gram entries differ by at most $1.03\times10^{-7}$, so the two point tables serve as numerical references. All permutations below are combinatorial.

The [queue](n18-queue.csv) identifies each graph by the full graph6 record. The shorter ID uses the first 16 hexadecimal digits of SHA-256 on that record without its newline and depends on labeling. Each nonblank status is indexed in the order below. K keeps the weak contact, D deletes it and X replaces it by the opposite diagonal. The three operations concern edges in the original reference.

| Position | Contact | Opposite |
|---:|---|---|
| 1 | 0–6 | 1–15 |
| 2 | 0–17 | 1–3 |
| 3 | 2–5 | 8–16 |
| 4 | 2–9 | 7–16 |
| 5 | 5–10 | 11–16 |
| 6 | 6–12 | 1–14 |
| 7 | 12–17 | 1–13 |
| 8 | 9–10 | 4–16 |

The column `project_to_graph` sends project label $i$ to a label of the row's graph6 graph. If `pilot_to_graph` is $q$, then `project_to_graph` is $q\circ p$. [final.py](final.py) reconstructs each matching graph from the project labels and checks every byte of its graph6 encoding. A blank status indicates no match found among these edits. This test makes no assertion about realizability, stationarity or uniqueness of the chosen permutation.

## Replay

The original input files and generated witness streams remain on Worldstream. For a fresh check of the stored results without numerical searches use

```bash
cd ~/thomson-17-32-study/zonal
bash hist-recheck.sh 5
```

[hist-recheck.sh](hist-recheck.sh) works in a fresh directory, checks census hashes, re-decodes each graph individually, replays all exact leaf checks, verifies the transfer permutations and reconstructs the queue. The final CSV must compare byte-for-byte. The [first pass](histsweep.py) stores records in chunks of 4,096 graph6 rows. Each record begins with degree 5 or 6 and the corresponding dyadic factors, or zero with a matching full key in the chunk's open list. The [separate replay](histreplay.py) checks that the records match the original input rows in order and the computed boxes agree. Tree files keyed by full graph6 strings live alongside these streams under `hist/`. Prior witnesses live under `full/`.

For new witnesses use the census instructions to regenerate both graph6 families, then run `bash hist-run.sh 13` in this directory with the Worldstream Python and g++ on the search path. The [driver](hist-run.sh) creates a separate directory. It requires a little-endian Linux host, Bash, GNU utilities, C++20 with 128-bit integers, Python 3.12 with assertions, NumPy, SciPy and Clarabel. Different hardware can change floating searches and the resulting queue. The archive here keeps the compact graph lists, programs, replay records and mappings. All original factor streams stay on Worldstream.
