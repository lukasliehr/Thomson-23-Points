# A larger orbit-37 floor and a smaller nonedge cap

These two results use the same [eleven established orbit floors](../floors/README.md) with numerators
$$
 (400,400,410,438,432,456,494,552,570,622,611)
$$
in order from orbit 37 through 47. Each result can be checked independently of the other.

* Every hull-edge product in orbit 37 is **strictly greater than $432/1024=0.421875$**.
* Every nonedge product is **strictly below $0.520$**.

Neither conclusion requires a prescribed number of contacts.

## Orbit 37

The [first archive](orbit37.xz) continues the [successive exclusions](../floors/README.md) on orbit 37 alone. Relabel a violating edge to the representative using the graph automorphisms. First cover $[400,420]/1024$ with the other 62 edges at their previous floors. After that exclusion, raise the floor on all six edges in this orbit to $420/1024$. Now cover $[420,432]/1024$. The two trees have 153 and 330 leaves respectively. All other upper endpoints start at $828/1024$. This does not assume equality of products in any orbit.

## A large nonedge forces a short pair of sides

Suppose a nonedge $xy$ has product $t\ge q=0.520$. Use the [geometric inequalities and coordinates](HINGES.md). There is a unique crossed edge $zw$ of product $s$ with
$$
 0.488\le s<S=1.02552-q=0.50552.
$$
All four side products are at least $1-(0.808-q)^2/0.192=0.568$. The upper bound on $s$ follows immediately if $s<0.498$, and otherwise uses the [mixed crossing result](../distances/OPPOSITE.md).

Use $b=0.808$, $r=(1+t)/2$, $r_0=(1+q)/2$, and the endpoint $z$ with $p_z\ge\sqrt r$. Its normal component satisfies $n_z^2\ge 1-b^2/r$. The projection onto $(1,0,-h)/\sqrt{1+h^2}$ gives $s\ge2r/(1+h^2)-1$, hence
$$
 h^2\ge \frac{t-s}{1+s}\ge \frac{q-S}{1+S}.
$$
Combining these two lower bounds yields
$$
 \frac{x\cdot z+y\cdot z}{2}
 = \sqrt r\,p_z = r+\sqrt r\,h n_z
 \ge r_0+\sqrt{(r_0-b^2)\frac{q-S}{1+S}}
 =:m.
$$
At least one product at $z$ is at least $m$. Both exceed $2m-b$ by separation. The checker verifies the following closed intervals by rational arithmetic, with products scaled by 1024.

| Pair | Lower bound | Upper bound |
|---|---:|---:|
| $zw$ | 499 | 518 |
| $xw,yw$ | 581 | 828 |
| $xz,yz$ | 794 | 828 |
| At least one of $xz,yz$ | 811 | 828 |

Only orbits 37 through 43 can contain $zw$, by the established floors. Move $zw$ to its representative, keeping both choices of high endpoint $z$. The two common neighbors of this edge in the triangulation must be $x,y$. The [second archive](nonedges.xz) uses either a single tree omitting the last row, or two trees for the two possible choices in that row. Every box also retains the previous eleven floors. The nonedge $xy$ itself receives no new constraint in the energy checker. Thus these exclusions use the same arithmetic verifier as the orbit-37 argument. The contradiction proves $t<0.520$.

## Replay

Run `JOBS=4 bash productbounds/check.sh` from the repository root. The [checker](check.py) imports the verified candidate labels, rebuilds every interval box, checks both closed children at each split and applies the ordinary [energy verifier](../crown/README.md). Setting `SCALAR=1` selects its scalar version. The [replay log](check.log) verifies 483 leaves for orbit 37 and 70 leaves for nonedges. Their smallest certified excesses exceed $1.28\cdot10^{-6}$ and $1.27\cdot10^{-5}$ respectively.

Each archive has a JSON line followed by four byte planes of signed little-endian 32-bit words. Each node $[e,m,L,R]$ cuts queue edge $e$ at $m/1024$, with the low child first. A leaf 0 consumes one 4,952-word witness in traversal order. The first header lists upper cutoffs and trees. The second gives the threshold numerator in thousandths, the five interval constants and all triples of orbit, endpoint choice and tree list. A list tagged $-1$ omits the last row of the table. Tags 0 and 1 designate the first or the second common neighbor in increasing queue order.
