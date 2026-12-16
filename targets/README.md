# Three open hull cells

The [new 22 cuts](../endgame/open-slabs.json) use a wider neighborhood than the original candidate chart. Substitute these when using that chart.

The files [486](hull-486.json), [600](hull-600.json), and [744](hull-744.json) are machine-readable inputs for the next comparisons. Run `python -B targets/make.py` from the top level to check them. All three are triangulations of the **hull**. Each allows weak edges. Graph 744 with every edge known strong has already been excluded. Each file here still has an open domain.

* The integer index is zero-based in [the minimum-degree-five list](../maps/min5.g6). `local_to_graph6` gives the permutation from the file's labels to the graph6 record. For 600 the file uses the stationary reference labeling, so the [22 contact cuts](../candidate/open-slabs.json) apply directly.
* Each row of `product_bounds_e9` is $[i,j,l,h]$, giving the closed product interval $[l,h]10^{-9}$. The lower endpoints for pairs with common neighbors are rounded down. These are safe initial intervals. Retain the graph, orientation and stationarity conditions when using them.
* `seed` gives the first positively oriented face, after a possible global reflection. `inputs` lists 43 pairs. Start with the three pair products of the seed, then take two further products per entry of `additions`. An entry $(i,j,k)$ means to place the new $k$ using the frame of the known ordered edge $(i,j)$, with positive component along $x_i\times x_j$. The formula is in [the strategy](../STRATEGY.md).
* `closure_edges` lists the other 20 edges to constrain after placing the new points. `faces` is the oriented triangular tiling and `hinges` gives $(i,j,k,l)$ with oriented faces $(i,j,k)$ and $(j,i,l)$. Every edge occurs in exactly one hinge.
* For 600 a lower cut on the weakest orbit is the pair $(2,6)$ at $t\le.607098595$. The subcase $t\le.53$ is a useful first stress test for a weak edge. Other orbits can have weak edges too. No symmetry on an unknown realization is implied by these choices.

The checker verifies the exact graph bytes, the candidate relabeling, orientation consistency and coverage of the edge inputs and outputs. It does not assert that a chart has any solution.
