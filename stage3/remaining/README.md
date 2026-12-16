# The 129 outstanding hull graphs

This directory contains the remaining cases, not a proof of their feasibility. [The derivation](../../GLOBAL.md) and [the graph-pass arithmetic](../README.md) are in the full package. All graph indices and labels start at zero.

* [open.csv](open.csv) gives graph6 keys and degree counts. The queue index refers to the previous 8,746-graph queue. The min5 index, where present, refers to the earlier minimum-degree-five list. They are different numberings. The candidate is queue index **1755**, minimum-degree-five index **600**.
* [open.g6](open.g6) has all 129 keys in CSV order. [alternatives.g6](alternatives.g6) has all 128 except the candidate.
* [charts.jsonl.xz](charts.jsonl.xz) contains the same 129 cases, one JSON object per line after XZ decompression. It can be read with the Python standard library. The uncompressed SHA-256 is `eb9217b830139003d9c57352127bab6bf25cfa42a600a5f0241dcb7441b96915`.
* [tasks.csv](tasks.csv) expands a sufficient covering family of comparisons. It contains 7,186 alternatives indexed by a minimum-product edge orbit and 17 candidate comparisons. Each row is an open task. The rows overlap at ties. A successful whole-graph exclusion supersedes every task on that graph.

## Chart convention

For each record, `chart_to_queue[i]` is the graph6 vertex corresponding to chart label $i$. Use **chart labels** for the pair bounds, construction, orbits and tasks. On the candidate they agree with the reference configuration, and the permutation is nontrivial. On the other 128 graphs they are already queue labels. Each `product_bounds_e9` row $[i,j,l,h]$ denotes the closed product interval $[l,h]10^{-9}$. The edges and nonedges obey the hull, path and common-neighbor restrictions in the full package. The chart still requires unit vectors, all hull supporting inequalities, the prescribed orientation and stationarity.

The seed is a positively oriented face, after a possible common reflection. For $s=t_{ij}$ and $u=t_{ik},v=t_{jk}$ form an orthonormal frame
$$
 e_1=x_i,\qquad e_2=(x_j-sx_i)/\sqrt{1-s^2},\qquad e_3=e_1\times e_2.
$$
Place the seed with first vector $(1,0,0)$ and second vector $(s,\sqrt{1-s^2},0)$. For the third vector of that face and for every later triple $[i,j,k]$ of `additions`, use
$$
 x_k=u e_1+\frac{v-su}{\sqrt{1-s^2}}e_2
 +\frac{\sqrt{1-s^2-u^2-v^2+2suv}}{\sqrt{1-s^2}}e_3.
$$
The positive sign follows from the consistent orientation of the radial tiling. The face plane bound and nondegeneracy ensure a strictly positive height. There are three seed products and two for each of twenty placements. These are the 43 entries of `inputs`. The remaining 20 hull edges, listed as `closure_edges`, are constrained outputs of these formulas, as are all 190 nonedges.

For a hinge $[i,j,k,l]$, the oriented faces are $(i,j,k)$ and $(j,i,l)$. If $u',v'$ refer to $l$ and $D,D'$ are the two positive square roots in the numerator above, its exact opposite product is
$$
 t_{kl}=uu'+\frac{(v-su)(v'-su')-DD'}{1-s^2}.
$$
The minus sign uses opposite normal coordinates. This is valid for a triangulation of a flat facet as well.

## Covering the tasks

On an alternative, the two integers in `min_edge_strict_cap` give the numerator and denominator of the bound on $s=\min_e t_e$. The list `edge_orbits` uses verified adjacency permutations. Every minimum edge can be relabeled to the representative of its orbit. In a row of kind `minimum`, constrain **all** hull edge products to be at least the representative product, and the latter to be at most the rational cap, including the boundary for interval work. The necessary mathematical bound is strict. If an interval $[l,h]$ is used for the minimum, improve all edge lower bounds to $l$, then use the corresponding common-neighbor inequality and any applicable crossing caps. This rule assumes no symmetry of the point positions.

On the candidate, impose the specified upper or lower constraint on the representative pair along with the ordinary whole-graph conditions. The 17 candidate comparisons are independent of the alternative minimum-edge cover. Their union covers the exterior of the certified chamber up to the graph action. [The chamber note](../../chamber/README.md) gives the extra conditional ordering of three lower cuts.

~~~python
import json, lzma
with lzma.open("charts.jsonl.xz", "rt") as source:
    cases = [json.loads(row) for row in source]
assert len(cases) == 129
candidate, = (r for r in cases if r["min5_index"] == 600)
assert len(candidate["exterior"]) == 17
~~~
