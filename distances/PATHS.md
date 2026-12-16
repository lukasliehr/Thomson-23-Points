# Graph-distance bounds on hull products

Assume [the cycle bounds](STRONG.md) have been checked. Run
`bash distances/paths.sh` for [the extra replay](paths.log).

| Graph distance at least | Strict upper product bound |
|---|---:|
| 1 | .808 |
| 2 | .530 |
| 3 | .105 |
| 4 | −.259 |
| 5 | −.690 |
| 6 | −.950 |

The diameter is at most six. For a pair at distance three connected by a **unique** path of three edges, the strict upper bound improves from $.105$ to $0$.

## Successive caps

Write $b_i$ for the rows. The first three are known. Work up the table for $m=4,5,6$. Assume graph distance at least $m$ and product $t\ge b_m$. A vertex on the interior of the short arc would have respective graph distances at least $i,m-i$ for some $1\le i<m$. The sum $\arccos b_i+\arccos b_{m-i}$ is greater than $\arccos b_m$ by the scalar checks, excluding this possibility.

Use [the first and last face notation](README.md). Their opposite sides $AB,CD$ have four distinct labels. The height bound on the first gives $1+t\le x\cdot Z+y\cdot Z$ with $Z=A$ or $B$, hence $t<b_1+b_{m-1}-1$. The upper bounds on $w,l,A\cdot C$ are $b_{m-1},b_{m-1},b_{m-2}$ by the graph triangle inequality. These are precisely the changes in the first three calls to [path.cpp](path.cpp), which uses the same outward-rounded branch proof and the same slope inequality $F+F'\le0$ as in the basic check. These arguments also apply when $t<0$.

For a pair at distance at least seven, any third label would have products summing to less than $b_i+b_{7-i}<0$ for an appropriate $i$. This excludes antipodes, an interior vertex on the short arc, and any crossed edge because the height condition would give a sum at least $1+t$. Thus no such pair exists.

## Exactly one path of length three

Suppose $x,y$ have distance three and there is exactly one edge $UV$ from $N_T(x)$ to $N_T(y)$. Exclude $0\le t\le .105$. The arc again misses every third label since $b_1^2+b_2^2<1$. Call an endpoint of $AB,CD$ marked if it is $U$ or $V$. At a marked endpoint the product with the opposite anchor is less than $.460$, since that pair has exactly one common neighbor. At every other endpoint the corresponding bound is $.105$, since the pair has none.

If $j$ of $A,C$ are marked, the sum of $j$ over the two sides is at most two. Choose the side giving
$$
 F+F'+.550(j-1)\le0.
$$
This works since the two slopes reverse signs together. For $j=2$ use $w,l<.460$ and $A\cdot C<.808$. Otherwise $AC$ cannot be the unique edge across the neighborhoods, so $A\cdot C<.530$. For $j=1$ orient the pair with $A$ marked and allow both orders of $u,v$. For $j=0$ both $w,l<.105$. The last three calls to the program exclude these three cases.
