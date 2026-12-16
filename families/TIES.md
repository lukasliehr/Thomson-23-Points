# Consequences for the actual hull

[Exact check](ties.py) · [Allowed diagonal changes](open/ties.json) · [Log](logs/ties) · [Current graphs](open/graphs.csv)

Every minimizing hull has only triangular and quadrilateral facets. **Its quadrilateral facets are vertex-disjoint.** The conclusion uses the degree bounds for *every* triangulation. A facet here is an actual planar face in three dimensions. The quadrilateral patches in the common chart are combinatorial pairs of triangles. Many or all of them can be bent.

## The degree argument

Every face of the untriangulated polyhedron is a convex polygon with vertices on a circle. For a vertex $v$ let $d(v)$ be its original degree. Each incident polygon with $m$ vertices has both a triangulation avoiding any added diagonal at $v$ and a fan with $m-3$ diagonals at $v$. These decisions are independent for distinct faces. The triangulations at the two extremes have degrees at $v$ equal to
$$d(v)\quad\text{and}\quad d(v)+\sum_{F\ni v}(|F|-3).$$
Both must belong to $\{5,6\}$. This proves that $d(v)\ge5$, no face has more than four vertices and no vertex lies on two quadrilaterals. Every vertex of a quadrilateral has degree five before triangulation.

For $q$ quadrilateral facets, the actual hull has $63-q$ edges, $42-2q$ triangles and degree counts $n_5=12+2q,\ n_6=11-2q$. For example, each added diagonal raises the degrees of two actual degree-five vertices by one. This argument alone gives $q\le5$.

## The sharper bound from all diagonal choices

In a fixed triangulation of the hull, write $ab$ for an edge separating triangles $abc$ and $bad$. The vertices $c,d$ are the only common neighbors of $a,b$ by the absence of separating triangles. For each of the 63 edges the checker forms
$$G'=G-ab+cd.$$
An edge is retained if this graph is isomorphic to one of the remaining keys. The isomorphism search first compares permutation-invariant degree data. It then tries every available image of the next vertex with matching neighbor-degree list and matching adjacency on the previously assigned vertices. This is exhaustive by induction on the number of assigned vertices. Every returned permutation is checked on the complete edge set. All lists use the queue labels of the source graph.

The chosen diagonals of distinct quadrilateral facets can be changed independently. All $2^q$ choices must give a graph on the list, even if some of those choices yield isomorphic graphs. The checker enumerates subsets of retained edges in increasing edge order, omitting pairs sharing a triangle. When a new edge is proposed it flips that edge in every graph already obtained from the subset. An extension is rejected if one of these changes leaves the list. Later edges cannot repair a rejected extension, since all subchoices must also work. Thus all possible sets of actual flat diagonals occur in the output field `separate`. No surviving set has size greater than three.

This is a necessary condition. It makes no claim that any nonempty set in the output is realizable. In an interval verification it is safe to use the result to recognize an exact coplanarity case. It supplies no fixed positive lower bound for a nonzero bending angle.
