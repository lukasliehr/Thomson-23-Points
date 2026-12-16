# The remaining N23 computation

Read [the chart guide](../README.md) before interpreting the labels. The four diagonal patterns include the candidate. A set bit selects the second diagonal. The shared input domain is specified by [common.json.xz](common.json.xz). The full proof of the reductions is in the separate disk package.

* [graphs.csv](graphs.csv) and [graphs.g6](graphs.g6) give the graph keys, in the previous queue numbering.
* [tests.json](tests.json) gives the ordered two-region cover in **main labels**. The first includes all completion masks. The second applies only to the zero mask, with the six previous lower bounds in the file. The representative can be chosen to minimize the product over its listed images for each test.
* [three.json](three.json) specifies the compact three-patch tests. [near.json.xz](near.json.xz) provides an [alternative labeling](../NEAR.md) that changes at most two candidate diagonals. It uses the same disk. Its graph identifier always refers back to the main mask.
* [subregions.json.xz](subregions.json.xz) further restricts the masks listed in its records. Each hexadecimal pair gives two sets of edges in the supplied ordering for its own mask. The first set has product at most $9/16$ and the second at least $9/16$. Use the union over the pairs in that record.
* [second.json](second.json) gives the [second-edge caps](../SECOND.md) for all 63 potential minimum edges per alternative in both labelings.
* [ties.json](ties.json) gives necessary conditions on [simultaneous flat facets](../TIES.md) in the original queue labels.
* [filter.py](../filter.py) can process a supplied 43-dimensional interval box. Run `python3 -B families/filter.py` in the extraction for its regression tests. It requires python-flint. No graphical display or numerical optimization solver is needed.

Both comparisons remain open.

[quotient.json](quotient.json) supplies one representative per orbit of the binary conjunctions. See [the chart guide](../README.md) for the restrictions on combining label choices. The filter mode `quotient` accounts for those restrictions.
