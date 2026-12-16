# Other numerical probes

These scripts do not enter either replay. Use the same search setup as in [the main note](../README.md). Work in the angles search directory after building the oracle, with `src` set to the absolute repository root, and invoke the scripts by path. `PYTHONPATH=$PWD` allows the grading script to find the search module.

The `oppfit.py` and `typedfit.py` pilots add terms from the edge-normal and edge-sum projections at a hinge. For a common edge with opposite labels $k,l$, the two normal heights sum to at most $\sqrt{2-2t_{kl}}$, and the two projections on the normalized edge sum add to at most $\sqrt{2+2t_{kl}}$. The scripts replace these square roots by upper Taylor polynomials through degree five. Subtracting these polynomial values and adding the projection terms is valid with nonnegative weights. In these trials the shared weights typically returned to zero, while weights grouped by edge type stayed small.

The `colorfit.py` pilot uses a three-color quantization of a smoothed degree defect. It suggested no clear benefit relative to the costs of computing the field. The angular identity itself works for arbitrary colors. No comparative claim from these numerical probes is used to exclude a graph.

The `early` directory stores superseded witness runs for the original power basis. Its files are unnecessary for the final demonstrations and can be omitted from a compact distribution.
