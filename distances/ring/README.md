# Optional cycle witness search

These scripts adapt the numerical two-class search from [anchored](../../anchored/explore/). The PSD matrices and force multipliers are fitted on sample points. The rigorous verification uses only the integer data in the parent directory. With NumPy, SciPy, Clarabel and single-threaded BLAS the commands used here were

```sh
python3 ring.py 5 775 9 11
python3 ring.py 6 783 9 12
```

The proposed triple constants were then reduced by the following total charges divided by each triple count, rounded to the dyadic grid. A negative charge increases a constant. These adjustments shorten subdivision and redistribute slack across triple types.

| Cycle | SSD | SXX | DXX | XXY | YYY |
|---|---:|---:|---:|---:|---:|
| 5 | −.0004 | −.002 | −.002 | .0128 | .0108 |
| 6 | .000042 | 0 | 0 | .00402 | .00218 |

The optional mixed crossing search used the original anchored search with
$(a,b,a_2)=(.498,.808,.526)$, order 10 and 13 iterations. The separate
sum in the sigma term was raised by .00152, with the corresponding increase
of the DXX constant by $.00152\sigma/38$, rounded down. The extra total
charges, in SXX, DXX, XXY, YYY order, were $.00065,.00031,.003312,.00121$.
Different numerical software versions can change the proposed matrices.
