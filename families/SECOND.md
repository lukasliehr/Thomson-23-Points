# A second weak edge on each alternative

[Verifier](../rapid/second.py) · [Per-edge thresholds](open/second.json) · [Proof data](../rapid/second.xz) · [Arithmetic replay](../rapid/logs/second)

Assume one of the three alternative graphs and the usual stationary sublevel. Write $s_1\le s_2\le\cdots\le s_{63}$ for the edge products in nondecreasing order with multiplicities. The [first comparison](../terminal/README.md) already gives $s_1<542/1024$. Now mark a hull edge $e$ and test
$$
 t_e\le 542/1024, \qquad t_f\ge b_e/1024\quad\text{for all }f\ne e .
$$
Here $b_e\ge542$ is the integer from the table. The new witnesses exclude the whole box for each choice of $e$. In particular, if $e$ attains $s_1$, some other edge has strictly smaller product than $b_e/1024$, so
$$
 s_2 < b_e/1024.
$$
This works with ties, also if multiple edges already lie below $542/1024$. The test does not constrain the identity of the other edge.

The resulting uniform bounds are
$$
s_1<.529296875,\qquad s_2<.552734375.
$$
The upper bound for $s_2$ on graph 130 improves to $.5498046875$. Here is the full distribution of the proved thresholds. Each column counts edges, before using symmetries.

| Graph | $542$ | $552$ | $560$ | $563$ | $566$ |
|---|---:|---:|---:|---:|---:|
| 800 | 59 | 1 | 2 | 0 | 1 |
| 130 | 59 | 1 | 2 | 1 | 0 |
| 486 | 53 | 0 | 2 | 2 | 6 |

### Numerical proof

The vertices and edges are first put in queue order. The checker verifies each graph permutation on the entire edge set and checks the group law. It verifies a disjoint cover of all 63 edges of each graph by the orbits of the supplied marked edges. A permutation moving an edge to its representative preserves the hypotheses. Only 158 marked edges need individual tests. No geometric symmetry of a proposed minimizer is assumed.

The proof data are an XZ-compressed JSON array. Each entry consists of the queue index, representative edge index, integer $b_e$, and a tree in [the joint comparison format](../link/README.md). The root intervals in units of $1/1024$ are $[319,542]$ for the representative and $[b_e,828]$ for all other edges. Both children of each subdivision are required and include the shared endpoint. At every leaf the checker takes the same 4,952 integers as in the other trees and performs the complete outward energy comparison. Numerical fitting and the method of choosing the split are not needed to verify a leaf.

The [table](open/second.json) is generated in both labelings and compared byte for byte. Each entry is a triple $[i,j,b_e]$ in the corresponding edge order. The `near` lists use the three-patch labeling, and `main` uses the common missing diagonal labeling. The [interval filter](filter.py) tests the new implication if exactly one product interval can fall below $542/1024$.

### Implication at 62 contacts

At threshold $.53$, a contact is a hull edge by the nonedge bound. If an alternative has 62 such contacts, its unique exceptional edge must have $b_e>542$. Indeed all other products are at least $.53>542/1024$. A value $b_e=542$ on the exceptional edge would directly contradict that. This is a restriction on the location of that edge. Even when $b_e>542$, both the original and the new constraints still apply.

In the [three-patch labels](NEAR.md) the only possible exceptional edges are listed below. On graph 486 they fall into five pairs under its order-two group. This leaves 13 representatives across the three graphs.

| Graph | Possible exceptional edges |
|---|---|
| 800 | 0–17, 3–7, 11–21, 13–17 |
| 130 | 4–9, 5–7, 14–22, 17–22 |
| 486 | 3–16, 4–9, 4–14, 6–9, 9–18, 11–19, 14–21, 14–22, 15–18, 17–22 |

These conditional positions apply to the alternatives only. The 62-contact case on the candidate itself remains part of its exterior proof.

For a separate arithmetic replay, from the package root run

~~~bash
export N23_BASE="$PWD"
(cd rapid && bash build.sh && JOBS=6 python3 -B second.py second.xz 566 --check)
~~~

The last integer is the maximum permitted secondary bound. The strict bounds used by the verifier come from the individual records.
