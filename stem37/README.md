# Orbit 37 trigger certificates

These files handle the **first trigger** at the indicated transitions in the paired argument. They establish one case of each level. The score cases on orbits 39 through 47 and the orbit 38 trigger require separate certificates.

Write $u_e=1024t_e$ for a hull edge. In a file named `trigger37-P-L.xz`, the certified root imposes
$$
633-L\le u_e\quad(e\in37),\qquad
635-L\le u_e\quad(e\in38),\qquad
u_{e_*}\le633-P
$$
on the selected orbit 37 representative $e_*$. An optional suffix `-mM` gives a separate upper bound $M$ on the maximum eligible score. If it is absent use $M=L$. For each orbit $k=39,\ldots,47$ use the paired formula
$$
u_e\ge\max\{319,\min(T_k-1,T_k+\beta_k-M)\}.
$$
These latter bounds follow when the maximum eligible score is at most $M$. The sole case in the header is `[37,P,M,tree]`. For $M<L$, an application of this trigger must separately cover scores in $[M,L]$. All other edge bounds, stationary relations and the strict energy target come from the published verification chain. The group moves a chosen low edge in orbit 37 to its representative, and all lower floors are invariant under this operation.

| Transition | Bounds on the representative | Minimum on orbit 38 |
|---|---|---|
| 90 to 105 | [528,543] | 530 |
| 105 to 125 | [508,528] | 510 |
| 125 to 150 | [483,508] | 485 |

The [supplementary record](records/trigger37-125-150-m125.xz) uses $M=125$. Its [middle score companion](../beyond/blocks/mid150.xz) supplies the other score interval. The earlier records are in [beyond](../beyond/blocks/). An independent replay compiles the baseline arithmetic in a new scratch directory, regenerates the root from the paired definitions, checks that each split makes two closed children covering their parent and that the number of decoded records matches the traversal, then proves a strictly positive energy excess in every leaf. The numerical search, warm starts and search diagnostics are unnecessary for replay.

## Replay

From the repository root on Worldstream use the following command for the supplementary 125 to 150 record. The two earlier records are checked by the [main replay](../descent/complete.sh).

```bash
JOBS=5 bash stem37/replay.sh
```

Set `SCALAR=1` for scalar-only arithmetic. The default verifies with the directed vector checker and retries the scalar checker if needed. The process must terminate successfully and print `PASS complete` with zero unresolved cells. Each file uses the usual paired header with exactly one case, followed by the two byte-plane streams of main and optional angular metric words. For integration into a full paired level, prepend this case and its two record streams to the corresponding case list and streams, separately for each byte plane.
