import Mathlib

/-!
# The Thomson problem for 23 points

The Thomson problem asks for the configurations of `N` points on the unit sphere of `ℝ³` that
minimize the Coulomb energy, the sum of the reciprocal distances over all pairs of points.
This file states its solution for `N = 23`: the minimizer consists of two opposite points, of three
points on the equator between them and of three sets of six points, each of which is an orbit of a
group of six rotations. It is unique up to orthogonal transformations and relabelling of the points,
its symmetry group is this group of six rotations, the dihedral group `D₃`, and its convex hull is a
polyhedron with 63 edges and 42 triangular faces.

All definitions needed to read the statement are included here, and Mathlib is the only import.
The same statement, with its proof, appears in `Showcase_WithProofs.lean`.
-/

noncomputable section

namespace Thomson23

open Real

/-! ## Configurations and Coulomb energy -/

/-- Three-dimensional Euclidean space. -/
abbrev Point := EuclideanSpace ℝ (Fin 3)

/-- Twenty-three distinct points on the unit sphere. -/
def IsConfiguration (Y : Fin 23 → Point) : Prop :=
  (∀ i, ‖Y i‖ = 1) ∧ Function.Injective Y

/-- The Coulomb energy, summed over the 253 unordered pairs of points.
(For two equal points Lean evaluates `1 / 0` to `0`; the theorem below concerns configurations
of distinct points only.) -/
def E (Y : Fin 23 → Point) : ℝ :=
  ∑ i : Fin 23, ∑ j : Fin 23 with i < j, 1 / ‖Y i - Y j‖

/-- `Y` arises from `Z` by an orthogonal transformation and a permutation of the labels.
Here `Point ≃ₗᵢ[ℝ] Point` is the type of the linear isometries of `ℝ³` onto itself, that is, of
the orthogonal transformations, and `Equiv.Perm (Fin 23)` is the type of the permutations of the
labels `0, …, 22`. -/
def Congruent (Y Z : Fin 23 → Point) : Prop :=
  ∃ (U : Point ≃ₗᵢ[ℝ] Point) (σ : Equiv.Perm (Fin 23)),
    ∀ i, Y i = U (Z (σ i))

/-- `Z` is a configuration that attains the global minimum of the energy, and equality occurs
exactly at its congruent copies. -/
def IsUniqueMinimizer (Z : Fin 23 → Point) : Prop :=
  IsConfiguration Z ∧ ∀ Y, IsConfiguration Y →
    E Z ≤ E Y ∧ (E Y = E Z ↔ Congruent Y Z)

/-! ## Two poles, three points on the equator and three orbits of six points -/

/-- The point of the unit sphere in the direction of the vector `(x, y, z)`: the vector divided by
its length `√(x² + y² + z²)`. Here `!₂[x, y, z]` is the Euclidean vector with coordinates
`(x, y, z)`. -/
def direction (x y z : ℝ) : Point :=
  (1 / √(x ^ 2 + y ^ 2 + z ^ 2)) • !₂[x, y, z]

/-- `X(p)` is a family of 23 points on the unit sphere that depends on six real numbers
`p = (p 0, …, p 5)`. The first six lines are the orbits of the directions `(p 0, p 1, 1)`,
`(p 2, p 3, 1)` and `(p 4, p 5, 1)` under the six maps
`(x, y, z) ↦ (x, y, z), (-x, -z, -y), (z, x, y), (-y, -x, -z), (y, z, x), (-z, -y, -x)`:
the labels `0, …, 5`, then `6, …, 11`, then `12, …, 17`. The labels `18, 19, 20` are three points
on the equator with respect to the poles `±(1, 1, 1)/√3`, and the labels `21, 22` are these poles.
Here `![x₀, …, x₂₂]` is the family with the entries `x₀, …, x₂₂`. -/
def X (p : Fin 6 → ℝ) : Fin 23 → Point :=
  ![direction (p 0) (p 1) 1, direction (-p 0) (-1) (-p 1), direction 1 (p 0) (p 1),
    direction (-p 1) (-p 0) (-1), direction (p 1) 1 (p 0), direction (-1) (-p 1) (-p 0),
    direction (p 2) (p 3) 1, direction (-p 2) (-1) (-p 3), direction 1 (p 2) (p 3),
    direction (-p 3) (-p 2) (-1), direction (p 3) 1 (p 2), direction (-1) (-p 3) (-p 2),
    direction (p 4) (p 5) 1, direction (-p 4) (-1) (-p 5), direction 1 (p 4) (p 5),
    direction (-p 5) (-p 4) (-1), direction (p 5) 1 (p 4), direction (-1) (-p 5) (-p 4),
    direction 1 (-1) 0, direction (-1) 0 1, direction 0 1 (-1),
    direction (-1) (-1) (-1), direction 1 1 1]

/-- `p` is a critical point: every coordinate `p k` differs by at most `0.0001` from the entry `k`
of `(0.0609, 0.2450, 0.8006, -0.3804, -0.2106, -0.5111)`, and the six partial derivatives of the
energy `E(X(q))` vanish at `q = p`. Here `Function.update p k t` is the vector `p` with its
coordinate `k` replaced by `t`. -/
def IsCriticalPoint (p : Fin 6 → ℝ) : Prop :=
  (∀ k, |p k - ![0.0609, 0.2450, 0.8006, -0.3804, -0.2106, -0.5111] k| ≤ 0.0001) ∧
    ∀ k, HasDerivAt (fun t => E (X (Function.update p k t))) 0 (p k)

/-! ## The symmetry group -/

/-- The rotation by `2πk/3` about the axis through the poles `±(1, 1, 1)/√3`: it moves every
coordinate of a point by `k` places in cyclic order. The index `j - k` of a coordinate is read
modulo `3`, and `k = 0` gives the identity. -/
def rotation (k : Fin 3) (v : Point) : Point :=
  !₂[v (0 - k), v (1 - k), v (2 - k)]

/-- The rotations by `π` about the three axes through the points of the equator with the labels
`18, 19, 20`: `(x, y, z)` is mapped to `(-x, -z, -y)` for `k = 0`, to `(-y, -x, -z)` for `k = 1` and
to `(-z, -y, -x)` for `k = 2`. Each of them exchanges the two poles. -/
def halfTurn (k : Fin 3) (v : Point) : Point :=
  !₂[-v (k - 0), -v (k - 1), -v (k - 2)]

/-- The map `f` of `ℝ³` is a symmetry of the configuration `Z`: it maps the set of the points of
`Z` onto itself. Here `Set.range Z` is the set `{Z 0, …, Z 22}` of the points of `Z`, and
`f '' S` is the image of the set `S` under `f`. -/
def IsSymmetry (f : Point → Point) (Z : Fin 23 → Point) : Prop :=
  f '' Set.range Z = Set.range Z

/-- The symmetry group of `Z` is the dihedral group `D₃` of six rotations: the three maps
`rotation k` and the three maps `halfTurn k` are symmetries of `Z`, and every orthogonal
transformation that is a symmetry of `Z` is one of them. In particular, no reflection is a symmetry
of `Z`. Here `⇑U` is the orthogonal transformation `U` as a map of `ℝ³`. -/
def HasSymmetryGroupD3 (Z : Fin 23 → Point) : Prop :=
  (∀ k, IsSymmetry (rotation k) Z ∧ IsSymmetry (halfTurn k) Z) ∧
    ∀ U : Point ≃ₗᵢ[ℝ] Point, IsSymmetry U Z → ∃ k, ⇑U = rotation k ∨ ⇑U = halfTurn k

/-! ## The polyhedron -/

/-- The 63 edges of the polyhedron, as pairs of labels. -/
def edges : List (Fin 23 × Fin 23) :=
  [(0, 6), (0, 10), (0, 12), (0, 19), (0, 22), (1, 7), (1, 9), (1, 13), (1, 18), (1, 21), (2, 6),
   (2, 8), (2, 14), (2, 18), (2, 22), (3, 9), (3, 11), (3, 15), (3, 20), (3, 21), (4, 8), (4, 10),
   (4, 16), (4, 20), (4, 22), (5, 7), (5, 11), (5, 17), (5, 19), (5, 21), (6, 12), (6, 13),
   (6, 18), (6, 22), (7, 12), (7, 13), (7, 19), (7, 21), (8, 14), (8, 15), (8, 20), (8, 22),
   (9, 14), (9, 15), (9, 18), (9, 21), (10, 16), (10, 17), (10, 19), (10, 22), (11, 16), (11, 17),
   (11, 20), (11, 21), (12, 13), (12, 19), (13, 18), (14, 15), (14, 18), (15, 20), (16, 17),
   (16, 20), (17, 19)]

/-- The 42 triangular faces of the polyhedron, as triples of labels. -/
def triangles : List (Fin 23 × Fin 23 × Fin 23) :=
  [(0, 6, 12), (0, 6, 22), (0, 10, 19), (0, 10, 22), (0, 12, 19), (1, 7, 13), (1, 7, 21),
   (1, 9, 18), (1, 9, 21), (1, 13, 18), (2, 6, 18), (2, 6, 22), (2, 8, 14), (2, 8, 22),
   (2, 14, 18), (3, 9, 15), (3, 9, 21), (3, 11, 20), (3, 11, 21), (3, 15, 20), (4, 8, 20),
   (4, 8, 22), (4, 10, 16), (4, 10, 22), (4, 16, 20), (5, 7, 19), (5, 7, 21), (5, 11, 17),
   (5, 11, 21), (5, 17, 19), (6, 12, 13), (6, 13, 18), (7, 12, 13), (7, 12, 19), (8, 14, 15),
   (8, 15, 20), (9, 14, 15), (9, 14, 18), (10, 16, 17), (10, 17, 19), (11, 16, 17), (11, 16, 20)]

/-- The points of `Z` with a label in `S` form a face of the convex hull of `Z`: there is a plane
`⟨u, p⟩ = c` with all points of `Z` on one side, `⟨u, Z i⟩ ≤ c`, that contains the points with a
label in `S` and no other point of `Z`, and `S` is not empty. Here `inner ℝ u p` is the inner
product `⟨u, p⟩` of `ℝ³`. -/
def IsFace (Z : Fin 23 → Point) (S : Set (Fin 23)) : Prop :=
  S.Nonempty ∧ ∃ (u : Point) (c : ℝ), u ≠ 0 ∧
    ∀ i, inner ℝ u (Z i) ≤ c ∧ (inner ℝ u (Z i) = c ↔ i ∈ S)

/-- The convex hull of `Z` is a polyhedron with the 23 vertices `Z 0, …, Z 22`, the 63 edges of the
list `edges` and the 42 triangular faces of the list `triangles`: the faces of `Z` are its single
points, the pairs of `edges` and the triples of `triangles`, and no other sets. -/
def IsPolyhedron (Z : Fin 23 → Point) : Prop :=
  ∀ S : Set (Fin 23), IsFace Z S ↔
    (∃ i, S = {i}) ∨ (∃ i j, (i, j) ∈ edges ∧ S = {i, j}) ∨
      (∃ i j k, (i, j, k) ∈ triangles ∧ S = {i, j, k})

/-! ## The main theorem -/

/-- Six decimal numbers with 100 decimal places, which approximate the six parameters `p` of the
theorem from below. -/
def p₀ : Fin 6 → ℝ :=
  ![0.0609098888350978647286694411417828909914215298696054655954592199580130366586544277124320028619279589,
    0.2450017884714105313881444284747400053193722623353607690537858307625250142667293908626664019627356233,
    0.8006073227069755445188109211196186838767026835325596844235499793171063923244497229424899138599593367,
    -0.3804135667424009050201086394482172576906529506286020030823020322896226221224063512220753377468501214,
    -0.2105769837926011398657864985415949525248273857431580715634896344874241819885474740373403246804107520,
    -0.5110721150687665338761868842310396579466187084490277739823901531457327417111868246534491356645249672]

/-- A decimal number with 100 decimal places, which approximates the minimal energy from below. -/
def E₀ : ℝ :=
  203.9301906628785361625711746375921873625629992865384612333789737795671338727815034909012213560492584470

/-- **The Thomson problem for 23 points.** There are six real numbers `p = (p 0, …, p 5)` with the
following properties.

* Each `p k` lies strictly between `p₀ k` and `p₀ k + 10⁻¹⁰⁰`.
* `p` is the only critical point: it is the only point `q` whose coordinates differ by at most
  `0.0001` from `0.0609, 0.2450, 0.8006, -0.3804, -0.2106, -0.5111` and at which the six partial
  derivatives of the energy `E(X(q))` vanish. This determines the six numbers.
* `X(p)` is a configuration of 23 distinct points on the unit sphere, every such configuration `Y`
  satisfies `E(X(p)) ≤ E(Y)`, and equality holds exactly when `Y` arises from `X(p)` by an
  orthogonal transformation and a relabelling of the points.
* The symmetry group of `X(p)` is the dihedral group `D₃` of six rotations: the maps `rotation k`
  and `halfTurn k` map the set of the points of `X(p)` onto itself, and they are the only orthogonal
  transformations with this property.
* The convex hull of `X(p)` is a polyhedron with 23 vertices, 63 edges and 42 triangular faces: a
  plane that has all points of `X(p)` on one side and contains one of them contains exactly one of
  them, or the two points of one of the 63 edges, or the three points of one of the 42 triangles,
  and each of these sets occurs.
* The minimal energy `E(X(p))` lies strictly between `E₀` and `E₀ + 10⁻¹⁰⁰`, so that the digits of
  `E₀` are its first 100 decimal places.

Every minimizer arises from `X(p)` by an orthogonal transformation and a relabelling of the points,
so that its symmetry group and its convex hull arise from those of `X(p)` by the same orthogonal
transformation. -/
theorem thomson_23_points :
    ∃ p : Fin 6 → ℝ,
      (∀ k, p₀ k < p k ∧ p k < p₀ k + 1 / 10 ^ 100) ∧
      (∀ q, IsCriticalPoint q ↔ q = p) ∧
      IsUniqueMinimizer (X p) ∧
      HasSymmetryGroupD3 (X p) ∧
      IsPolyhedron (X p) ∧
      E₀ < E (X p) ∧ E (X p) < E₀ + 1 / 10 ^ 100 := by
  sorry

end Thomson23
