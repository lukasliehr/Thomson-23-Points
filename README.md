# The Thomson problem for 23 points

> This repository is part of the ongoing project **Lean Verification and Computer-Assisted Proofs in Geometry**, led by Henry Cohn, Javier Gómez-Serrano, Liudmyla Kryvonos, Lukas Liehr, and Mitchell A. Taylor. The project homepage [lean-geometry.com](https://lean-geometry.com) provides links to various other repositories associated with the project.

This repository contains a Lean 4 formalization of the solution of the Thomson problem for
$N=23$ points on the sphere $S^2$. The main theorem says that the Coulomb energy has a minimizer,
that the minimizer is unique up to orthogonal transformations and relabelling of the points, that
it consists of two opposite points, of three points on the equator between them and of the images
of three further points under six rotations, that its symmetry group is the group $D_3$ of these
six rotations, that its convex hull is a polyhedron with 63 edges and 42 triangular faces, and
where it lies: the minimizer is determined by six numbers, which are given up to $10^{-100}$, and
the minimal energy is given up to $10^{-100}$.

Two parts of the theorem describe the shape of the minimizer. The first is its symmetry group, the
dihedral group $D_3$, which consists of six rotations: the identity, the rotations by $2\pi/3$ and
$4\pi/3$ about the axis through the two opposite points, which we call the poles, and the rotations
by $\pi$ about three axes that are perpendicular to it. These six map the minimizer onto itself, and
no other orthogonal transformation does. In particular no reflection does, so that the minimizer is
chiral: its mirror image is a minimizer that does not arise from it by a rotation. The points are
five orbits of the group: the two poles, the three points on the equator, which lie on the three
axes of the rotations by $\pi$, one on each, and three sets of six points. The second part is the
polyhedron: the points are the vertices of a convex polyhedron with 63 edges and 42 faces, all of
which are triangles, and the theorem lists the edges and the faces. Twelve of the points, which are
two of the sets of six, have five neighbours, and the other eleven points have six. The Lean code
proves one more statement, which is not part of the main theorem: the edges join the pairs of points
at a distance of less than $0.8791$, an angular distance of less than 53°, and every other pair has
a distance of more than $1.1818$ and is more than 72° apart.

![The minimizer for 23 points on the unit sphere, rotating about its threefold axis.](Visualization/thomson-23-minimizer.svg)

## Preliminaries

For a configuration $Y=(y_0,\ldots,y_{22})$ of distinct points on $S^2$ let

```math
E(Y)=\sum_{0\le i\lt j\le 22}\frac{1}{\lVert y_i-y_j\rVert}.
```

For six real numbers $p=(p_0,\ldots,p_5)$ let $X(p)=(x_0,\ldots,x_{22})$ be the following
twenty-three points of $S^2$. Each point is given by its direction: the point is the vector of the
table divided by its length.

| Points | Directions |
| --- | --- |
| $x_0,\ldots,x_5$ | $(p_0,p_1,1)$, $(-p_0,-1,-p_1)$, $(1,p_0,p_1)$, $(-p_1,-p_0,-1)$, $(p_1,1,p_0)$, $(-1,-p_1,-p_0)$ |
| $x_6,\ldots,x_{11}$ | $(p_2,p_3,1)$, $(-p_2,-1,-p_3)$, $(1,p_2,p_3)$, $(-p_3,-p_2,-1)$, $(p_3,1,p_2)$, $(-1,-p_3,-p_2)$ |
| $x_{12},\ldots,x_{17}$ | $(p_4,p_5,1)$, $(-p_4,-1,-p_5)$, $(1,p_4,p_5)$, $(-p_5,-p_4,-1)$, $(p_5,1,p_4)$, $(-1,-p_5,-p_4)$ |
| $x_{18},x_{19},x_{20}$ | $(1,-1,0)$, $(-1,0,1)$, $(0,1,-1)$ |
| $x_{21},x_{22}$ | $(-1,-1,-1)$, $(1,1,1)$ |

The points $x_{21}$ and $x_{22}$ are the poles $\pm(1,1,1)/\sqrt3$, and $x_{18},x_{19},x_{20}$ lie
on the equator, which is the great circle in the plane $v_0+v_1+v_2=0$. The other points are the
images of the points in the directions $(p_0,p_1,1)$, $(p_2,p_3,1)$ and $(p_4,p_5,1)$ under six
rotations: for $k=0,1,2$ let

```math
R_k(v_0,v_1,v_2)=(v_{-k},\ v_{1-k},\ v_{2-k}),\qquad
H_k(v_0,v_1,v_2)=(-v_k,\ -v_{k-1},\ -v_{k-2}),
```

where the indices are taken modulo $3$. The map $R_k$ is the rotation by $2\pi k/3$ about the axis
through the poles. The maps $H_0,H_1,H_2$ are the rotations by $\pi$ about the axes through the
points $x_{20},x_{18},x_{19}$ of the equator, in this order; each of them exchanges the two poles. Let

```math
\begin{aligned}
d_0&=0.06090988883509786472866944114178289099142152986960\\
&\qquad\,\,54655954592199580130366586544277124320028619279589,\\
d_1&=0.24500178847141053138814442847474000531937226233536\\
&\qquad\,\,07690537858307625250142667293908626664019627356233,\\
d_2&=0.80060732270697554451881092111961868387670268353255\\
&\qquad\,\,96844235499793171063923244497229424899138599593367,\\
d_3&=-0.38041356674240090502010863944821725769065295062860\\
&\qquad\,\,\,\,\,\,20030823020322896226221224063512220753377468501214,\\
d_4&=-0.21057698379260113986578649854159495252482738574315\\
&\qquad\,\,\,\,\,\,80715634896344874241819885474740373403246804107520,\\
d_5&=-0.51107211506876653387618688423103965794661870844902\\
&\qquad\,\,\,\,\,\,77739823901531457327417111868246534491356645249672,\\
E_0&=203.93019066287853616257117463759218736256299928653846\\
&\qquad\,\,\,\,\,\,\,12333789737795671338727815034909012213560492584470.
\end{aligned}
```

The two lines of digits of each number are one number with 100 decimal places.

## Formalized theorem

**Theorem.** There exist six real numbers $p=(p_0,\ldots,p_5)$ with

```math
d_k\lt p_k\lt d_k+10^{-100}\qquad(k=0,\ldots,5)
```

such that the configuration $X=X(p)$ has the following properties:

1. The point $p$ is the only critical point of the energy near these numbers: it is the only point
   $q=(q_0,\ldots,q_5)$ of the box with the centre
   $(0.0609,\,0.2450,\,0.8006,\,-0.3804,\,-0.2106,\,-0.5111)$ and the sides $2\cdot10^{-4}$ at which
   the six partial derivatives of the function $q\mapsto E(X(q))$ vanish.
2. $X$ consists of 23 distinct points of $S^2$. Every configuration $Y$ of 23 distinct points on
   $S^2$ satisfies $E(Y)\ge E(X)$, with equality if and only if $Y$ arises from $X$ by an
   orthogonal transformation and a relabelling of the points.
3. The symmetry group of $X$ is the dihedral group $D_3$ of six rotations: the maps
   $R_0,R_1,R_2$ and $H_0,H_1,H_2$ map the set $\lbrace x_0,\ldots,x_{22}\rbrace$ onto itself, and
   they are the only orthogonal transformations of $\mathbb{R}^3$ with this property.
4. The convex hull of $X$ is a polyhedron with 23 vertices, 63 edges and 42 triangular faces. Its
   faces are the triangles with the corners $x_i,x_j,x_k$ for the 42 triples $(i,j,k)$ below, and
   its edges are the 63 sides of these triangles. Precisely: if a plane has all points of $X$ on
   one side and contains at least one of them, then the points of $X$ in the plane are a single
   point, or the two end points of an edge, or the three corners of a face; and every point, every
   edge and every face arises from such a plane.
5. The minimal energy satisfies $E_0\lt E(X)\lt E_0+10^{-100}$.

The 42 triples of the faces are

```math
\begin{gathered}
(0,6,12),\ (0,6,22),\ (0,10,19),\ (0,10,22),\ (0,12,19),\ (1,7,13),\ (1,7,21),\\
(1,9,18),\ (1,9,21),\ (1,13,18),\ (2,6,18),\ (2,6,22),\ (2,8,14),\ (2,8,22),\\
(2,14,18),\ (3,9,15),\ (3,9,21),\ (3,11,20),\ (3,11,21),\ (3,15,20),\ (4,8,20),\\
(4,8,22),\ (4,10,16),\ (4,10,22),\ (4,16,20),\ (5,7,19),\ (5,7,21),\ (5,11,17),\\
(5,11,21),\ (5,17,19),\ (6,12,13),\ (6,13,18),\ (7,12,13),\ (7,12,19),\ (8,14,15),\\
(8,15,20),\ (9,14,15),\ (9,14,18),\ (10,16,17),\ (10,17,19),\ (11,16,17),\ (11,16,20).
\end{gathered}
```

The first property determines $p$. The digits of $d_0,d_1,d_2$ are the first 100 decimal places of
$p_0,p_1,p_2$, and $d_3,d_4,d_5$ are the negative numbers $p_3,p_4,p_5$ rounded down to 100 decimal
places. By the second property every minimizer arises from $X$ by an orthogonal transformation $U$
and a relabelling. So its symmetry group consists of the six transformations $USU^{-1}$, where $S$
runs through the symmetry group of $X$, and its convex hull is a polyhedron with the same edges and
faces after the relabelling. By the fifth property the digits of $E_0$ are the first 100 decimal
places of the minimal energy.

`thomson_23_points` is the Lean formulation of this theorem. The following declaration is from
[Showcase.lean](Showcase.lean), which contains all definitions that the statement uses and imports
only Mathlib. In it `p₀ k` is the number $d_k$.

```lean
theorem thomson_23_points :
    ∃ p : Fin 6 → ℝ,
      (∀ k, p₀ k < p k ∧ p k < p₀ k + 1 / 10 ^ 100) ∧
      (∀ q, IsCriticalPoint q ↔ q = p) ∧
      IsUniqueMinimizer (X p) ∧
      HasSymmetryGroupD3 (X p) ∧
      IsPolyhedron (X p) ∧
      E₀ < E (X p) ∧ E (X p) < E₀ + 1 / 10 ^ 100
```

The configuration and the first property are the following definitions of the same file. Here
`!₂[x, y, z]` is the vector with the coordinates $(x,y,z)$, `![x₀, …, x₂₂]` is the family with these
entries, `Function.update p k t` is the point `p` with its coordinate `p k` replaced by `t`, and
`HasDerivAt f 0 a` says that the function `f` has the derivative $0$ at `a`.

```lean
def direction (x y z : ℝ) : Point :=
  (1 / √(x ^ 2 + y ^ 2 + z ^ 2)) • !₂[x, y, z]

def X (p : Fin 6 → ℝ) : Fin 23 → Point :=
  ![direction (p 0) (p 1) 1, direction (-p 0) (-1) (-p 1), direction 1 (p 0) (p 1),
    direction (-p 1) (-p 0) (-1), direction (p 1) 1 (p 0), direction (-1) (-p 1) (-p 0),
    direction (p 2) (p 3) 1, direction (-p 2) (-1) (-p 3), direction 1 (p 2) (p 3),
    direction (-p 3) (-p 2) (-1), direction (p 3) 1 (p 2), direction (-1) (-p 3) (-p 2),
    direction (p 4) (p 5) 1, direction (-p 4) (-1) (-p 5), direction 1 (p 4) (p 5),
    direction (-p 5) (-p 4) (-1), direction (p 5) 1 (p 4), direction (-1) (-p 5) (-p 4),
    direction 1 (-1) 0, direction (-1) 0 1, direction 0 1 (-1),
    direction (-1) (-1) (-1), direction 1 1 1]

def IsCriticalPoint (p : Fin 6 → ℝ) : Prop :=
  (∀ k, |p k - ![0.0609, 0.2450, 0.8006, -0.3804, -0.2106, -0.5111] k| ≤ 0.0001) ∧
    ∀ k, HasDerivAt (fun t => E (X (Function.update p k t))) 0 (p k)
```

The third and the fourth property are the following definitions. In the first three `rotation k` is
the map $R_k$ and `halfTurn k` the map $H_k$, and `IsSymmetry f Z` says that `f` maps the set of the
points of `Z` onto itself. In the other two `edges` and `triangles` are the lists of the 63 pairs and
of the 42 triples, and `inner ℝ u p` is the inner product. Lean numbers the points from 0 to 22 and
the coordinates from 0 to 2, as above.

```lean
def rotation (k : Fin 3) (v : Point) : Point :=
  !₂[v (0 - k), v (1 - k), v (2 - k)]

def halfTurn (k : Fin 3) (v : Point) : Point :=
  !₂[-v (k - 0), -v (k - 1), -v (k - 2)]

def HasSymmetryGroupD3 (Z : Fin 23 → Point) : Prop :=
  (∀ k, IsSymmetry (rotation k) Z ∧ IsSymmetry (halfTurn k) Z) ∧
    ∀ U : Point ≃ₗᵢ[ℝ] Point, IsSymmetry U Z → ∃ k, ⇑U = rotation k ∨ ⇑U = halfTurn k

def IsFace (Z : Fin 23 → Point) (S : Set (Fin 23)) : Prop :=
  S.Nonempty ∧ ∃ (u : Point) (c : ℝ), u ≠ 0 ∧
    ∀ i, inner ℝ u (Z i) ≤ c ∧ (inner ℝ u (Z i) = c ↔ i ∈ S)

def IsPolyhedron (Z : Fin 23 → Point) : Prop :=
  ∀ S : Set (Fin 23), IsFace Z S ↔
    (∃ i, S = {i}) ∨ (∃ i j, (i, j) ∈ edges ∧ S = {i, j}) ∨
      (∃ i j k, (i, j, k) ∈ triangles ∧ S = {i, j, k})
```

<table><tr><td>

**Dependencies:** The proof of `thomson_23_points` in
[Showcase_WithProofs.lean](Showcase_WithProofs.lean) compiles and depends only on `propext`,
`Classical.choice` and `Quot.sound`, Lean's three standard axioms. It uses neither
`native_decide` nor `sorry`.

</td></tr></table>

## The ideas of the proof

The energy has a global minimizer $Y$, by compactness. The proof shows in two halves that $Y$ is $X$
up to an orthogonal transformation and a relabelling: the convex hull of $Y$ has the combinatorial
structure of the convex hull of $X$ and lies close to it, and near $X$ there is no other
configuration in equilibrium with an energy that is at most $E(X)$.

* **Distances.** Lower bounds for sums over all pairs of points, which come from spherical harmonics,
  are combined with the equations of equilibrium that every minimizer satisfies. They show that any
  two points of $Y$ have a distance of more than $0.6$, that every supporting plane of the convex
  hull has a distance of more than $0.78$ from the centre, and that two points at a distance of at
  most $0.98$ are always joined by an edge of the convex hull.
* **The convex hull as a triangulation.** The convex hull of $Y$, with its faces cut into triangles
  where necessary, is a triangulation of the sphere with 23 vertices, 63 edges and 42 faces. Its
  edges have a length of at most $1.2516$, every cycle of three edges bounds a face, and every vertex
  has at least four neighbours.
* **An energy bound for a triangulation.** For a fixed triangulation the energy is at least a sum
  over the faces, in which the term of a face depends only on its three sides. The angles at every
  vertex add up to $2\pi$, and multipliers for these equations and for the harmonic sums make the
  bound strong enough. The terms are bounded from below on a grid.
* **Classes of triangulations.** Let $n_4$ and $n_7$ be the numbers of the vertices with four and
  with seven neighbours. The bound excludes every triangulation with a vertex that has nine or more
  neighbours and every triangulation with two vertices that have eight. If one vertex has eight
  neighbours, it leaves the twelve pairs $(n_4,n_7)$ with $n_4\le5$ and $n_7\le1$; if no vertex has
  more than seven, it leaves 36 pairs, all with $n_4\le6$ and $n_7\le5$. For 21 of these 48 classes it
  also gives every vertex a price that depends on the degrees of its neighbours, and it limits the
  sum of the prices.
* **The search.** A search builds the triangulations of the 48 classes face by face and leaves a
  branch as soon as its prices exceed the limit. Lean does not trust the program that found the steps:
  the kernel repeats every step. There are 158 million steps. The result is a list of 752,561
  triangulations that contains the triangulation of every minimizer: 341,509 in the 36 classes and
  411,052 with a vertex that has eight neighbours.
* **Single triangulations.** Three tests of rising cost shorten this list. The first one, the energy
  bound with data that depend only on one of nine labels of each vertex, leaves 7,310. The second one
  chooses a price for every edge of the single triangulation and leaves 436. The third one also
  distinguishes whether certain edges are longer or shorter than $0.98$; it leaves 148, one of which is
  the triangulation of $X$.
* **The 147 remaining triangulations.** Most of them have an energy that can come close to the
  minimum, and the bounds above do not suffice for them. For all but one of them a list of cases
  says which edges can be longer than $0.98$: either all edges outside a set of about twenty edges
  are short, or one of a few named edges is long. In every case the ranges of the edge lengths are
  divided into pieces, and on each piece the energy bound is strengthened by positive semidefinite
  matrices. All of the 6,987 pieces are excluded.
* **The neighbourhood of $X$.** If $Y$ has the triangulation of $X$, then 1,363 pieces of the same
  kind show that $Y$ is close to $X$: after a relabelling, the squares of the differences between the
  inner products $\langle y_i,y_j\rangle$ and $\langle x_i,x_j\rangle$ have a sum of at most $1.5$
  over all pairs, or of at most $2.4$ if no edge is longer than $0.98$. In this neighbourhood the
  energies are compared directly: an orthogonal map aligns the two configurations, the equations of
  equilibrium of both give a formula for $E(Y)-E(X)$ as a sum over the pairs of points, and a
  certificate with one positive semidefinite matrix of order 207 for each of the two bounds shows that
  the sum is positive unless $Y$ and $X$ are congruent.
* **The configuration $X$.** On the box of the first property the energy is a strongly convex
  function of the six parameters. So it has only one critical point there, and interval arithmetic
  with integers gives the 100 decimal places. The symmetry group and the faces of the polyhedron
  follow from finite computations of the same kind.

The finite parts are certificates: exact data on which the Lean kernel evaluates a checker, with a
theorem that derives the mathematical statement from an accepted check.
[AnalyticArguments](AnalyticArguments) contains the complete proof.

## Lean entry points

- [Showcase.lean](Showcase.lean): the definitions and the statement of the theorem, with `sorry`
  in place of the proof. Mathlib is its only import.
- [Showcase_WithProofs.lean](Showcase_WithProofs.lean): the same definitions and the same
  statement with the complete proof, followed by a test of its axioms. The lemmas before the
  theorem translate the definitions of the statement into those of the library `T23`: `X_eq` and
  `E_eq` for the configuration and the energy, `isCriticalPoint_iff` for the critical point,
  `hasSymmetryGroupD3` for the symmetry group and `isPolyhedron` for the polyhedron.
- [LeanCode/T23/End.lean](LeanCode/T23/End.lean): the end of the proof. `T23.thomson23` is the
  theorem without the polyhedron, in the notation of the library; its statement `T23.Thm23` is in
  [LeanCode/T23/RefStatement.lean](LeanCode/T23/RefStatement.lean).
- [LeanCode/T23/Interface.lean](LeanCode/T23/Interface.lean) and
  [LeanCode/T23/KnownAll.lean](LeanCode/T23/KnownAll.lean): the statements on the distances and on the
  convex hull of a minimizer, named `T23.S07` to `T23.S24c`, and the theorem `T23.known`, which
  collects them. The least distance is in [LeanCode/T23/TwoS07.lean](LeanCode/T23/TwoS07.lean), the
  distance of the supporting planes in [LeanCode/T23/TwoS19.lean](LeanCode/T23/TwoS19.lean), and the
  cycles of three edges in [LeanCode/T23/TwoS15.lean](LeanCode/T23/TwoS15.lean).
- [LeanCode/T23/FaceHull.lean](LeanCode/T23/FaceHull.lean): the energy bound for a triangulation
  (`T23.Face.hull_bound`).
- [LeanCode/T23/EightAll.lean](LeanCode/T23/EightAll.lean) and
  [LeanCode/T23/GenEightAll.lean](LeanCode/T23/GenEightAll.lean): no vertex has more than seven
  neighbours. The first file excludes all cases except twelve classes (`T23.C8.parts`), and the second
  one excludes these (`T23.Gen.eight`).
- [LeanCode/T23/ClassAll.lean](LeanCode/T23/ClassAll.lean): the classes $(n_4,n_7)$ without a vertex
  that has more than seven neighbours. `T23.certs` excludes all of them except the 36 of the list
  `T23.srch7`.
- [LeanCode/T23/GenRun.lean](LeanCode/T23/GenRun.lean) and
  [LeanCode/T23/GenWRun.lean](LeanCode/T23/GenWRun.lean): the search is sound (`T23.Gen.runs_sound`,
  `T23.GenW.runs_sound`). Its results are the theorems `among` of the single classes, for example
  `T23.Gen.C50.among` in [LeanCode/T23/GenC50.lean](LeanCode/T23/GenC50.lean) for $n_4=5$, $n_7=0$.
- [LeanCode/T23/HullCertNine.lean](LeanCode/T23/HullCertNine.lean),
  [LeanCode/T23/HullCertPUse.lean](LeanCode/T23/HullCertPUse.lean) and
  [LeanCode/T23/HullCertPTree.lean](LeanCode/T23/HullCertPTree.lean): the three tests for single
  triangulations (`T23.HC9.nine_none`, `T23.HC1.no_hulls`, `T23.HC1.tree_sound`). The theorems `done`
  of the files `ClassD…` combine their results for the single classes.
- [LeanCode/T23/HcAll.lean](LeanCode/T23/HcAll.lean): the 147 remaining triangulations belong
  to no minimizer (`T23.Hc.out`).
- [LeanCode/T23/OnePiece.lean](LeanCode/T23/OnePiece.lean) and
  [LeanCode/T23/CovEnd.lean](LeanCode/T23/CovEnd.lean): the energy bound on a piece
  (`T23.One.piece_sound`), and the pieces for the triangulation of $X$ (`T23.Cov.pieces`).
- [LeanCode/T23/RefCompareA.lean](LeanCode/T23/RefCompareA.lean) and
  [LeanCode/T23/RefCompareB.lean](LeanCode/T23/RefCompareB.lean): uniqueness near $X$. A configuration
  in equilibrium that lies near $X$ has a larger energy or is congruent to $X$
  (`T23.Ref.Compare`, proved in `T23.Ref.compareA` and `T23.Ref.compareB` for the two bounds).
- [LeanCode/T23/RefMain.lean](LeanCode/T23/RefMain.lean) and
  [LeanCode/T23/RefRoot.lean](LeanCode/T23/RefRoot.lean): the critical point with the 100 decimal
  places of $p$ and the energy (`T23.S06_proof`) and its uniqueness (`T23.Ref.critical_unique`).
- [LeanCode/T23/Minimizer.lean](LeanCode/T23/Minimizer.lean) and
  [LeanCode/T23/Stationary.lean](LeanCode/T23/Stationary.lean): existence of a minimizer
  (`T23.exists_minimizer`) and the equations of equilibrium at a minimizer
  (`T23.stationary_of_minimizes`).
- [LeanCode/T23/RefGroup.lean](LeanCode/T23/RefGroup.lean): the symmetry group. The six rotations
  permute the points (`T23.Ref.sym_preserves`), and no further orthogonal transformation does
  (`T23.Critical.symmetries`).
- [LeanCode/T23/ShapePolyhedron.lean](LeanCode/T23/ShapePolyhedron.lean): the polyhedron.
  `T23.Shape.polyhedron` proves the statement on the faces for all $p$ in the box of the first
  property. It uses no certificate.
- [comparator.json](comparator.json): Comparator configuration for the theorem and its
  definitions in the two showcase files.

## Repository layout

| Path | Contents |
| --- | --- |
| [Showcase.lean](Showcase.lean) | The statement of the main theorem, self-contained on the basis of Mathlib. |
| [Showcase_WithProofs.lean](Showcase_WithProofs.lean) | The same statement with its proof. |
| [AnalyticArguments](AnalyticArguments) | The proof in the form that Lean verifies (TeX and PDF): the theorem, the plan of the proof, the statements that Lean takes from the certificates, and the arguments that lead from them to the theorem, with the names of their Lean theorems. |
| [LeanCode](LeanCode) | The Lean code of the verification: checkers and their soundness theorems (`CAP`), the reader of hexadecimal numerals (`CAPNumeral`), and the proof for 23 points (`T23`): 665 modules with definitions, soundness theorems, analytic arguments and small certificates. |
| [Certificates](Certificates) | The data of the certificates: 10,218 further modules of the library `T23`, stored in 36 compressed archives (642 MB), the list of the SHA-256 of all modules, and the program that unpacks them into `LeanCode/T23`. |
| [Visualization](Visualization) | The animation above, an SVG file of 138 kB, and the program that writes it. |
| [lakefile.toml](lakefile.toml), [lake-manifest.json](lake-manifest.json), [lean-toolchain](lean-toolchain) | The Lake project. They pin Lean 4.33.0 and the revision of Mathlib. |

## Building

The project uses Lean 4.33.0. The dependencies are pinned in
[lake-manifest.json](lake-manifest.json). To unpack the certificates and to compile both showcase
files with everything that they import, run

```sh
python3 Certificates/unpack.py
lake exe cache get
LEAN_NUM_THREADS=4 lake build
```

`Showcase.lean` produces one expected `sorry` warning. `Certificates/unpack.py` writes the 10,218
data modules into `LeanCode/T23` and compares all 10,883 modules of the three libraries with the
SHA-256 values of [Certificates/MANIFEST.sha256](Certificates/MANIFEST.sha256); it needs Python 3
only. The unpacked modules need 1.7 GB of disk space and the `.lake` directory, without Mathlib, 21
GB.

`lake build` compiles 10,883 modules of this repository and the two showcase files on top of
Mathlib, in about 51 hours of CPU time. `LEAN_NUM_THREADS` is the number of modules that are
compiled at a time. On 19 machines with several modules at a time on each, the libraries were
compiled in about 48 minutes. The largest module, `T23.EightQ42S`, needs 12.3 GB of memory, and the
last one, `Showcase_WithProofs`, needs 11.3 GB. So one module at a time needs a machine with 16 GB
of memory, and four at a time need 48 GB. A process also keeps thousands of files of Mathlib open,
so that the limit of the system for open files can bound the number of modules that can be compiled
at a time.

## The reference proof

An earlier computer-assisted proof of the theorem, with programs in Python and C++ that verify its
own certificates, preceded the formalization. It starts from a list of all triangulations with 23
vertices, which a program generates, and excludes them step by step. The Lean proof follows its
geometric arguments and does not use any of its programs or results: the search in the kernel of Lean
takes the place of the list, and the certificates for the distances, for the triangulations and for
the comparison near $X$ are different.
